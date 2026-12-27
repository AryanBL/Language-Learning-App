# Reading v2.6.0 modernization report

## Active implementation

Reading v2.6.0 is the sole supported generation version. It pins blueprint
v2.0.0, snapshot version 5, weighted routing and objective scoring, and a
v2.6.0 draft contract. Each B2 or C1 module has one passage and ten allocated
questions spanning A1–C2. The assessment uses one module from each band.

`bank.generate` owns the lifecycle from weighted allocation through
segmented passage and question generation, bounded passage repair, frozen
prose, structural and evidence validation, independent blind review, scoped
refinement, duplicate checks, and bank approval. The worker and inventory
CLI reach it through `inventory.generate_band`. The manual generation CLI
and `scripts/reading_diagnostic.py` call the same pipeline. Pending review
uses `bank.resume_review`. The worker defaults to generation on demand, two
concurrent jobs, and a ten-operation budget per module. Stage-specific token
ceilings, HTTP request caps, provider pacing, deadlines and recovery budgets
continue to apply.

Offline replay uses a disposable PostgreSQL schema. It validates the saved
configuration, allocations, candidate identities and request packets. Each
recorded response enters at the wire boundary before production decoding.
Replay supports passage generation and length repair, question generation,
blind review, scoped refinement, and review recovery with a saved checkpoint.
The diagnostic reports local validation, independent review and isolated bank
approval separately. Incomplete captures can replay through their final
recorded exchange. A missing or incompatible trace is unreplayable.

## Retired execution paths and dependency audit

| Former path | Reason, replacement and dependency check |
| --- | --- |
| `configuration.current_config` version matrix, reading rollout settings and generic reading selection in `diagnostics.attempt_rubric` | New attempts pin v2.6.0. Generation guards reject older versions. The stored snapshot resolver and shared writing and listening routing remain available. |
| `bank.generate` branches for monolithic drafts, pilot relaxation and automatic segment model switching | Those branches could bypass the current segmented contract or change routing. The modern pipeline keeps shared evidence, draft and provider transport primitives. Historical release assets used by compatibility fixtures remain in the checkout. Obsolete release prompts are excluded from the backend image. |
| `worker.serve` legacy loop, `inventory._legacy_replenish`, legacy foreground demand and v2.3.0 generation in `prefetch.run_one` | The worker replenishes v2.6.0 stock and retains per-band claims and recovery concurrency. Historical prefetch can reserve already banked compatible modules. |
| `pilot.py`, root cURL and schema-comparison scripts, and legacy terminal and probe utilities | Those paths exercised retired contracts or separate implementations. The current diagnostic records and replays the production lifecycle. The legacy scripts are archived for reference. |
| Historical forward-generation tests and browser journeys | Original suites are archived. Active tests exercise modern segmented generation, transport budgets and failure classification. Seeded historical modules still exercise historical assignment and scoring. CI targets a modern browser smoke test. |

## Preserved compatibility

Existing attempts retain their pinned configuration, modules, answer keys
and results. The historical output, routing and scoring registries interpret
those records by the version that produced them. Older stock retains its
provenance and stays outside compatible v2.6.0 inventory. Older pending
candidates become terminal upon the next eligible recovery claim, with their
candidate, blind review and provenance retained. A historical attempt that
runs out of compatible stock can be archived through the application.
Migration files and production database records were preserved.

## Archive

| Category | Repository files | Protected local files | Location |
| --- | ---: | ---: | --- |
| Historical tests or original mixed suites | 10 | 0 | `archive/reading/legacy/` |
| Experiment scripts | 25 | 15 | `archive/reading/legacy/` and `artifacts/` |
| Request and response recordings | 2968 | 898 | `archive/reading/artifacts/` |
| Diagnostic logs | 401 | 198 | `archive/reading/logs/` and `artifacts/` |
| Historical reports | 31 | 305 | `archive/reading/reports/` and `artifacts/` |
| Other artifacts | 1 | 62 | `archive/reading/legacy/` and `artifacts/` |

The [archive manifest](../../archive/reading/manifest.json) maps original paths
and identifies protected originals, redactions and two recordings that informed
the active sanitized failure fixture. The archive has 141 redacted repository
copies. The protected-local column excludes the retained originals of these
redacted copies. Private captures and originals use an owner-only directory
outside the repository, accessible on this machine through the ignored
`archive/reading/private` link. A scan of 2,088 historical blobs in
reading-related paths found no known local provider credential or provider-key
signature. Current runtime logs remain in their ignored locations.

## Offline verification

Relevant provider tests used deterministic fixtures and mocked wire responses.
Integration tests ran on disposable PostgreSQL schemas over a Unix socket.
The test commands below were run from `backend/` unless indicated.

