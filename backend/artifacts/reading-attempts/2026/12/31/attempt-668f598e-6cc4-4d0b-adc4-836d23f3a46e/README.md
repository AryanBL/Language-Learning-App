# Reading attempt

## Attempt overview

Created 2026-12-31 05:14:56 +0330 (Asia/Tehran). Noted status: failed.

```
{
  "logging_schema_version": 1,
  "attempt_id": "668f598e-6cc4-4d0b-adc4-836d23f3a46e",
  "parent_attempt_id": null,
  "retry_number": 0,
  "timezone": "Asia/Tehran",
  "source_host": "AryanDesktop",
  "reading_skill_version": "2.6.0",
  "blueprint_id": "C1",
  "blueprint_version": "2.6.0",
  "blueprint_hash": "cf9206836e0fbe95ba427691f381879446ffe6d854c436c17ece57bc8f8947aa",
  "cefr_level": "C1",
  "language": "en",
  "session_id": "aeab3fe5-5a9a-4d9c-ba1d-09324b746c31",
  "provider_and_model": {
    "passage": {
      "error": "unsupported_parameters",
      "parameter": "thinking"
    },
    "length_repair": {
      "error": "unsupported_parameters",
      "parameter": "thinking"
    },
    "questions": {
      "error": "unsupported_parameters",
      "parameter": "thinking"
    },
    "passage_suitability": {
      "error": "unsupported_parameters",
      "parameter": "thinking"
    },
    "question_feasibility": {
      "error": "unsupported_parameters",
      "parameter": "thinking"
    },
    "opportunity_review": {
      "error": "unsupported_parameters",
      "parameter": "thinking"
    },
    "review": {
      "error": "unsupported_parameters",
      "parameter": "thinking"
    },
    "refine": {
      "error": "unsupported_parameters",
      "parameter": "thinking"
    }
  }
}
```

[Timeline](timeline.md) · [Attempt metadata](attempt.json)

## Generation configuration

### 2026-12-31 05:14:56 +0330 · configuration · stage-routes

[Event 2](events/000002-20261231-051456+0330-configuration-stage-routes.json)

```
{
  "passage": {
    "error": "unsupported_parameters",
    "parameter": "thinking"
  },
  "length_repair": {
    "error": "unsupported_parameters",
    "parameter": "thinking"
  },
  "questions": {
    "error": "unsupported_parameters",
    "parameter": "thinking"
  },
  "passage_suitability": {
    "error": "unsupported_parameters",
    "parameter": "thinking"
  },
  "question_feasibility": {
    "error": "unsupported_parameters",
    "parameter": "thinking"
  },
  "opportunity_review": {
    "error": "unsupported_parameters",
    "parameter": "thinking"
  },
  "review": {
    "error": "unsupported_parameters",
    "parameter": "thinking"
  },
  "refine": {
    "error": "unsupported_parameters",
    "parameter": "thinking"
  }
}
```

## Final result

```
{
  "status": "failed",
  "blueprint_version": "2.6.0",
  "blueprint_hash": "cf9206836e0fbe95ba427691f381879446ffe6d854c436c17ece57bc8f8947aa",
  "completed": "2026-12-31 05:14:56 +0330",
  "last_completed_stage": "Unknown",
  "final_rejection_reason": "Invalid Reading stage configuration for passage, length_repair, questions, question_feasibility, opportunity_review, review, refine",
  "retry_number": 0,
  "recovery_count": 0,
  "inference_operations_started": 0,
  "generation_started_at": null,
  "generation_completed_at": null,
  "generation_duration_ms": null,
  "generation_duration_seconds": null,
  "reason": "Invalid Reading stage configuration for passage, length_repair, questions, question_feasibility, opportunity_review, review, refine",
  "chain_operations": "Unknown",
  "elapsed_ms": 97,
  "usage": {
    "operations": 0,
    "requests_attempted": 0,
    "responses_received": 0,
    "validation_failures": 0
  },
  "passage_word_counts": {
    "initial_words": null,
    "final_words": null
  },
  "retry_counters": {
    "candidate_attempts": 1,
    "candidate_retries": 0,
    "passage_draft_repairs": 0,
    "passage_length_repairs": 0,
    "passage_opportunity_repairs": 0,
    "opportunity_retries": 0,
    "suitability_schema_corrections": 0,
    "opportunity_schema_corrections": 0,
    "opportunity_review_schema_corrections": 0,
    "opportunity_semantic_revisions": 0,
    "transport_retries": 0,
    "provider_response_retries": 0,
    "wire_compatibility_retries": 0,
    "question_generation_repairs": 0,
    "question_refinements": 0,
    "independent_review_repairs": 0
  },
  "stages": {},
  "adjudication_by_rule": {},
  "adjudication_outcomes": {},
  "reported_cost": "Not available"
}
```
