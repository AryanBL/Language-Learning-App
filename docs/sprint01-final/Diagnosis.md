# Sprint 01 repository diagnosis

Baseline at commit `8995a4b`. The working tree was clean. Scope was checked against the revised product and three-sprint backlogs in the parent directory and the diagnostic-first backlog in First Sprint Docs. The earlier reports served as historical context.

| Component | Current state | Identified problem | Required action | Priority |
|---|---|---|---|---|
| Authentication | Argon2id, token digests, verified sessions and exact-origin writes | Registration exposes a local inbox instruction in the product. Verification drops the fragment before a transient failure can be retried. Password entry has no visibility control. | Improve authentication and recovery states. Verify session expiration, logout, CSRF and cross-account isolation. | High |
| Database | Seven SQL migrations and Psycopg pooling | PostgreSQL was unavailable in the initial sandbox. Existing migration tests skipped. | Start a separate disposable cluster. Test fresh, legacy, populated upgrade and replay paths against it. | High |
| Assessment | Adaptive skills, immutable answers, versioned rubrics and grouped results | Public snapshots expose verdicts and feedback before the scored assessment closes. The UI shows withheld placement while assessment is underway. | Keep feedback and outcome evidence private until review. Distinguish progress from final placement. | High |
| Listening | Private media, two grants per recording and bounded replacement | Display has no elapsed or total time. A stale decode error can leave the player referencing a bad blob. | Improve media states and recovery while retaining server-enforced plays. | High |
| Roadmap and practice | Versioned plans, evidence references, daily activities, saved submissions | Daily activity and milestones are visually buried. A new task or feedback can appear off-screen. | Make current priorities, completed activity and history visible. Keep generated text in its declared language. | High |
| Workspace navigation | One protected dashboard, profile switching and sign-out | One long page gives diagnostic, plan, profile and preferences equal weight. Historical skill workflows have little context. | Add navigable learner sections, put the next action first and preserve route refresh and profile isolation. | High |
| Onboarding and localization | English/Persian UI and English/French practice | All setup controls appear together. The public header repeats account creation inside the signed-in workspace. | Stage language choices and goals. Keep language roles independent. Improve mixed direction labels. | High |
| Browser and accessibility | Existing Puppeteer fixture flows | Full browser registration, keyboard access, motion preferences and width checks need direct assertions. | Extend Chromium coverage and capture real product states. | High |
| AI and audio provider | Fixture mode and server-only real adapters | The live text model and key are unset. Historical live checks remain open. | Verify failure recovery with fixtures and keep live/cost gates blocked without approved access. | Release gate |
| Release and reporting | Historical reports, diagram sources and CI checks | Current UI and validation evidence need consolidated documentation. | Update setup, acceptance matrix, security review, workflow diagrams and PDF. | Medium |

## Plan and checkpoints

1. Inspect the repository, verify baseline tooling and run existing regression suites in an isolated environment.
2. Close assessment feedback and recovery defects. Preserve assessment scoring, records and language separation.
3. Build the public and workspace design system. Improve setup, navigation, placement, roadmap and practice.
4. Execute the full database and browser checks, capture screenshots and address inspection findings.
5. Produce the release checklist, final acceptance matrix, security review, synchronized diagrams and compiled report.

The first Python 3.12 run passed 38 tests, skipped 18 database-dependent tests and emitted one existing Starlette/AnyIO warning. The Windows npm shim failed to start under the sandbox. Node, database, audio and browser tooling are being prepared in a disposable directory. No learner database was touched.
