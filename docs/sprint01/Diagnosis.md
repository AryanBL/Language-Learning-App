# Foundation audit and implementation log

The checkout had an unborn `master`, no remote and no tracked files. All original files were working-tree inputs. The revised product and delivery backlogs were in the parent directory and the diagnostic-first backlog was in `First Sprint Docs`. The older use cases and implementation reports describe the prior increment.

| Area | Current state at intake | Problems | Required change |
|---|---|---|---|
| Account and session | Implemented and verified. Synchronous FastAPI registers a learner, hashes the password, creates a hashed verification challenge, sends its fragment link over SMTP, checks verification on login, then resolves the opaque cookie on each protected request. | Registration committed before token creation. Test suite uses SQLite for these routes. | Keep Argon2id, token expiry, Origin, cookie and role checks. Test on PostgreSQL and make issuance atomic. |
| Profiles | Implemented and verified. A verified learner creates a profile and optional plan, then selects it through an owner-scoped settings FK. Next server component forwards the cookie. | Five choices in API, DB, browser and tests. Existing uniqueness could prevent replacing an archived profile. | Archive in place, filter active profiles, use a partial unique index. |
| Storage | Obsolete under revised requirements. SQLAlchemy engine, Base, sessions, six mapped classes, relationships, ORM services/routers and readiness query. Two Alembic revisions. | ORM also referenced by test fixtures, config, Docker entrypoint, CI, mypy plugin and README. | Capture original DDL, compare schema on adoption, checksum and lock SQL upgrades. |
| Removed features | No classroom, tutor workflow, materials or MCP routes or tables in the migrations. `tutor` is a reserved legacy role. | Historical documentation proposes removed features. | Preserve old accounts, restrict learner routes and new role creation. Label historical documents. |
| Frontend | Implemented; baseline dashboard offers account-scoped onboarding, preferences, interface switch, RTL workspace and LTR samples. | Static sample and five-language selector. | Add a profile-keyed diagnostic workspace and restore from API. |
| Diagnostics, rubrics, provider | Missing. No approved model, key or provider adapter configured. | No assessment persistence, evidence or retry boundary. | Add versioned evidence, bounded branching, server-side provider configuration and explicit fixtures. |
| Operations | Compose specifies PostgreSQL 16, Mailpit and API. Live project services stopped. CI uses PostgreSQL and separate frontend checks. | Local limiter is process-specific. A project data volume exists, registry denied the original server image. | Use isolated PostgreSQL and distinguish source schema from installed data. |

## Baseline and sequence

All **15 original backend tests passed** on Python 3.12 using the existing virtual environment, original SQLite auth tests and disposable PostgreSQL for profile tests. One Starlette deprecation warning. The default npm launcher was broken. Node 22.23.2 and project-local frontend binaries are available. No provider credentials or model were configured.

1. Capture the old schema and validate adoption at each known revision. Preserve unsupported profiles and their dependencies.
2. Port account and profile routes. Gate further implementation on PostgreSQL regression tests.
3. Implement immutable responses, versioned rubrics, operations and bounded skill diagnostics. Add provider contracts and retries.
4. Exercise both languages through the UI and API. Render schema and document verified behavior and open gates.

The five foundation gate cases passed before assessment development. A compatible PostgreSQL 16 image from the public ECR mirror opened a private copy of the stopped project volume, mounted read-only. Aggregate queries found **zero accounts, zero profiles, six application tables and alembic_version**. No classroom table or unsupported records existed there. The populated upgrade tests independently cover the preservation path.

## Delivered and verified

| Stage | Implementation | Verification |
|---|---|---|
| S1.1 | Five ordered SQL migrations, pool lifecycle, owner-scoped account and profile services, independent interface locale and preserved legacy archives. | Fresh install, concurrent migration replay, both legacy revisions, catalog mismatch, file drift, rollback, language constraints, sign-in/out and pool-error handling. |
| S1.2 | Six-band reading, writing and listening rubrics; explicit states; relational evidence; immutable submitted answers and accepted feedback; strictly validated provider contracts. | English/French band fixtures, invalid verdicts and languages, fabricated excerpts, insufficient results and the five-item termination rule. |
| S1.3 | Separate adaptive reading and writing attempts in the dashboard. Database-backed generation, objective scoring, writing feedback, recovery leases, retry limits and operation provenance. | All four language/skill browser flows completed and reopened on PostgreSQL 16. One simulated writing timeout retained its answer through refresh and retry. |
| Documentation | Catalog-derived ER diagram, data dictionary, seven additional rendered Mermaid workflows, browser screenshots and editable technical report. | Catalog cross-check verifies all 13 tables and every FK relationship. |

Final commands included `python -m pytest -q` (30 passed on PostgreSQL 16, one Starlette deprecation warning), `python -m ruff check .`, `python -m mypy app`, `npm run lint`, `npm run typecheck`, `next build`, and the browser runner documented in the README. A sandboxed Next build failed during worker communication; the same production checks passed with child processes allowed. The original 15-test result used the earlier suite. The two counts represent different suites.

The live model and production email delivery remain unverified. Provider-backed browser tests used a clearly labelled fixture and an in-memory verification mailbox. Rubrics and the conservative skill policy need pedagogical calibration. No hosted CI run was available from the uncommitted repository. Later sprint packages remain in the backlog.

On 8 December the seeded upgrade case also verified the original password and session against the migrated database, restored the supported profile and rejected an assessment start on the archived profile. The 30-case suite passed again. Tectonic 0.17.0 compiled the final 29-page guide. After correcting table overflow, page inspection and automated text-bound checks passed for all pages. The PDF contains three actual browser screenshots, the eight diagrams and the full Mermaid ER source.
