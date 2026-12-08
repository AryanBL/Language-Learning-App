# Sprint 01 — Diagnostic-first release

## Sprint 01 — Diagnostic-first release
07–20 December 2026  |  Revised two-week sprint


### Sprint goal
Deliver an independent AI language-learning application increment with reading, writing and listening diagnostics in English and French; provisional CEFR placement, a personal roadmap, targeted practice, and polished onboarding/dashboard.

**10 working days  /  96 planned team-hours  /  24 h reserve**
Target a usable private release and Sprint Review on Friday, 18 December. The sprint formally ends on Sunday, 20 December. No work is presumed on 19–20 December.

### Planning assumptions
The prior plan assumed two developers with six focused hours each per working day. Ten nominal weekdays = 120 team-hours. Confirm actual availability at planning. Coding agents can help, but do not replace testing or rubric review.

### Starting point
Treat S1–S4 from the prior one-week plan as reusable only if verified in the repository. No repository has been inspected for this plan. Re-estimate if foundations are missing or conversion from ORM exceeds the existing budget.

**Definition of done**
Reviewed code; safe migrations; tests and CI executed; verified usable UX; evidence and privacy rules respected; actual outcomes documented; unresolved items carried forward explicitly. Update README, API contracts, Mermaid ER diagram and implementation notes. No claim of production readiness or accreditation.

Source: Three-Sprint Delivery Backlog (07 December 2026), pp. 1–6 and 11; Revised Product Backlog & Use Cases. Scope and estimates retained.

## Revised scope & release logic
The revised catalog governs product requirements; this plan sequences delivery.


### Language rules
Persian (fa) is the first language and may be used for interface localization only. English (en) and French (fr) are the only learning and support languages: four valid pairs, including identical pairs. Interface locale is independent; retain Persian RTL and English/French LTR where supported. Enforce separate UI/server allowlists. Preserve unsupported legacy records read-only or migrate with explicit user approval; never silently delete or relabel learning history.

### What “verified CEFR level” means
A user should not choose their own verified CEFR level. The application assesses evidence against versioned CEFR-aligned criteria, records per-skill estimates, and uses an explicit aggregation/placement rule. A learner with insufficient evidence receives a pending or provisional result, not a fabricated grade. Product placement is an internal estimate, not an externally accredited certificate.

**Speaking is deferred, not removed**
In Sprint 01, speaking is Not assessed. Show assessed reading, writing and listening levels and a clearly labeled provisional placement. Sprint 02 completes the diagnostic with real recorded speech and produces a four-skill estimate when sufficient evidence exists. No readiness for a final or course completion is granted by a diagnostic alone.

### Keep the original learning model
Preserve all retained account, privacy, language profile, diagnostic, roadmap, adaptive practice, vocabulary, speaking, writing, review, progression, progress and service-support requirements. The new catalog preserves original use-case IDs. Individual learner-written answers, personal decks, and explicitly shared context remain useful learning inputs; learning materials are AI-generated.

### Release discipline
A sprint delivers a usable increment, not a declaration that all mapped use cases are fully implemented. Features beyond the core and incomplete scope remain visible in the product backlog. Use a private test deployment until privacy, security, rubric and reliability gates are satisfied.

## Diagnostic foundation
07–20 Dec 2026  |  Target: private usable release by 18 Dec  |  96 planned team-hours


### S1.1 — Foundation & regression (12 h)
Audit the existing foundation, auth and profiles. Reuse Next.js/React/TypeScript, FastAPI/Pydantic, PostgreSQL, CI and configuration. Replace ORM access with Psycopg 3, parameterized SQL and versioned SQL migrations. Preserve accounts, preferences, data and RTL; verify legacy schema upgrade before removing dependencies.

Acceptance: Clean install and safe upgrade pass; no ORM runtime; existing auth tests pass; all four pairs validate, Persian is rejected for support/learning, and profile isolation holds.

### S1.2 — Assessment domain & rubric (14 h)
Define A1–C2 level descriptors and reading/writing/listening rubric versions for both target languages; include below-A1/insufficient evidence state. Define SQL tables and Pydantic schemas for attempts, items, responses, evaluations and skill results, with ownership, statuses, rubric/model versions and audit metadata.

Acceptance: Fresh and upgrade SQL migrations pass; criteria and score meanings are explicit; no missing-skill or unvalidated evidence can become a result.

### S1.3 — Adaptive reading and writing (16 h)
Generate or select validated diagnostic tasks at appropriate difficulty, with bounded branching based on evidence. Score objective items on the backend; evaluate writing using structured AI outputs with exact supporting excerpts. Persist tasks/answers before evaluation; enforce limits and retry behavior. Provide a basic test UI for starting attempts, reading/writing and showing saved responses or errors.

Acceptance: Basic browser flow finishes reading/writing in both languages; known-answer and level fixtures pass; malformed output, timeouts and duplicates never fabricate scores.

### S1.4 — Listening diagnostic (12 h)
Produce or select AI-generated audio and comprehension questions for each target language. Store asset reference, correct answers, task conditions and response evidence; allow permitted replay, handle loading failures, prevent transcript disclosure during scored assessment.

Acceptance: Playback and scoring work for each target language; unavailable audio is marked incomplete; answer keys stay server-side; missing audio never produces a listening result.

**Core use cases**
UC 01–05, 07, 09–13, 16, 65, 72 (selected slices). S1.1 replaces reimplementation of the old foundation where it is already working.

