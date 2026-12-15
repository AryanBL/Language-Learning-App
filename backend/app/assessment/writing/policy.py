"""Deterministic implementation of the skill's provisional writing pilot policy."""

from dataclasses import dataclass, field
from itertools import combinations

from app.assessment.contracts import BANDS

MAX_TASKS = 4
POSITIVE = {"strong", "adequate"}
BAD_BELOW_A1 = {
    "off_topic",
    "wrong_language",
    "mixed_language",
    "copied_material",
    "embedded_instructions",
    "authenticity_uncertain",
    "conflict",
}


@dataclass(frozen=True)
class Sample:
    key: str
    mode: str
    source_based: bool
    rating: dict
    conflicts: tuple[tuple[str, str | None], ...] = ()
    independent: bool = False

    @property
    def target(self):
        return "A2" if self.key == "screening" else self.key

    @property
    def credible(self):
        return (
            self.rating["sample_level"] is not None
            and self.rating["sample_performance"] in POSITIVE
            and self.rating["sample_sufficiency"] == "sufficient"
            and self.rating["response_status"] == "usable"
            and not self.conflicts
        )


@dataclass(frozen=True)
class Decision:
    status: str | None = None
    level: str | None = None
    reason: str = "more_evidence_needed"
    key: str | None = None
    mode: str | None = None
    missing: tuple[str, ...] = ()
    conflicts: frozenset[tuple[str, str | None]] = field(default_factory=frozenset)

    def route(self):
        return {
            "key": self.key,
            "mode": self.mode,
            "reason": self.reason,
            "missing": list(self.missing),
        }


def band_at_least(level, band):
    return level is not None and BANDS.index(level) >= BANDS.index(band)


def clamped_level(sample, row):
    level = row["demonstrated_level"]
    if band_at_least(level, sample.target):
        return sample.target
    return level


def observed(sample, scope, field, band):
    return {
        row[field]
        for row in sample.rating[scope]
        if row["performance"] in POSITIVE
        and row["sufficiency"] == "sufficient"
        and band_at_least(clamped_level(sample, row), band)
    }


def needs_second(sample, prior, response_id):
    r = sample.rating
    if r["response_status"] not in ("usable", "partial"):
        return False
    return (
        r["uncertainty"] == "high"
        or bool({"borderline", "conflict", "authenticity_uncertain"} & set(r["flags"]))
        or (
            sample.key != "screening"
            and (
                r["sample_level"] in ("C1", "C2")
                or sample.key == "A1"
                and r["sample_performance"] == "weak"
            )
        )
        or bool(contradictions([*prior, sample]))
        or int(response_id[-2:], 16) < 13  # Stable, approximately 5% quality sample.
    )


def disagreements(primary, second):
    critical_flags = {
        "off_topic",
        "wrong_language",
        "copied_material",
        "embedded_instructions",
        "authenticity_uncertain",
        "task_floor",
    }
    keys = ("sample_level", "response_status", "sample_sufficiency")
    scopes = []
    if (
        any(primary[k] != second[k] for k in keys)
        or (set(primary["flags"]) ^ set(second["flags"])) & critical_flags
        or material_performance(primary["sample_performance"], second["sample_performance"])
    ):
        scopes.append({"kind": "sample", "id": None})
    for bucket, key in (("dimensions", "dimension_id"), ("competencies", "competency_id")):
        for a, b in zip(
            sorted(primary[bucket], key=lambda x: x[key]),
            sorted(second[bucket], key=lambda x: x[key]),
            strict=True,
        ):
            if (
                a["demonstrated_level"] != b["demonstrated_level"]
                or a["sufficiency"] != b["sufficiency"]
                or a.get("status") != b.get("status")
                or material_performance(a["performance"], b["performance"])
            ):
                scopes.append({"kind": key.removesuffix("_id"), "id": a[key]})
    return scopes


def material_performance(left, right):
    return left != right and not {left, right} <= POSITIVE


def contradictions(samples):
    """Two corroborating positives can resolve a single negative at comparable demands."""
    conflicts = set()
    for scope in (
        "sample",
        "task_communication",
        "coherence_cohesion",
        "lexical_resource",
        "grammar",
    ):
        points = []
        for sample in samples:
            if sample.key == "screening":
                continue
            if scope == "sample":
                r = sample.rating
                points.append(
                    (
                        r["sample_level"],
                        r["sample_performance"],
                        sample.target,
                        r["sample_sufficiency"],
                        sample.mode,
                    )
                )
            else:
                row = next(r for r in sample.rating["dimensions"] if r["dimension_id"] == scope)
                points.append(
                    (
                        clamped_level(sample, row),
                        row["performance"],
                        sample.target,
                        row["sufficiency"],
                        sample.mode,
                    )
                )
        negatives = [p for p in points if p[1] == "weak" and p[3] == "sufficient"]
        for _, _, band, _, _ in negatives:
            positives = [
                p
                for p in points
                if p[1] in POSITIVE and p[3] == "sufficient" and band_at_least(p[0], band)
            ]
            if positives and (len(negatives) != 1 or len({p[4] for p in positives}) < 2):
                conflicts.add(("sample", None) if scope == "sample" else ("dimension", scope))
    return frozenset(conflicts)


