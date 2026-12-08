# S1.4–S1.6 repository diagnosis and implementation log

The checkout is an unborn `master` with untracked source and documentation. The revised product and delivery backlogs sit one directory above the checkout. The diagnostic-first backlog is in `First Sprint Docs`. The S1.1–S1.3 diagnosis, architecture, technical report and older reports describe the migration from the legacy authentication and profile schema. The running PostgreSQL 16.8 catalog had migrations 001–005, the legacy adoption marker, 13 current tables, one account and no profiles or attempts. Only read-only catalog and aggregate queries touched that instance. Implementation and migration tests use a separate PostgreSQL container on port 55432.

| Area | Intake status | Findings and work |
|---|---|---|
| Authentication and profiles | Implemented | Verified learner from opaque cookie, Origin and JSON checks on mutations, ownership joins, Psycopg pool, English/French preferences and independent Persian interface. Reuse unchanged. |
| Migrations | Implemented | Checksums, ordered versions, advisory locking and legacy schema fingerprint. Append new migrations. |
| Reading and writing | Implemented | `router` starts or resumes an owned attempt. `service.claim` locks, determines the next band, loads rubric and prior samples, and records a bounded operation lease. `provider.request` runs outside the transaction. Reading uses a stored four-choice key. Writing commits the exact reply before the provider call and requires every criterion and exact excerpts. `finish_item` saves evidence and advances or completes after five tasks. `repository.snapshot` projects public fields and failed operations. |
| Listening | Missing | The rubric exists. API skill, database state, audio storage, player and confidentiality projections need extension. |
| Overall diagnostic and history | Incomplete | Independent skill attempts have immutable evidence and resume/retry. A profile-scoped diagnostic must associate one attempt per skill and snapshot the versioned placement. |
| Roadmap and practice | Missing | Preferences are available through the existing profile service. Add versioned plans and separately stored practice. |
| Provider | Live unverified | API key and model were unset. Existing HTTP/Pydantic adapter and curriculum fixtures are available. |

Initial sandbox run before edits yielded 16 passes and 14 PostgreSQL skips. Local Node and browser binaries were present outside PATH. No OpenAI SDK or external storage service is required. Expanded baseline and final checks are recorded in the verification report.

## Implementation sequence

1. Extend diagnostic persistence, provider contracts and safe media delivery. Keep skill evidence and retries in the existing pipeline.
2. Add profile-scoped diagnostic snapshots and a conservative weakest-demonstrated-band placement policy.
3. Generate versioned evidence-led plans, preserve practice and require explicit acceptance of adjustments.
4. Exercise both languages end to end, update the schema diagrams and compile a separate technical report.

## Implementation log

| Stage | Delivered | Check |
|---|---|---|
| Intake | Read all three backlogs, reviewed earlier reports and traced existing routes, SQL, provider and browser runner. | 30 baseline tests passed on PostgreSQL 16.8. |
| S1.4 | Versioned listening rubric, independently reviewed task, WAV adapter, private storage, two-play policy, protected projection and bounded repair. | English and French speech fixture files decoded and played in Chromium. Backend tests exercised concurrent grants, missing audio and playback-error recovery. |
| S1.5 | Profile-scoped three-skill groups, immutable placement snapshots, conservative aggregation, archived or resumed attempts and explicit fresh starts. | Level fixtures cover A1–C2, unsupported skills and conflicting evidence. Prior skill and report data are preserved through upgrade and reassessment. |
| S1.6 | Evidence-led planning with explicit revision acceptance, daily practice, retained feedback and progress. | English and French plans differed by budget and purpose. Practice remained accessible after refresh and roadmap changes. |
| Documentation | Catalog-derived ER diagram and data dictionary, workflow sources and renders, technical report and actual dashboard screenshots. | All source diagrams rendered. The verification report records final tests, the live provider gap and PDF inspection. |
