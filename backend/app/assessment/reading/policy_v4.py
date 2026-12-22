"""Provisional adaptive cutoffs for the two B1 screening passages."""

from . import policy, policy_v3
from .contracts import ReadingResult

VERSION = "reading-routing-4"
SCORING_VERSION = "reading-objective-3"
TIMING = "reading-timing-2"
DURATIONS = {band: duration // 2 for band, duration in policy_v3.DURATIONS.items()}
DURATIONS["screening"] = 840
score = policy_v3.score


def screening_route(module):
    a, b = module.passage_scores
    if min(module.passage_answered) < 4:
        return "B1", True
    if abs(a - b) >= 3:
        return "B1", True
    total = a + b
    if total <= 2:
        return "A1", False
    if total <= 6 or min(a, b) < 3:
        return "A2", False
    if total == 10:
        return "C1", False
    if total == 9:
        return "B2", False
    return "B1", False


def evidence(public, stage, scores, groups, reason):
    module = policy_v3.evidence(
        public,
        stage,
        scores,
        groups,
        reason,
        cuts={
            5: (4, 5, 4, 4, 5),
            6: (5, 6, 5, 5, 6),
            7: (5, 6, 6, 5, 6),
            10: policy_v3.CUTS[10],
        },
    )
    if stage == 1:
        band, uncertain = screening_route(module)
        module.supported = not uncertain and band in ("B1", "B2", "C1")
    return module


def next_stage(modules, replaced):
    first, last = modules[0], modules[-1]
    if len(modules) >= 3:
        return None
    if len(modules) == 1:
        band, uncertain = screening_route(first)
        if band == "B1" and not uncertain and not replaced:
            return None
        return policy.Decision(band, "screening")
    if last.classification == "strong":
        target = policy.adjacent(last.band, 1)
    elif last.classification == "weak":
        target = policy.adjacent(last.band, -1) or "A1"
    elif last.supported and last.band not in replaced:
        return None
    else:
        target = last.band
    if target and not (target == "B1" and first.supported and last.band == "B2"):
        return policy.Decision(target, "confirmation")
    return None


def report(modules, replaced, **kwargs):
    supported = [m.band or "B1" for m in modules if m.supported]
    weak = [m.band for m in modules if m.classification == "weak"]
    from app.assessment.contracts import BANDS

    eligible = [b for b in supported if all(BANDS.index(b) < BANDS.index(w) for w in weak)]
    level = max(eligible, key=BANDS.index, default=None)
    status = "supported" if level else "below_a1" if weak.count("A1") >= 2 else "inconclusive"
    reasons = []
    if status == "inconclusive":
        reasons.append("no_supported_full_module")
        if any(m.outcomes.get("timeout_unanswered") for m in modules):
            reasons.append("timeout_insufficient")
    if status == "below_a1":
        reasons.append("confirmed_below_a1_threshold")
    return ReadingResult(
        status=status,
        level=level,
        reasons=reasons,
        modules=modules,
        limitation=policy.LIMITATION,
        routing_policy=VERSION,
        **kwargs,
    )
