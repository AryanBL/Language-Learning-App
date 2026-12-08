# Lingo Current · Diagnostics and personalized practice

Verified learners can complete English or French reading, writing and listening diagnostics, view a provisional CEFR placement, and follow a saved roadmap with daily practice. English and French are available as both learning and support languages. English and Persian interface settings remain independent of the selected pair.

## Run locally

Use Python 3.12, Node 22, PostgreSQL 16 and an SMTP inbox. Compose provides PostgreSQL, Mailpit and the API. Copy the settings file and choose a provider before starting the stack.

```bash
cp .env.example .env
docker compose up -d --build api
cd frontend
npm ci
npm run dev
```

Open the dashboard at http://localhost:3000. Register and open the verification email at http://localhost:8025. Sign in, create or select a profile, then start the three-skill diagnostic. After completing it, generate a learning roadmap and choose the next recommended activity. Saved diagnostics and practice can be reopened after refresh or sign-in. Retry keeps the saved response. The individual skill diagnostics remain available for earlier attempts.

For live generation, set backend-only `OPENAI_API_KEY` and `OPENAI_MODEL` to an approved model that supports Chat Completions structured outputs. An unconfigured provider leaves a recoverable failure. Set `OPENAI_AUDIO_MODEL` and `OPENAI_AUDIO_VOICE` for the server-only Realtime speech adapter. Compose persists WAV files in the private `assessment_audio` volume. For a fixture-based local demonstration, set `APP_ENVIRONMENT=development` and `AI_PROVIDER=fixture` before starting the API. Fixture mode uses synthetic tasks and audible English and French eSpeak NG recordings. Compose installs eSpeak NG. For a host-run backend, install eSpeak NG or point `FIXTURE_SPEECH_COMMAND` to an existing executable. Every fixture attempt identifies its source. Production settings reject fixture mode. The live provider and the educational accuracy of the estimates still require verification.

For a host API, start only the db and mailpit services and use the following commands. The container runs the same migration entry point. The browser and API must use the same hostname for cookies. Set `FRONTEND_ORIGIN` to the exact browser origin, and `NEXT_PUBLIC_API_URL` for a different API address. Enable secure cookies under HTTPS. Example Compose database credentials are for local development.

```bash
cd backend
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements-dev.txt
.venv/bin/python -m app.migrate
.venv/bin/python -m uvicorn app.main:app --reload
```

## Persistence and migrations

Synchronous FastAPI routes borrow Psycopg 3 connections. Bind all values using `%s` or named placeholders and pass parameters separately. Explicit SQL shows the ownership predicates, joins, constraints, locks and conflict handling where they matter. Use a short `with db.transaction()` around each group of related writes. A raised exception rolls back the group. PostgreSQL-specific SQL makes support for a second database a separate engineering decision.

Append a new numbered SQL file in `backend/migrations`. Run the migration command from `backend`. It takes a transaction-level advisory lock, validates the ordered history and SHA-256 digests, then commits the batch atomically. Keep deployed files immutable. Back up the target before deployment and rehearse an upgrade on a copy. The migrator needs schema creation privileges to verify a legacy catalog in a private reference schema.

Fresh installations apply all seven files. Installations at either known historical revision undergo a catalog comparison of columns, defaults, constraints and indexes before adoption. Unexpected history or schema differences stop the transaction. Existing unsupported profiles keep their original UUID, language codes and plan. Active queries exclude them. A partial unique index allows a new supported profile without repurposing the archived identity. The six historical application tables and pre-existing login data survive adoption. The migration history for new deployments lives in `schema_migrations`. Migrations 006–007 append diagnostic groups, listening recordings and play grants, versioned reports, roadmaps and daily practice.

## Verification

Run the following checks from their respective directories. Supply `PROFILE_TEST_DATABASE_URL` for a disposable database where the test user may create schemas. Each database test creates and drops its own UUID-named schema. The Linux/Python 3.12 constraints file pins the tested transitive dependency resolution. npm uses its existing package lock.

```bash
# backend
.venv/bin/python -m ruff check .
.venv/bin/python -m mypy app
.venv/bin/python -m pytest -q
# frontend
npm run lint
npm run typecheck
npm run build
```

For the browser smoke test, build the frontend, install Puppeteer 23.11.1 in a tooling environment and provide Chromium. From `backend`, run `PYTHONPATH=. .venv/bin/python tests/browser/run.py` with `PROFILE_TEST_DATABASE_URL`, `CHROMIUM` and, for an external installation, `PUPPETEER_MODULE`. Ports 3000 and 8000 must be free. The runner creates a private schema, registers and verifies a synthetic account with an in-memory mailbox, starts both applications, exercises independent reading and writing and the full diagnostic-to-practice workflow, captures screenshots and cleans up. Set `BROWSER_ASSETS` to route captures to a scratch directory. Alternate ports require `BROWSER_API_PORT` and `BROWSER_FRONTEND_PORT` plus a build that sets `NEXT_PUBLIC_API_URL` to the alternate API. An injected timeout is confined to the browser test process.

## Documentation

- [REST API, architecture and policy](docs/sprint01-s146/Architecture.md)
- [Repository diagnosis and implementation log](docs/sprint01-s146/Diagnosis.md) and [verification report](docs/sprint01-s146/Verification.md)
- [Database diagram and constraints](ER_Diagram.md) and [editable Mermaid source](ER_Diagram.mmd)
- [Technical report](docs/sprint01-s146/Technical_Report.pdf), [editable LaTeX](docs/sprint01-s146/Technical_Report.tex), [data dictionary](docs/sprint01-s146/DataDictionary.tex), [workflow diagram sources](docs/sprint01-s146/diagrams) and [rendered diagrams and browser screenshots](docs/sprint01-s146/assets)
- [Current sprint backlog](First%20Sprint%20Docs/Sprint_01_Diagnostic_First_Backlog.md) and [S1.1–S1.3 technical report](docs/sprint01/Technical_Report.pdf)

Run `tectonic -X compile Technical_Report.tex` from `docs/sprint01-s146` to rebuild from the saved assets. The source uses DejaVu Serif, Sans and Sans Mono. To refresh the data dictionary and ER source after a schema change, run `PYTHONPATH=. .venv/bin/python ../docs/sprint01-s146/schema_docs.py` from `backend` with the test database URL set. Render Mermaid sources with Mermaid CLI, for example `mmdc -i ER_Diagram.mmd -c docs/sprint01-s146/diagrams/theme.json -o docs/sprint01-s146/assets/ER_Diagram.pdf -f`.
