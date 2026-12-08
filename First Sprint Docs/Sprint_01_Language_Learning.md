> Historical document. The December diagnostic-first backlog and current project README supersede this material.

01 / SPRINT CHARTER

## A foundation for learning

First one‐week sprint ∙ Learner onboarding + AI evidence prototype

5

48 h

working days

planned team effort

12 h

contingency reserve

## Sprint goal

Deliver an integrated development build in which a learner can verify an account, sign in, create or switch language‐specific profiles, save study preferences, and submit one writing diagnostic prototype that returns evidence‐linked AI feedback without awarding a CEFR level.

## Why this sprint comes first

The catalog defines a learner‐controlled, AI‐evaluated learning journey, not just a collection of exercises. The account and language profile are prerequisites for diagnostics, roadmaps, adap‐ tive coaching and personal progression. A narrow writing assessment tests the most important uncertainty early: whether the AI can return structured, evidence‐supported feedback that the backend can safely store and display.

A reproducible local or private development build, with persistent data, a working learner onboarding flow, a demonstrable writing evaluation prototype, automated checks and a documented route to the full four‐skill diagnostic. No course completion or accreditation is claimed.

## End‐of‐week increment

## Planning assumptions

- Two contributors (A and B), fiveworking days, six focused hours per person per day: 60 team hours. Plan 48 hours and leave 12 for integration, unexpected work and Scrum events.

- Greenfield project; no existing implementation, team skills, budget or deployment environ‐ ment were specified. Estimates are provisional, not measured velocity.

- Use a private development environment, a test email inbox and synthetic test responses. A real AI smoke test requires authorized provider credentials and budget.

## Priority boundaries

Must: usable account and profile foundation, persistence, safe AI evaluation path, basic acces‐ sibility and tests. Not this week: public launch, complete diagnostics, readiness, final exams, vocabulary system, streaming/live voice, class tools, rankings and reminders.

Basis: use‐case catalog dated 13 November 2026, pp. 1–7 and 22–23. This plan is a recommendation,

not a statement that any feature is already built.


## 02 / COMMITTED BACKLOG

## Six deliverable work packages

Hours are team effort; owners are proposed roles, not assigned individuals. Partial use cases are delib‐ erately bounded.

| ID Work package and scope | Lead / source Hours |   |
| --- | --- | --- |
| S1 Engineering foundation. Create frontend/backend skeleton, Post‐ | A + B | 7 |
| greSQL, first Alembic migration, environment template, local run | pp. 22–23 |   |
| instructions, health endpoint and CI checks. |   |   |
| S2 Learner authentication. Registration, one‐time expiring email ver‐ | B | 9 |
| ification (development inbox), sign in/out, protected route and | UC 01–02 |   |
| persistent account. Server‐side learner/tutor capability boundary; | (partial) |   |
| no tutor tools yet. |   |   |
| S3 Language profiles. Select both languages from all five catalog op‐ | A + B | 10 |
| tions, including identical pairs; create/switch profiles by learning | UC 03, 05 |   |
| language. Persist support language and keep each profile’s records | (partial) |   |
| isolated. |   |   |
| S4 Preferences and UI. Save interests, purpose, minutes, target skills | A | 5 |
| and correction preferences. Responsive onboarding, keyboard | UC 04, 07 |   |
| controls, Persian RTL interface‐shell proof with LTR study content. | (partial) |   |
| S5 Writing assessment prototype. One fixed English writing prompt | B + A | 10 |
| (Persian support pilot), draft rubric, submit and persist original re‐ | UC 09, 11–13 |   |
| sponse, call server‐side AI adapter, validate structured feedback | (partial) |   |
| with evidence, expose failure/retry state. No overall estimate or |   |   |
| placement. |   |   |
| S6 Integration and QA. Automated API and UI smoke checks, isola‐ | A + B | 7 |
| tion and progression‐negative tests, error handling, demo script, | pp. 2–3, UC |   |
| README, sprint review and handoff evidence. | 72 (founda‐ |   |
|   | tion) |   |
| Total |   | 48 |

## Scope cut line

If integration costs exceed the reserve, reduce S5 to a controlled provider fixture for the pi‐ lot pair, not the integrity of authentication, evidence validation or record isolation. The real‐ provider acceptance test then remains outstanding and the prototype must be labeled simu‐ lated. Full password recovery, session management, multilingual interface translation and full accessibility settings remain deferred.

Dependency chain: S1 enables S2 and S3; S2 protects profiles; S3 enables preferences and assessment ownership; S5 consumes the saved profile; S6 verifies the entire path.


