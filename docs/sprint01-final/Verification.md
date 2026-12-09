# Sprint 01 final verification

All database writes used a disposable PostgreSQL 16.8 cluster and unique schemas. The repository’s current database and learner records were outside the test targets. Final browsers used the production build, synthetic learners, a mailbox patched only into the test API and audible eSpeak NG recordings. The historical baseline ran from a separate checkout.

| Check | Command or case | Observed result |
|---|---|---|
| Initial sandbox baseline | `python -m pytest -q` through the Python 3.12 environment | 38 passed, 18 skipped without PostgreSQL |
| Reproduced untouched baseline | `pytest -q` with `PROFILE_TEST_DATABASE_URL`, npm lint/types/build, original Puppeteer workflows | 56 passed. Baseline production build and English/French browser flows passed. |
| Final Python regression | `python -m pytest -q` with the disposable database | 57 passed. One existing Starlette/AnyIO deprecation warning. The suite includes new assertions for in-progress confidentiality and closed review. |
| Python lint and types | `ruff check .`, `mypy app` | Passed. Mypy checked 33 sources. |
| Python format | `ruff format --check app tests` | Reported four assessment files that also need formatting in the untouched baseline. Repo-wide formatting is reported as open. |
| Frontend | `npm ci`, `npm run lint`, `npm run typecheck`, `npm run build` | Passed on Linux Node 22.22.0. The installed workspace npm shim initially targeted Windows. The clean Linux copy selected compatible SWC and Sharp binaries. |
| Migration CLI | `python -m app.migrate` twice on a fresh isolated schema and a fresh catalog export | Seven applied files on both runs. The exported catalog describes 20 tables and the OpenAPI snapshot matches 35 documented REST operations. |
| Dependency audit | `npm audit --omit=dev` | npm reported zero applicable advisories for the locked frontend production tree at verification time. |
| Browser | `PYTHONPATH=. python tests/browser/run.py` | Both independent skills and both complete three-skill journeys passed. Real registration, verification, saved state, signed-out direct access, post-login restoration, an injected network loss and a writing-provider timeout were checked. |
| Visual and accessibility | Chromium 131.0.6778.204 and axe-core 4.14.1 | Checked overflow at 390, 820 and 1440 px, keyboard skip, archive focus/Escape, reduced motion, paused audio and mixed direction. Zero axe WCAG A/AA findings in the landing, mobile onboarding and Persian mobile listening sample. |
| Landing performance | Chromium navigation entry, isolated startup | Successful isolated runs observed 40–48 ms to DOMContentLoaded, 5,020–5,021 transferred document bytes and 18 resource entries. The WebP original is 54,742 bytes. These are local observations with no matched before/after benchmark. |
| Hosted pipeline | Local equivalent commands and revised CI YAML | Hosted execution unavailable. Browser and axe checks are configured in the frontend job. |
| Provider | Deterministic fixtures plus adapter and failure regressions | Live text/speech, usage, billing and live latency blocked. `OPENAI_API_KEY` and `OPENAI_MODEL` were unset. |
| Documentation | PostgreSQL catalog, Mermaid CLI, Tectonic and PyMuPDF | 20 catalog tables, 17 rendered diagrams and a 52-page report. Inspected sample pages and checked every PDF page for out-of-bounds blocks and missing characters. |

## Environment and dependencies

The application pins FastAPI 0.115.12, Psycopg 3.2.13, Psycopg Pool 3.2.6, HTTPX 0.28.1 and WebSockets 17.4. The Python 3.12.3 verification environment contained pip 25.1.1, Pydantic 2.14.4, Uvicorn 0.34.2, pytest 8.3.5, Ruff 0.11.5 and mypy 1.15.0. Linux tests used Node 22.22.0, npm 10.9.4, Next.js 16.4.6, React 19.2.7 and TypeScript 5.8.3. Docker CLI 29.9.1 and Compose 5.6.0 were present. The Docker endpoint was inaccessible in the sandbox, so the suite used a standalone cluster. The original workspace’s Windows SWC installation was left intact.

Lucide React 0.468.0 is the only added application dependency. It was added with `npm install --package-lock-only --save-exact lucide-react@0.468.0` followed by a clean `npm ci` in the verification copy. No Python dependencies were added or removed. The isolated tooling directory used verified-version npm tarballs for Node 22.22.0, npm 10.9.4 and embedded PostgreSQL 16.8. eSpeak NG 1.52.0 and local supporting libraries came from `apt-get download` and `dpkg-deb -x`. Browser and diagram tooling was installed with `npm install --prefix <scratch> puppeteer-core@23.11.1 axe-core@4.14.1` and `npm install --prefix <scratch> @mermaid-js/mermaid-cli@11.12.0`. Tectonic 0.17.0 came from its packaged release. PDF inspection used `python -m pip install --target <scratch> PyMuPDF==1.26.7`. No global installation was performed.

## Implementation log

1. Read the three backlogs and previous implementation reports. Reproduced the exact baseline with independent tooling.
2. Withheld assessment verdicts, estimates and explanations from live snapshots. Kept stored responses reviewable on closure and protected listening material private. Serialized archive with scored writes and closed running operations when a diagnostic is archived.
3. Reworked the public and workspace layouts, steps, result views, controls, roadmap and practice. Bound development services to loopback.
4. Extended the real browser route from account registration to repeat diagnostic and tested accessibility. Fixed a wait for restored history and captured the final rendered views.
5. Regenerated the ER against PostgreSQL, documented the API and release gates, and compiled and checked the consolidated report.

The landing artwork was created with the built-in ImageGen tool and encoded to [language-study.webp](../../frontend/public/language-study.webp). Prompt: “Use case: stylized-concept. Website hero artwork for Lingo Current, a modern language study app. Square composition. Editorial 3D still life: smooth midnight-navy over-ear headphones resting around an open ivory notebook with subtle unmarked pages, a small cobalt glass sphere and a curved translucent teal acrylic strip evoking a current. Objects fill the center, with comfortable edge breathing room. Cool periwinkle seamless tabletop and backdrop, soft blue studio lighting, crisp contact shadows, refined material textures, restrained navy, cobalt and sea-glass palette. Polished, inviting and calm. No text, letters, numerals, people, brands, or UI.”
