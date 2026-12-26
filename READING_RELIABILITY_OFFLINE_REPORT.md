# Reading diagnostic reliability follow-up

Reviewed starting point `b753a5e070f5c74d6480b262f919264a67478210` on `reading-skill-revise`. All verification used deterministic fixtures, mocked provider responses, static analysis, historical logs, or a disposable local PostgreSQL cluster. `RUN_LIVE_AI_TESTS` was set to `0`. The active model and provider selections and the user's `.env` were untouched. **Live generation reliability and acceptance rates remain unmeasured.**

## Findings and changes

| Issue | Confirmed | Fixed | Offline verified | Remaining limitation |
|---|---|---|---|---|
| Standalone count variants | The validator required a standalone count after the author returned a count plus noun. | `validation.py::normalize_count_variants` and `bank.py::_validate_assembly` add a grounded variant before candidate validation. The original variant and final validator are retained. The candidate then supplies the reviewer comparison, stored key, approval and scoring. | Safe, already-present, idempotent and ambiguous cases. Real extractive validation rejects unsupported variants and enforces the word limit. | The deterministic rule deliberately covers simple integer counts of recognized countable nouns. Other expressions go through normal validation and review. |
| Redundant `word_count` | Removal depended on the wire shape and operation. Scoped replacements and some passage shapes missed consistent handling. | `bank.py::_strip_authoring_word_count` is shared by shape normalization, patch normalization and draft repair. It recognizes integer authoring metadata at the envelope or authored passage. The backend counts actual prose. | List and keyed draft handling, scoped replacement, short and oversized prose, unexpected fields and canonical metadata. | A malformed `word_count` with a different value type remains a schema issue. |
| Stage completion budgets | The stage-specific settings already existed. Length repair uses the same full-passage output budget as initial passage authoring. | Kept the established limits and restricted segmented overrides to their three generation stages. Kept evidence, schema and allocation input in the prompts, and shortened repeated guidance. | Deterministic wire tests exercise passage, length repair, questions, full generation, full and scoped review, and refinement. Recovery uses the same adapter with the full-review setting for fresh review. | Defaults are unchanged. Effective completion remains dependent on the configured model and its routing. |
| Truncation and reasoning controls | `transport.py::_response` grouped every `length` finish into `truncated`. Requested reasoning settings did not describe what an automatic route actually executed. | Reading calls distinguish reasoning-only exhaustion, truncated JSON, content truncation, empty output, malformed JSON, explicitly reported context exhaustion and unknown truncation. Transport failures keep their own codes. Diagnostics include the requested limit, available usage, wire reasoning control, finish reason, actual and requested model, provider and operation. Reasoning-only failures never trigger educational refinement. Partial question and review responses retry only the affected stage within its existing bounds. | Mocked Chat Completions envelopes, provider errors, configured reasoning parameters and routed identity. Existing streaming tests cover reassembly. | Missing provider evidence can leave the cause unknown. A truncated invalid JSON reply establishes a failed parse with a truncation signal, not the exact byte or token where the provider stopped. |
| Persistent provider failures and HTTP 402 | Existing cooldowns applied only to selected routes, and the transport classified 402 as generic configuration failure. | `transport.py::_error_code` emits `payment_required`. `reliability.py` and migration `021` extend the shared cooldown table to structured reasons and route state, and serialize in-flight calls and probes with a session advisory lock. Configuration failures block immediately. Repeated transient or empty/reasoning-only failures open at the configured threshold. | Isolated PostgreSQL tests cover competing connections, threshold, 402 suppression, bounded cooldown, expiry, reset, independent models and restart. Recovery retains waiting candidates. | Route admission is shared across operations for the same provider, endpoint and requested model. The row records which operation and actual model failed, where known. |
| Modern paragraph constraints | The audited v2.6.0 paths already disabled the legacy per-paragraph word pattern. The modern profile kept blueprint-specific total length and paragraph bounds. | Preserved profile gating in `_paragraph_schema`, `_slot_schema`, `_strict_schema`, `_patch_schema`, passage instructions and canonical validation. Segmented passage validation also requires nonblank prose before questions. | Modern and legacy schema tests, nonuniform modern paragraph lengths, allowed counts, invalid refs and total length. | Coherence and CEFR still require the regular educational checks and independent review. |
| Allocation-aware passage planning | The segmented prompt already used the deterministic question allocation. It repeated synthesis guidance and the modern full-generation path could use the same focused plan. | `bank.py::_passage_fact_plan` supplies paragraph main ideas, distinct supporting details, optional natural counts, reference relationships, contrasts, synthesis and vocabulary as the allocation calls for them. It also feeds modern full generation. | Existing weighted allocation and scoped wire suites plus passage/repair prompt fixtures. | The plan supplies opportunities. The reviewer still evaluates how the author and question writer use them. |
| Passage-length repair | The existing repair was bounded and ran before passage freeze. The modern prompt did not explicitly give the desired repaired target alongside the backend count. | `bank.py::_segment_prompt` includes the actual count, bounds, target, expansion or compression, existing paragraph structure and the allocation-aware plan. The same limited repair stage handles a partial response. | Existing short and persistently short passage fixtures validate bounded behavior, frozen inputs and no early question generation. | Once the passage repair budget is exhausted the module cannot advance. |
| Recovery request and logical operation limits | `_resume_claimed` collapsed the limits and charged one request per logical call. | Generation and recovery share admission and HTTP charging rules. Recovery separately persists the trace request charge, logical operations, review requests, refinement attempts and recovery claims. Known actual HTTP attempts reconcile the reservation. | Mocked multi-attempt provider and PostgreSQL restart checks verify independent limits and exhausted budgets. | Custom content adapters that can send multiple HTTP requests must declare `max_http_attempts_per_operation` and bound their own retries. The built-in transport sends one attempt per dispatch. |
| Deadline semantics | Generation used one monotonic deadline. Recovery already started a fresh execution window on each invocation. | Documented and enforced an execution deadline per generation trace or recovery claim. The transport receives the smaller of its stage deadline and the remaining window. Durable call and claim caps also bound recovery across restarts. | Controlled clock prevents dispatch after the current claim deadline and preserves the candidate for a later eligible claim. | The deadline is elapsed time within an invocation. Pending time is governed by eligibility and the durable budgets. |
| Interrupted refinement | A persisted unresolved marker could trigger immediate rejection when the prior worker was interrupted. | `_resume_claimed` persists repair scope, finding records and lifecycle state, reuses the frozen candidate and previous draft, reserves a repair attempt before dispatch, and requires fresh independent review after persisting a valid scoped successor. | Interruptions before request, during request and before successor persistence; repair budget exhaustion; passage-wide defects; frozen passage and unaffected question preservation; fresh review. | Pre-existing unresolved markers without a persisted repair context still fail safely. |
| Duplicate detection and reviewer parity | Approval was already shared. An in-process caller could enable a semantic checker for generation and omit it in a later recovery call. | Both paths use `_approve`, shared review schema, public projection, response validation, review assembly and candidate normalization. A candidate generated with a semantic checker requires one on recovery. Standard CLI and worker paths currently configure deterministic duplicate checks, with no external semantic provider. | Existing prompt, projection, frozen key, severity, evidence, hash and approval parity tests. Mocked semantic checker verifies that a required checker cannot be bypassed. | Historically persisted candidates have no recorded requirement for a previously injected checker. |
| Portable worker monitoring | The script used a fixed local path, ignored command failures and treated a running container as its only health signal. | `scripts/monitor_reading_worker.py` resolves the repository path, checks Compose status and runs the read-only `worker-health` command inside a running container. The command reports compatible inventory, waiting bands, pending candidates, recent activity and acceptance, and persistent provider failure state. | Mocked Docker success, missing executable/configuration, daemon errors, stopped/exited/unknown results and operational states. Database queries also run in an enforced read-only transaction. | Operational status is inferred from recent persisted activity. A live Docker worker was not started for end-to-end testing. Lack of evidence can produce `unknown`. |
| Failure attribution | Transport, response contract failures and deterministic normalizations were not consistently distinguishable. | Structured response causes are retained in call provenance. `diagnostics.py::summarize` separately counts normalization rules and subsequent validation, and reports recovery claims. Passage, educational, contract, budget and final outcome records remain distinct. | Mocked response and diagnostic fixtures, plus generation and recovery integration tests. | Some historical rows predate the new fields. |