## 03 / EXECUTION PLAN

## Five days, one usable increment

A: frontend / UX lead. B: backend / data / AI lead. Both contribute to integration, review and tests. Adjust after sprint planning.

| Day / ef‐ | Contributor A | Contributor B |
| --- | --- | --- |
| fort |   |   |
| D1 | Frontend scaffold; map onboarding | Backend scaffold, DB migration, CI/local |
| 10 h | screens; agree REST payloads; UI design | boot; define account model and begin au‐ |
| S1, S2 | tokens and test setup. | thentication. |
| D2 | Build sign‐up/sign‐in/verification screens | Implement verify/sign‐in/sign‐out, access |
| 10 h | and start language selection; connect au‐ | checks, dev inbox; begin language‐profile |
| S2, S3 | thenticated API client. | API and constraints. |
| D3 | Complete profile selection/switching, | Finish profile/preferences persistence and |
| 10 h | preference form, keyboard and RTL shell | validation; test ownership, language pairs |
| S3, S4 | checks. | and isolation. |
| D4 | Finish preferences; build writing task, sub‐ | Define prototype rubric and response |
| 10 h | mission and feedback views; display error | schema; implement provider adapter, eval‐ |
| S4, S5 | and retry states. | uation storage, evidence checks and retry |
|   |   | behavior. |
| D5 | Integrate UI; run demo and accessibility | Complete AI smoke test if credentials ex‐ |
| 8 h | smoke checks; report findings and update | ist; integration, security and progression‐ |
| S5, S6 | README. | negative tests; document limitations. |

## Daily checkpoints

D1 Both apps boot; DB migration and CI run.

D2 Verified learner signs in and protected route rejects anonymous access.

D3 Preferences and distinct profiles survive reload and sign‐in.

D4Writing response is saved; structured feedback or a truthful failure is displayed.

D5 Integrated demonstration and acceptance checklist are ready for review.

## Sprint rhythm

Day 1: agree goal, scope and acceptance criteria. Each day: short coordination meeting, iden‐ tify blockers and update the sprint backlog. Day 5: demonstrate the increment, review evi‐ dence against the goal, then retrospect and select one process improvement. Keep meetings and unplanned integration within the 12‐hour reserve.


04 / TECHNICAL BLUEPRINT

## Build the smallest complete path

Aligned with the modular monolith and technology choices on catalog pp. 22–23. Names below are proposed implementation contracts.

Onboarding, profile selector, writing task, feedback

Auth ∙ Profiles ∙ Assessment prototype

↓

AI provider adapter

PostgreSQL

OpenAI text API

SQLAlchemy + Alembic

Validated structured output

Durable records

## Next.js / React / TypeScript

## FastAPI / Pydantic — REST API ↓

↓

## Minimum data model

| Record | Minimum persisted fields and constraints |
| --- | --- |
| Account / session User ID, unique email, credential hash, verification state, role/capabilities, |   |
|   | session or token metadata. Use established auth primitives. |
| Language profile | Owner ID, learning language, support language, preferences; unique owner + |
|   | learning language. No default completed level. |
| Assessment attempt Profile ID, task and rubric versions, original response, skill=writing, status, |   |
|   | creation time; prototype type. |
| Evaluation | Attempt ID, criterion feedback, quoted evidence, limitations, model identifier, evaluation time and result status; preserve previous results on retry. |

## Proposed REST surface

POST /auth/register, /auth/verify, /auth/login, /auth/logout GET/POST /profiles; PATCH /profiles/{id} POST /profiles/{id}/writing-attempts; GET /writing-attempts/{id}; POST /writing-attempts/{id}/retry; GET /health

## Evaluation and trust constraints

The server owns authorization, rubric selection and storage. Use a draft writing rubric (gram‐ mar, vocabulary, clarity and task completion); require criterion‐level feedback, exact evidence excerpts where claimed, and explicit uncertainty. Reject malformed results or unsupported ex‐ cerpts. Missing evidence means not assessed, not zero or a fabricated result. No placement, readiness or completed‐level write path exists in this prototype. Schema validation is not proof of pedagogical correctness.


## 05 / QUALITY GATES

## Acceptance and demonstration

Every committed package needs evidence. Record pass, fail or blocked at review; do not treat a partial use case as fully delivered.

