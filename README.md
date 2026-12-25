# Lingo Current · Diagnostics and personalized practice

Verified learners can complete English reading, writing and listening diagnostics, view a provisional CEFR placement, and follow a saved roadmap with daily practice. English is available as both learning and support languages. English and Persian interface settings remain independent of the selected pair.

The Sprint 01 local candidate passed fixture-based verification. The live private release remains blocked on authorized English provider checks and representative rubric calibration.

## Run locally

Install Docker with Docker Compose v2 and run the commands below from the repository root. Create the root `.env` only if it does not already exist, then configure the text provider and model before starting the app. Python and Node are provided by the containers.

The Compose database listens on host port `6432` by default, avoiding a conflict with local PostgreSQL on `5432`. Set `POSTGRES_HOST_PORT` in `.env` to another free port if needed; the API connects to the database through Compose's internal network and does not use this host port.

```bash
test -f .env || cp .env.example .env
```

For live reading diagnostics, set `RUN_LIVE_AI_TESTS=1` in `.env` and configure reading generation, review, refinement and feedback to use your provider. The existing GapGPT configuration uses the `custom` adapter with `https://api.gapgpt.ir/v1`. The worker makes provider calls while stocking passages.

Start the complete app with one command.

```bash
docker compose up --build
```

Compose starts the four core services automatically. The API applies database migrations at startup, and the frontend waits for the API readiness check to pass. The reading worker is opt-in and does not start unless the `reading-bank` profile is explicitly enabled.

| Service | Purpose | Local address |
| --- | --- | --- |
| `frontend` | Learner interface | http://localhost:3000 |
| `api` | Backend and diagnostic endpoints | http://localhost:8000 |
| `db` | PostgreSQL storage | `localhost:6432` |
| `mailpit` | Verification email inbox | http://localhost:8025 |
| `reading-worker` | Generate, review and stock reading passages | Opt-in via `--profile reading-bank` |

Start the reading worker explicitly with `docker compose --profile reading-bank up -d reading-worker`. It saves accepted passages in the database. For timed reading, the worker checks for new demand every two seconds and the page checks for accepted passages every three seconds. Set `READING_WAITING_ONLY=0` to build stock ahead of demand after approving provider usage.

Press Ctrl+C to stop the stack. Database, audio and diagnostic logs persist in Docker volumes. Rebuild with the same startup command after code changes. The first build downloads container images and frontend dependencies.

The frontend server connects to the API at `http://api:8000` inside Docker. Browser requests use `http://localhost:8000` by default.

Open the landing page at http://localhost:3000. Register and open the verification email at http://localhost:8025. Sign in and choose separate interface, learning and support languages, then save study preferences. Start or resume the three-skill diagnostic. Scored evidence becomes available when the diagnostic closes or is archived. Generate a learning roadmap from a completed diagnostic and choose a milestone or its next recommended activity. Saved diagnostics and practice can be reopened after refresh or sign-in. Retry keeps the submitted response. Standalone skill diagnostics are available from the dashboard.

