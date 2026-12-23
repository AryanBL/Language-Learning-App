# Two-phase reading pilot

Snapshot 4 pins skill and output contract 2.3.0, reading-routing-5-pilot,
reading-objective-5-pilot, reading-timing-3-pilot, the four blueprint definitions,
operation hashes, prefetch and retrieval flags, offer window and reservation grace.
The public module keeps the timed 2.0.0 blueprint format. Result version 2 records
the base and any probe or challenge separately. Earlier attempts retain their
original timers, tables, evidence and interpretation.

## Provisional policy

| Passage | Words | Foundation / Core / Stretch | Time |
| --- | --- | --- | --- |
| B2 | 500–600 | 4 / 5 / 3 | 30 minutes shared with C1 |
| C1 | 600–750 | 4 / 7 / 3 | Same clock |
| A1/A2 probe | 140–200 | 2 / 2 / 2 | 6 minutes |
| C2 | 700–850 | 3 / 5 / 4 | 16 minutes |

Each correct answer contributes one point. On the 26-item base, 21–26 places
at C1, 14–20 at B2 and 8–13 at B1. Below 8, a short everyday A2 passage
includes two concrete A1-accessible details. Four or more correct places at A2,
otherwise A1. This probe is required on that route. These working cuts and
lengths need representative learner data before rollout. In particular, inspect
the effect of omissions and guessing at the low end.

Only a manual 26/26 submission with a valid reservation opens the choice.
The learner has 24 hours to start. Starting immediately starts a separate
timer. Ten correct out of 12 promotes to C2 only if all responses are valid
and submitted before expiry. Skipping, expiry, abandonment, missing stock
or any other challenge outcome retains C1. Accommodations extend test clocks.

## State and recovery

Apply migrations with `python -m app.migrate` from backend. Migration 017 adds
reading_phases, reading_phase_modules (an ordered view of the fixed foreign
keys), save receipts and reading_prefetch. The phase row holds the mutable
draft and an immutable submission. Each local ID is prefixed by module position.
The attempt lock serializes assignment, saves, submission and decisions. A
server trigger sets start and deadline, freezes every unit including omissions
from the saved revision, and guards linked evidence. The second phase is
either the probe or the challenge. A pending choice keeps the attempt in
awaiting_answer. No feedback job exists until completion.

The API under `/api/attempts/{attempt}/reading/v4` uses POST phases to assign,
POST phases/{stage}/start, PATCH phases/{stage}/draft for responses and flags,
POST phases/{stage}/submit or expire, and POST decision with start or skip.
Refresh the attempt after a conflict. An unstarted phase returns counts and
duration. Public question projections omit difficulty.

The first non-empty answer save checks available stock and records one demand
per immutable attempt. The inventory worker services waiting diagnostics first,
then claims speculative work with a lease. Run the existing reading-worker
service with the same skill and flags as the API. A worker restart picks up
queued work and expired leases. Generation runs outside the claim transaction.
An expired lease permits one recovery attempt. Check worker health, provider
cooldowns and current compatible stock before restarting. A failed or late job
does not hold up placement. The expiration worker closes overdue phases and
offers and releases unused reservations. Restart the API worker if sweeps stop.
Never clear submitted rows, force a decision or rewrite a pinned config.
A retired offer is closed on refresh or start. Delivered challenges cannot be
reserved again. Unused released modules can serve another learner.

## Generation and measurement

Set READING_DIAGNOSTIC_V3_ENABLED=true and READING_TIMED_SKILL=2.3.0 only in
an isolated pilot or a deliberately selected cohort. Apply both to the worker.
READING_PREFETCH_ENABLED and READING_SIMILARITY_ENABLED independently control
speculation and optional context. The latter defaults off. The lexical source
reads static guidance and accepted bank titles and prompts only. It never writes
a query index. It returns at most three examples within a conservative 1,400-byte
budget. Required context is always assembled from the plan and draft.

Generate B2 and C1 independently. The selector checks exposure, genre, topics,
titles, prompts, vocabulary overlap, semantic clusters and extract cues.
The first review solves the full public passage blind. A single repair may
change affected questions and their group dependencies. Judgments require all
paragraphs for absence checks. A passage rewrite reopens its dependants.
The reviewer gets the full public text but solves only the affected slots when
a prior review exists. A pre-review repair still requires a full first review.
No repair changes the assigned labels.

Set `READING_SEGMENTED_GENERATION=true` to pilot separate passage and question
calls on skill 2.3.0. The worker checks passage length before authoring
questions. `READING_PASSAGE_ATTEMPTS` and `READING_QUESTION_ATTEMPTS` default to
two primary requests each. `READING_LENGTH_REPAIRS` allows up to two focused
passage edits. The passage and question calls default to completion budgets of
2,500 and 5,000 tokens. Set `READING_GENERATION_FALLBACK_MODEL` to the alternate
model ID to allow one additional request for a passage or question segment
that exhausts its primary attempts on a schema error. The fallback inherits the
generation provider and credential.

Use the existing generation, review and refinement timeout settings. Scoped
review uses READING_SCOPED_REVIEW_TIMEOUT_SECONDS and
READING_SCOPED_REVIEW_MAX_COMPLETION_TOKENS. Keep thinking disabled. The
module deadline and request caps bound infrastructure retries.

