# Timed reading diagnostics

Run `python -m app.migrate` from `backend` before deploying the API. Migration 014 adds timing, drafts, save receipts, accommodations and immutable submissions. Keep the existing bank and skill versions in place. Older timed attempts use the `reading-module-1` rubric with snapshot 2, skill and blueprint `2.0.0`, `reading-routing-3`, `reading-objective-2` and `reading-timing-1`.

## Adaptive reading 2.2.0

Apply migrations through 016 before enabling `READING_TIMED_SKILL=2.2.0` on the bank worker and API. Back up existing data first. Migration 015 permanently removes French-learning profiles and their dependent learning records. English-learning profiles keep their history and switch to English support. Migration 016 adds version-specific guards and the feedback queue. Retain the old skill assets and bank stock for active attempts.

Snapshot 3 pins `reading-routing-4`, `reading-objective-3`, `reading-timing-2` and candidate/review contract 2.2.0. The draft format remains 2.0.0. Screening uses two B1 passages with five questions each in 14 minutes. With at least four attempts per passage, 7–8 correct and at least three correct per passage establish B1. Unbalanced results or missing evidence prompt confirmation. Lower results route to A1 or A2 and higher results to B2 or C1. A third stage can confirm or adjust the estimate, including C2. Single-passage stages use 5, 6 or 7 questions and 5–10 minutes. Each correct answer earns one point. FOUNDATION, CORE and STRETCH describe difficulty within the passage level.

The API commits placement and enqueues feedback together. A worker sends aggregate evidence to the configured OpenRouter report model. It accepts only cited HTTPS resources. The reading view returns `report_status` (pending, ready or failed), `report` and `report_error` once review is allowed. Each leased job has three attempts. A failed report leaves placement available. Check `SELECT status,count(*) FROM reading_reports GROUP BY status` for queue health.

## Rollout

The timed skill defaults to `READING_TIMED_SKILL=2.0.0`. Version `2.1.0` is
opt-in while live evaluation is incomplete. See [evaluation and compatibility](reading-skill-2.1.md).

