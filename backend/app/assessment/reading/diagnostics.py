"""Aggregate generation/review diagnostics from persisted module provenance."""

from collections import Counter


ACCEPTED = {"accepted"}


def _events(row: dict) -> list[dict]:
    provenance = row.get("provenance") or {}
    return list(provenance.get("recovery_events") or ())


def _accepted(row: dict) -> bool:
    return row.get("status") == "accepted"


def _first_pass(row: dict) -> bool:
    acceptance = (row.get("provenance") or {}).get("acceptance") or {}
    return _accepted(row) and bool(acceptance.get("first_pass"))


def summarize(rows: list[dict]) -> dict:
    rows = list(rows)
    total = len(rows)
    accepted = [row for row in rows if _accepted(row)]
    first = [row for row in accepted if _first_pass(row)]
    events = [event for row in rows for event in _events(row)]
    attempted_review = sum(
        1
        for row in rows
        if any(str(k).startswith("review") for k in ((row.get("provenance") or {}).get("call_counts") or {}))
    )
    attempted_passage = sum(
        1
        for row in rows
        if any(
            str(k).startswith(("passage", "length_repair"))
            for k in ((row.get("provenance") or {}).get("call_counts") or {})
        )
    )

    def rate(part: int, whole: int) -> float | None:
        return round(part / whole, 4) if whole else None

    def row_has(row: dict, category: str, operations: set[str] | None = None) -> bool:
        return any(
            event.get("category") == category
            and (operations is None or event.get("operation") in operations)
            for event in _events(row)
        )

    def has_event(category: str, operations: set[str] | None = None) -> bool:
        return any(row_has(row, category, operations) for row in rows)

    pending = [row for row in rows if (row.get("provenance") or {}).get("outcome") == "review_pending"]
    refine_attempts = sum(1 for row in rows if (row.get("provenance") or {}).get("stages", {}).get("refinement"))
    refinement_rows = [row for row in rows if (row.get("provenance") or {}).get("stages", {}).get("refinement")]
    refine_success = sum(1 for row in refinement_rows if _accepted(row))
    calls = [
        sum(((row.get("provenance") or {}).get("call_counts") or {}).values())
        for row in accepted
    ]
    latencies = [
        (row.get("provenance") or {}).get("trace_time_to_complete_ms")
        for row in accepted
        if (row.get("provenance") or {}).get("trace_time_to_complete_ms") is not None
    ]
    return {
        "modules": total,
        "accepted": len(accepted),
        "acceptance_rate": rate(len(accepted), total),
        "first_pass_accepted": len(first),
        "first_pass_acceptance_rate": rate(len(first), total),
        "generation_contract_failure_rate": rate(
            sum(row_has(row, "contract", {"generate"}) for row in rows), attempted_passage
        ),
        "review_contract_failure_rate": rate(
            sum(row_has(row, "contract", {"review"}) for row in rows), attempted_review
        ),
        "passage_constraint_failure_rate": rate(
            sum(row_has(row, "structural", {"generate", "refine"}) for row in rows), attempted_passage
        ),
        "answer_disagreement_rate": rate(
            sum(
                any(e.get("code") == "review_disagreement" for e in _events(row))
                for row in rows
            ),
            attempted_review,
        ),
        "educational_rejection_rate": rate(
            sum(row_has(row, "educational") for row in rows), total
        ),
        "review_pending": len(pending),
        "review_pending_rate": rate(len(pending), total),
        "refinement_success_rate": rate(refine_success, refine_attempts),
        "budget_exhaustion_rate": rate(
            sum((row.get("provenance") or {}).get("outcome") in {"budget", "call_budget"} or has_event("budget") for row in rows),
            total,
        ),
        "average_llm_calls_per_accepted": round(sum(calls) / len(calls), 3) if calls else None,
        "average_latency_ms_per_accepted": round(sum(latencies) / len(latencies), 1) if latencies else None,
        "events_by_category": dict(
            Counter(e.get("category") for e in events if e.get("category"))
        ),
        "events_by_recovery": dict(
            Counter(e.get("recovery") for e in events if e.get("recovery"))
        ),
    }


def rows_from_database(db) -> list[dict]:
    return [dict(row) for row in db.execute(
        "SELECT status,provenance FROM reading_modules WHERE provenance IS NOT NULL"
    ).fetchall()]
