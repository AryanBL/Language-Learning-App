# Writing Diagnostics V2

Writing V2 is a feature-flagged pilot for English and French written production and interaction. It uses [Writing Diagnostic 1.0.0](../backend/app/skills/writing-diagnostic/SKILL.md) as the educational specification. A supported result is a provisional learning estimate. Below-A1 and inconclusive outcomes carry no A1–C2 label. The pilot offers no official IELTS score, exam equivalence, or certification.

## Data flow

The [writing package](../backend/app/assessment/writing) runs independently of the legacy diagnostic paths.

| Component | Responsibility |
| --- | --- |
| `skill.py`, `ai.py` | Load packaged resources with safe local paths, parse unique YAML and JSON keys, resolve offline Draft 2020-12 contracts, and select operation-specific resources. Reuse the app's OpenAI transport with versioned prompts and strict provider schemas. |
| `validation.py`, `bank.py` | Validate public/private correspondence, accept only independently reviewed revisions, and deliver eligible tasks under transactional exposure checks. |
| `repository.py`, `service.py` | Own attempt identity, drafts, submissions, delivery, persisted evaluation jobs and worker leases. |
| `evaluation.py`, `policy.py` | Verify literal text anchors, run the blind second rating when required, reconcile material disputes, and deterministically route and classify from accepted evidence. |
| `report.py`, `views.py`, `router.py` | Produce an immutable internal summary and a learner-safe report, and expose typed owner-scoped projections. |

### Pinned configuration

An attempt stores one JSON snapshot at creation. It records SHA-256 hashes of the packaged skill resources, the blueprint IDs and versions, the resource manifest, taxonomy, analytic rubric, competency and evidence versions, evaluation and contract versions, runtime and generation/routing/classification policy versions, a runtime content hash, and operation-specific model identifiers and limits. PostgreSQL prevents snapshot updates. Each bank delivery and scoring job resolves the snapshot before making a decision. A report remains readable after its historical implementation has become unavailable.

The loader caches validated bundles per process. Generation, review, and refinement use the selected blueprint, eligible family and competency slice. The two ratings use the approved task and opportunity map, original text, language guide, rubric and applicable competency entries. Adjudication receives both ratings with the specific disputed scopes. Report feedback gets a scoped set of approved learner excerpts and an outcome description with level fields omitted. Each provider operation records the selected resource paths and hashes, rendered request hash, actual provider model, latency, retries and available usage. Logs carry operation identifiers or error classes without learner text.

Deploy packaged resources as immutable releases. Compatible historical resources can be placed at `backend/app/skills/writing-diagnostic-releases/<bundle_hash>/` when the deployed reader recognizes their versions and runtime hash. If the runtime hash changed as well, retain and use the exact previous compatible deployment to finish those in-progress attempts. An incompatible or missing release exposes a recoverable configuration error. Operators can run `check --attempt …` to identify the required release. Learners can read their saved work and archive an unrecoverable attempt, then start a fresh one if the flag is enabled. Combined learners use the group archive action. Original submissions and completed reports remain intact. Immutable configuration makes the procedure interpretable, but provider aliases, model revisions and probabilistic outputs can still vary. Legacy assessments retain their existing records and provenance.

### Bank and exposure

An authorized operator chooses a language, blueprint, family and topic hint. The workflow allows up to two generated candidates and two revisions per candidate. Independent review receives the public prompt and trusted design obligations. A blocking finding rejects the candidate. A repairable finding triggers a bounded refinement and fresh independent review. The backend checks identity, required moves, opportunities, length guidance, findings and revision lineage before approval. Review determines educational suitability. Literal checks cannot independently establish task equivalence or fairness.

A bank row stores its exact public and private task, review, revision lineage, topic and family, provider provenance, fingerprint, compatible bundle and lifecycle state. An assignment is a frozen copy of that revision and the exposure event. A profile lock serializes deliveries across standalone and combined attempts. Selection avoids exposed lineages and exact normalized repeats for each profile and learning language. It prefers complementary modes and source demand, then task and topic variety. Skipped and abandoned deliveries count. Retiring or invalidating a revision blocks future assignments and preserves prior assignments and completed evidence.

