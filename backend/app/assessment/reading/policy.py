"""reading-routing-2. Retain this implementation for attempts pinned to it."""

from dataclasses import dataclass
from typing import Literal

from app.assessment.contracts import BANDS, Band
from app.assessment.reading.contracts import (
    AssessmentVersions,
    Classification,
    Competency,
    ModuleEvidence,
    PublicModule,
    ReadingResult,
)
from app.assessment.reading.text import SCORING_VERSION
from app.footprints import traced

VERSION = "reading-routing-2"
PASSAGE_UNITS = 4
STAGE_UNITS = 8
MIN_STAGES = 3
MAX_STAGES = 4
STRONG_TOTAL = 7
SUPPORT_TOTAL = 6
WEAK_TOTAL = 4
LOW_PASSAGE = 1
MIN_ANSWERED_PER_PASSAGE = 3
LIMITATION = (
    "This provisional CEFR-informed reading estimate reflects the passages and competencies "
    "sampled. The provisional cutoffs and modules require learner calibration."
)


def screening(a2: int, b1: int, a2_answered: int = PASSAGE_UNITS) -> tuple[Band, bool]:
    conflict = a2_answered >= MIN_ANSWERED_PER_PASSAGE and a2 <= 1 and b1 >= 3
    if a2 <= 1 and b1 <= 1:
        return "A1", conflict
    if a2 >= 3 and b1 <= 1:
        return "A2", conflict
    if a2 >= 2 and b1 >= 3:
        return "B2", conflict
    return "B1", conflict


def screening_route(module: ModuleEvidence) -> tuple[Band, bool]:
    if module.passage_totals:
        from .policy_v3 import screening_route as timed_screening

        return timed_screening(module)
    a2, b1 = module.passage_scores
    return screening(a2, b1, module.passage_answered[0] if module.passage_answered else 0)


@traced
def evidence(
    public: PublicModule,
    stage: int,
    correct_ids: set[str],
    groups: list[list[Competency]],
    answered_ids: set[str],
) -> ModuleEvidence:
    units = public.scoring_units
    scores = [
        sum(u.id in correct_ids for u in units if u.passage_id == p.id) for p in public.passages
    ]
    answered = [
        sum(u.id in answered_ids for u in units if u.passage_id == p.id) for p in public.passages
    ]
    sampled = {u.competency for u in units}
    correct = {u.competency for u in units if u.id in correct_ids}
    covered = [g for g in groups if sampled.intersection(g) and correct.intersection(g)]
    unsupported = [g for g in groups if g not in covered]
    total = sum(scores)
    supported = stage > 1 and total >= SUPPORT_TOTAL and min(scores) >= 2 and not unsupported
    classification: Classification
    if stage == 1:
        classification = "screening"
    elif total >= STRONG_TOTAL and min(scores) >= 3:
        classification = "strong" if supported else "strong_unsupported"
    elif supported:
        classification = "supported"
    elif min(answered) >= MIN_ANSWERED_PER_PASSAGE and (
        total <= WEAK_TOTAL or min(scores) <= LOW_PASSAGE
    ):
        classification = "weak"
    else:
        classification = "indeterminate"
    return ModuleEvidence(
        stage=stage,
        band=public.target_band,
        passage_bands=[p.target_band for p in public.passages],
        passage_scores=scores,
        passage_answered=answered,
        total_correct=total,
        classification=classification,
        supported=supported,
        competencies_sampled=sorted(sampled),
        competencies_correct=sorted(correct),
        competency_groups_supported=covered,
        competency_groups_not_supported=unsupported,
    )


def adjacent(band: Band, step: int) -> Band | None:
    target = BANDS.index(band) + step
    return BANDS[target] if 0 <= target < len(BANDS) else None


@dataclass(frozen=True)
class Decision:
    band: Band
    reason: str


@dataclass(frozen=True)
class Contradiction:
    code: str
    band: Band


@dataclass
class BandEvidence:
    supported: set[Band]
    issues: list[Contradiction]


def _balanced(module: ModuleEvidence) -> bool:
    if module.passage_totals:
        rates = [s / n for s, n in zip(module.passage_scores, module.passage_totals, strict=True)]
        return max(rates) - min(rates) <= 0.200001
    return max(module.passage_scores) - min(module.passage_scores) <= 1


