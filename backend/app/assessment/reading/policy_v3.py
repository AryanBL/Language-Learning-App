"""Pilot cutoffs; use only with the timed snapshot. Share conflict resolution with V2."""

from collections import Counter

from . import policy, text
from .contracts import ModuleEvidence

VERSION = "reading-routing-3"
SCORING_VERSION = "reading-objective-2"
TIMING = "reading-timing-1"
DURATIONS = {"screening": 720, "A1": 600, "A2": 720, "B1": 840, "B2": 960, "C1": 1080, "C2": 1200}
# support, strong, minimum attempted, minimum correct, strong minimum (per passage)
CUTS = {10: (8, 9, 4, 3, 4), 12: (9, 11, 5, 3, 5), 14: (11, 13, 6, 4, 5)}


def screening_route(module):
    a, b = module.passage_scores
    if min(module.passage_answered) < 4:
        return ("B1" if max(a, b) >= 3 else "A2"), False
    if a <= 1 and b <= 1:
        return "A1", False
    if a >= 4 and b <= 1:
        return "A2", False
    if a >= 3 and b >= 4:
        return "B2", False
    return "B1", a <= 1 and b >= 4


def score(public, keys, responses):
    groups = {g.id: g for g in public.groups}
    scores = {}
    for u in public.scoring_units:
        response = responses[u.id]
        if response["status"] in ("timeout_unanswered", "learner_skipped"):
            scores[u.id] = response["status"]
        else:
            from .contracts import Answered

            answer = Answered.model_validate(response)
            if not text.response_valid(u, answer, groups):
                scores[u.id] = "invalid_answer"
            elif text.matches(keys[u.id], answer.answer):
                scores[u.id] = "answered_correctly"
            else:
                scores[u.id] = "answered_incorrectly"
    return scores


def evidence(public, stage, scores, groups, reason, *, cuts=CUTS):
    units = public.scoring_units
    correct = {u.competency for u in units if scores[u.id] == "answered_correctly"}
    missing = [g for g in groups if not correct.intersection(g)]
    rows = [[scores[u.id] for u in units if u.passage_id == p.id] for p in public.passages]
    points = [r.count("answered_correctly") for r in rows]
    attempted = [s + r.count("answered_incorrectly") for s, r in zip(points, rows, strict=True)]
    total = sum(points)
    support, strong, floor, low, high = cuts[len(units)]
    sufficient = min(attempted) >= floor
    supported = stage > 1 and sufficient and total >= support and min(points) >= low and not missing
    classification = "indeterminate"
    if stage == 1:
        classification = "screening"
    elif sufficient:
        if total >= strong and min(points) >= high:
            classification = "strong" if supported else "strong_unsupported"
        elif supported:
            classification = "supported"
        elif total * 2 <= sum(attempted) or min(points) <= 1:
            classification = "weak"
    return ModuleEvidence.model_validate(
        dict(
            stage=stage,
            band=public.target_band,
            passage_bands=[p.target_band for p in public.passages],
            passage_scores=points,
            passage_totals=list(map(len, rows)),
            passage_answered=attempted,
            total_correct=total,
            outcomes=dict(Counter(scores.values())),
            submission_reason=reason,
            classification=classification,
            supported=supported,
            competencies_sampled=sorted({u.competency for u in units}),
            competencies_correct=sorted(correct),
            competency_groups_supported=[g for g in groups if g not in missing],
            competency_groups_not_supported=missing,
        )
    )


next_stage = policy.next_stage


def report(modules, replaced, **kwargs):
    result = policy.report(modules, replaced, **kwargs)
    result.routing_policy = VERSION
    if result.status == "inconclusive" and any(
        (m.outcomes or {}).get("timeout_unanswered") for m in modules
    ):
        result.reasons.append("timeout_insufficient")
    return result
