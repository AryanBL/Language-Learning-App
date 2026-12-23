"""Pilot policy. No weights for question format or difficulty."""

from .contracts import PhaseSettings
from .text import require

VERSION = "reading-routing-5-pilot"
SCORING_VERSION = "reading-objective-5-pilot"
TIMING = "reading-timing-3-pilot"
BANDS = ("B2", "C1", "C2", "A2")
QUOTAS = {"A2": (2, 2, 2), "B2": (4, 5, 3), "C1": (4, 7, 3), "C2": (3, 5, 4)}
DURATIONS = {"base": 1800, "challenge": 960, "probe": 360}
PROBE_CUT = 8


def settings(config):
    return PhaseSettings(
        prefetch=config.reading_prefetch_enabled,
        retrieval=config.reading_similarity_enabled,
        offer_seconds=config.reading_offer_seconds,
        grace_seconds=config.reading_reservation_grace_seconds,
    )


def labels(band, questions):
    foundation, core, stretch = QUOTAS[band]
    require(len(questions) == foundation + core + stretch, "difficulty_mix")
    order = ("R02", "R01", "R06", "R03", "R05", "R07", "R04", "R08", "R09")
    ranked = sorted(range(len(questions)), key=lambda i: order.index(questions[i]["competency"]))
    result = ["CORE"] * len(questions)
    for i in ranked[:foundation]:
        result[i] = "FOUNDATION"
    used = set()
    for i in reversed(ranked[foundation:]):
        family = questions[i]["family"]
        if family not in used:
            used.add(family)
            result[i] = "STRETCH"
            if len(used) == stretch:
                return result
    require(False, "difficulty_mix")


def placement(correct):
    return (
        "C1" if correct >= 21 else "B2" if correct >= 14 else "B1" if correct >= PROBE_CUT else None
    )


def probe_placement(correct):
    return "A2" if correct >= 4 else "A1"


def promote(base, correct, valid, reason):
    return "C2" if base == "C1" and valid == 12 and correct >= 10 and reason == "manual" else base


def score(public, keys, responses):
    """Reuse the frozen objective matcher and respect each non-reusable bank."""
    from collections import Counter

    from .policy_v3 import score as objective_score

    outcomes = objective_score(public, keys, responses)
    for group in public.groups:
        if group.reuse_headings or not group.options:
            continue
        members = [u.id for u in public.scoring_units if u.task_id == group.id]
        choices = {uid: responses[uid].get("answer") for uid in members}
        counts = Counter(choices.values())
        for uid, answer in choices.items():
            if answer and counts[answer] > 1:
                outcomes[uid] = "invalid_answer"
    return outcomes
