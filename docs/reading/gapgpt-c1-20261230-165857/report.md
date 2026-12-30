# GapGPT C1 Reading v2.6.0 Live Test Report

## Run identity

- **Commit tested:** `83abe3e8b01e65c7659c8418d5c2422ed86f2e89` (`reading-skill-revise`)
- **Pipeline:** Reading v2.6.0
- **Blueprint:** C1, version `2.6.0`, SHA-256 `608ce344bdf22b9fda2bd9ddc7491425183f760e28d4ff00fa6e35f538afbcee`
- **Scope:** One live C1 generation attempt; no code or configuration modifications.
- **Started:** `2026-12-30T16:59:43.529248Z` (passage generation start)
- **Completed:** `2026-12-30T17:02:17.733313Z`
- **Total elapsed time:** `154.2s` (`2m 34.2s`)

## Provider and model

- **Provider:** `gapgpt`
- **Model:** `deepseek-v4.1-flash`
- **Base URL:** `https://api.gapgpt.ir/v1`
- Credentials were loaded from `key.txt` into process memory only and were not exposed.

## Provider calls and retries

- **Total provider calls:** `7`, all HTTP 200.
  - Candidate 1: passage generation plus two length repairs (`3` calls).
  - Candidate 2: passage, suitability, question feasibility, opportunity review (`4` calls).
- **Candidate retries:** `1`
- **Length repairs:** `2`
- All other retry/correction counters were `0` (transport, provider response, schema, semantic revision, question refinement, independent review).

## Passage and question generation

- **Candidate 1:** `1,038` words, 9 paragraphs. Two length repairs reduced it to `994` then `958` words; rejected for `passage_length` (limit `950`).
- **Candidate 2:** `827` words, 9 paragraphs. Passed passage validation.
- **Suitability:** Passed with all nine competencies `R01`–`R09` rated `strong`, `0` unknown, `0` schema defects.
- **Question feasibility/discovery:** `25` proposals, `23` valid, `2` rejected (`candidate_limit`, `incompatible_task`).
- **Opportunity review:** `23` verdicts, all `strong`, all `distractors_feasible=true`; `2` conflicts (`duplicate_concept`, `answer_dependency`).
- **Qualification:** `8` approved, `15` discarded (`5` `invalid_extractive_span`, `3` `unsupported_opportunity`, `3` `invalid_judgment_outcome`, `2` `invalid_reference_positions`, `1` `invalid_opportunity_evidence`, `1` `invalid_task_package`).
- **Allocation:** Failed with `no_feasible_allocation`; `7` jointly selectable opportunities, shortfall of `3` questions and `1` B1 item.
- **Question authoring:** Not reached.

## Semantic review and blind solving

- **Semantic review:** Not reached.
- **Blind solving / independent review:** Not reached.
- **Bank acceptance:** Not completed.

## Rejections and recovery

1. Candidate 1 rejected by `passage_length` after two length-repair refinements.
2. Candidate 2 rejected by `no_feasible_allocation`.
3. Recovery after allocation failure was skipped:
   - `questions`: `insufficient_requests_after_downstream_reserve`
   - `passage`: `no_verified_textual_deficiency`

## Final status

- **Final status:** `rejected`
- **Last successfully completed stage:** `opportunity_review`
- **First failing stage:** `question_feasibility` / allocation

## Preserved local artifacts

The full sanitized attempt journals and generated artifacts remain under the ignored directory:

`artifacts/reading-live-v260/live-20261230-165857-gapgpt-v260-c1-latest/recording/`