Fingerprinting normalizes NFC, case and whitespace in ordered scenario, moves and source text. It can miss semantic paraphrases, rearrangements and changed topic details. Task family and operator-supplied topic tags support selection, with no semantic similarity service or calibrated duplicate threshold.

### Drafts, submissions and rating

Each assigned task has an optimistic server-side draft revision. Saves with outdated revisions receive a conflict and the client offers a comparison. The submission transaction records the exact original text or a separate skip event, plus a durable job. It accepts a replay of the same submitted content and rejects a conflicting replacement. Immutable originals preserve whitespace, paragraphs, accents and Unicode. Blank originals submitted through the API and skips produce no proficiency evidence. The editor uses a separate advisory word count and disables supported spelling/autocorrection controls.

The job worker claims a lease, releases database connections before external work and commits validated rating stages separately. A restarted worker can recover an expired claim and reuse accepted stages. The pilot permits three job claims, including interrupted claims, and one immediate retry per eligible failed provider stage. Rate limits and unavailable credentials surface as operational failures. A submission never needs to be retyped for retry. A missing bank task can be retried after inventory is restored or the learner can finish with the evidence collected. An early finish produces a deterministic report without a feedback call.

The four qualitative dimensions are task and communication, coherence and cohesion, lexical resource, and grammar. Thirteen competency records distinguish observed strengths, shortfalls, insufficient samples and opportunities that never arose. Orthography is included as instructional evidence. Exact, case-sensitive excerpts resolve to half-open Unicode code point offsets in the original response. The backend checks span and requirement references, competency ownership, task opportunity, evidence status and recurrence separately from JSON shape. The app preserves accepted and disputed ratings, source operation, competency record and evidence provenance by attempt. Joining through the attempt gives longitudinal memory isolated by profile and learning language. Prior levels, weaknesses and learner history are absent from blind rating requests.

Stateless AI requests treat all task, sample and rating text as data. The provider has no tools and the backend validates all returned contracts, identities and anchors. Public views expose neither raw rating payloads nor private prompts. Accessible fictional scenarios and minimal necessary text reduce privacy exposure. Like the current application, profile archival is a soft archive with normal access controls. This migration adds no hard deletion or automated retention schedule. Learner text resides in PostgreSQL and can be sent to a configured provider for evaluation. The OpenAI request disables API storage. Provider-specific retention terms remain part of rollout review.

### Pilot routing and outcomes

The budget is one A2-centered routing-only screen and up to three further assignments, including skips. The target, complementary confirmation and optional focused follow-up rely on independently accepted material. A supported band needs two distinct level-bearing samples in both interaction and production, sufficient combined evidence across all four analytic dimensions, and coverage of the band’s mandatory competencies. A1 confirmation also requires supported discourse evidence from W04, W05 or W06. Source-mediated evidence needs a source-light complement. Both samples must corroborate task fulfillment and communicative effectiveness. Strong evidence with missing coverage triggers another opportunity at the same band. Missing coverage, unavailable tasks and the assignment cap can leave an inconclusive result.

The screen can route to A1, A2, B1 or B2. When a strong sample carries higher-level anchored cues across at least three dimensions, the early target may request a higher-band probe while two task slots remain. Individual cues beyond a reviewed ceiling influence probing only. C2 needs its own complementary confirmation. Same-scope strong versus weak evidence at comparable or cross-band demand holds progression. The current policy allows two positive samples in different modes to resolve one isolated negative at the comparable demand. Unresolved rating disputes are kept separate from cross-task contradictions and can withhold placement.

A blind second rating runs on high uncertainty, flagged borderline or authenticity concerns, contradictory evidence, advanced band decisions, weak A1 and a stable approximately 5% quality sample. Material disagreements preserve both ratings and get scope-specific adjudication with verified evidence. Unresolved adjudication can direct further evidence collection but remains recorded as conflicting. A below-A1 outcome needs two interpretable original A1 samples in distinct modes, independent agreement on anchored fragments and repeated communicative shortfall, with task misunderstandings and unsuitable samples excluded. The flag and qualitative thresholds require empirical calibration. No fixed probability or numeric score is shown.