def below_a1(samples):
    valid = [
        s
        for s in samples
        if s.key == "A1"
        and s.independent
        and not s.conflicts
        and s.rating["response_status"] in ("usable", "partial")
        and s.rating["sample_performance"] == "weak"
        and s.rating["sample_sufficiency"] == "sufficient"
        and "task_floor" in s.rating["flags"]
        and not (set(s.rating["flags"]) & BAD_BELOW_A1)
    ]
    return len(valid) >= 2 and len({s.mode for s in valid}) == 2


def upper_probe(sample, maximum):
    """Three sufficiently anchored dimensions can justify probing a higher demand."""
    if not sample.credible or sample.rating["sample_performance"] != "strong":
        return None
    supports = [
        r["demonstrated_level"]
        for r in sample.rating["dimensions"]
        if r["performance"] in POSITIVE
        and r["sufficiency"] == "sufficient"
        and r["demonstrated_level"] is not None
    ]
    for band in reversed(BANDS[BANDS.index(sample.target) + 1 : BANDS.index(maximum) + 1]):
        if sum(band_at_least(level, band) for level in supports) >= 3:
            return band
    return None


def requested(skill, samples, delivered):
    conflicts = contradictions(samples).union(
        c for s in samples if s.key != "screening" for c in s.conflicts
    )
    credible = [s for s in samples if s.key != "screening" and s.credible]
    candidate = max((s.rating["sample_level"] for s in credible), key=BANDS.index, default=None)
    last = samples[-1] if samples else None
    if conflicts:
        if delivered >= MAX_TASKS:
            return Decision("inconclusive", reason="unresolved_disagreement", conflicts=conflicts)
        return Decision(
            key=candidate or (last.target if last else "A1"),
            reason="confirmation",
            conflicts=conflicts,
        )

    if not credible and below_a1(samples):
        return Decision("below_a1", reason="affirmative_below_a1")

    if candidate:
        # At the task cap, an unconfirmed higher probe must not erase a
        # corroborated lower band. Only consider bands actually observed.
        candidates = sorted(
            {s.rating["sample_level"] for s in credible}, key=BANDS.index, reverse=True
        )
        for band in candidates if delivered >= MAX_TASKS else [candidate]:
            decision = assess_band(skill, credible, band, delivered, last)
            if decision.status == "supported" or delivered < MAX_TASKS:
                return decision
        return assess_band(skill, credible, candidate, delivered, last)

    if delivered >= MAX_TASKS:
        return Decision("inconclusive", reason="budget_exhausted")
    if last is None:
        return Decision(key="A1", reason="accessible_sample")
    performance = last.rating["sample_performance"]
    if last.key == "screening":
        start = (
            (upper_probe(last, "B2") or "B1")
            if last.credible and performance == "strong"
            else "A2"
            if last.credible
            else "A1"
        )
        return Decision(key=start, reason="target")
    band = BANDS.index(last.target)
    if performance == "weak" and band:
        band -= 1
    complementary = "production" if last.mode == "interaction" else "interaction"
    return Decision(key=BANDS[band], mode=complementary, reason="confirmation")


def assess_band(skill, credible, candidate, delivered, last):
    mandatory = set(skill.blueprints[candidate]["mandatory_competencies"])
    qualified = [s for s in credible if band_at_least(s.rating["sample_level"], candidate)]
    seen = set().union(
        *(observed(s, "competencies", "competency_id", candidate) for s in qualified)
    )
    missing = tuple(sorted(mandatory - seen))
    if (
        delivered == 2
        and last
        and last in qualified
        and not missing
        and observed(last, "dimensions", "dimension_id", candidate) == skill.dimensions.keys()
    ):
        probe = upper_probe(last, "C2")
        if probe:
            return Decision(key=probe, reason="upper_boundary")
    for pair in combinations(qualified, 2):
        if pair[0].mode == pair[1].mode or all(s.source_based for s in pair):
            continue
        competencies = [observed(s, "competencies", "competency_id", candidate) for s in pair]
        dimensions = set().union(
            *(observed(s, "dimensions", "dimension_id", candidate) for s in pair)
        )
        if (
            mandatory <= set.union(*competencies)
            and dimensions == skill.dimensions.keys()
            and all({"W01", "W02"} <= c for c in competencies)
            and (candidate != "A1" or set.union(*competencies) & {"W04", "W05", "W06"})
        ):
            return Decision("supported", candidate, reason="coverage_met")
    if delivered >= MAX_TASKS:
        return Decision("inconclusive", reason="budget_exhausted", missing=missing)
    modes = {s.mode for s in qualified}
    mode = ("production" if "interaction" in modes else "interaction") if len(modes) == 1 else None
    if candidate == "A1" and not seen & {"W04", "W05", "W06"}:
        missing = tuple(sorted({*missing, "W04", "W05", "W06"}))
    return Decision(
        key=candidate,
        mode=mode,
        reason="coverage" if missing else "confirmation",
        missing=missing,
    )
