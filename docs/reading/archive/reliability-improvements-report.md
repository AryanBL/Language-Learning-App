# Reading v2.6.0 offline reliability implementation

Starting revision `14f39203fd9f813b2b2301ab4f2890f2ebee0219`.
Reading v2.6.0 remains the only active generation version. It still uses the
production B2 and C1 blueprint, weighted ten-slot allocation, local typed and
evidence validation, independent blind review, scoped refinement, duplicate
detection and shared approval. Historical attempts, assessments and archives
were preserved.

- The seven preserved screening traces support 20 inference POSTs, 22 logical
  operations and 11 rejected candidates. They establish underdeveloped
  Super VL passages, unsuccessful length repairs, one routing rejection, two
  local policy rejects, two throttled POSTs and one reasoning-only response.
  Full campaign requests, the additional token figures and QGEN object counts
  remain unverified. [Historical reconciliation](live-evaluation-reconciliation.md)
- The existing adapters now support a one-step, evidence-triggered compatibility
  negotiation under the route claim. Effective format and reasoning controls,
  requested and returned identities, HTTP status, usage and errors are recorded
  per dispatch. The ledger reports separately from educational outcomes.
  [Provider compatibility](provider-compatibility.md)
- Passage prompts include allocation-specific opportunities and advisory
  development budgets. Length repair uses typed paragraph replacements and
  revalidates the assembled passage. The frozen title and prose are protected
  during refinement. Multi-stage assembly is deferred. Recovery after
  question generation continues through the pending-review path. An interrupted
  pre-freeze repair has persisted attempt and scope telemetry, with no new
  mid-generation resume path. [Passage improvements](passage-generation-improvements.md)
- The B2 benchmark has a manually authored source, audited keys and defects,
  blind review input, deterministic fixtures and denominator-aware review
  measurements. It can run with caller-supplied review responses independently
  of generation. [Reviewer benchmark](reviewer-benchmark.md)

## Stage configuration

`READING_PASSAGE_MODEL` and `READING_QUESTIONS_MODEL` override the common
`READING_GENERATION_MODEL` on its configured provider. Repair uses
`READING_PASSAGE_REPAIR_MODEL`, then the passage override, then the common
generation model. Existing provider/global inheritance applies when the common
role is unset. `READING_REVIEW_MODEL` and `READING_REFINEMENT_MODEL` retain their
existing role overrides and provider settings. A failure never selects another
model automatically.

New candidates carry credential-free fingerprints of resolved role settings.
Pending review uses the same pinned roles and defers if they have changed.
Restoring the original role settings allows recovery. Older pending records
without a stage fingerprint retain their historical recovery behavior.

## Changes by file

| Area | Files |
| --- | --- |
| Canonical lifecycle, configuration and passage contracts | `backend/app/assessment/reading/bank.py`, `scope.py`, `fixtures.py`, `backend/app/config.py`, `.env.example` |
| Provider transport and reliability | `backend/app/assessment/text_ai/configuration.py`, `transport.py`, `usage.py`, `backend/app/assessment/reading/reliability.py`, `defects.py` |
| Request records, summaries and replay | `backend/app/assessment/reading/ledger.py`, `diagnostic.py`, `diagnostics.py` |
| Benchmark and source | `backend/app/assessment/reading/reviewer_benchmark.py`, `benchmark/library.md` |
| Regression tests and guard | `backend/tests/test_reading_260_reliability.py`, `test_reading_modern.py`, `test_reading_phases.py`, `conftest.py` |
| Reports | `docs/reading/live-evaluation-reconciliation.md`, `provider-compatibility.md`, `passage-generation-improvements.md`, `reviewer-benchmark.md`, this report |

## Offline verification

The ignored local `.env` now has `RUN_LIVE_AI_TESTS=0`. The execution
environment also set it to zero. Test fixtures mask dotenv loading, reject
external Python socket connections and DNS lookups, and require a local
database DSN. The full verification used a temporary native PostgreSQL
16.16 cluster initialized from a locally cached image. It listened only on
a private Unix socket. A temporary seccomp launcher separately denied IPv4,
IPv6 and packet socket creation for pytest and its subprocesses. No
production worker, provider probe, model catalog or live CLI mode ran.