## Data migration and API

[008_writing_diagnostics_v2.sql](../backend/migrations/008_writing_diagnostics_v2.sql) adds the attempts, bank, assignments/exposure, drafts, submissions, jobs, ratings, accepted sample decisions, competency evidence and reports tables. Composite ownership and lineage foreign keys, unique active standalone attempts, unique per-attempt assignments and submissions, exposure indexes, lease checks and immutable evidence/report triggers enforce the main lifecycle invariants. Legacy tables, earlier migration files and stored reports are kept intact. The browser continues to use the previous reading and listening engines, and a combined diagnostic always marks speaking unassessed.

The flag controls new attempts. In-progress combined groups use the writing engine selected at creation. Existing standalone legacy writing can resume when the flag is enabled, and existing Writing V2 can be read or recovered when the flag is disabled. Supported Writing V2 can contribute to the existing weakest-supported-skill placement and roadmap source. Below-A1, inconclusive, conflicted, failed and unfinished writing are distinct from supported evidence. Detailed combined feedback becomes available when the group closes.

| Method and route | Public behavior |
| --- | --- |
| GET `/api/profiles/{profile}/writing-v2` | Feature availability and standalone writing history |
| POST `/api/profiles/{profile}/writing-v2` | Start or resume using `request_id` |
| GET `/api/writing-v2/{attempt}` | Current task, draft, submitted text, review phase or approved report |
| POST `/api/writing-v2/{attempt}/next` | Deliver the backend-selected task |
| PUT `/api/writing-v2/{attempt}/tasks/{task}/draft` | Save `original` at the supplied `revision` |
| POST `/api/writing-v2/{attempt}/tasks/{task}/submit` | Record `request_id`, `revision`, `original` and `skipped` |
| POST `/api/writing-v2/{attempt}/retry` | Requeue a recoverable rating job |
| POST `/api/writing-v2/{attempt}/finish` | Close with the evidence collected |
| POST `/api/writing-v2/{attempt}/archive` | Archive an unfinished standalone attempt with its saved work |

The combined API continues to use `/api/profiles/{profile}/diagnostics` and `/api/diagnostics/{diagnostic}`. An additive `writing_v2` discriminator identifies a Writing V2 step.

## Learner interface and skills

The standalone entry is under **Individual skill diagnostics**. The combined entry uses the existing skill stepper. The introduction explains adaptive effort, draft recovery and AI-assisted feedback. The editor keeps instructions within reach, with a collapsible prompt on a narrow screen. Plain text, advisory length, visible save status, immutable submission confirmation, review status, retry and report reading all use the existing dashboard tokens. Task count shows completed activity without predicting a fixed total.

- `ui-ux-pro-max` used `scripts/search.py --design-system` and targeted form status, visible focus and Next.js searches. Its functional layout guidance informed the instruction/editor split, visible labels, touch targets, inline recovery and one primary decision per stage. The project keeps its Geist/Vazirmatn typography and existing color tokens.
- `rtl-design` used `scripts/detect.py`, `references/web.md` and the installed skill’s direction rules. Persian chrome inherits RTL direction and Persian numbers. The English/French task, editor and excerpts carry their own language and explicit LTR direction. CSS uses logical properties, while CEFR labels and ranges use bidi isolation.
- `impeccable` was installed, but its `scripts/impeccable context` command could not bootstrap the engine in this environment. The local Operate, new-work, craft-floor, polish and critique guides informed the hierarchy, use of the incumbent visual system, lower visual emphasis on secondary actions and manual browser critique. The browser runner captured the rendered states.

The accessibility target is WCAG 2.2 AA. Current checks exercise visible focus, native dialog interaction, keyboard navigation, async status, mixed direction, overflow and axe rules. Screen-reader and assistive-technology coverage remains a pilot validation task.

## Local operation and verification

Run the backend commands from `backend`. Keep the flag off on ordinary deployments until reviewed inventory and model configuration are ready.

