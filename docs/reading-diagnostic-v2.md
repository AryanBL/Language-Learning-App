# Reading diagnostic v2

## Repository baseline and migration plan

Inspected the clean local branch `reading-diagnostics-refinement` at `1127d31a29c2fcac6aa2bb029303ad5507ed027f` before editing.

- FastAPI routes use strict Pydantic provider contracts, explicit public response models and Psycopg 3 with PostgreSQL. `app.migrate` applies immutable checksummed SQL migrations under an advisory lock. Migration 007 was current.
- The assessment domain stores profile-owned attempts, objective items, immutable responses and evaluations, and provider operation records. Three-skill diagnostics own child reading, writing and listening attempts and save an immutable report revision. Standalone readings use the same attempt model.
- Legacy reading starts at B1 and generates five individual passages with four-choice questions. Each correct or incorrect index comparison moves up or down one band within A1–C2. Generation avoids exact repetition from recent responses. The shared `diagnostic-2` Chat Completions prompt provides an answer index and evidence anchor. Reading has no independent review. Listening has its own reviewer and WAV lifecycle.
- The API exposes profile-scoped `/attempts` and `/diagnostics` lists and starts, owner-scoped attempt and diagnostic detail, attempt processing and item response, listening audio operations, and diagnostic archive. Authentication uses verified learner sessions and profile ownership checks. English and French are active target and support languages. English and Persian are interface locales.
- `Diagnostics.tsx` serves standalone attempts and child sections, and `ThreeSkill.tsx` manages combined sessions, archive and placement. Request IDs, row locks, immutable evidence, operation leases, retry limits and response replay checks already exist. HTTPX provides the OpenAI transport. Synthetic fixtures and mocked HTTP cover offline use. CI runs PostgreSQL migrations, Ruff, mypy, pytest, Next.js lint/typecheck/build, and Chromium journeys with axe.

The migration adds a private validated bank and stage/delivery records alongside existing attempts. Version the start decision on each reading attempt and preserve the existing paths for historical attempts. Compile the checked-in skill into provider requests, validate content, blind-review it, then freeze accepted keys before delivery. Score locally and adapt the public reading section to render the persisted stages. Test both launch modes and migrate populated schemas before enabling new starts.

## Rollout and API

Run `python -m app.migrate` from `backend`. Migration 008 adds `reading_modules` and `reading_deliveries`, extends existing attempts for immutable reading reports and standalone reading archive, and retains the previous five-response checks for legacy reading, writing and listening. The migration runner is forward-only. Set `READING_DIAGNOSTIC_V2_ENABLED=false` to roll back new starts. Attempts keep the version they started with, including attempts in a combined diagnostic. The same attempt IDs, profile ownership checks, start/list/detail endpoints and three-skill archive apply.

The attempt response has a nullable `reading` field. The reading field shows assignment state, progress, the current delivery's public module and the final provisional evidence. The legacy process and single-item submission endpoints remain in use for historical attempts.

| Method and path | Request and behavior |
| --- | --- |
| `POST /api/attempts/{id}/reading/stage` | `{"stage":1}` assigns from the bank and records delivery and exposure atomically. Repeating the request for the active stage returns the same delivery. An exhausted bank returns 503. |
| `GET /api/attempts/{id}` | Reads the existing assignment or indicates that a stage is ready for assignment. |
| `POST /api/attempts/{id}/reading/stages/{stage}/submit` | Supplies the delivery ID and one response per scoring unit. Use `{"status":"answered","answer":"…"}` or `{"status":"learner_skipped"}`. An absent or technically missing unit returns 409 and leaves the stage open. An identical submitted payload can be replayed. |
| `POST /api/attempts/{id}/reading/archive` | An empty body archives an unfinished standalone reading attempt. Combined readings use the existing diagnostic archive endpoint. |

Learners can move between both passages and edit responses until they confirm the stage. Confirmation makes every unanswered unit an explicit skip. Drafts are browser-tab session storage, and the assignment and submitted stages are persisted in PostgreSQL. Reading is untimed. Item-level keys, evidence and reviewer notes stay private. A standalone report appears when reading completes. In a combined diagnostic its evidence appears on completion of the full diagnostic. An abandoned attempt still excludes the passages, modules and available duplicate clusters it exposed. A retake uses the same screening policy and fresh material. Retakes can start immediately after completion or archive.

Normal retirement prevents new delivery. Invalidation also blocks unfinished readings that used the material. Recovery voids the affected stage and any subsequent live stages transactionally, keeps their exposure and submitted answers for audit, and allows the affected stage to receive a fresh assignment. Completed reports are immutable. If a replacement changes boundary evidence, the routing policy requests confirmation when its ordering permits, otherwise unresolved evidence yields an inconclusive result.

## Stocking and live smoke test

Material is generated outside learner HTTP requests. Run the operator command for each language and blueprint, with enough independent modules for retakes and multiple visits to the same band. A very small bank can run out even during a first attempt. Generation and independent review use the existing Chat Completions transport and Pydantic-derived strict Structured Outputs. The loader compiles the skill and the applicable normative fragments into the system message. Previous text and public review material are serialized as data. The reviewer request has no generator answers or learner data. Acceptance freezes keys and records actual provider identifiers, request trace, bundle digests, review, duplicate-check status and usage where available.

For an explicitly opted-in live smoke test, configure the key in application secrets and choose structured-output models through `OPENAI_MODEL` or the two reading model overrides. From `backend`, point to a dedicated test database, migrate it and run:

