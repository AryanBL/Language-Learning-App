# Pending-review recovery verification

Follow-up to [PART_G_FINAL_REPORT.md](PART_G_FINAL_REPORT.md) on `reading-skill-revise`. This report covers the recovery implementation and gives the test totals for this follow-up. The totals in the earlier report refer to its historical runs.

## Bugs and regression coverage

| Finding | Root cause and fix | Executed coverage |
| --- | --- | --- |
| Recovery could fail before review | The original `resume_review` used an undefined skill version and the wrong normalization keyword. Recovery now resolves the version from the candidate and passes the same annotated public projection to the review normalizer. | `test_resume_review_matches_original_and_uses_real_approval`, `test_segmented_generation_restores_review_input` |
| Recovery could change configuration or component identity | Recreating configuration and allocation at recovery time could change the review contract and relabel questions or options. Pending rows now save the original configuration, allocation, draft and ordered reference maps. Restoration checks the source hashes, rebuilds sentence indices from frozen paragraphs, verifies the canonical public module, and validates the candidate against the original allocation. | Reviewer request comparison after changing the active skill, public module and private key comparison, and terminal handling for missing original inputs |
| Review and approval followed divergent paths | Recovered candidates previously had a weaker approval write. Both paths now share schema selection, review projection, normalization, contract checks, canonical review assembly, independent evidence validation, and `_approve`. | Actual database acceptance with frozen keys and fingerprints, duplicate rejection, independent evidence and quality tests |
| Retry and claim state could reset or outlive ownership | In-memory budgets and elapsed-time claims could overspend or admit overlapping reviews. A session advisory lock covers the provider call. Claim and call counts are committed before external requests. Connection closure releases the claim, and the next worker reads the persisted budget. | Concurrent connections, worker reconnection, unexpected interruption, backoff, permanent provider failure, and exhaustion |
| Confirmed defects could loop in the pending queue | Recovery now applies the existing scoped refinement machinery when a question can be edited with frozen source prose. It validates the replacement and requires a fresh blind review. An unresolved defect without a permitted repair becomes a terminal educational rejection. | Scoped refinement with unchanged source and unaffected questions, and a terminal critical passage finding |
| Worker submission could exceed capacity | The worker now submits within available slots, alternates foreground priority, and uses the injected connection factory for recovery. | More pending candidates than worker slots, concurrent claim and existing foreground inventory tests |
| Conflicting identifiers could redirect evidence or answers | Normalization rejects duplicate paragraph refs, conflicting keys and embedded refs, and duplicate option refs. Matching-option echoes use the relevant group and passage. The canonical review validator rejects unexplained negative quality judgments. | Paragraph and review-key conflicts, reused matching option refs, and explained versus unexplained quality judgments |

The original undefined name, invalid keyword and placeholder approval are visible in the reviewed commit. The tests execute the corrected paths on real persisted candidates with deterministic provider responses.

## Lifecycle and accounting

The worker discovers eligible validating rows with outcome `review_pending`. A dedicated autocommit connection holds the PostgreSQL session lock. Recovery records the claim, attempts and consumed call budget on the row before contacting the provider. Retryable failures keep the candidate pending with bounded backoff. Successful review goes through transactional approval, and unrecoverable input, permanent failure, budget exhaustion, duplicates and confirmed educational rejection leave the automatic queue with explicit outcomes.

Rows saved before the recovery snapshot existed become `recovery_unrecoverable` with `missing_recovery_input`. Their original provider projection and configuration cannot be established from the available row fields. No database migration was needed. The integration fixture applied the existing migrations to isolated schemas on PostgreSQL 16.8.

Diagnostics retain the existing fields and add recovery claims, attempts, reviewer calls, recovered acceptance, exhaustion, permanent failure, and educational rejection. Recovery contributes to the candidate's call, token, latency and cost totals where measurements are available. An interrupted request consumes budget even when usage is unavailable.

## Verification

Run from `backend` with `PROFILE_TEST_DATABASE_URL` set to a disposable PostgreSQL database. The test fixture migrates and removes a separate schema per database test.

```bash
.venv/bin/python -m pytest -q --tb=short tests/test_reading_improvements.py tests/test_reading_v3.py tests/test_reading_drafts.py tests/test_reading_phases.py tests/test_reading_weighted.py tests/test_diagnostics.py
.venv/bin/ruff check --select F,I app/assessment/reading/{bank,diagnostics,inventory,validation,worker}.py app/config.py tests/test_reading_improvements.py tests/test_reading_drafts.py tests/test_reading_v3.py
.venv/bin/mypy --follow-imports=silent --cache-dir /tmp/reading-recovery-mypy app/assessment/reading/{bank,diagnostics,inventory,validation,worker}.py app/config.py
```

Ruff name and import checks passed. Mypy reported 14 diagnostics in six source files, all present at the reviewed commit, compared with 31 diagnostics at that commit. The removed diagnostics include the undefined recovery variables and invalid normalization keyword. The full Ruff configuration also reports existing line-length violations.

The workspace is configured for `READING_TIMED_SKILL=2.6.0` and `READING_DIAGNOSTIC_V3_ENABLED=true`. Compose continues to place the worker behind the opt-in `reading-bank` profile.

## Controlled live benchmark

Live generation reliability remains unmeasured. To benchmark after expenditure is authorized, point the backend at a fresh PostgreSQL test database, run `python -m app.migrate`, select skill 2.6.0 and set `DIAGNOSTIC_LLM_LOG=full` with a private `DIAGNOSTIC_LLM_LOG_DIR`. Keep the background worker off. Invoke `python -m app.assessment.reading generate en B2` one invocation at a time for five to ten bounded generation runs using the configured models. Count persisted rows as candidates, since one invocation can create a scoped successor. To exercise pending recovery, call `bank.resume_review` with a dedicated autocommit connection, a pending row ID from `inventory.pending_review_modules`, and `bank.ConfiguredContent()`. Observe the persisted next-eligible time before retrying.

Use `python -m app.assessment.reading diagnostics` and the per-call logs to report acceptance, contract failures, educational defects, pending and recovery outcomes, refinement, calls, tokens, latency and available costs. For each observed rejection, retain the transmitted schema or prompt-schema fragment, raw response, normalized result when available, validation error and final row outcome. Keep historical 2.3.0 results separate from the 2.6.0 run.

## Assessment

Recovery can restore valid pending candidates and approve them through the same review and duplicate gates as normal generation. The original reviewer input, allocation, canonical identifiers, and private keys round-trip through persistence. Parallel workers cannot hold the same claim, review attempts survive reconnection, and unresolved candidates cannot be published. The isolated integration suite establishes the persistence and concurrency behavior. Live provider reliability and crash behavior during a real provider request remain outside the measured results.

Production readiness remains unconfirmed until the controlled provider benchmark and operational verification are complete.
