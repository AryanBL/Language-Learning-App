"""Reconcile per-candidate provenance without adding cumulative retry snapshots."""

from collections import Counter
from typing import Any

from app.assessment.text_ai.usage import summarize


def campaign(rows: list[dict]) -> dict[str, Any]:
    calls = [call for row in rows for call in (row.get("provenance") or {}).get("calls", ())]
    by_stage: Counter[str] = Counter()
    by_route: Counter[tuple] = Counter()
    outcomes: Counter[str] = Counter()
    legacy_attempts = 0
    unknown = 0
    returned_content = 0
    decoded = 0
    for call in calls:
        entries = call.get("inference_attempts")
        if entries is None:
            count = call.get("http_attempts", int(call.get("request_attempted") is True))
            unknown += int("http_attempts" not in call and "request_attempted" not in call)
            legacy_attempts += count
            entries = [call] * count
        for entry in entries:
            returned_content += int(entry.get("response_content_present") is True)
            decoded += int(entry.get("response_json_decoded") is True)
            by_stage[entry.get("segment") or entry.get("operation") or "unknown"] += 1
            by_route[
                (
                    entry.get("provider"),
                    entry.get("requested_model"),
                    entry.get("actual_model"),
                    entry.get("upstream_provider"),
                )
            ] += 1
            outcomes[entry.get("outcome", "unknown")] += 1
    return {
        "candidate_attempts": len(rows),
        "logical_operations_started": len(calls),
        "logical_operations_completed": sum(
            bool(call.get("outcome") and call["outcome"] != "interrupted") for call in calls
        ),
        "open_or_unverified_legacy_operations": unknown,
        "legacy_attempts_without_rows": legacy_attempts,
        "approved_candidates": sum(row.get("status") == "accepted" for row in rows),
        "preflight_requests": None,  # Separate phase, absent from bank provenance.
        "resources": summarize(calls),
        "http_attempts_by_stage": dict(sorted(by_stage.items())),
        "http_attempts_by_route": [
            {
                "provider": provider,
                "requested_model": requested,
                "actual_model": actual,
                "upstream_provider": upstream,
                "http_attempts": count,
            }
            for (provider, requested, actual, upstream), count in by_route.items()
        ],
        "http_attempt_outcomes": dict(sorted(outcomes.items())),
        "observed_content_responses": returned_content,
        "decoded_json_responses": decoded,
        "structurally_valid_responses": sum(
            call.get("schema_valid") is True and not call.get("validation_failure")
            for call in calls
        ),
        "locally_valid_candidates": sum(
            (row.get("provenance") or {}).get("stages", {}).get("educational_validation")
            == "passed"
            for row in rows
        ),
    }
