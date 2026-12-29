# Reading v2.6.0 GapGPT B2/C1 Campaign — 2026-12-29

- **Branch:** `reading-skill-revise`
- **Tested commit:** `055767f` (Reading skill v2.6.0, passage range 600–800 words)
- **Mode:** production `--live --campaign` with independent B2 and C1 sessions
- **Provider / model:** GapGPT, `deepseek-v4.1-flash`, `json_object`, thinking disabled
- **Campaign ID:** `95496c2e-a04b-435c-9636-36dd74461617`
- **Artifact directory:** `artifacts/reading-live-v260/live-20261229-gapgpt-campaign-145607/`
- **Sanitized record:** `docs/reading/gapgpt-campaign-20261229/`

## Verdict

**FAILED — 0 of 2 sessions approved; backend bank approval not completed.**

Both sessions stopped at `question_feasibility` provider transport failures. No opportunities, allocations, generated questions, answers, independent reviews, refinements, or approvals were reached.

| Level | Session | Outcome | Passage candidates | Final rejection reasons |
|---|---|---|---|---|
| B2 | `608e1da2-c8fb-4894-bf75-e85fc2b17f50` | `provider_failure` | “The Bench on Maple Street” (376 → 1,704 words); “The Long Wait at the Village Hall” (790 words) | `passage_repair_no_progress`, `circuit_open` |
| C1 | `dd59c33e-f09d-47b4-8d9a-12f465ee3d89` | `provider_failure` | “The Weight of What We Carry” (581 → 703 words) | `timeout` |

### Stage details

- **B2 attempt `78f3a80c-befa-4abb-a9d2-b825a57d2baf`** (retry 0, final status `rejected`, last completed stage `length_repair`): 376 words rejected at `passage_length_check` (`passage_length`); length repair returned 1,704 words and failed `draft_schema` (`schema_validation`) and `passage_length_check` (`passage_repair_no_progress`).
- **B2 attempt `8d926f54-de54-438c-9961-ce265e8dc6ad`** (retry 1): 790 words passed passage length validation; `question_feasibility` timed out, then retry admission returned `circuit_open` at `provider_transport`.
- **C1 attempt `6c8bdd52-e41e-4ad0-9a1c-fb08c9d78110`** (retry 0): 581 words rejected at `passage_length_check`; one length repair produced 703 words which passed. `question_feasibility` returned `truncated_json`, and its retry timed out (`timeout`).

## Questions and types

- **B2:** 0 questions generated; no question types reached.
- **C1:** 0 questions generated; no question types reached.

## Retry and request accounting

| Level | Logical ops | Requests attempted | Responses received | Candidate retries | Length repairs | Transport retries | Opportunity retries | Input tokens | Output tokens | Total tokens | Est. cost |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| B2 | 6 | 5 | 4 | 1 | 2 | 1 | 0 | 9,609 | 5,037 | 14,646 | $0.00446355 |
| C1 | 4 | 4 | 3 | 0 | 1 | 0 | 1 | 8,209 | 11,453 | 19,662 | $0.00810315 |
| **Total** | **10** | **9** | **7** | **1** | **3** | **1** | **1** | **17,818** | **16,490** | **34,308** | **$0.01256670** |

Request budgets used were far below `reading_max_calls_per_module=10`. Retries were bounded by `READING_CANDIDATE_ATTEMPTS=3` and `READING_QUESTION_REFINEMENTS=2` (maximum 2 retries per operation).

## Artifacts

Full attempt journals, passages, traces, and diagnostic logs are committed under `artifacts/reading-live-v260/live-20261229-gapgpt-campaign-145607/`. This directory records the sanitized campaign report, campaign summary, attempt manifest, and candidate passages.

No application code, schema, prompt, blueprint, validation rule, configuration, `.env`, or `key.txt` was modified. Secret scan found no API key in the campaign artifacts. Temporary PostgreSQL container `reading-campaign-db-145607` was removed.