```sh
RUN_LIVE_AI_TESTS=1 python -m app.assessment.reading generate en screening
RUN_LIVE_AI_TESTS=1 python -m app.assessment.reading generate fr screening
```

Check the returned trace and module IDs and the private database acceptance metadata. Stock several modules per blueprint before trying a full route in the UI, then enable the flag in that test environment. The command caps generation/refinement at three attempts and six total model calls by default. Timeout, models, attempts, calls and completion tokens are configurable. To retire a module use `python -m app.assessment.reading retire MODULE_ID`. Add `--invalidate` for material that needs replacing in unfinished readings. This implementation uses a controlled unavailable response when the bank is exhausted.

The duplicate scan uses normalized passage hashes and five-word shingle similarity against accepted and retired content in the same language. Similarity is a signal with an initial threshold of 0.72. Semantic comparison is an injectable provider at the bank boundary. The operator CLI ships without a configured semantic provider, so its status is `unavailable`. Synthetic fixtures run in offline tests and in the isolated browser test bank. They are technical test data.

## Provisional policies and calibration

The routing and deterministic scoring policy versions are `reading-routing-1` and `reading-objective-1`. The shipped skill and blueprint versions are 1.0.0. A 5/8 module with both passages at or above 2/4 is indeterminate. A 1/4 + 4/4 module meets the explicit weak-passage rule and triggers the contradiction check for severe disparity. Strong routing and support for reporting are computed separately. Case order for Stage 4 is higher untested band, lack of support, then contradictions. Confirmation of a lower band can resolve a higher-supported/lower-weak inversion. Contradictions that survive the final stage withhold a reading band.

The delivery records supply administrations, exposure count, selected distractors, skip/incorrect/correct rates, and passage and stage score distributions. Test fixture records and voided technical deliveries can be filtered. The app records delivery and submission timestamps for operations and does not add item-level timing. Public evidence uses raw counts and competency coverage, with no learner-facing probability estimates.

The screening thresholds and the 6/8 and 7/8 cutoffs are provisional application rules. The pilot has eight steps.

1. Ask qualified assessment experts to review the competencies, examples, passage demands, and blueprints.
2. Build large reviewed banks for each language and band with multiple independent modules.
3. Recruit representative learners with external proficiency evidence when practical and ethical, using an approved collection and consent process.
4. Collect performance and approved timing measurements.
5. Analyze item facility, distractor selections, passage/testlet effects, competency coverage, routing paths, floor and ceiling effects, and fairness. Analyze English and French separately.
6. Revise blueprint ranges, question-family mix, routing cutoffs and support thresholds using the pilot evidence.
7. Consider Rasch, IRT or testlet models only when sample size and specialist expertise warrant them.
8. Version every policy revision and preserve the versions attached to prior evidence.

Public claims require user and qualified assessment-expert approval of the competency mapping, passage lengths, family distributions, the 24/32-unit design, screening, routing cutoffs, the 6/8 and competency-group support rules, and Stage 4 stopping. Product decisions awaiting approval include skipping, timing, feedback, retake interval, use for course placement, and fairness criteria. Claims beyond a provisional CEFR-informed reading estimate require further review and calibration.

## Implementation inventory

- Added `backend/app/assessment/reading/` with the loader, contracts, scoring, routing, provider pipeline, duplicate checks, transactional stage service and operator command.
- Added migration `backend/migrations/008_reading_modules.sql`.
- Extended assessment `diagnostics.py`, `provider.py`, `repository.py`, `router.py`, `service.py` and `views.py` to integrate the reading version with the existing lifecycle.
- Added reading settings in `backend/app/config.py`, `.env.example` and `compose.yaml`. Added PyYAML as a runtime dependency in `backend/requirements.txt`.
- Added `frontend/components/profiles/ReadingModule.tsx` and updated `Diagnostics.tsx`, `ThreeSkill.tsx`, `copy.ts` and dashboard `workspace.css`.
- Added `backend/tests/test_reading_v2.py`, reusable fixtures in `backend/tests/reading_fixtures.py`, and `backend/tests/browser/reading.cjs`. Updated the browser runner, CI, shared test settings and the existing migration assertion to cover the added revision.

## Verification

The verification environment used disposable PostgreSQL 16.8, local eSpeak for the existing listening fixtures, and Node.js 22 with Chromium, Puppeteer and axe. The verification commands ran without an OpenAI API key.

| Command | Result |
| --- | --- |
| `python -m app.migrate` | All eight revisions applied to a fresh schema. The test suite also migrated populated historical schemas. |
| `python -m pytest -q --tb=short` | 236 passed, zero skipped, one Starlette test-client deprecation warning. |
| `python -m ruff check .` and `python -m mypy app` | Both passed. mypy checked 43 source files. |
| `node node_modules/typescript/bin/tsc --noEmit` and `node node_modules/eslint/bin/eslint.js .` | Both passed. |
| `node node_modules/next/dist/bin/next build` | Production build passed. |
| `BROWSER_READING_V2=1 python tests/browser/run.py` | Reading modules, keyboard headings, axe, resume, network retry and the provisional report passed. |
| `BROWSER_READING_V2=0 python tests/browser/run.py` | Both existing Chromium journeys passed with their axe checks. |
| `git diff --check` | Passed. |

Live OpenAI provider verification **NOT RUN**.
