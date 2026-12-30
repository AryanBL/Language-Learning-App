# Lingo Current · Diagnostics and personalized practice

Verified learners can complete English or French reading, writing and listening diagnostics, view a provisional CEFR placement, and follow a saved roadmap with daily practice. English and French are available as both learning and support languages. English and Persian interface settings remain independent of the selected pair.

The Sprint 01 local candidate passed fixture-based verification. The live private release remains blocked on authorized English and French provider checks and representative rubric calibration.

## Run locally

Use Python 3.12, Node 22, PostgreSQL 16 and an SMTP inbox. Compose provides PostgreSQL, Mailpit and the API. Copy the settings file and choose a provider before starting the stack.

```bash
cp .env.example .env
docker compose up -d --build api
curl --fail --retry 8 --retry-connrefused http://localhost:8000/health/ready
cd frontend
npm ci
npm run dev -- -H 127.0.0.1
```

Open the landing page at http://localhost:3000. Register and open the verification email at http://localhost:8025. Sign in and choose separate interface, learning and support languages, then save study preferences. Start or resume the three-skill diagnostic. Scored evidence becomes available when the diagnostic closes or is archived. Generate a learning roadmap from a completed diagnostic and choose a milestone or its next recommended activity. Saved diagnostics and practice can be reopened after refresh or sign-in. Retry keeps the submitted response. Standalone skill diagnostics are available from the dashboard.

Configure a text provider and model in the root `.env`. Built-in providers use standard endpoints. You can also configure an OpenAI-compatible endpoint and select providers and models independently for Reading V2 generation, review and refinement. [Text provider configuration and migration](docs/llm-provider-configuration.md) · [Reading V2 provider setup](docs/reading-diagnostic-v2.md#stocking-the-bank-and-configuring-text-providers) An unconfigured provider leaves a recoverable failure. Set `OPENAI_AUDIO_MODEL` and `OPENAI_AUDIO_VOICE` for the server-only Realtime speech adapter. Compose persists WAV files in the private `assessment_audio` volume. For a fixture-based local demonstration, set `APP_ENVIRONMENT=development`, `AI_DEFAULT_PROVIDER=fixture` and `AUDIO_PROVIDER=fixture` before starting the API. Fixture mode uses synthetic tasks and audible English and French eSpeak NG recordings. Compose installs eSpeak NG. For a host-run backend, install eSpeak NG or point `FIXTURE_SPEECH_COMMAND` to an existing executable. Every fixture attempt identifies its source. Production settings reject fixture mode. The live provider and the educational accuracy of the estimates still require verification.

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

## Persistence and migrations

Synchronous FastAPI routes borrow Psycopg 3 connections. Bind all values using `%s` or named placeholders and pass parameters separately. Explicit SQL shows the ownership predicates, joins, constraints, locks and conflict handling where they matter. Use a short `with db.transaction()` around each group of related writes. A raised exception rolls back the group. PostgreSQL-specific SQL makes support for a second database a separate engineering decision.

Append a new numbered SQL file in `backend/migrations`. Run the migration command from `backend`. It takes a transaction-level advisory lock, validates the ordered history and SHA-256 digests, then commits the batch atomically. Keep deployed files immutable. Back up the target before deployment and rehearse an upgrade on a copy. The migrator needs schema creation privileges to verify a legacy catalog in a private reference schema.

Fresh installations apply all twelve files. Migrations 008-010 cover Reading V2 and 011-012 cover Writing V2. Installations at either known historical revision undergo a catalog comparison of columns, defaults, constraints and indexes before adoption. Unexpected history or schema differences stop the transaction. Existing unsupported profiles keep their original UUID, language codes and plan. Active queries exclude them. A partial unique index allows a new supported profile without repurposing the archived identity. The six historical application tables and pre-existing login data survive adoption. The migration history for new deployments lives in `schema_migrations`. Migrations 006–007 append diagnostic groups, listening recordings and play grants, versioned reports, roadmaps and daily practice.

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

If registration cannot connect, open the app at `http://localhost:3000` and check `http://localhost:8000/health/ready`. If readiness is unavailable, run `docker compose ps -a` and `docker compose up -d api` from the repository root. The default browser origin uses `localhost`. If you change the development host or port, set the API's `FRONTEND_ORIGIN` to the same origin and set `NEXT_PUBLIC_API_URL` to the API address on that hostname before restarting or rebuilding Next.js.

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





flowchart TD
    subgraph CONTENT["A. Background Content Production"]
      START["Worker starts / polls inventory"]
      DEMAND["Check demand and available stock"]
      PENDING{"Pending review to recover?"}
      RECOVER["Resume pending review"]
      PLAN["Load skill version, CEFR blueprint and generation settings"]
      PASSAGE["LLM authors passage"]
      OPPS["Discover and qualify reading opportunities"]
      ALLOC["Allocate question slots"]
      QUESTIONS["LLM authors questions and answers"]
      SEMANTIC["Independent semantic review"]
      VALIDATE["Backend deterministic validation"]
      VALID{"Candidate satisfies acceptance rules?"}
      REPAIR["Scoped refinement / repair"]
      ACCEPT["Accept and freeze module"]
      STORE[("Store module in PostgreSQL")]
      RETRY["Record rejection / retry or cooldown"]

      START --> DEMAND --> PENDING
      PENDING -->|Yes| RECOVER --> SEMANTIC
      PENDING -->|No| PLAN
      PLAN --> PASSAGE --> OPPS --> ALLOC --> QUESTIONS --> SEMANTIC
      SEMANTIC --> VALIDATE --> VALID
      VALID -->|No, repairable| REPAIR --> SEMANTIC
      VALID -->|No, not recoverable| RETRY --> DEMAND
      VALID -->|Yes| ACCEPT --> STORE --> DEMAND
    end

    subgraph LEARNER["B. Learner Assessment Delivery"]
      BEGIN["Learner starts Reading Diagnostic"]
      API["FastAPI creates / loads assessment attempt"]
      ASSIGN["Request compatible Reading module"]
      AVAILABLE{"Accepted module available?"}
      WAIT["Return waiting state / retry later"]
      LOAD["Assign module to assessment"]
      ANSWER["Learner answers timed phases"]
      SUBMIT["Submit responses"]
      SAVE[("Persist answers and phase state")]
      RESULT["Produce diagnostic evidence and result"]
      UI["Frontend displays result"]

      BEGIN --> API --> ASSIGN --> AVAILABLE
      AVAILABLE -->|No| WAIT
      WAIT --> ASSIGN
      AVAILABLE -->|Yes| LOAD --> ANSWER --> SUBMIT --> SAVE --> RESULT --> UI
    end

    STORE -. "accepted inventory becomes available" .-> AVAILABLE
    classDef ai fill:#dbeafe,stroke:#2563eb,color:#172554
    classDef backend fill:#dcfce7,stroke:#16a34a,color:#14532d
    classDef decision fill:#fef3c7,stroke:#d97706,color:#78350f
    classDef storage fill:#ede9fe,stroke:#7c3aed,color:#3b0764
    class PASSAGE,OPPS,QUESTIONS,SEMANTIC,REPAIR ai
    class API,ASSIGN,VALIDATE,ACCEPT,LOAD,SUBMIT,RESULT backend
    class PENDING,VALID,AVAILABLE decision
    class STORE,SAVE storage
