"""Track the effect of bounded question repairs across generation and recovery."""

import json
from hashlib import sha256

from .text import normal


def fingerprint(value):
    return sha256(json.dumps(value, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def _questions(draft, scope):
    return {q["slot"]: q for q in draft["questions"] if q["slot"] in scope} if draft else {}


def _content(question):
    content = {key: value for key, value in question.items() if key != "justification"}
    # Exact answer and citation changes, including casing, can correct a defect.
    content["prompt"] = normal(question["prompt"], punctuation=".!?")
    return content


def changed_questions(before, after, scope):
    old, new = _questions(before, scope), _questions(after, scope)
    return sorted(
        slot for slot in old if slot in new and _content(old[slot]) != _content(new[slot])
    )


def attempt_version(before, after, scope, output_hash):
    return {
        "scope": sorted(scope),
        "before": _questions(before, scope),
        "after": _questions(after, scope),
        "output_fingerprint": output_hash,
        "changed_questions": changed_questions(before, after, scope),
    }


def _defect_key(record):
    # Paths and wording may change when the same educational defect is restated.
    code = {
        "review_ambiguity": "review_ambiguous",
        "review_answerability": "review_unanswerable",
    }.get(record["code"], record["code"])
    return record["stage"], code, record.get("entity")


def record_rejection(history, version, previous_defects, current_defects, *, stall_limit):
    """Stop when the same question defect survives two consecutive repair attempts."""
    prior = {_defect_key(row): row for row in previous_defects}
    current = {_defect_key(row): row for row in current_defects}
    if not version.get("installed", True) or not version["after"] or all(
        row["code"] == "refinement_unchanged" for row in current_defects
    ):
        # An unusable response leaves the original defects in the trusted draft.
        current = prior | current
    persisted = prior.keys() & current.keys()
    severity = {"blocking": 2, "major": 1, "advisory": 0}
    improved = {
        key[2] for key in prior.keys() - current.keys()
    } | {
        key[2] for key in persisted
        if severity.get(current[key].get("severity"), 2)
        < severity.get(prior[key].get("severity"), 2)
    }
    # Resolution of a different defect on the same slot counts as progress.
    # Wording changes alone cannot clear an independently confirmed defect.
    previous_stalls = {
        tuple(row["defect"]): row["count"] for row in (history[-1]["stalls"] if history else ())
    }
    stalls = [
        {"defect": list(key), "count": previous_stalls.get(key, 0) + 1}
        for key in prior if key in persisted and key[2] in version["scope"]
        and key[2] not in improved
    ]
    output_hash = version["output_fingerprint"]
    entry = {
        **version,
        "defects": current_defects,
        "persisted_defects": [current[key] for key in prior if key in persisted],
        "new_defects": [current[key] for key in current if key not in prior],
        "identical_output": bool(output_hash) and any(
            row["output_fingerprint"] == output_hash for row in history
        ),
        "immutable_change": any(row["code"] == "refinement_scope" for row in current_defects),
        "stalls": stalls,
        "unresolved": [
            current[tuple(row["defect"])] for row in stalls if row["count"] >= stall_limit
        ],
    }
    history.append(entry)
    return entry["unresolved"]
