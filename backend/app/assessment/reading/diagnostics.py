"""Aggregate generation/review diagnostics from persisted module provenance.

Metric conventions
------------------
All ``*_rate`` fields are fractions in ``[0, 1]`` rounded to four decimal places,
or ``None`` when their denominator is empty.

Candidate-level rates use final persisted outcomes where the question is what
happened to a candidate (for example final educational rejection). Historical
incidence rates instead count candidates that experienced at least one matching
recovery event, even if they were repaired and later accepted. Per-attempt
rates divide recorded failure events by the relevant operation call attempts.
The two populations are deliberately kept separate: a recovered failure is not
a final rejection.
"""

from collections import Counter

ACCEPTED = {"accepted"}
BUDGET_OUTCOMES = {"budget", "call_budget", "recovery_exhausted"}
EDUCATIONAL = "educational"
BUDGET = "budget"


def _events(row: dict) -> list[dict]:
    provenance = row.get("provenance") or {}
    return list(provenance.get("recovery_events") or ())


def _defects(row: dict) -> list[dict]:
    provenance = row.get("provenance") or {}
    return list(provenance.get("defects") or ())


def _categories(row: dict) -> set[str]:
    categories = {
        event.get("category") for event in _events(row) if event.get("category")
    }
    categories.update(defect.get("category") for defect in _defects(row) if defect.get("category"))
    return categories


def _accepted(row: dict) -> bool:
    return row.get("status") == "accepted"


def _first_pass(row: dict) -> bool:
    acceptance = (row.get("provenance") or {}).get("acceptance") or {}
    return _accepted(row) and bool(acceptance.get("first_pass"))


def _outcome(row: dict) -> str:
    provenance = row.get("provenance") or {}
    value = provenance.get("outcome")
    status = row.get("status")
    if status == "accepted":
        return "accepted"
    if value == "review_pending" or status == "validating":
        return "review_pending"
    if value in BUDGET_OUTCOMES:
        return "budget_exhausted"
    if status == "rejected":
        return "rejected"
    return str(value or status or "unknown")


def _final_categories(row: dict) -> set[str]:
    """Categories that caused the candidate's final outcome.

    Pending and accepted rows never have a final rejection category even though
    their history may contain terminal-looking failure records. Use the final
    defect records when present, otherwise the final recovery event.
    """
    if _outcome(row) != "rejected":
        return set()
    defects = _defects(row)
    if defects:
        return {defect.get("category") for defect in defects if defect.get("category")}
    events = _events(row)
    terminal = [event for event in events if event.get("terminal")]
    chosen = terminal[-1:] if terminal else events[-1:]
    return {event.get("category") for event in chosen if event.get("category")}


def _call_counts(row: dict) -> dict[str, int]:
    raw = (row.get("provenance") or {}).get("call_counts") or {}
    result = {}
    for key, value in raw.items():
        if isinstance(value, int) and value > 0:
            result[str(key)] = value
    return result


def _attempts(counts: dict[str, int], prefixes: tuple[str, ...]) -> int:
    return sum(count for key, count in counts.items() if key.startswith(prefixes))


