# Reading diagnostic v2

Reading V2 uses a private, independently reviewed module bank, deterministic scoring, and staged routing. Both standalone and combined diagnostics use the same reading attempt lifecycle. The refinement started from clean branch `reading-diagnostics-refinement` at `a116651`, with migration 008 and the original V2 routing already in place.

## Rollout and API

Run `python -m app.migrate` from `backend` before deploying this application version. Migration 008 introduced the module bank and delivery history. Forward-only migration 009 adds the immutable attempt configuration, guards compatible deliveries and submissions, and requires completed pinned reports to identify that configuration. Legacy reading, writing, and listening keep their five-response lifecycle. `READING_DIAGNOSTIC_V2_ENABLED` defaults to `false` and controls new starts.

Pre-009 V2 attempts have no reliable snapshot of the configuration at start. Their configuration stays null. Completed reports are served as stored, and unfinished attempts show `configuration_unavailable` and return HTTP 409 on assignment or submission. Learners can archive the standalone attempt or its combined diagnostic and start again. Exposure and submitted evidence stay in the database. Accepted bank modules from migration 008 can still be selected if their frozen review and generation or refinement provenance matches the requested configuration.

The attempt response has a nullable `reading` field. The reading field shows assignment state, progress, the current delivery's public module and the final provisional evidence. The legacy process and single-item submission endpoints remain in use for historical attempts.

| Method and path | Request and behavior |
| --- | --- |
| `POST /api/attempts/{id}/reading/stage` | `{"stage":1}` assigns from the bank and records delivery and exposure atomically. Repeating the request for the active stage returns the same delivery. An exhausted compatible bank returns 503. |
| `GET /api/attempts/{id}` | Reads the existing assignment or indicates that a stage is ready for assignment. |
| `POST /api/attempts/{id}/reading/stages/{stage}/submit` | Supplies the delivery ID and one response per scoring unit. Use `{"status":"answered","answer":"…"}` or `{"status":"learner_skipped"}`. An absent or technically missing unit returns 409 and leaves the stage open. An identical submitted payload can be replayed. |
| `POST /api/attempts/{id}/reading/archive` | An empty body archives an unfinished standalone reading attempt. Combined readings use the existing diagnostic archive endpoint. |

Learners can move between both passages and edit responses until they confirm the stage. Confirmation makes every unanswered unit an explicit skip. Drafts are browser-tab session storage, and the assignment and submitted stages are persisted in PostgreSQL. Reading is untimed. Item-level keys, evidence and reviewer notes stay private. A standalone report appears when reading completes. In a combined diagnostic its evidence appears on completion of the full diagnostic. An abandoned attempt still excludes the passages, modules and available duplicate clusters it exposed. A retake uses the same screening policy and fresh material. Retakes can start immediately after completion or archive.

Normal retirement prevents new delivery. Invalidation also blocks unfinished readings that used the material. Recovery voids the affected stage and any subsequent live stages transactionally, retains their exposure and submitted answers for audit, and assigns a replacement compatible with the original snapshot. A change to boundary evidence requires corroboration before a proficiency estimate can be published.

## Assessment version management

Each V2 start saves the reading rubric, skill version and asset hashes, competency taxonomy version and hash, the output contract version, routing and scoring versions, and all seven validated blueprint definitions and hashes. The manifest includes per-blueprint source digests for generation, review and refinement. Standalone and combined starts use the same snapshot builder. Replaying a start reuses the already pinned attempt.

On assignment and submission, the bank and database guard check the module language, skill version, blueprint version and hash, scoring policy, competency groups, and frozen generation or refinement and blind-review traces against the snapshot. The backend reads mandatory competency groups from the stored blueprint definition. Runtime registries select the retained routing and scoring code and the module and answer-key decoder. Each scored delivery records the two policy versions, and the database rejects a submission with missing or mismatched policy versions. A deployment can change the current settings and files while a pinned attempt continues with compatible bank content. If the required implementation or snapshot is unavailable, the attempt reports `configuration_unavailable` and returns HTTP 409 for new work. Restoring the matching implementation allows a pinned attempt to resume.

New reports store the rubric, skill, blueprint, competency, output-contract, routing, and scoring identifiers and the relevant public hashes. Completed reports are served from their stored evidence even when a runtime version is unavailable. The private snapshot and module provenance stay server-side.

When introducing a new runtime version, add a registry entry and retain existing implementations and compatible decoders for unfinished attempts. Add a new snapshot schema if its shape changes. Retain the source bundles needed to replenish earlier compatible banks. Each attempt saves the blueprint definitions and digests needed for delivery and scoring. Generating new material for a pinned older bundle also requires the corresponding generation and review assets.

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

The routing and deterministic scoring policy versions are `reading-routing-2` and `reading-objective-1`. The shipped skill, blueprint, taxonomy and candidate/review contract versions are 1.0.0. Objective scoring retains the existing answer-key and normalization rules. Classification also records how many units on each passage the learner answered.

