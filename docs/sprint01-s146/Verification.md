# S1.4–S1.6 verification

Checks used disposable PostgreSQL 16.8 on port 55432. Read-only catalog checks inspected the existing application database before edits. The existing project data and live services were outside the test targets.

| Check | Command or case | Outcome |
|---|---|---|
| Baseline | \`python -m pytest -q\` on PostgreSQL before edits | 30 passed. An earlier sandbox run passed 16 and skipped 14 until the database was available. |
| Backend style and types | \`.venv/bin/python -m ruff check .\`, \`.venv/bin/python -m mypy app\` | Passed. Mypy checked 33 source files. |
| Full backend suite | \`.venv/bin/python -m pytest -q\` with \`PROFILE_TEST_DATABASE_URL\` and \`FIXTURE_SPEECH_COMMAND\` | 56 passed. Starlette emitted one existing AnyIO deprecation warning. |
| SQL migration and schema | Automated fresh, historical, replay, checksum, rollback and populated 005 upgrade cases. \`PYTHONPATH=. .venv/bin/python ../docs/sprint01-s146/schema_docs.py\` | Passed. Prior evidence survived upgrade. Catalog confirmed 20 tables and the diagram’s foreign-key edges. |
| Frontend | \`npm run lint\`, \`npm run typecheck\`, \`npm run build\` | Passed. Alternate origin set at build time for isolated browser verification. |
| Chromium | \`PYTHONPATH=. .venv/bin/python tests/browser/run.py\` with isolated origins, Chromium, Puppeteer 23.11.1 and eSpeak NG | Independent reading and writing completed and restored in both languages. Grouped English and French flows played actual fixture speech, reached placement, opened a plan, completed practice and restored progress. French content ran inside a Persian RTL interface. |
| Documentation | Mermaid CLI 11.12.0, Tectonic 0.17.0, PyMuPDF 1.26.7 | Generated the ER plus ten workflow PDFs. Compiled the 39-page report, checked all text bounds and visually inspected sample pages, the ER and diagrams. |

Backend assertions cover authorization and cross-account audio rejection, private scripts and answer keys, versioned rubric and policy, replay cap and overlapping requests, missing files, repair, independent task review, provider timeouts, A1–C2 coverage, withheld results, historical reports, roadmap validation and acceptance, and the original response through a retried practice evaluation.

Browser checks exercise real WAV decoding, elapsed playback time, pause and resume with the fixture provider. Test selector issues in Persian initially interrupted the browser runs. They were resolved by scoping controls to their panels and using exact button matches. The initial TeX run found an unavailable optional landscape package. The report now uses the built-in graphics sizing and includes a standalone ER for zoomed inspection.

The OpenAI key and text model were unset. Live text generation, task review and Realtime speech remain unverified. Hosted CI was unavailable for this checkout, so its lint, types, PostgreSQL and frontend build checks were executed locally. Browser checks used one Chromium build. Representative learner data and broader accessibility checks remain necessary before release.

## Changed files

| Area | Paths |
|---|---|
| Listening, CEFR and grouped attempts | `backend/app/assessment/audio.py`, `contracts.py`, `diagnostics.py`, `fixtures.py`, `listening.py`, `provider.py`, `repository.py`, `router.py`, `service.py`, `views.py` |
| Roadmap and practice | `backend/app/learning/__init__.py`, `contracts.py`, `operations.py`, `practice.py`, `roadmaps.py`, `router.py` |
| Database and integration | `backend/migrations/006_listening_placement.sql`, `backend/migrations/007_roadmap_practice.sql`, `backend/app/config.py`, `backend/app/main.py`, `backend/app/profiles/router.py` |
| Dashboard | `frontend/components/profiles/Diagnostics.tsx`, `LearnerWorkspace.tsx`, `LearningPlan.tsx`, `ListeningPlayer.tsx`, `ThreeSkill.tsx`, `frontend/app/dashboard/workspace.css` |
| Environment and tests | `.env.example`, `.gitignore`, `compose.yaml`, `backend/Dockerfile`, `backend/requirements.txt`, `.github/workflows/ci.yml`, `backend/tests/test_s146.py`, `backend/tests/browser/run.py`, `workflow.cjs`, `three_skill.cjs` |
| Documentation | `README.md`, `ER_Diagram.md`, `ER_Diagram.mmd`, and the reports, data dictionary, source diagrams, rendered diagrams and screenshots in `docs/sprint01-s146/` |