These commands were run from `backend/` except root collection, historical
trace analysis and Git checks. The disposable DSN was
`host=/tmp/reading-reliability-native/socket port=5432 dbname=postgres user=postgres`.

| Command | Outcome | Process exit |
| --- | --- | --- |
| `RUN_LIVE_AI_TESTS=0 PROFILE_TEST_DATABASE_URL='<disposable DSN above>' .venv/bin/python /tmp/reading-offline-exec.py .venv/bin/python -m pytest -q -rs --tb=short tests` | 749 passed, 0 failed, 6 skipped in 252.94 seconds | 0 |
| `RUN_LIVE_AI_TESTS=0 .venv/bin/python -m pytest -q --tb=short tests/test_reading_260_reliability.py` | 35 passed, 0 failed, 0 skipped | 0 |
| `RUN_LIVE_AI_TESTS=0 backend/.venv/bin/python -m pytest --collect-only -q` | 755 collected, zero archived tests | 0 |
| `RUN_LIVE_AI_TESTS=0 .venv/bin/python /tmp/reading-offline-exec.py .venv/bin/python -m unittest discover -s app/skills/writing-diagnostic/tests` | 10 passed, 0 failed, 0 skipped | 0 |
| `RUN_LIVE_AI_TESTS=0 PYTHONPATH=/tmp/reading-historical-revision/backend backend/.venv/bin/python /tmp/reading-offline-exec.py backend/.venv/bin/python /tmp/reading-historical-replay.py` with the disposable DSN and `READING_TRACE_ROOT="$PWD/.reading-diagnostics"` | Seven exact replays at the starting revision | 0 |
| `PYTHONPATH=backend RUN_LIVE_AI_TESTS=0 backend/.venv/bin/python /tmp/reading-offline-exec.py backend/.venv/bin/python /tmp/reading-historical.py` | Decoded the same 20 POSTs with current decoder and historical schema outcomes | 0 |
| `.venv/bin/ruff check . ../scripts` | Passed | 0 |
| `.venv/bin/mypy app` | Passed, 104 source files | 0 |
| `.venv/bin/python -m compileall -q app tests ../scripts` | Passed | 0 |
| `git diff --check` and `git diff --cached --check` | Passed | 0 |

The final six skips required eSpeak NG or a configured speech fixture.

The first full native run had 55 failures due to the new planner looking for
the wrong skill fragment label, with 659 passes and six skips, exit 1.
The fragment lookup was corrected at the source. A later run exposed a test that mocked rejection of a reasoning field
the selected route never sent. The mock now uses the existing Kilo Lightning
capability whose automatic disable actually reaches the wire. That run had
746 passes, one failure and six skips, exit 1. The final
results above apply to the corrected source. The earlier modernization
report's shell-wrapper exit of 1 after a passing pytest summary cannot be
attributed from the archived text. This run captures the actual pytest process
status independently of database shutdown.

New coverage includes three wire formats with shared validation, hard and
optional reasoning policies, bounded negotiation and disqualifying statuses,
dispatch accounting, expected model provenance, credential redaction, stage
inheritance and pending recovery configuration, expansion and compression
scope, preservation after freezing, reviewer metrics, and offline isolation.
Existing suites exercise circuit breakers, 402 handling, evidence checks,
replay and recovery, allocation, historical scoring and shared assessment
behaviors. Current exact wire replay uses recordings from the matching prompt
revision. The old requests intentionally differ from the new ones, and the
original historical lifecycle was verified separately at its recorded revision.

## Repository and live status

The pre-existing untracked `docs/reading/live-evaluation-report.md` is preserved
and remains outside the new commits. The source and tests are in local commit `235d4a2`. The new reports are
committed separately. No archives, credentials, raw traces, disposable
database files, or logs are included. No push was made.

- Active reading skill is v2.6.0.
- Live inference requests, live provider probes, live reviewer requests and paid requests were all zero.
- Free inference quota consumed was zero.
- Credentials were neither newly exposed nor transmitted.
- Production data and permanent model/provider selections were untouched.
- Educational and reliability safeguards were preserved.
- Live evaluation was not executed. It awaits explicit user authorization.
