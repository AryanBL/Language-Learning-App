"""Reconcile per-candidate provenance without adding cumulative retry snapshots."""

from collections import Counter
from typing import Any

from app.assessment.text_ai.usage import summarize


def retry_counters(calls, candidate_attempts):
    kinds = Counter(call.get("retry_kind") for call in calls)
    segments = Counter(call.get("segment") for call in calls if not call.get("transport_retry"))
    length_repairs = [
        call["passage_repair"] for call in calls
        if call.get("passage_repair") and not call.get("transport_retry")
    ]
    return {
        "candidate_attempts": candidate_attempts,
        "candidate_retries": max(0, candidate_attempts - 1),
        "passage_draft_repairs": (
            kinds["passage_draft_repairs"] + kinds["passage_schema_corrections"]
        ),
        "passage_length_repairs": sum(p.get("mode") != "opportunity" for p in length_repairs),
        "passage_opportunity_repairs": sum(p.get("mode") == "opportunity" for p in length_repairs),
        "opportunity_retries": (
            kinds["opportunity_retries"] + kinds["opportunity_schema_corrections"]
            + kinds["opportunity_review_schema_corrections"]
            + kinds["opportunity_semantic_revisions"]
            + kinds["question_feasibility_schema_corrections"]
        ),
        "suitability_schema_corrections": kinds["suitability_schema_corrections"],
        "opportunity_schema_corrections": (
            kinds["opportunity_schema_corrections"]
            + kinds["question_feasibility_schema_corrections"]
        ),
        "opportunity_review_schema_corrections": kinds["opportunity_review_schema_corrections"],
        "opportunity_semantic_revisions": kinds["opportunity_semantic_revisions"],
        "transport_retries": kinds["transport_retries"],
        "provider_response_retries": kinds["provider_response_retries"],
        "wire_compatibility_retries": sum(
            attempt.get("compatibility_retry", False)
            for call in calls for attempt in call.get("inference_attempts") or ()
        ),
        "question_generation_repairs": (
            kinds["question_generation_repairs"] + kinds["questions_schema_corrections"]
        ),
        "question_refinements": segments["refine"],
        "independent_review_repairs": (
            kinds["independent_review_repairs"] + kinds["independent_review_schema_corrections"]
        ),
    }


def passage_word_counts(calls):
    measurements = []
    for call in calls:
        if call.get("segment") == "passage":
            count = call.get("passage_words")
        else:
            count = call.get("passage_repair", {}).get("repaired_words")
        if count is not None:
            measurements.append(count)
    return {
        "initial_words": measurements[0] if measurements else None,
        "final_words": measurements[-1] if measurements else None,
    }


def campaign(rows: list[dict]) -> dict[str, Any]:
    calls = [call for row in rows for call in (row.get("provenance") or {}).get("calls", ())]
    by_stage: Counter[str] = Counter()
    by_route: Counter[tuple] = Counter()
    outcomes: Counter[str] = Counter()
    operations_without_attempt_records = 0
    returned_content = 0
    decoded = 0
    for call in calls:
        entries = call.get("inference_attempts")
        if entries is None and call.get("request_attempted") is not False:
            operations_without_attempt_records += 1
        for entry in entries or ():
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
    # Scoped refinements get their own module row and retain the original attempt journal.
    journals = [(row.get("provenance") or {}).get("attempt_log_id") for row in rows]
    candidate_attempts = len({journal for journal in journals if journal}) + journals.count(None)
    return {
        "candidate_attempts": candidate_attempts,
        "retry_counters": retry_counters(calls, candidate_attempts),
        "logical_operations_started": len(calls),
        "logical_operations_completed": sum(
            bool(call.get("outcome") and call["outcome"] != "interrupted") for call in calls
        ),
        "operations_without_attempt_records": operations_without_attempt_records,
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