## Placement, roadmap & experience
The first increment must be an actual learning flow, not only a writing prototype.


### S1.5 — CEFR result & safe reassessment (10 h)
Aggregate the three assessed skills using a versioned, explicit policy rather than an arbitrary numeric average. Show per-skill estimates, evidence, uncertainty, strengths, weaknesses and provisional placement; persist attempts and allow resume/retry and a fresh diagnostic.

Acceptance: A1–C2 results are evidence-based and reproducible; an incomplete attempt cannot claim verified overall proficiency; old results remain available and no course-completion record is written.

### S1.6 — Personalized roadmap & practice (12 h)
Use the current profile, diagnostic gaps, time budget, interests and target skills to generate a versioned roadmap with milestones and suggested next activities. Deliver one small daily practice flow (reading, listening, writing or quiz) and immediate feedback; mark speaking milestones pending.

Acceptance: Two different learner profiles get different plans; the learner can revisit the plan and complete an activity; progress is saved; repeat diagnostics can suggest adjustments without silently changing completed levels.

### S1.7 — Polished UI & animations (12 h)
Build or refine onboarding, diagnostic stepper, audio controls, writing editor, result cards, roadmap timeline and dashboard. Apply a consistent navy/indigo/teal design system, tasteful transitions, progress animation, loading/empty/error states, responsive layouts and Persian RTL.

Acceptance: The complete journey is coherent at desktop and mobile widths; keyboard and reduced-motion behavior work; screenshots or browser tests demonstrate real UI states.

### S1.8 — Quality & release (8 h)
Run end-to-end flows in all target languages, privacy/ownership and failure tests, rubric spot checks, migrations, CI/build, provider smoke test and cost/latency checks. Document environment, architecture, schema/ER diagram, endpoints and limitations.

Acceptance: Private demo passes the release checklist on p. 6; real provider is verified or release is explicitly blocked, not replaced by a claimed live mock.

**Scope cut line**
96 h planned + 24 h nominal reserve. Protect assessment validity, both target languages, roadmap, ownership and accessible core UI. Reduce optional animation complexity, exercise variety and dashboard extras first. If provider or rubric validation is blocked, report the failed gate and do not claim CEFR verification.

## Ten working days
Proposed day-by-day plan  |  A: frontend/UX lead  ·  B: backend/data/AI lead


### 07 Dec | D1 — Inspect and align
Both: baseline tests, account/profile and ORM inventory, language rules, acceptance criteria, AI/audio access and budget. B: schema and rubric contracts; A: diagnostic flow and design tokens.

### 08 Dec | D2 — Data and task engine
B: SQL migrations, attempt lifecycle, provider adapter, evidence schemas. A: onboarding/profile updates and diagnostic entry.

### 09–10 Dec | D3–4 — Reading and writing
B: validated item generation, objective scoring, writing rubric and persistence. A: stepper, task rendering, response autosave and error states.

### 11 Dec | D5 — First vertical slice
Both: complete a real reading/writing flow, verify saved attempts and all language configurations. Fix integration before audio expansion.

### 14–15 Dec | D6–7 — Listening and placement
B: audio tasks, evidence checks, aggregation and resume. A: playback, result screen, provisional indicators, accessibility and RTL.

### 16 Dec | D8 — Roadmap and practice
B: roadmap generation and versioning, targeted activity feedback. A: roadmap timeline, activity cards and dashboard progress.

### 17 Dec | D9 — Polish and regression
Both: all-language end-to-end paths, cross-account isolation, provider errors, migrations, CI and visual polish. Update documentation.

### 18 Dec | D10 — Review and release
Both: acceptance gates, demo, bug fixes, private deployment, retrospective and remaining backlog. No work is presumed on 19–20 Dec.

## Release acceptance & demo
A usable diagnostic and learning increment is the required outcome.


### A1 | Authentication & profile
Verified account signs in; four pairs succeed and Persian is rejected for support/learning. Cross-account profile, audio, attempt and roadmap access fails. Existing data survives SQL migrations; no ORM runtime.

### A2 | Three-skill diagnostics
For each target language, complete reading, writing and listening with saved answers, skill-specific evidence, versioned rubrics, validated outputs and resume after interruption. Speaking is visibly unassessed.

### A3 | CEFR integrity
Test fixtures cover each A1–C2 band, insufficient evidence and missing skills. No self-assigned level, fabricated result, unsupported evidence, automatic promotion or completed-level write. Calibrate/spot-check tasks and outputs; document limitations.

### A4 | Roadmap & practice
Two contrasting results and preferences yield distinct milestones, study schedules and next activities. Learners can complete and revisit a practice activity, view stored progress and request reassessment without losing earlier attempts.

### A5 | UI & accessibility
Real browser demo shows responsive onboarding, animated diagnostic progress, results and roadmap, Persian RTL interface with English/French LTR content, keyboard navigation, focus, reduced-motion alternative, error and empty states.

### A6 | Operational reliability
Run migrations, build, CI and automated tests. Real AI and listening audio smoke checks use authorized credentials. Record model/rubric versions, latency, failures, retries and cost; redact secrets and private learner data.

**Review demonstration (8–12 minutes)**
Sign in using the Persian interface with English support and French learning. Finish reading, writing and listening; view evidence, provisional CEFR result and pending speaking. Open the roadmap and finish a targeted activity. Switch to an English profile and show isolated data. Reopen an interrupted diagnostic; demonstrate a provider failure and successful retry. Show CI and known limitations.
