from app.assessment.contracts import BANDS

MAX_TASKS = 5


def next_band(evaluations):
    if not evaluations:
        return "B1"
    last = evaluations[-1]
    step = {"meets": 1, "below": -1, "insufficient": 0}[last["verdict"]]
    return BANDS[max(0, min(len(BANDS) - 1, BANDS.index(last["band"]) + step))]


def estimate(evaluations):
    """Two distinct demonstrations at or above the estimate; cap at the lowest failed band."""
    passed = sorted(
        (BANDS.index(e["band"]) for e in evaluations if e["verdict"] == "meets"), reverse=True
    )
    if len(passed) < 2:
        return None
    ceiling = min(
        (BANDS.index(e["band"]) - 1 for e in evaluations if e["verdict"] == "below"), default=5
    )
    level = min(passed[1], ceiling)
    return BANDS[level] if level >= 0 else None