| Test Observable acceptance criterion | Evidence |
| --- | --- |
| T1 Clean checkout starts the two apps and database using documented | S1: run log, CI |
| commands; migrations apply and CI passes. | result |
| T2 Unverified account cannot enter protected learner flow. Verification | S2: auth/API |
| token expires and cannot be reused. Sign‐in/out works; anonymous or | tests |
| wrong‐role access is rejected. |   |
| T3 All 25 support/learning pairs pass server validation; invalid languages | S3: parameter‐ |
| are rejected. Create two profiles, save distinct data, switch and reload. | ized and isolation |
| Account B cannot read or alter account A’s profile or attempt. | tests |
| T4 All five preference fields persist; form is usable by keyboard and on nar‐ | S4: UI checks |
| row viewport. Persian shell is RTL and English study content stays LTR. |   |
| T5 Save a writing response before evaluation. Valid fixture returns criterion | S5: fixture tests; |
| feedback with matching evidence and limitations; malformed output, | live smoke test if |
| timeout and missing evidence are handled. Retrying preserves original | authorized |
| response and evaluation history. |   |
| T6 No writing prototype, client request, role or AI response can grant | S5/S6: negative |
| a completed level or establish final readiness. Show other skills as | tests |
| unassessed; no overall CEFR estimate. |   |

## Review demo (suggested 6–8 minutes)

- 1. Register in the test inbox, verify, sign in, and create Persian‐support / English‐learning and English‐support / German‐learning profiles.

- 2. Save different preferences for each, switch and refresh to demonstrate data isolation. Also demonstrate an identical language pair.

- 3. In the English profile, submit “She go to school yesterday.” Display rubric‐linked feedback, the exact quoted evidence and the unassessed skills. Trigger a simulated provider failure and retry.

- 4. Show sign‐out, rejected unauthorized access, the CI report and the unchanged progression record. Explain what remains prototype‐only.

## Definition of done

Reviewed, merged, documented and reproducible; applicable acceptance tests pass; secrets excluded from source and logs; safe validation and access checks in place; no known critical defects; limitations and deferred work recorded. No real provider claim without a successful live check. Unmet criteria are carried forward explicitly, not marked done.


06 / ROADMAP CONTEXT

## What the full catalog implies

All nine use‐case groups reviewed, including UC 73 on p. 13. This mapping is a scope decision, not a delivery promise.

| Catalog group / pages UC 01–08 / 4–5 | Sprint 01 disposition and rationale Implement learner onboarding, profiles and preferences in slices. Defer full tutor registration, context sharing, export/deletion, session recovery and complete accessibility. No optional personal context collected. Prototype writing evidence only. Next: reading, listening, speaking, durable resume, estimates, reassessments and personalized roadmap. Defer readiness, fresh exams, passing, retakes and review. Preserve sepa‐ rate diagnostic, active and completed records; no progression from a diag‐ nostic alone. Defer continuous coaching, time adjustment, challenges and review mode until profile and diagnostic evidence exist. |
| --- | --- |
| UC 09–16 / 6–7 |   |
| UC 17–24 / 8–9 |   |
| UC 25–32 / 10–11 |   |
| UC 33–40, 73 / 12–13 Defer decks, multiple meanings/examples, spaced repetition, related | words, quizzes and offline sync. Defer live speaking and full writing revision practice; reuse assessment adapter and evidence approach later. Defer class participation, invitations, rankings and feedback. Class results remain class‐local. Defer tutor content, provenance, assignments and dashboards. Tutor judg‐ ments cannot award app‐wide progression. Lay groundwork for evaluation history and technical failure logging; defer progress dashboards, XP, reminders, reports and admin tools. |
| UC 41–48 / 14–15 |   |
| UC 49–56 / 16–17 |   |
| UC 57–64 / 18–19 |   |
| UC 65–72 / 20–21 |   |

## Risks and next decisions

AI reliability: use explicit draft rubric and test cases; calibrate later. Auth and privacy: test ownership and token behavior; agree retention/export/deletion before real user rollout. Capacity and integra‐ tion: agree contracts early, review daily, retain reserve. External dependency: confirm email/provider credentials and budget on Day 1; use fixtures if unavailable.

## Recommended next increment

Sprint 02 candidate: finish account recovery gaps and expand to a four‐skill diagnostic slice with saved attempts and cautious CEFR estimates, subject to rubric review. Then roadmap and adaptive prac‐ tice, followed by full readiness/finals and optional class workflows. Defer SSE, S3, pgvector, WebRTC, Celery/Redis, PWA offline until their dependent features need them; retain REST and direct Python module calls now, not gRPC. Source: Language Learning Product, use‐case catalog, 13 Nov 2026, pp. 1–23. Sizing, roles, contracts and sequencing are proposals. No external sources.