Configure a text provider and model in the root `.env`. Built-in providers use standard endpoints. You can also configure an OpenAI-compatible endpoint and select providers and models independently for Reading V2 generation, review and refinement. [Text provider configuration and migration](docs/llm-provider-configuration.md) · [Reading V2 provider setup](docs/reading-diagnostic-v2.md#stocking-the-bank-and-configuring-text-providers) An unconfigured provider leaves a recoverable failure. Set `OPENAI_AUDIO_MODEL` and `OPENAI_AUDIO_VOICE` for the server-only Realtime speech adapter. Compose persists WAV files in the private `assessment_audio` volume. For a fixture-based local demonstration, set `APP_ENVIRONMENT=development`, `AI_DEFAULT_PROVIDER=fixture` and `AUDIO_PROVIDER=fixture` before starting the API. Fixture mode uses synthetic tasks and audible English eSpeak NG recordings. Compose installs eSpeak NG. For a host-run backend, install eSpeak NG or point `FIXTURE_SPEECH_COMMAND` to an existing executable. Every fixture attempt identifies its source. Production settings reject fixture mode. The live provider and the educational accuracy of the estimates still require verification.

For a host API, start only the db and mailpit services and use the following commands. The container runs the same migration entry point. The browser and API must use the same hostname for cookies. Set `FRONTEND_ORIGIN` to the exact browser origin, and `NEXT_PUBLIC_API_URL` for a different API address. Enable secure cookies under HTTPS. Example Compose database credentials are for local development.

```bash
cd backend
python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements-dev.txt
.venv/bin/python -m app.migrate
SMTP_PORT=11025 .venv/bin/python -m uvicorn app.main:app --reload
```

For a local production frontend build, run `npm run build` then `npm run start -- -H 127.0.0.1` from `frontend`. The build embeds `NEXT_PUBLIC_API_URL`. Compose publishes the development ports on loopback. A remote private environment needs its own HTTPS, authenticated SMTP and storage configuration. Check `GET /health` for process liveness and `GET /health/ready` for database readiness.

For feature-flagged writing, see the [Writing Diagnostics V2 guide](docs/writing-diagnostics-v2.md) for no-key setup, learner flows, bank operations, testing and calibration.

Enable the single-stage A1–C2 assessment with `READING_DIAGNOSTIC_V3_ENABLED=true` and `READING_TIMED_SKILL=2.5.0` on both the API and reading worker. Migration 019 adds the weighted result. The worker stocks two independently reviewed passages with 10 questions each. Keep `READING_WAITING_ONLY=1` for generation on demand.

See [Timed reading diagnostics](docs/reading-diagnostic-v3.md) for Reading V3 rollout, bank preparation, expiration and offline tests.

The [two-phase reading pilot](docs/reading-diagnostic-v4.md) covers skill 2.3.0, the A1/A2 probe, reservations, and initial live measurements.

## Trace frontend API traffic locally

Set `COMMUNICATION_TRACE=true` and `APP_ENVIRONMENT=development` in the root `.env`. Set `NEXT_PUBLIC_COMMUNICATION_TRACE=1` in `frontend/.env.local`. If you run Next.js on a custom origin, set `FRONTEND_ORIGIN` to that exact origin in both files. Restart the API and Next.js. Rebuild Next.js if you run a production frontend build locally.

With a host-run API started from `backend`, the trace is at `backend/logs/communication/traffic.jsonl`. Compose writes the same file to its existing log volume. Follow live traffic with one of these commands from the repository root.

```bash
tail -F backend/logs/communication/traffic.jsonl
docker compose exec api tail -F /srv/logs/communication/traffic.jsonl
```

Search for `client_trace_id` to join browser or Next.js events to FastAPI even if the response never reached the frontend. `request_id` matches the API's `X-Request-ID` response header and existing reading request logs. Each native practice audio player has one client trace ID that can match multiple HTTP requests. CORS preflights appear as separate FastAPI events.

The logger keeps route templates, status, duration, and outcomes. It excludes payloads, learner answers, cookies, credentials, raw URLs, and query values. The file rotates at 10 MiB with three backups. Frontend events retry from bounded memory queues during outages. Closing a tab or stopping Next.js can discard pending events. The collector accepts records only in development and test environments.

For new JSON calls, use `api()` in browser components and `serverApi()` in Next.js server components. Add new endpoints to the route patterns in `frontend/lib/communication.ts` so frontend events show a route template.

To verify joined traces in the browser harness, build the frontend with `NEXT_PUBLIC_COMMUNICATION_TRACE=1` and run the three-skill journey with `BROWSER_WORKFLOWS=three_skill.cjs BROWSER_COMMUNICATION_TRACE=1`.

## Persistence and migrations

Synchronous FastAPI routes borrow Psycopg 3 connections. Bind all values using `%s` or named placeholders and pass parameters separately. Explicit SQL shows the ownership predicates, joins, constraints, locks and conflict handling where they matter. Use a short `with db.transaction()` around each group of related writes. A raised exception rolls back the group. PostgreSQL-specific SQL makes support for a second database a separate engineering decision.

Append a new numbered SQL file in `backend/migrations`. Run the migration command from `backend`. It takes a transaction-level advisory lock, validates the ordered history and SHA-256 digests, then commits the batch atomically. Keep deployed files immutable. Back up the target before deployment and rehearse an upgrade on a copy. The migrator needs schema creation privileges to verify a legacy catalog in a private reference schema.

Fresh installations apply all fourteen files. Migrations 008–010 cover Reading V2, 011–013 cover Writing V2 and 014 adds timed Reading V3. Installations at either known historical revision undergo a catalog comparison of columns, defaults, constraints and indexes before adoption. Unexpected history or schema differences stop the transaction. Existing unsupported profiles keep their original UUID, language codes and plan. Active queries exclude them. A partial unique index allows a new supported profile without repurposing the archived identity. The six historical application tables and pre-existing login data survive adoption. The migration history for new deployments lives in `schema_migrations`. Migrations 006–007 append diagnostic groups, listening recordings and play grants, versioned reports, roadmaps and daily practice.

## Verification

Run the following checks from their respective directories. Supply `PROFILE_TEST_DATABASE_URL` for a disposable database where the test user may create schemas. Each database test creates and drops its own UUID-named schema. The Linux/Python 3.12 constraints file pins the tested transitive dependency resolution. npm uses its existing package lock.

```bash
# backend
.venv/bin/python -m ruff check .
.venv/bin/python -m ruff format --check app tests
.venv/bin/python -m mypy app
.venv/bin/python -m pytest -q
# frontend
npm run lint
npm run typecheck
npm run build
```

For browser verification, build the frontend, provide Chromium and install `puppeteer-core@23.11.1` and `axe-core@4.14.1` in a tooling directory. From `backend`, run `PYTHONPATH=. .venv/bin/python tests/browser/run.py` with `PROFILE_TEST_DATABASE_URL`, `CHROMIUM`, `PUPPETEER_MODULE` pointing to the installed package and `AXE_SCRIPT` pointing to axe’s `axe.min.js`. Ports 3000 and 8000 must be free. The runner uses a private schema, a synthetic verification mailbox and temporary audio. It exercises both learning languages, English/Persian layout, practice, refresh, re-login and reassessment. For retained screenshots, set `BROWSER_ASSETS` to an output directory. Alternate ports require `BROWSER_API_PORT`, `BROWSER_FRONTEND_PORT` and a matching build-time API URL.

If registration cannot connect, open the app at `http://localhost:3000` and check `http://localhost:8000/health/ready`. If readiness is unavailable, run `docker compose ps -a` and `docker compose logs --tail=100 api db` from the repository root, then restart with `docker compose up --build`. For passage generation problems, check `docker compose --profile reading-bank logs --tail=100 reading-worker`. If the frontend image build fails while downloading npm packages, check access to the npm registry and retry the startup command. The default browser origin uses `localhost`. If you change the development host or port, set the API's `FRONTEND_ORIGIN` to the same origin and set `NEXT_PUBLIC_API_URL` to the API address on that hostname before restarting or rebuilding Next.js.

The Mailpit inbox is at `http://localhost:8025`. For a host-run backend, Compose publishes SMTP on port `11025`. Set `MAILPIT_SMTP_HOST_PORT` to a free port if it is occupied and use that value for the host API's `SMTP_PORT`. The Compose API reaches Mailpit on its internal port `1025`. If signup saves your account but email delivery fails, request a new link after Mailpit is available.

If sign-in succeeds but the dashboard redirects, check the exact browser and API hostname, origin, and secure-cookie policy. If a practice or diagnostic operation fails, reopen the saved state and use the offered retry. Audio failures can indicate an unavailable provider, missing fixture engine or inaccessible media directory. Use the private volume and operation error code to diagnose them.

## Documentation

- [Sprint 01 technical report](docs/sprint01-final/Technical_Report.pdf), [editable LaTeX](docs/sprint01-final/Technical_Report.tex), [data dictionary](docs/sprint01-final/DataDictionary.tex), [diagram sources](docs/sprint01-final/diagrams) and [rendered diagrams and screenshots](docs/sprint01-final/assets)
- [REST API](docs/sprint01-final/API.md) and [OpenAPI snapshot](docs/sprint01-final/OpenAPI.json) and [provider contracts and examples](docs/sprint01-final/Provider.md)
- [Initial diagnosis and plan](docs/sprint01-final/Diagnosis.md), [implementation log and verification](docs/sprint01-final/Verification.md) and [full acceptance matrix](docs/sprint01-final/Acceptance.md)
- [Release checklist and release notes](docs/sprint01-final/Release.md) and [security and privacy review](docs/sprint01-final/Security.md)
- [Database diagram and keys](ER_Diagram.md) and [editable ER source](ER_Diagram.mmd)
- [Current sprint backlog](First%20Sprint%20Docs/Sprint_01_Diagnostic_First_Backlog.md) and historical reports for [S1.1–S1.3](docs/sprint01/Technical_Report.pdf) and [S1.4–S1.6](docs/sprint01-s146/Technical_Report.pdf)

Rebuild with `tectonic Technical_Report.tex` from `docs/sprint01-final`. The source uses DejaVu Serif, Sans and Sans Mono. Run `python3 report_tables.py` after changing the Markdown tables. To refresh the data dictionary and ER sources, run `PYTHONPATH=. .venv/bin/python ../docs/sprint01-final/schema_docs.py` from `backend` with the disposable test database URL set. Render updated Mermaid with `mmdc -i ER_Diagram.mmd -c docs/sprint01-final/diagrams/theme.json -o docs/sprint01-final/assets/ER_Diagram.pdf -f`.