### Operation settings and recovery accounting

| Operation | Completion limit |
|---|---|
| Full generation | `READING_GENERATION_MAX_COMPLETION_TOKENS`, with the shared completion setting as fallback |
| Segmented passage and length repair | `READING_PASSAGE_MAX_COMPLETION_TOKENS` (default 2,500) |
| Segmented questions | `READING_QUESTIONS_MAX_COMPLETION_TOKENS` (default 5,000) |
| Independent full review, including resumed review | `READING_REVIEW_MAX_COMPLETION_TOKENS`, with the shared completion setting as fallback |
| Scoped review of changed items | `READING_SCOPED_REVIEW_MAX_COMPLETION_TOKENS` (default 9,000) |
| Scoped or full refinement | `READING_REFINEMENT_MAX_COMPLETION_TOKENS`, with the shared completion setting as fallback |

`READING_PROVIDER_FAILURE_THRESHOLD` defaults to 2. `READING_PROVIDER_COOLDOWN_SECONDS` defaults to 60 and `READING_PROVIDER_CONFIGURATION_COOLDOWN_SECONDS` to 900. Thresholds and cooldowns are bounded by settings validation. A circuit denial has no HTTP charge. A pre-dispatch failure with known zero HTTP attempts releases the reservation. An interruption or missing attempt metadata retains the reservation as a budget charge. The persisted call retains any observed HTTP attempt count and flags an interrupted operation separately from a returned response. The legacy logical-operation exemption for a provider-rejected admission such as HTTP 429 remains in place. The independent HTTP ceiling still charges its attempted request. Prior request consumption is retained on recovery, and rejected circuit admissions get a later eligibility time without spending a no-request recovery attempt.

