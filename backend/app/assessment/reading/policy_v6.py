"""Weighted placement for the single-stage 2.5.0 reading assessment."""

from typing import Final

from app.assessment.contracts import BANDS

from .contracts import WeightedBandCount
from .policy_v5 import score as score

SKILL = "2.5.0"
SNAPSHOT: Final = 5
VERSION = "reading-routing-6"
SCORING_VERSION = "reading-objective-6"
TIMING = "reading-timing-4"
BLUEPRINTS = ("B2", "C1")
UNITS_PER_PASSAGE = 10
WEIGHTS = dict(zip(BANDS, range(1, 7), strict=True))
CUTS = dict(zip(BANDS, (0, 8, 16, 27, 41, 58), strict=True))
QUOTAS = {
    "B2": dict(zip(BANDS, (2, 2, 2, 1, 1, 2), strict=True)),
    "C1": dict(zip(BANDS, (2, 1, 1, 2, 2, 2), strict=True)),
}


def difficulty_counts():
    return {
        band: WeightedBandCount(
            weight=weight, correct=0, total=sum(quota[band] for quota in QUOTAS.values())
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