From backend, set PROFILE_TEST_DATABASE_URL to a disposable PostgreSQL server
and select the pilot settings above. Live calls require RUN_LIVE_AI_TESTS=1
and may incur charges. The pilot command creates and drops its own schema.

```sh
python -m app.assessment.reading pilot B2 C1 C2 A2
python -m app.assessment.reading phase-metrics
python -m pytest -q tests/test_reading_phases.py
```

The metrics command reads the configured application database. The pilot emits
per-call measurements before dropping the temporary schema. Compare full and
scoped packet characters separately from provider prompt and completion tokens.
Use the content-free aggregates to inspect rejection reasons, repair success,
completion, perfect scores, reservations, offers, and per-band correctness by
assigned label. Investigate difficulty findings and inversions in observed
accuracy with content reviewers. Do not relabel or move thresholds automatically.
Use an independently assessed cohort and held-out confirmation before adopting
cuts or tightening caps. Fixture answers exercise software only.

The headless component check in backend/tests/browser/reading_phases.cjs
uses puppeteer-core, esbuild and CHROMIUM. It runs the React workspace against
a local simulated transport.

## Initial pilot measurements

The initial disposable live run on 2026-12-23 used the configured Kilo
generation route and OpenRouter refinement and review routes with thinking
off. Each band had one attempt and one repair. Every initial text missed its
word range. These are elapsed operation times, including local pacing where
applicable. Token pairs give prompt and completion counts.

| Band | Generation seconds | Generation tokens | Repair seconds | Repair tokens | Outcome |
| --- | ---: | ---: | ---: | ---: | --- |
| B2 | 72.4 | 2256 / 3294 | 11.8 | 8195 / 2812 | Review rate-limited twice, circuit opened |
| C1 | 83.3 | 2470 / 3941 | 13.3 | 9528 / 3629 | Length outside range |
| C2 | 72.5 | 2359 / 3430 | 10.1 | 8568 / 2823 | Invalid reference |
| A2 | 25.8 | 1852 / 1314 | 4.3 | 4921 / 1048 | Evidence excerpt missing |

No module was accepted. A passage rewrite requires the entire dependency
graph, so these repair costs do not measure a local fix. Following these
results the generation schema gained paragraph budgets, and repair guidance
now reports measured length and the distance to the target. No cut or token
cap was calibrated from this run. Keep broad rollout disabled pending verified
bank acceptance and learner calibration.

Run `python -m app.assessment.reading pilot --scoped-fixture B2 C1 C2 A2`
for an offline single-item defect in each band. This command uses a disposable
schema and bypasses provider calls. The following sample measures serialized
context characters before schema injection. The re-review keeps the full public
input so savings there are in the number of requested answers.

| Band | Full repair context | Scoped context | Solves before / after |
| --- | ---: | ---: | ---: |
| B2 | 10629 | 1861 | 12 / 1 |
| C1 | 12647 | 1962 | 14 / 1 |
| C2 | 12360 | 1979 | 12 / 1 |
| A2 | 5264 | 1633 | 6 / 1 |

All four fixtures were accepted after the repair. This verifies the packet
structure and bounded cycle. It provides no human placement accuracy estimate.

## Worker and assignment latency

The persistent worker polls every two seconds by default. Two foreground
slots let a cold B2 and C1 pair generate concurrently. Set
`READING_GENERATION_CONCURRENCY=1` to serialize foreground calls and
`READING_WORKER_POLL_SECONDS` to adjust the polling interval. The worker claims
each language and band with a PostgreSQL session lock and releases the claim
when its connection closes. C2 prefetch has its own slot and shares the C2
claim with stock generation. Its trigger still requires a saved response.
In `phase-metrics`, look at late and failed jobs among perfect bases when
deciding whether the trigger needs to move earlier.

Keep `READING_WAITING_ONLY=1` for demand only. With paid stock approved, set
it to 0 and use `READING_STOCK_PER_BAND` to set the bank target, which defaults
to three. The worker prioritizes a compatible B2/C1 pair and fills remaining
stock slots alongside demand. Each module still goes through blind review.
Snapshot 4 assignment asks the client to retry after three seconds. The
isolated harness records `assignment_seconds` from the first request until
delivery, including its polling time.

An inspection of archived, mixed-route traces found the following baseline.
The 131 calls include 51 rate-limit outcomes and four schema validation errors.
There were no calls labeled `gpt-luna-6` in this archive.

| Operation | Calls | p50 seconds | p95 seconds |
| --- | ---: | ---: | ---: |
| Generation | 70 | 5.21 | 134.50 |
| Review | 33 | 7.41 | 150.02 |
| Refinement | 28 | 7.10 | 59.62 |

These figures mix successes and failures. Collect route-specific measurements
before tightening provider limits or claiming an improvement in live latency.

In the authorized isolated Compose smoke test, the first B2 and C1 candidates
started 41 milliseconds apart. Both requests returned HTTP 404 with
`unsupported_model` for `gpt-luna-6`. The run was stopped and produced no
accepted pair or delivery latency measurement. The local reading model
settings now use the provider's documented `gpt-6-luna` ID. The corrected
route still needs live verification.