def summarize(rows: list[dict]) -> dict:
    rows = list(rows)
    total = len(rows)
    accepted = [row for row in rows if _accepted(row)]
    first = [row for row in accepted if _first_pass(row)]
    events = [event for row in rows for event in _events(row)]
    outcomes = Counter(_outcome(row) for row in rows)

    normalization_rules: Counter[str] = Counter()
    validated_normalization_rules: Counter[str] = Counter()
    for row in rows:
        provenance = row.get("provenance") or {}
        records = [
            *provenance.get("normalizations", []),
            *(record for call in provenance.get("calls", [])
              for record in call.get("normalizations", [])),
        ]
        for record in records:
            if isinstance(record, dict) and isinstance(record.get("rule"), str):
                normalization_rules[record["rule"]] += 1
                if record.get("validation_passed"):
                    validated_normalization_rules[record["rule"]] += 1

    def rate(part: int, whole: int) -> float | None:
        return round(part / whole, 4) if whole else None

    def events_matching(row: dict, category: str, operations: set[str] | None = None) -> int:
        return sum(
            1
            for event in _events(row)
            if event.get("category") == category
            and (operations is None or event.get("operation") in operations)
        )

    def row_has(row: dict, category: str, operations: set[str] | None = None) -> bool:
        if events_matching(row, category, operations):
            return True
        return any(
            defect.get("category") == category
            and (operations is None or defect.get("operation") in operations)
            for defect in _defects(row)
        )

    def event_count(category: str, operations: set[str] | None = None, *, code=None) -> int:
        return sum(
            1
            for event in events
            if event.get("category") == category
            and (operations is None or event.get("operation") in operations)
            and (code is None or event.get("code") == code)
        )

    attempted_review = sum(
        1
        for row in rows
        if any(str(key).startswith("review") for key in _call_counts(row))
    )
    attempted_passage = sum(
        1
        for row in rows
        if any(
            str(key).startswith(("passage", "length_repair"))
            for key in _call_counts(row)
        )
    )
    attempted_generation = sum(
        1
        for row in rows
        if any(
            str(key).startswith(("passage", "length_repair", "questions"))
            or key in {"generate", "refine"}
            for key in _call_counts(row)
        )
    )
    review_calls = sum(
        count
        for row in rows
        for key, count in _call_counts(row).items()
        if key.startswith("review")
    )
    passage_calls = sum(
        count
        for row in rows
        for key, count in _call_counts(row).items()
        if key.startswith(("passage", "length_repair"))
    )
    generation_calls = sum(
        count
        for row in rows
        for key, count in _call_counts(row).items()
        if key.startswith(("passage", "length_repair", "questions"))
        or key in {"generate", "refine"}
    )

    pending = [row for row in rows if _outcome(row) == "review_pending"]
    recovery = [(row.get("provenance") or {}).get("recovery") or {} for row in rows]
    recovery_outcomes = Counter(meta.get("outcome") for meta in recovery)
    educational_incidence = [row for row in rows if row_has(row, EDUCATIONAL)]
    educational_resolved = [row for row in educational_incidence if _accepted(row)]
    final_educational = [
        row for row in rows if EDUCATIONAL in _final_categories(row)
    ]
    budget_incidence = [row for row in rows if row_has(row, BUDGET)]
    final_budget = [
        row
        for row in rows
        if _outcome(row) == "budget_exhausted"
        or BUDGET in _final_categories(row)
    ]

    refine_attempts = sum(
        1
        for row in rows
        if (row.get("provenance") or {}).get("stages", {}).get("refinement")
    )
    refine_success = sum(
        1
        for row in rows
        if (row.get("provenance") or {}).get("stages", {}).get("refinement")
        and _accepted(row)
    )
    calls = [sum(_call_counts(row).values()) for row in accepted]
    latencies = [
        (row.get("provenance") or {}).get("trace_time_to_complete_ms")
        for row in accepted
        if (row.get("provenance") or {}).get("trace_time_to_complete_ms") is not None
    ]

    generation_contract_rows = [
        row for row in rows if row_has(row, "contract", {"generate", "refine"})
    ]
    review_contract_rows = [
        row for row in rows if row_has(row, "contract", {"review"})
    ]
    passage_constraint_rows = [
        row for row in rows if row_has(row, "structural", {"generate", "refine"})
    ]
    disagreement_rows = [
        row
        for row in rows
        if any(event.get("code") == "review_disagreement" for event in _events(row))
    ]

    return {
        "modules": total,
        "accepted": len(accepted),
        "acceptance_rate": rate(len(accepted), total),
        "first_pass_accepted": len(first),
        "first_pass_acceptance_rate": rate(len(first), total),
        "generation_contract_failures": len(generation_contract_rows),
        "generation_contract_failure_rate": rate(
            len(generation_contract_rows), attempted_passage
        ),
        "generation_contract_attempt_failure_rate": rate(
            event_count("contract", {"generate", "refine"}), generation_calls
        ),
        "review_contract_failures": len(review_contract_rows),
        "review_contract_failure_rate": rate(len(review_contract_rows), attempted_review),
        "review_contract_attempt_failure_rate": rate(
            event_count("contract", {"review"}), review_calls
        ),
        "passage_constraint_failures": len(passage_constraint_rows),
        "passage_constraint_failure_rate": rate(
            len(passage_constraint_rows), attempted_passage
        ),
        "passage_constraint_attempt_failure_rate": rate(
            event_count("structural", {"generate", "refine"}), passage_calls
        ),
        "answer_disagreement_cases": len(disagreement_rows),
        "answer_disagreement_rate": rate(len(disagreement_rows), attempted_review),
        "answer_disagreement_attempt_rate": rate(
            sum(1 for event in events if event.get("code") == "review_disagreement"),
            review_calls,
        ),
        "educational_defect_incidence": len(educational_incidence),
        "educational_defect_incidence_rate": rate(len(educational_incidence), total),
        # Historical alias retained for API compatibility; this measures
        # incidence, not final rejection.
        "educational_rejection_rate": rate(len(educational_incidence), total),
        "final_educational_rejection": len(final_educational),
        "final_educational_rejection_rate": rate(len(final_educational), total),
        "educational_repair_success": len(educational_resolved),
        "educational_repair_success_rate": rate(
            len(educational_resolved), len(educational_incidence)
        ),
        "deterministic_normalizations": dict(normalization_rules),
        "validated_normalizations": dict(validated_normalization_rules),
        "review_recovery_claims": sum(
            meta.get("claims", meta.get("attempts", 0)) for meta in recovery
        ),
        "review_pending": len(pending),
        "review_pending_rate": rate(len(pending), total),
        "review_recovery_claimed": sum(meta.get("status") == "claimed" for meta in recovery),
        "review_recovery_attempts": sum(meta.get("attempts", 0) for meta in recovery),
        "review_recovery_calls": sum(meta.get("calls", 0) for meta in recovery),
        "review_recovery_accepted": recovery_outcomes["recovered_accepted"],
        "review_recovery_exhausted": recovery_outcomes["recovery_exhausted"],
        "review_recovery_permanent_failures": (
            recovery_outcomes["recovery_permanent_failure"]
            + recovery_outcomes["recovery_unrecoverable"]
        ),
        "review_recovery_educational_rejections": (
            recovery_outcomes["recovery_educational_rejection"]
        ),
        "refinement_attempts": refine_attempts,
        "refinement_success_rate": rate(refine_success, refine_attempts),
        "budget_event_incidence": len(budget_incidence),
        "budget_event_incidence_rate": rate(len(budget_incidence), total),
        "final_budget_exhaustion": len(final_budget),
        "budget_exhaustion_rate": rate(len(final_budget), total),
        "average_llm_calls_per_accepted": round(sum(calls) / len(calls), 3) if calls else None,
        "average_latency_ms_per_accepted": round(sum(latencies) / len(latencies), 1)
        if latencies
        else None,
        "attempted_review_candidates": attempted_review,
        "attempted_passage_candidates": attempted_passage,
        "attempted_generation_candidates": attempted_generation,
        "review_call_attempts": review_calls,
        "passage_call_attempts": passage_calls,
        "generation_call_attempts": generation_calls,
        "outcomes": dict(sorted(outcomes.items())),
        "events_by_category": dict(
            Counter(e.get("category") for e in events if e.get("category"))
        ),
        "events_by_recovery": dict(
            Counter(e.get("recovery") for e in events if e.get("recovery"))
        ),
    }


def rows_from_database(db) -> list[dict]:
    return [
        dict(row)
        for row in db.execute(
            "SELECT status,provenance FROM reading_modules WHERE provenance IS NOT NULL"
        ).fetchall()
    ]
