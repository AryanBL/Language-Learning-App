> Historical document. The December diagnostic-first backlog and current project README supersede this material.

# Sprint 01 S3/S4 implementation and verification

Implemented UC 03, UC 04, UC 05 and the Sprint 01 slice of UC 07. A verified learner can create one profile for each target language, change its support language, switch profiles, and maintain five independent study preferences. The dashboard restores the selected profile and English or Persian interface from PostgreSQL. First-time onboarding saves the profile, its preference plan and its selection in a single transaction.

## Implementation

- **Backend.** Added `backend/app/profiles/` for models, schemas, services and routes. Reused the verified learner session dependency. Added `PUT` and `PATCH` to the existing CORS policy.
- **Database.** Revision `0002_profiles` adds `language_profiles`, `study_preferences` and `learner_settings`. The owner/language key blocks duplicates, and a composite foreign key blocks selecting another learner's profile. The original migration remains the base of the history.
- **Frontend.** Updated `/dashboard` and added reusable profile forms, workspace controls and English/Persian labels. The learner shell carries language and direction metadata. Sample phrases have their own language and direction.
- **Tests and CI.** Added PostgreSQL integration and migration tests using isolated, randomly named schemas. Updated the existing SQLite auth fixture and wired the PostgreSQL suite into the backend CI job.

| Method | Route | Purpose |
|---|---|---|
| GET | `/api/profiles` | List owned profiles and restore workspace settings |
| POST | `/api/profiles` | Create and select a profile with optional preferences |
| GET | `/api/profiles/{profile_id}` | Read an owned profile |
| PATCH | `/api/profiles/{profile_id}` | Update support language |
| PUT | `/api/profiles/{profile_id}/preferences` | Create or replace a complete study plan |
| PATCH | `/api/me/active-profile` | Select an owned profile |
| PATCH | `/api/me/settings` | Save the interface language independently |

## Verification

| Check | Result |
|---|---|
| `ruff check .`, `mypy app` | Passed. |
| `PROFILE_TEST_DATABASE_URL=… .venv/bin/python -m pytest -q` from `backend/` | **15 passed**. Five S1/S2 auth regressions and ten profile/migration cases. The cases cover all 25 pairs, rejected inputs and roles, foreign UUIDs, concurrent duplicates, preference isolation and session restoration. One inherited Starlette/AnyIO deprecation warning. |
| Alembic `upgrade head` and `check` | Passed on PostgreSQL 16.8. Fresh and seeded S1/S2 upgrades were exercised in isolated schemas. Seeded account, verification token and session survived. Live Compose schema reported no drift. |
| `npm run lint`, `npm run typecheck`, `npm run build` | Passed on Next.js 16.4.6. |
| Local Playwright walkthrough against the built UI | Passed. Registration with Mailpit, protected route, keyboard focus and selection, 390 px layout, invalid input, pending save, network failure and retry, two profiles, support and study edits, switching, reload and re-login. Browser computed RTL for Persian controls and LTR for the English phrase. |
| `docker compose restart db api`, then login and workspace reads | Passed. The active profile and both saved plans survived PostgreSQL/API restart. Liveness, readiness and live OpenAPI returned 200. |
| Mermaid CLI and Tectonic | Passed. Rendered the schema and compiled the guide with the diagram, real browser screenshots and raw source appendix. |

Hosted GitHub Actions and broader browser/accessibility testing were not run. The first pytest invocation from the repository root could not import the backend package. The corrected invocation from `backend/` passed. Playwright's bundled installer rejected the Ubuntu 26.04 host. The browser walkthrough ran successfully using Chromium from the temporary Mermaid tooling. The first PDF compile needed a Listings language definition, which is now supplied in the LaTeX source.

## Toolchain and decisions

Reused Python 3.12.3, pip 25.1.1, Git 2.53.0, Docker 29.9.1, Compose 5.6.0 and the original project packages. Backend versions include FastAPI 0.115.12, Pydantic 2.14.4, SQLAlchemy 2.0.40, Alembic 1.15.2, psycopg 3.2.13, Argon2-cffi 23.1.0, pytest 8.3.5, Ruff 0.11.5 and mypy 1.15.0. Frontend pins are Next.js 16.4.6, React 19.2.7, TypeScript 5.8.3 and ESLint 9.39.5. PostgreSQL 16.8 and Mailpit 1.24.0 ran in Compose.

Restored temporary Node 22.15.0/npm 10.9.2 and Tectonic 0.17.0. Installed Playwright 1.56.1, Mermaid CLI 11.12.0 and PyMuPDF 1.26.5 under `/tmp` for local verification and artifacts. Buildx is unavailable in this environment, so the README's legacy Docker builder worked. The runtime dependency declarations and frontend lockfile did not change.

The application uses fixed choices for purpose and interests and accepts 5–180 whole minutes and one to four target skills. Active selection is account-wide. The most recent committed change becomes visible on reload. Unsaved drafts live in the current form. The Persian translation covers the learner workspace, and the public pages remain English. Broader display accessibility settings, profile deletion, assessment and progression are deferred.

## Artifacts

- [README and local runbook](README.md)
- [ER Markdown](ER_Diagram.md), [raw Mermaid](ER_Diagram.mmd), [rendered ER diagram](docs/assets/ER_Diagram.png)
- [Technical PDF](docs/Sprint_01_S3_S4.pdf) and [editable LaTeX](docs/Sprint_01_S3_S4.tex)
- Screenshots of [onboarding](docs/assets/s34-onboarding.png), [English workspace](docs/assets/s34-english-dashboard.png) and [Persian workspace](docs/assets/s34-persian-dashboard.png)
