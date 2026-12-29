"""Scoring and weighted placement for Reading v2.6.0."""

from collections import Counter
from typing import Final, get_args

from app.assessment.contracts import BANDS

from . import text
from .contracts import Answered, Competency, ModuleEvidence, WeightedBandCount

SKILL = "2.6.0"
SNAPSHOT: Final = 6
VERSION = "reading-routing-7"
SCORING_VERSION = "reading-objective-7"
TIMING = "reading-timing-4"
BLUEPRINTS = ("B2", "C1")
UNITS_PER_PASSAGE = 10
WEIGHTS = dict(zip(BANDS, range(1, 7), strict=True))
QUOTAS = {
    "B2": dict(zip(BANDS[1:], (3, 2, 2, 1, 2), strict=True)),
    "C1": dict(zip(BANDS[1:], (2, 2, 2, 2, 2), strict=True)),
}


def _total(band):
    return sum(quota.get(band, 0) for quota in QUOTAS.values())


# Two correct at the target band plus all available points below it.
CUTS = {"A1": 0}
points_below = 0
for band in BANDS[1:]:
    CUTS[band] = points_below + 2 * WEIGHTS[band]
    points_below += _total(band) * WEIGHTS[band]


def difficulty_counts():
    return {
        band: WeightedBandCount(
            weight=weight, correct=0, total=_total(band)
        )
        for band, weight in WEIGHTS.items()
    }


def placement(counts):
    points = sum(count.correct * count.weight for count in counts.values())
    maximum = sum(count.total * count.weight for count in counts.values())
    level = next(
        (
            band for band in reversed(BANDS[1:])
            if points >= CUTS[band] and counts[band].correct >= 2
        ),
        "A1",
    )
    return level, points, maximum


def score(public, keys, responses):
    groups = {g.id: g for g in public.groups}
    scores = {}
    for unit in public.scoring_units:
        response = responses[unit.id]
        if response["status"] in ("timeout_unanswered", "learner_skipped"):
            scores[unit.id] = response["status"]
            continue
        answer = Answered.model_validate(response)
        if not text.response_valid(unit, answer, groups):
            scores[unit.id] = "invalid_answer"
        elif text.matches(keys[unit.id], answer.answer):
            scores[unit.id] = "answered_correctly"
        else:
            scores[unit.id] = "answered_incorrectly"

    for group in public.groups:
        if group.reuse_headings or not group.options:
            continue
        members = [unit.id for unit in public.scoring_units if unit.task_id == group.id]
        choices = {uid: responses[uid].get("answer") for uid in members}
        counts = Counter(choices.values())
        for uid, answer in choices.items():
            if answer and counts[answer] > 1:
                scores[uid] = "invalid_answer"
    return scores


def evidence(public, scores, reason):
    units = public.scoring_units
    correct = {unit.competency for unit in units if scores[unit.id] == "answered_correctly"}
    assessed = {unit.competency for unit in units if scores[unit.id] in {
        "answered_correctly", "answered_incorrectly",
    }}
    outcomes = Counter(scores.values())
    points = outcomes["answered_correctly"]
    return ModuleEvidence(
        stage=1, band=public.target_band, passage_bands=[public.target_band],
        passage_scores=[points], passage_totals=[len(units)],
        passage_answered=[points + outcomes["answered_incorrectly"]], total_correct=points,
        outcomes=dict(outcomes), submission_reason=reason,
        competencies_sampled=sorted({unit.competency for unit in units}),
        competencies_correct=sorted(correct),
        competencies_assessed=sorted(assessed),
        competencies_unassessed=sorted(set(get_args(Competency)) - assessed),
    )