The automatic Kilo outage switch is disabled in this bank path. A separately configured legacy segmented schema fallback still applies only after primary schema failures, never on a circuit denial, HTTP 402 or reasoning-only exhaustion. No fallback or other model setting was changed in the environment. The configured reasoning setting is a request to the provider. A routed model's behavior is observed from its response when it exposes reasoning, content or usage metadata.

### Historical evidence and test provenance

The available archived diagnostics in `logs-backup-20261225T130756+0330/diagnostics` contain backend-computed short-passage verdicts of 534 and 408 words, an HTTP 402 passage response, question-stage schema failures, and two Lightning passage responses with `finish_reason=length`, 3,000 completion tokens and zero reported reasoning tokens. The latter is evidence against treating those events as reasoning-only failures. The passages, errors and request bodies were not copied into tests.

The reported Beam reasoning-only response and `count_variant` examples were not found in the accessible archive. Its `word_count` references include ordinary computed passage metrics. They do not establish that the specific illustrative JSON was rejected. The new response envelopes and count examples are synthetic, with the 3,000-token completion and 402 regressions informed by the historical observations. The archive did not establish the reported incomplete question JSON payload. Stage-specific malformed and truncated responses are mocked.

## Verification

All commands below ran from `backend`. PostgreSQL 18.7 used a UNIX socket in `/tmp` with no TCP listener. The test fixture created and dropped a separate schema for each database test. The cluster was shut down after verification. There were no database integration blockers or integration skips. The Docker daemon socket was inaccessible in this environment, so Compose handling was verified with deterministic subprocess fixtures.

```bash
reading_suites=(
  tests/test_reading_improvements.py
  tests/test_reading_v3.py
  tests/test_reading_drafts.py
  tests/test_reading_phases.py
  tests/test_reading_weighted.py
  tests/test_diagnostics.py
  tests/test_text_ai.py
  tests/test_reading_reliability.py
)
env -u PROFILE_TEST_DATABASE_URL RUN_LIVE_AI_TESTS=0 \
  .venv/bin/python -m pytest -q "${reading_suites[@]}"

export RUN_LIVE_AI_TESTS=0
export PROFILE_TEST_DATABASE_URL='postgresql:///postgres?host=/tmp/reading-offline-postgres/socket&port=56427'
.venv/bin/python -m pytest -q "${reading_suites[@]}"
.venv/bin/python -m pytest -q tests/test_reading_v2.py tests/test_reading_skill.py
.venv/bin/python -m pytest -q \
  'tests/test_reading_phases.py::test_segmented_generation_and_fallback[partial_questions]' \
  'tests/test_reading_phases.py::test_segmented_generation_and_fallback[always_partial]' \
  tests/test_reading_improvements.py::test_generation_deadline_before_first_dispatch_is_recorded
.venv/bin/python -m pytest -q \
  tests/test_reading_improvements.py::test_generation_deadline_before_first_dispatch_is_recorded \
  tests/test_writing_text_ai.py
```