- A full module supports its band with at least 6/8, at least 2/4 on each passage, and a correct response in each mandatory competency group. Strong performance requires at least 7/8 and 3/4 per passage. A strong score with a missing group is classified as `strong_unsupported`.
- Weak evidence requires at least three answered units on each passage and either at most 4/8 overall or at most 1/4 on one passage. Other unsupported outcomes are indeterminate. Explicit skips contribute no correct units. Missing technical responses leave the stage unscored and open. Screening can use raw scores to choose a starting band. A screening conflict requires at least three answers on the A2 passage.
- A same-band conflict requires both a supporting module and a weak module. A fresh Stage 4 module at that band can resolve the conflict by providing a second supporting result or a second weak result with passage scores within one point. Two weak results remove that band's support. An indeterminate or strong-but-unsupported result cannot decide the conflict. A lone supporting confirmation against prior weakness produces a tie.
- The policy also checks higher support against lower weakness, screening conflicts, severe passage disparity (4/4 alongside at most 1/4 on a weak module), and boundary changes after replacement. A screening conflict clears with effective B1 support or with weak B1 and lower-band support. A severe disparity requires a same-band decisive Stage 4 with scores within one point. A changed boundary requires Stage 4 to agree with earlier decisive evidence at the affected band. Each remaining contradiction prevents placement.
- Below A1 requires two distinct, fully answered, weak A1 modules with passage scores within one point on each. All other full modules must also be weak and no contradiction may remain. This is a conservative provisional reporting rule for the tested A1 threshold.

Apply the first matching row within the relevant stage.

| Completed stage | Evidence | Next decision |
| --- | --- | --- |
| 1 | A2 ≤1 and B1 ≤1 | Test A1 |
| 1 | A2 ≥3 and B1 ≤1 | Test A2 |
| 1 | A2 ≥2 and B1 ≥3 | Test B2 |
| 1 | Other screening result | Test B1 |
| 2 or 3 | Significant contradiction | Target the unresolved band. Prioritize a same-band conflict, then lower-band weakness against higher support, screening, passage disparity, and replacement. Band ties are resolved deterministically. |
| 2 or 3 | Strong with a missing competency group, or the current band has such evidence and no band is supported | Confirm at the same band. Prefer eligible modules with more units covering the missing groups. |
| 2 or 3 | Strong and supported, and the next higher band is untested | Test that higher band |
| 2 | Weak and a lower adjacent band exists | Test that lower band |
| 2 | All other outcomes | Confirm at the current band |
| 3 | Effective support or sufficient below-A1 evidence | Finish with a provisional result |
| 3 | Weak and no sufficient evidence | Test the lower adjacent band, or confirm A1 if already there |
| 3 | Other insufficient evidence | Confirm at the current band |
| 4 | Any completed evidence | Finish. Unresolved contradictions or insufficient evidence yield `inconclusive`. |

Every attempt submits three or four modules. If no compatible, unexposed module is available for the stored route, assignment returns a retryable HTTP 503. The route and completed evidence are retained while the bank is replenished. This includes unavailable confirmation material. Blueprint, language, and learner exposure requirements still apply to targeted confirmation.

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

Public claims require qualified assessment-expert approval of the competency mapping, passage lengths, family distributions, 24/32-unit design, screening, thresholds, below-A1 rule, contradiction resolution, and Stage 4 stopping. Product decisions awaiting approval include skipping, timing, feedback, retake interval, use for course placement, and fairness criteria. Claims beyond a provisional CEFR-informed reading estimate require further review and calibration.

## Implementation inventory

- Added `backend/app/assessment/reading/` with the loader, contracts, scoring, routing, provider pipeline, duplicate checks, transactional stage service and operator command.
- Added migrations `backend/migrations/008_reading_modules.sql` and `backend/migrations/009_reading_assessment_config.sql`.
- Extended assessment `diagnostics.py`, `provider.py`, `repository.py`, `router.py`, `service.py` and `views.py` to integrate the reading version with the existing lifecycle.
- Added reading settings in `backend/app/config.py`, `.env.example` and `compose.yaml`. Added PyYAML as a runtime dependency in `backend/requirements.txt`.
- Added `frontend/components/profiles/ReadingModule.tsx` and updated `Diagnostics.tsx`, `ThreeSkill.tsx`, `copy.ts` and dashboard `workspace.css`.
- Added `backend/tests/test_reading_v2.py`, reusable fixtures in `backend/tests/reading_fixtures.py`, and `backend/tests/browser/reading.cjs`. Updated the browser runner, CI, shared test settings and the existing migration assertion to cover the added revision.
- The refinement adds feasible routing-path enumeration, confirmation and evidence-floor regressions, bank eligibility and exhaustion checks, and populated migration and deployment recovery tests.

## Verification

The verification environment used disposable PostgreSQL 16.8, Python 3.12, local eSpeak NG for listening fixtures, and Node.js 22 with Chromium, Puppeteer and axe. The verification commands ran without an OpenAI API key.

| Command | Result |
| --- | --- |
| `python -m app.migrate` | All nine revisions applied to a fresh database. Reapplying was idempotent. Tests also upgraded populated legacy and V2 schemas. |
| `python -m pytest -q --tb=short` | 260 passed, zero skipped, one Starlette test-client deprecation warning. |
| `python -m ruff check .` and `python -m mypy app` | Both passed. mypy checked 44 source files. |
| `npm ci`, `npm run lint`, `npm run typecheck` and `npm run build` | Lockfile install, ESLint, TypeScript, and production build passed. |
| `BROWSER_READING_V2=1 PYTHONPATH=. python tests/browser/run.py` | Reading modules, keyboard headings, resume, network retry, inconclusive reporting after skipped full modules, and axe passed. |
| `BROWSER_READING_V2=0 PYTHONPATH=. python tests/browser/run.py` | Both legacy Chromium journeys passed, including their axe checks. |
| `git diff --check` | Passed. |

Provider verification used offline fixtures and mocked requests.