def _band_evidence(modules: list[ModuleEvidence], replaced: set[Band]) -> BandEvidence:
    supported: set[Band] = set()
    weak: set[Band] = set()
    issues = []
    confirmation = modules[-1] if modules[-1].stage == MAX_STAGES else None
    for band in BANDS:
        positive = [m for m in modules if m.band == band and m.supported]
        negative = [m for m in modules if m.band == band and m.classification == "weak"]
        if positive and negative:
            if len(positive) == 2 and confirmation in positive:
                supported.add(band)
            elif len(negative) == 2 and confirmation in negative and _balanced(confirmation):
                weak.add(band)
            else:
                issues.append(Contradiction("same_band_conflict", band))
        elif positive:
            supported.add(band)
        elif negative:
            weak.add(band)

    for band in sorted(weak, key=BANDS.index):
        if any(BANDS.index(high) > BANDS.index(band) for high in supported):
            issues.append(Contradiction("higher_supported_lower_weak", band))
    _, conflict = screening_route(modules[0])
    if (
        conflict
        and "B1" not in supported
        and not ("B1" in weak and supported.intersection(("A1", "A2")))
    ):
        target: Band = "A2" if "B1" in weak else "B1"
        issues.append(Contradiction("screening_conflict", target))

    for m in modules:
        if (
            m.band is not None
            and m.classification == "weak"
            and max(m.passage_scores)
            == (max(m.passage_totals) if m.passage_totals else PASSAGE_UNITS)
            and min(m.passage_scores) <= LOW_PASSAGE
            and not (
                confirmation
                and confirmation.band == m.band
                and _balanced(confirmation)
                and (confirmation.supported or confirmation.classification == "weak")
            )
        ):
            issues.append(Contradiction("passages_inconsistent", m.band))
    for band in sorted(replaced, key=BANDS.index):
        if not (
            confirmation
            and confirmation.band == band
            and any(
                m.band == band
                and m.stage != MAX_STAGES
                and (
                    (m.supported and confirmation.supported)
                    or m.classification == confirmation.classification == "weak"
                )
                for m in modules
            )
        ):
            issues.append(Contradiction("boundary_changed_after_replacement", band))
    return BandEvidence(supported, list(dict.fromkeys(issues)))


def _below_a1(modules: list[ModuleEvidence]) -> bool:
    full = modules[1:]
    return (
        all(m.classification == "weak" for m in full)
        and sum(
            m.band == "A1"
            and m.passage_answered == (m.passage_totals or [PASSAGE_UNITS, PASSAGE_UNITS])
            and _balanced(m)
            for m in full
        )
        >= 2
    )


@traced
def next_stage(modules: list[ModuleEvidence], replaced: set[Band]) -> Decision | None:
    current = modules[-1]
    if current.stage == 1:
        target, conflict = screening_route(current)
        return Decision(target, "screening_conflict" if conflict else "screening")
    if current.stage == MAX_STAGES:
        return None
    band = current.band
    if band is None:
        raise ValueError("Full module needs a band")
    outcome = _band_evidence(modules, replaced)
    if outcome.issues:
        issue = outcome.issues[0]
        return Decision(issue.band, issue.code)
    if current.classification == "strong_unsupported" or (
        not outcome.supported
        and any(m.band == band and m.classification == "strong_unsupported" for m in modules)
    ):
        return Decision(band, "confirm_missing_competencies")

    higher, lower = adjacent(band, 1), adjacent(band, -1)
    if (
        current.classification == "strong"
        and current.supported
        and higher
        and all(m.band != higher for m in modules)
    ):
        return Decision(higher, "strong" if current.stage == 2 else "test_higher_boundary")
    if current.stage == 2:
        if current.classification == "weak" and lower:
            return Decision(lower, "weak")
        return Decision(band, "confirm_band")
    if outcome.supported or _below_a1(modules):
        return None
    if current.classification == "weak":
        return Decision(lower or band, "test_lower_boundary" if lower else "check_a1_threshold")
    return Decision(band, "resolve_indeterminate")


@traced
def report(
    modules: list[ModuleEvidence],
    replaced: set[Band],
    *,
    scoring_policy=SCORING_VERSION,
    assessment_versions: AssessmentVersions | None = None,
    fixture=False,
) -> ReadingResult:
    if not MIN_STAGES <= len(modules) <= MAX_STAGES:
        raise ValueError("Invalid completed stage count")
    outcome = _band_evidence(modules, replaced)
    status: Literal["supported", "below_a1", "inconclusive"]
    level = None
    if outcome.issues:
        status = "inconclusive"
        reasons = list(dict.fromkeys(issue.code for issue in outcome.issues))
    elif outcome.supported:
        status, level, reasons = "supported", max(outcome.supported, key=BANDS.index), []
    elif _below_a1(modules):
        status, reasons = "below_a1", ["confirmed_below_a1_threshold"]
    elif any(m.classification == "strong_unsupported" for m in modules):
        status, reasons = "inconclusive", ["insufficient_competency_evidence"]
    else:
        status, reasons = "inconclusive", ["no_supported_full_module"]
    return ReadingResult(
        status=status,
        level=level,
        reasons=reasons,
        modules=modules,
        limitation=LIMITATION,
        routing_policy=VERSION,
        scoring_policy=scoring_policy,
        assessment_versions=assessment_versions,
        fixture=fixture,
    )
