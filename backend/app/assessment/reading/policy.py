"""Provisional routing and reporting. All thresholds operate on scored units."""

from dataclasses import dataclass
from typing import Literal

from app.assessment.contracts import BANDS, Band
from app.assessment.reading.contracts import (
    Classification,
    Competency,
    ModuleEvidence,
    PublicModule,
    ReadingResult,
)
from app.assessment.reading.text import SCORING_VERSION

VERSION = "reading-routing-1"
PASSAGE_UNITS = 4
STAGE_UNITS = 8
MIN_STAGES = 3
MAX_STAGES = 4
STRONG_TOTAL = 7
SUPPORT_TOTAL = 6
WEAK_TOTAL = 4
LOW_PASSAGE = 1
LIMITATION = (
    "This provisional CEFR-informed reading estimate reflects the passages and competencies "
    "sampled. The provisional cutoffs and modules require learner calibration."
)


def screening(a2: int, b1: int) -> tuple[Band, bool]:
    conflict = a2 <= 1 and b1 >= 3
    if a2 <= 1 and b1 <= 1:
        return "A1", conflict
    if a2 >= 3 and b1 <= 1:
        return "A2", conflict
    if a2 >= 2 and b1 >= 3:
        return "B2", conflict
    return "B1", conflict


def evidence(
    public: PublicModule,
    stage: int,
    correct_ids: set[str],
    groups: list[list[Competency]],
) -> ModuleEvidence:
    units = public.scoring_units
    scores = [
        sum(u.id in correct_ids for u in units if u.passage_id == p.id) for p in public.passages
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
        classification = "strong"
    elif supported:
        classification = "supported"
    elif total <= WEAK_TOTAL or min(scores) <= LOW_PASSAGE:
        classification = "weak"
    else:
        classification = "indeterminate"
    return ModuleEvidence(
        stage=stage,
        band=public.target_band,
        passage_bands=[p.target_band for p in public.passages],
        passage_scores=scores,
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


def contradictions(evidence: list[ModuleEvidence], replaced: set[Band]) -> list[Contradiction]:
    full = [m for m in evidence if m.band is not None]
    confirmed = full[-1] if full and full[-1].stage == MAX_STAGES else None
    weak = [
        m
        for m in full
        if m.classification == "weak"
        and not (confirmed and confirmed.band == m.band and confirmed.supported)
    ]
    supported = [m for m in full if m.supported]
    issues = []
    for lower in weak:
        if lower.band is not None and any(
            high.band is not None and BANDS.index(high.band) > BANDS.index(lower.band)
            for high in supported
        ):
            issues.append(Contradiction("higher_supported_lower_weak", lower.band))
    _, conflict = screening(*evidence[0].passage_scores)
    if conflict:
        coherent_b1 = any(m.supported and m.band == "B1" for m in full)
        coherent_lower = any(m.band in ("A1", "A2") for m in supported) and any(
            m.band == "B1" for m in weak
        )
        if not (coherent_b1 or coherent_lower):
            issues.append(Contradiction("screening_conflict", "B1"))
    for m in full:
        if (
            m.band is not None
            and not m.supported
            and max(m.passage_scores) == PASSAGE_UNITS
            and min(m.passage_scores) <= LOW_PASSAGE
        ):
            if not (
                confirmed
                and confirmed.band == m.band
                and max(confirmed.passage_scores) - min(confirmed.passage_scores) <= 1
                and confirmed.classification != "indeterminate"
            ):
                issues.append(Contradiction("passages_inconsistent", m.band))
    for band in sorted(replaced, key=BANDS.index):
        if not (
            confirmed
            and confirmed.band == band
            and any(
                m.band == band
                and m.stage != MAX_STAGES
                and m.supported == confirmed.supported
                and m.classification == confirmed.classification
                for m in full
            )
        ):
            issues.append(Contradiction("boundary_changed_after_replacement", band))
    return list(dict.fromkeys(issues))


def next_stage(modules: list[ModuleEvidence], replaced: set[Band]) -> Decision | None:
    current = modules[-1]
    if current.stage == 1:
        target, conflict = screening(*current.passage_scores)
        return Decision(target, "screening_conflict" if conflict else "screening")
    band = current.band
    if band is None:
        raise ValueError("Full module needs a band")
    higher, lower = adjacent(band, 1), adjacent(band, -1)
    if current.stage == 2:
        if current.classification == "strong" and higher:
            return Decision(higher, "strong")
        if current.classification == "weak" and lower:
            return Decision(lower, "weak")
        return Decision(band, "confirm_band")
    if current.stage == MAX_STAGES:
        return None
    if current.classification == "strong" and higher and all(m.band != higher for m in modules):
        return Decision(higher, "test_higher_boundary")
    if not any(m.supported for m in modules):
        if current.classification == "indeterminate":
            return Decision(band, "resolve_indeterminate")
        if current.classification == "weak" and lower:
            return Decision(lower, "test_lower_boundary")
        return Decision("A1", "check_a1_threshold")
    if issues := contradictions(modules, replaced):
        return Decision(issues[0].band, issues[0].code)
    return None


def report(modules: list[ModuleEvidence], replaced: set[Band], *, fixture=False) -> ReadingResult:
    if len(modules) < MIN_STAGES:
        raise ValueError("Incomplete diagnostic")
    issues = contradictions(modules, replaced)
    supported = [m.band for m in modules if m.supported and m.band is not None]
    status: Literal["supported", "below_a1", "inconclusive"]
    if issues:
        status, level = "inconclusive", None
        reasons = list(dict.fromkeys(issue.code for issue in issues))
    elif supported:
        status, level, reasons = "supported", max(supported, key=BANDS.index), []
    elif any(m.band == "A1" for m in modules):
        status, level, reasons = "below_a1", None, ["a1_not_yet_supported"]
    else:
        status, level, reasons = "inconclusive", None, ["no_supported_full_module"]
    return ReadingResult(
        status=status,
        level=level,
        reasons=reasons,
        modules=modules,
        limitation=LIMITATION,
        routing_policy=VERSION,
        scoring_policy=SCORING_VERSION,
        fixture=fixture,
    )