| Run | Passed | Failed | Skipped |
|---|---:|---:|---:|
| Reading and provider suites without a database | 299 | 0 | 106 |
| Reading and provider suites on disposable PostgreSQL | 402 | 0 | 0 |
| Legacy reading and skill suites on disposable PostgreSQL | 177 | 0 | 0 |
| Follow-up segmented truncation and early deadline cases on disposable PostgreSQL | 3 | 0 | 0 |
| Shared writing transport compatibility plus the early deadline case on disposable PostgreSQL | 43 | 0 | 0 |

The 106 skips in the database-free run are the database-dependent cases. The three follow-up cases were added after the main integration run collected tests. The early deadline case ran in both follow-ups. Pytest also emitted the existing Starlette/AnyIO deprecation warning.

```bash
.venv/bin/ruff check . --output-format concise
.venv/bin/ruff check app/assessment/reading/{bank,validation,reliability,worker,__main__,defects,diagnostics}.py \
  app/assessment/text_ai/{configuration,transport}.py app/config.py \
  tests/test_reading_reliability.py tests/test_text_ai.py ../scripts/monitor_reading_worker.py
.venv/bin/mypy app
.venv/bin/python -m compileall -q app ../scripts/monitor_reading_worker.py
git diff --check
```

Targeted Ruff, compilation and the whitespace check passed. Repository-wide Ruff reports 18 residual findings compared with 32 on the starting commit. The residual findings are existing import, unused import, shadowing and line-width issues in the reading assembly, decisions, draft contracts, fixtures, scope, sentences, skill and three test files. Mypy reports the same 19 existing errors across seven files as the starting commit. They cover optional values and return types in diagnostics, bank, validation and configuration, collection/attribute types in decisions, and inherited field typing in scope and the review contracts. **No new Ruff or mypy diagnostics were found.**

## Requested answers

1. **Yes.** Safe, evidence-backed standalone count variants are added locally.
2. **The supported integer authoring echoes are handled.** Invalid types and unrelated or conflicting schema fields remain subject to validation.
3. **Yes.** The relevant 600–750-word constraints still use backend-counted prose. A 150-word passage remains invalid.
4. **Yes.** v2.6.0 keeps blueprint paragraph counts, nonempty paragraphs and contiguous refs. Legacy profiles keep their compatibility behavior.
5. **Yes, for the operations and configurations exercised offline.** The limits are listed above. No default was increased.
6. **Yes, when the provider exposes evidence of reasoning or content.** The unknown category covers a length finish with insufficient evidence.
7. **The built-in worker issues bounded requests.** Persistent cooldowns and serialized route admission apply across workers and restarts.
8. **Yes.** A 402 blocks the route immediately for the configuration cooldown. Recovery candidates and inventory demand are retained.
9. **Yes.** Logical operations and HTTP budget charges are independent.
10. **Yes.** Recovery claims and resource consumption are persisted before attempting a call and reconciled with observed metadata.
11. **Yes, with a saved repair scope and sufficient remaining budget.** Fresh blind review is required after a valid repair.
12. **Yes.** Both paths use shared approval. An explicitly enabled semantic check is required for a marked candidate to recover.
13. **Yes.** Container state and operational evidence are reported separately.
14. **No.** Word counts, scoring, allocation, grounding, blind review, severity rules and duplicate checks remain enforced.
15. **No.** The configured models and providers were unchanged.
16. **No.** No external LLM requests or provider probes were made.
17. **Actual route availability, routed reasoning behavior, response quality and live acceptance are unverified.** Docker status handling was exercised with mocks and the operational queries with local PostgreSQL.
18. **Persistent 402 or unsupported routing, repeated reasoning-only exhaustion with an appropriate limit, or sustained failures to meet passage, evidence or independent review standards could justify a model change in a separately authorized evaluation.**