```bash
python -m pip install -r requirements-dev.txt
python -m app.migrate
export APP_ENVIRONMENT=development AI_PROVIDER=fixture WRITING_DIAGNOSTIC_V2_ENABLED=true
python -m app.assessment.writing seed
python -m app.assessment.writing inventory
python -m app.assessment.writing check
python -m uvicorn app.main:app --reload
```

With Compose, set the same flags in the local `.env`, recreate the API with `docker compose up -d --build api`, and seed using `docker compose exec api python -m app.assessment.writing seed`. Set `WRITING_DIAGNOSTIC_V2_ENABLED=false` and restart or recreate the API to stop new V2 enrollment. Keep migration 008 and its data when disabling the feature. Run the frontend from `frontend` with `npm run dev -- -H 127.0.0.1` and use the mail inbox and login described in the [README](../README.md).

```bash
# backend, using a disposable PostgreSQL schema-capable database URL
ruff check .
mypy app
pytest -q
python -m unittest discover -s app/skills/writing-diagnostic/tests -v

# frontend
npm run lint
npm run typecheck
npm run build
```

Set `PROFILE_TEST_DATABASE_URL`, `CHROMIUM`, `PUPPETEER_MODULE` and `AXE_SCRIPT` as described in the README, then run `PYTHONPATH=. python tests/browser/run.py` from `backend`. The runner launches a legacy journey on a flag-off database and a separate Writing V2 journey on a flag-on database. Use `BROWSER_ASSETS` to retain screenshots. For Writing V2 only, add `BROWSER_WORKFLOWS=writing_v2.cjs BROWSER_WRITING_V2=1`. The fixtures are synthetic and use no model credentials.

Operators can run `python -m app.assessment.writing failures`, `check --attempt "$ATTEMPT_ID"`, `retire "$REVISION_ID"` or `invalidate "$REVISION_ID"`. Before live use, verify reviewed inventory in each language across blueprints, complementary modes and replacement forms. No live calls are required for migration, fixture commands or CI.

For a **later authorized live smoke test**, configure `AI_PROVIDER=openai`, `OPENAI_MODEL` and a server-only `OPENAI_API_KEY`. Optional `WRITING_V2_REVIEW_MODEL` and `WRITING_V2_SECOND_MODEL` select independently configured reviewer and second-rater models. Generate one approved revision per required test blueprint and family. For example:

```bash
python -m app.assessment.writing generate --allow-live --language en \
  --blueprint screening --family functional_message --topic 'shared workshop'
python -m app.assessment.writing inventory
```

Repeat for French and the required complementary follow-ups. Enable the flag in the authorized test environment and submit consented or synthetic writing through the dashboard. Inspect the final report and nonsensitive operation metadata, including interruptions, rate limits, retries, actual model identifiers and cost. Live task review and rating still need this verification.

## Calibration and future integration

The [skill calibration plan](../backend/app/skills/writing-diagnostic/references/calibration.md) governs educational validation. Synthetic development fixtures test software behavior. Teacher-reviewed exemplars can train and align raters. Only representative, consented learner samples and independently collected human ratings constitute empirical evidence.

Recruit qualified English and French raters. Double-rate a stratified sample blind to model outputs and learner history. Measure human–human and AI–human agreement by band and dimension, exact and adjacent band accuracy, disagreement patterns, and the share of inconclusive results. Evaluate task difficulty and comparability with linked or counterbalanced forms, and check test–retest behavior, subgroup fairness, accommodations, fatigue, completion rates, latency and cost. Hold out learners and task lineages during calibration. Report sample sizes and uncertainty in all comparisons. The task budget, coverage rules, second-rating rate, higher-band probes and conflict resolution are provisional. Software correctness and model agreement alone establish no psychometric validity.

When integrating a separate Reading V2 branch, check both branches’ migration prefixes before combining them. This migrator rejects duplicate numbers and changed applied files. Preserve every deployed migration and its checksum. Resolve numbering before either migration ships together, or reconcile divergent deployed histories through a separately tested forward upgrade. Reconcile combined step discrimination and placement after both skill-specific APIs are present. Snapshot and manifest mechanics, operation records, exposure and bank primitives may be candidates for later consolidation. Review writing-specific evidence, open text, assessor blinding, adjudication and task effort before sharing any educational policy with reading.
