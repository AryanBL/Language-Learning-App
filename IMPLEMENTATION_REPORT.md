> Historical document. The December diagnostic-first backlog and current project README supersede this material.

# Sprint 01 S1/S2 implementation and verification report

## Delivered

- S1: Next.js/React/TypeScript frontend; FastAPI/Pydantic modular backend; PostgreSQL SQLAlchemy models; initial Alembic migration; Compose database, Mailpit, and API; environment templates; CORS, health/readiness, error logging, CI, README, and lockfile.
- S2: learner registration, lowercase unique email, Argon2id password hashing, expiring one-time verification links, resend flow, sign-in/out, revocable database sessions, learner-only backend access, server-checked dashboard, cookie/Origin/JSON safeguards, local throttling, and automated tests. Public registration cannot assign tutor capabilities.
- Three application tables: `accounts`, `verification_tokens`, `login_sessions`. No profile, assessment, AI, class, or progression tables or endpoints were added.

## Environment and dependency changes

| Category | Found before work | Added or selected for project |
| --- | --- | --- |
| Python | 3.14.4 default; 3.12.3 also installed; pip 25.1.1 | Python 3.12 virtual environment in ignored `backend/.venv`; FastAPI 0.115.12, Pydantic 2.14.4 (resolved), SQLAlchemy 2.0.40, Alembic 1.15.2, psycopg 3.2.13, Argon2 23.1.0, pytest 8.3.5, Ruff 0.11.5, mypy 1.15.0. Full direct pins are in requirements files. |
| JavaScript | Linux Node missing; Windows npm visible but unusable in this WSL instance | Temporary Node 22.15.0/npm 10.9.2 under `/tmp`; Next.js 16.4.6, React 19.2.7, TypeScript 5.8.3, ESLint 9.39.5 and lockfile-pinned transitive packages in `frontend/node_modules`. |
| Infrastructure | Git 2.53.0; Docker CLI 29.9.1 / Compose 5.6.0; no `psql` or TeX executable | PostgreSQL 16.8 and Mailpit 1.24.0 containers; temporary Tectonic 0.17.0 and PyMuPDF 1.26.5 for PDF creation and inspection. No system-wide package upgrade. |

Python 3.12 avoids an ORM compatibility failure observed with this SQLAlchemy pin on Python 3.14. The first `psycopg-binary` pin lacked a Python 3.14 wheel, so 3.2.13 was selected. Next.js 15 was replaced after `npm audit` found high-severity transitive advisories; Next.js 16.4.6 produced a successful build and the final production audit reported zero vulnerabilities. ESLint 9.39.5 emits an upstream support warning but passes all checks; it is development-only.

## Executed verification

| Check | Result |
| --- | --- |
| `docker compose config --quiet`; `docker compose up -d db mailpit`; API image build/start | Passed. Local Docker buildx was missing, so the legacy builder was used for this environment. |
| `alembic upgrade head`; `alembic check`; PostgreSQL table inspection | Passed. Three application tables plus `alembic_version`; no model/migration drift. |
| `ruff check .`; `mypy app`; `pytest -q` | Passed. Five auth/security tests; one upstream Starlette/AnyIO deprecation warning. |
| Live REST, PostgreSQL, Mailpit workflow | Passed: register 201, duplicate 409, unverified login 403, verify 200, reuse/expiry 400, bad password 401, login 200, anonymous 401, tutor 403, expired session 401, logout 200, old session 401. Invalid lowercase/role data rejected by PostgreSQL. Fragment-based email link delivered and verified. |
| Built Next.js landing/verify/dashboard over HTTP | Passed: public pages 200, anonymous dashboard 307, verified learner dashboard 200 with account identity, post-logout dashboard 307. This was an HTTP integration check, not a browser automation test. |
| `npm run lint`; `npm run typecheck`; `npm run build`; `npm audit --audit-level=high` | Passed after final UI changes; the full audit found zero vulnerabilities. Build needed unsandboxed execution because the restricted sandbox prevented Next.js from capturing a TypeScript child process. |
| Tectonic compile and PDF inspection | Passed: 14-page PDF, no TeX overflow warnings or text outside page bounds, rendered ER figure, complete Mermaid source. |

## Problems resolved and current limits

The first test fixture used `example.test`, rejected by the email validator; it was changed to synthetic `example.com` addresses. Host-to-container SMTP stalled in this WSL environment, so the API ran on Compose's internal network, where Mailpit delivery worked. A missing Docker buildx plugin required the legacy builder. An initial Next.js 15 dependency tree failed the production audit; Next.js 16 resolved it. The verification token moved from a query string to a URL fragment so frontend HTTP logs never receive it.

Hosted CI was configured but not executed in GitHub. Automated browser interaction tests and an automated PostgreSQL integration suite remain future work; the live manual checks above covered their key S1/S2 paths. Python transitive dependencies are not hash-locked. The per-process rate limit, local SMTP, development database password, and non-Secure local cookie are not production deployment settings. Password recovery, account/session management beyond current-session sign-out, and all S3--S6 features remain out of scope.

## Deliverable paths

- Source and run guide: `README.md`, `backend/`, `frontend/`, `compose.yaml`, `.env.example`, `frontend/.env.example`, `.github/workflows/ci.yml`.
- Actual schema diagram: `ER_Diagram.md`.
- Technical source: `docs/Technical_Documentation.tex`.
- Compiled technical PDF: `docs/Technical_Documentation.pdf`.