| Check | Command | Result |
| --- | --- | --- |
| Baseline at `6476404` | `RUN_LIVE_AI_TESTS=0 PROFILE_TEST_DATABASE_URL='host=/tmp/reading-modern-pg/socket port=54837 dbname=postgres' <workspace>/backend/.venv/bin/python -m pytest -q -rs --tb=short tests` from the baseline checkout's `backend/` | 753 passed, 0 failed, 6 skipped |
| Modernized backend and PostgreSQL integration | `RUN_LIVE_AI_TESTS=0 PROFILE_TEST_DATABASE_URL='host=/tmp/reading-modern-offline/socket port=54837 dbname=postgres' .venv/bin/python -m pytest -q -rs --tb=short tests` | 714 passed, 0 failed, 6 skipped |
| Focused modernization and replay integration | `RUN_LIVE_AI_TESTS=0 PROFILE_TEST_DATABASE_URL='host=/tmp/reading-modern-offline/socket port=54837 dbname=postgres' .venv/bin/python -m pytest -q tests/test_reading_modern.py` | 14 passed, exit 0 |
| Root discovery | `RUN_LIVE_AI_TESTS=0 backend/.venv/bin/python -m pytest --collect-only -q` | 720 collected, with zero archive tests |
| Writing skill units | `RUN_LIVE_AI_TESTS=0 .venv/bin/python -m unittest discover -s app/skills/writing-diagnostic/tests` | 10 passed |
| Lint | `.venv/bin/ruff check . ../scripts` | Passed |
| Types | `.venv/bin/mypy app` | 102 source files checked |
| Python compilation | `.venv/bin/python -m compileall -q app tests ../scripts` | Passed |
| Browser script syntax | `node --check backend/tests/browser/reading_weighted.cjs` from the repository root | Passed |
| Git whitespace | `git diff --check` and `git diff --cached --check` from the root | Passed |

The baseline collected 759 cases and the modernized suite collected 720.
694 node IDs stayed the same, 65 are baseline-only and 26 are new or renamed.
Archived and skipped cases are outside the current pass count. Six backend
cases require eSpeak NG. The full-suite shell wrapper returned status 1 after
pytest printed its pass summary and PostgreSQL shut down. The standalone
focused run returned status 0. The Chromium journey could not run locally because
Puppeteer was unavailable in the offline package cache.

## Repository status and acceptance answers

Branch `reading-skill-revise`. The implementation and archive commit is
`24cc52df500a6d598fa02b3cf6323035bd4571e8`. This report is committed separately. The working tree
was verified clean after committing, unrelated user files were preserved, and
no push occurred.

| # | Question | Answer |
| ---: | --- | --- |
| 1 | Is v2.6.0 the only active generation version? | Yes. |
| 2 | Can an obsolete version be selected for new generation? | No. An explicit request returns the supported version and configuration guidance. |
| 3 | Does the worker use the canonical modern pipeline? | Yes. |
| 4 | Does the diagnostic reuse the same production pipeline? | Yes. |
| 5 | Does offline replay support modern segmented generation? | Yes, including passage repair, scoped refinement, blind review and pending recovery when the trace has the associated context. |
| 6 | Have obsolete generation paths been removed? | Yes. The retained historical routing and scoring paths operate on existing data. |
| 7 | Have historical tests been archived? | Yes. |
| 8 | Have historical recordings been archived? | Yes, including `artifacts/reading-curl-test/`. |
| 9 | Have historical logs been archived? | Yes. |
| 10 | Have historical reports been archived? | Yes. |
| 11 | Are current regression tests active? | Yes. |
| 12 | Are archived tests excluded from automatic discovery? | Yes. |
| 13 | Are historical assessment records preserved? | Yes. |
| 14 | Is migration history preserved? | Yes. |
| 15 | Were educational safeguards weakened? | No. |
| 16 | Were provider reliability safeguards weakened? | No. |
| 17 | Were models or providers changed? | No. |
| 18 | Were external LLM requests made? | No. |
| 19 | Were live tests executed? | No. |
| 20 | Were unrelated user changes preserved? | Yes. |
| 21 | Is the Git working tree clean? | Yes. |
| 22 | What remains for future live evaluation? | Explicit provider authorization, route and model evaluation under the segmented budgets, and measurement of real output quality, latency and quota behavior. Replay requires matching route settings and exercises approval in an isolated bank. |

The local environment already selects v2.6.0. It still includes the retired
`READING_DIAGNOSTIC_V2_ENABLED`, `READING_DIAGNOSTIC_V3_ENABLED`,
`READING_SEGMENTED_GENERATION`, `READING_RELAXED_PILOT_VALIDATION`,
`READING_GENERATION_FALLBACK_MODEL` and `READING_KILO_FALLBACK` entries.
Remove those entries when updating local configuration. The task left `.env`
and its provider settings untouched.
