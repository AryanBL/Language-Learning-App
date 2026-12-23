# Automatic reading-diagnostic run

This harness starts the backend from the repository Compose file, creates a
learner through the real API, generates and answers one standalone reading
diagnostic, waits for its feedback report, and records the whole exchange.
It does not need a frontend, a Python virtual environment or a manual
registration step.

## Answerer configuration

No extra answerer setting is normally needed. When the dedicated settings
below are absent, the harness reuses `AI_DEFAULT_MODEL` with the existing
`custom` (`CUSTOM_BASE_URL` / `CUSTOM_API_KEY`) or `openrouter`
(`OPENROUTER_API_KEY`) provider. The default model should differ from the
reading generation model when possible.

To use another OpenAI-compatible chat model, add these to the root `.env`:

```dotenv
READING_SOLVER_BASE_URL=https://provider.example/v1
READING_SOLVER_API_KEY=...
READING_SOLVER_MODEL=provider/model-name
```

`READING_SOLVER_BASE_URL` may be the API base or the complete
`/chat/completions` URL. The key may be blank for a local endpoint. Optional
settings are `READING_SOLVER_TIMEOUT_SECONDS` (120),
`READING_SOLVER_MAX_ATTEMPTS` (3), `READING_SOLVER_TEMPERATURE` (omitted unless
set) and `READING_SOLVER_MAX_TOKENS` (omitted unless set).

Other provider families need these explicit answerer settings. The normal
generation, review, refinement and report providers must also be configured
in `.env`. Fixture providers are rejected because the passages and answers
must come from real model calls.

## Run

From the repository root:

```bash
python3 reading-diagnostic/run.py
```

Docker and a current Docker Compose v2 are required. No other setup command is
needed.

Each run creates an isolated Compose project, builds the current backend, and
starts PostgreSQL, Mailpit, the API and the reading worker on free loopback
ports. The worker is started in waiting-only mode, so it generates content in
response to this diagnostic rather than stocking unrelated bands.

The harness:

1. Registers a synthetic learner, reads the verification message from Mailpit
   and signs in.
2. Starts a standalone English reading attempt.
3. Requests each adaptive stage. If content is still being generated, it waits
   for the worker's normal “waiting for content” flow and retries.
4. Starts the timed stage, sends only the learner-visible passages and
   questions to the independent answerer, saves a draft and submits before the
   server deadline.
5. Repeats for the assigned stages, including any confirmation stage, and
   waits for the placement and feedback report.

The answerer never receives an answer key, scoring result or database content.
It must return exact option IDs for fixed-choice questions and answers within
the item word limit for written questions. Invalid formats are repaired with
another recorded request. Wrong answers are submitted normally. The harness
does not extend the timer; an answerer that misses it produces a failed run.

## Records

Every run is written under `reading-diagnostic/runs/<timestamp>-<id>/` with
private permissions and is ignored by Git.

| Path | Contents |
| --- | --- |
| `summary.md`, `summary.json` | Outcome, placement, stage table and failures |
| `passages.md` | All generated passages and questions in Markdown, without keys |
| `phase-1.md` | The learner-visible B2 and C1 passages and questions for the two-phase pilot |
| `answers.md` | Submitted answers, resolved option text and rationales |
| `diagnostic/` | Learner/profile IDs, stage assignments, timing, drafts, submissions and results |
| `llm/application/` | Full application trace: requests, responses, parsed content, retries and reports |
| `llm/application/reading/attempts/<trace>/modules/<module>/validation.md` | Generated drafts, validation stages and rejection reasons for each module candidate |
| `llm/solver/` | Exact answerer input and every HTTP request, response and format-repair attempt |
| `llm/index.json` | Stage → module → generation trace correlation, plus the feedback trace |
| `http/exchanges.jsonl` | API and Mailpit request/response transcript |
| `timeline.jsonl` | Ordered harness events |
| `services/compose.log` | Logs from every container |
| `compose/` | Repository Compose copy, generated override and executed Compose commands |

Application LLM records include failed/rejected generation attempts, review,
refinement and retries, not only the accepted modules. HTTP headers and
credentials are excluded from LLM logs. Cookies, passwords, verification
tokens and API keys are redacted from harness HTTP logs. Provider request and
response content, learner answers and generation answer keys remain in the
private run directory because they are required for diagnosis.

Normal completion, errors and Ctrl-C all remove the run's containers and
volumes after attempting to collect their records.

## Timing and wait settings

| Variable | Default | Purpose |
| --- | ---: | --- |
| `READING_DIAGNOSTIC_WAIT_SECONDS` | 1800 | Maximum wait for the worker to publish a requested stage |
| `READING_DIAGNOSTIC_EVALUATION_SECONDS` | 180 | Maximum wait for stage evaluation |
| `READING_DIAGNOSTIC_REPORT_SECONDS` | 300 | Maximum wait for the feedback report |

A failed feedback report is recorded with its provider exchanges and does not
remove a successfully produced reading placement. Generation or answerer
failure does make the run fail, while keeping all records from before the
failure.

## Two-phase pilot

The isolated Compose harness defaults to timed skill 2.3.0. Export
`READING_SEGMENTED_GENERATION=true` to pilot separate passage and question
calls. The Generation section of `summary.md` shows candidate attempts,
rejections, accepted latency and call counts per band.
Export `READING_TIMED_SKILL=2.2.0` to exercise the previous timed route. The pilot
answers the additional low-band probe when required and chooses start if a
challenge is offered. Each generated passage has its own trace. See the
[pilot and recovery guide](../docs/reading-diagnostic-v4.md) for the disposable
generation CLI and provisional scoring rules.