1. Set `READING_DIAGNOSTIC_V3_ENABLED=true` **on the generation process first**. Validate the [provider settings](reading-diagnostic-v2.md#stocking-the-bank-and-configuring-text-providers) with `python -m app.assessment.reading validate`. Use the token and timeout settings in `.env.example` as starting values.
2. Stock the matching version using the Reading worker. Run `RUN_LIVE_AI_TESTS=1 docker compose --profile reading-bank up -d --build api reading-worker` to enable it locally. Check `python -m app.assessment.reading inventory` for compatible English screening and A1–C2 stock. Inventory excludes fixtures. Generation requires a complete module, validation and a separate review without keys. A repair must pass a fresh review. Rejected modules cannot be assigned.
3. Enable the same flag on the API for new standalone and combined attempts. It takes precedence over V2. Disabling it affects new starts; ongoing attempts retain their configuration. Keep stock available for ongoing versions. When matching stock is empty, the 2.2.0 stage endpoint returns HTTP 202 with `waiting_for_content=true` and `Retry-After: 15`. The client retries while the bank worker replenishes the requested band. No provider calls run on the learner request.

For the anonymous Kilo Nemotron Super VL route, set `READING_CALL_TIMEOUT_SECONDS=180`,
`READING_GENERATION_MAX_COMPLETION_TOKENS=18000`, `READING_REFINEMENT_MAX_COMPLETION_TOKENS=18000`
and `READING_REVIEW_MAX_COMPLETION_TOKENS=12000`. Set `READING_GENERATION_THINKING`,
`READING_REFINEMENT_THINKING` and `READING_REVIEW_THINKING` to `false` on this route. The
structured decoder receives separate paragraph and table constraints. The server still
checks passage length, exact evidence, leakage, uniqueness and blind agreement.

Set `READING_WAITING_ONLY=0` to check shared stock as well as waiting attempts.
The worker prioritizes waiting learners and generates one legacy module at a
time under a session lock. It stops requesting content when targets are met. Do not start a second worker to compensate for a provider cooldown.
An accepted module can have earlier rejected drafts in its trace. Check `module_id` and
the final bank status rather than counting a successful HTTP response as published content.

The worker and inventory default to English. Run `python scripts/verify_reading.py en`
from the repository root to check every compatible non-fixture module against its public
blueprint, stored review, evidence and frozen scoring. This read-only check makes no provider
calls. It exits nonzero if a check fails or any band has no compatible modules. One module
per band covers an initial assessment; use `python scripts/diagnostics.py` to check the
larger targets needed for repeat attempts.

Use `python scripts/verify_reading.py en --automatic` to require unattended coverage. It
checks the generation history across retries, excluding editorial revisions even if a model
later refined them, and requires a live blind review on the accepted candidate.

## Timing and recovery

In snapshot 2 each stage has two passages. Screening has 10 questions in 12 minutes. A1/A2 have 10 in 10/12 minutes, B1/B2 have 12 in 14/16 minutes, and C1/C2 have 14 in 18/20 minutes. The adaptive route takes three or four stages. These are pilot thresholds, not a standardized exam score.

Assignment exposes counts and duration only. Starting sets a database deadline. `reading_accommodations` can add 25% or 50% per profile before assignment. The timer continues across reloads and closed tabs. Each draft update includes a unique request ID and base revision. A stale revision requires reloading the saved answers. At the deadline only the last committed answers count.

The API sweeps due stages every `READING_EXPIRATION_INTERVAL` seconds (default 2); opening the attempt also checks expiration. Evaluation retries use the frozen submission. If evaluation is interrupted, restart the API with the pinned skills available. Do not edit the deadline or resubmit answers manually.

## Diagnosing a slow stage

From the repository root, run `python scripts/diagnostics.py`. It checks the Compose worker, reports compatible stock and waiting blueprints, and shows the latest 15 reading events. It does not generate content. A stopped worker and zero stock for a waiting blueprint mean the learner is waiting for replenishment before any model request.

Set `DIAGNOSTIC_LLM_LOG` in `.env` to `metadata` for timings or `full` for private inputs and outputs. The default is `off`. Recreate the API and any already-running worker after configuration changes. The worker and API share the `diagnostic_logs` Docker volume at `/srv/logs`. For a host-run backend use `--log-dir backend/logs/diagnostics` or the configured `DIAGNOSTIC_LLM_LOG_DIR`.

```sh
python scripts/diagnostics.py --trace TRACE_ID
python scripts/diagnostics.py --trace TRACE_ID --payloads
python scripts/diagnostics.py --skill writing
python scripts/diagnostics.py --skill listening
docker compose exec api tail -F /srv/logs/diagnostics/performance.jsonl
```

`performance.jsonl` contains UTC `timestamp` plus local system `local_timestamp`, trace and call IDs, elapsed milliseconds, request summary (model, message roles and sizes, output mode parameters), response metadata (status, finish reason, usage, cost and errors when returned), and outcomes. `errors.jsonl` indexes failures, including failed attempts later recovered. Every generation trace ID starts with the local system timestamp and timezone offset, for example `20261223T134512+0330-<uuid>`, so attempt folders sort chronologically and identify when the try happened even before opening a file. Reading generation uses the same trace ID as the bank. Compare `response` durations with `provider_cooldown_end`, `retry_wait_end`, `bank_lookup_end` and `bank_acceptance_end`. `attempt_end` includes the provider call; do not add the two. A `rejection` identifies the stage, reason, code, entity and attempt for regeneration or scoped repair.

Full mode adds `<skill>/calls.jsonl` with request messages, wire schema and options, bounded raw response text, parsed content, and validation details. A timeout without a response has no body. Fixture calls are labelled `fixture`. Credentials are redacted and HTTP headers are excluded. Full files can contain learner submissions, assessment content and keys. Keep them private and use metadata mode after debugging. `DIAGNOSTIC_LLM_LOG_BYTES` defaults to 25,000,000 bytes per file with four rotated backups (`DIAGNOSTIC_LLM_LOG_BACKUPS`). Switching logging off stops new writes; old files remain in the volume.

Full mode also writes one readable folder per reading generation run at `reading/attempts/<trace_id>/`. The folder appears on the first model call or fixture event, not for a pure assignment lookup, and contains `summary.json` plus one pretty-printed file per HTTP attempt under `calls/` (passage, questions, length repair, generate, review, refine and retries). Each call file includes a request summary (model, message roles, lengths, temperature/token/reasoning/output-mode parameters), the full request JSON, HTTP status, response JSON or decoded SSE frames with a reconstructed completion, bounded raw text only for non-JSON bodies, normalized usage and cost, provider identity, finish reason, structured timing including local timestamps, and errors; headers are never written. Lifecycle events are linked back onto the call record as `outcome`, `validation` (schema paths, normalizations, failure stage, returned draft) and `rejection` (stage, reason, code, entity and full defect list), so every model call explains how it ended. `summary.json` lists calls, totals, result, final candidate `verdict`, per-passage `passages` verdicts and a structured `rejections` index alongside the validation lifecycle events. `reading/attempts/<trace_id>/modules/<module_id>/validation.md` adds each passage's acceptance or rejection status with attributable defect reasons, module-wide rejections, stage outcomes and the LLM draft attempts. Passage draft checks from segmented generation record their own word count and length-repair verdicts. Directories are private (`0700`) and files are private (`0600`). `DIAGNOSTIC_LLM_LOG_ATTEMPTS` defaults to 50 and prunes the oldest completed run folders; in-progress folders are left alone. Existing `performance.jsonl`, `errors.jsonl` and reading/calls.jsonl remain unchanged.

Inspect the readable call artifacts from the repository root:

```sh
python scripts/diagnostics.py --attempts
python scripts/diagnostics.py --attempts --trace TRACE_ID
python scripts/diagnostics.py --trace TRACE_ID --call 1
python scripts/diagnostics.py --log-dir backend/logs/diagnostics --attempts
```

Run `python scripts/reading_diagnostics.py` from the repository root with
Compose PostgreSQL already running. It does not sign in or contact the
frontend/API. It creates a disposable schema, generates a C2 reading module
with the [two-phase pilot skill](reading-diagnostic-v4.md) (`2.3.0`), then saves the accepted passages and
questions as readable Markdown at
`backend/logs/diagnostics/c2-reading-output.md`. The file contains public
learner content only, without the answer key. The database can be overridden
with `--database-url` (or `PROFILE_TEST_DATABASE_URL`), and the output path
with `--output`. If the model produces a module that fails validation or
review, the script stops after one generation and at most one repair. Use
`--attempts N` for independent pilot runs or `--band B2 --scoped-fixture`
to measure a local repair without contacting a provider.

```sh
python scripts/reading_diagnostics.py
python scripts/reading_diagnostics.py --language en
python scripts/reading_diagnostics.py --attempts 5 --output /tmp/c2-reading.md
```

## Offline verification

From `backend`, point `PROFILE_TEST_DATABASE_URL` at a disposable PostgreSQL database and run:

```sh
python -m pytest -q tests/test_reading_v3.py tests/test_text_ai.py::test_timed_reading_wire_roundtrip
```

The matrix uses synthetic content. The HTTP mock exercises strict schema serialization, blind disagreement, scoped repair and re-review. For the browser workflow, build the frontend, install Puppeteer and set `AXE_SCRIPT` to the local `axe.min.js`, then run `PYTHONPATH=. BROWSER_WORKFLOWS=reading_v3.cjs python tests/browser/run.py`.
