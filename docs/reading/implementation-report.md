# Reading v2.6.0 implementation report

## Legacy removal

`skill.py` resolves v2.6.0 and loads the expanded B2 or C1 blueprint directly. Snapshot validation and the bank recheck the same versions. The learner API accepts one timed phase with one B2 and one C1 module. PostgreSQL rejects obsolete versions and the retired routes return 404. The worker, manual generation and offline replay enter the same bank lifecycle. Tests exercise rejected skill and blueprint versions, historical response shapes, absent stage configuration and retired routes.

| Area | Removed |
| --- | --- |
| Skill assets | Versions 1.0.0, 2.0.0, 2.1.0, 2.2.0, 2.3.0 and 2.5.0, the old root manifests, prompts and draft examples, the projected design file, screening and A1/A2/B1/C2 module blueprints |
| Runtime modules | `policy.py`, `policy_v3.py`, `policy_v4.py`, `policy_v5.py`, `draft_contracts_v2.py`, `draft_contracts_v3.py` and the rotating `assessment/attempt_log.py` |
| Dispatch and validation | Historical skill selection, version-dependent blueprint projection, alternate allocation, single-payload diagnostic generation, former review envelopes, author-evidence substitution, scoped review and review-result reuse after refinement |
| Learner workflow | Screening, adaptive and challenge phases, old delivery and response routes, speculative stock jobs and the old browser fixture that injected single-task Reading into a diagnostic |
| Settings | `READING_PREFETCH_ENABLED`, `READING_OFFER_SECONDS`, `READING_RESERVATION_GRACE_SECONDS`, `READING_SCOPED_REVIEW_TIMEOUT_SECONDS`, `READING_SCOPED_REVIEW_MAX_COMPLETION_TOKENS`, `DIAGNOSTIC_LLM_LOG_ATTEMPTS` and shared provider/model fallback for bank operations |
| Database | Historical Reading attempt items, operations, responses, evaluations, phase receipts, phases, reports and bank rows. Migration 022 also removes the `reading_deliveries`, `reading_drafts`, `reading_submissions`, `reading_save_receipts` and `reading_prefetch` tables, their obsolete guard functions and the challenge index. |

The migration preserves accounts, profiles, writing and listening records and roadmap associations. It retains combined report IDs and withholds an old combined placement after its Reading evidence is retired. Opening an active combined diagnostic with a retired Reading attempt creates a current Reading attempt alongside its existing writing and listening attempts. Earlier migrations remain in sequence for reproducible PostgreSQL upgrades. Historical investigations live in the archive. The shared single-task Reading schema remains in learning-plan practice, a separate product flow.

## Current execution flow

```text
New bank candidate → UUID journal → pinned v2.6.0 routes and blueprint
→ weighted allocation → passage output and validation → optional length repair
→ frozen passage and sentence index → question output and validation
→ full blind solve and educational criticism → evidence and finding validation
→ scoped question patch if needed → fresh full blind review
→ shared approval and duplicate checks → bank decision and final report
```

The allocator chooses feasible families and stable question slots before dispatch. It enforces difficulty, competency, family, extractive and selected-unit limits. The reviewer receives all public questions, options and frozen paragraphs. Author answers, justifications and citations stay on the backend. Approval rechecks the approved revision against the allocated assessment and its own review. The learner receives the paired modules and the backend scores the 20 responses against 70 weighted points. The combined report uses the stable scored Reading item IDs and competencies for roadmap evidence.

Rejected candidates use the same journal. The raw response is saved before decode, with subsequent validation and decision events linked to it. An interrupted review resumes on its original pinned input and remaining budgets. A regenerated candidate links back to its predecessor and gets a new directory.

## Attempt logging

Every journal includes `README.md`, `timeline.md`, `attempt.json` and numbered event files under `YYYY/MM/DD/attempt-<uuid>/`. Reports use the process's local timezone and preserve the UTC timestamp and offset in structured records. The timeline appends events. Immutable response records are synced before the atomic metadata and Markdown snapshots advance.

The journal retains rejected prose, question sets and author keys, raw and normalized reviewer results, scoped changes, before-and-after questions, evidence citations and actionable rejection diagnostics. The writer strips credentials and URLs. Compose shares a private named volume across the API and worker, and restart reconciliation uses the database's decision if a worker stopped after committing approval. The attempt-logging guide includes an excerpt from a rejected offline run and the inspection and archival procedures. [Attempt logging guide](attempt-logging.md)

## Critical fixes and coverage

| Defect and cause | Change | Offline coverage |
| --- | --- | --- |
| Incorrect author keys or a reviewer verdict could survive when review omitted a slot or fell back to author evidence | `bank.py`, `review_contract.py`, `assembly.py` and `validation.py` require independently solved slots, compare both answers and block unverified evidence | Clean acceptance, wrong keys, invalid schema, missing answers and evidence, ambiguous and unanswerable slots |
| Advisory text and unsupported findings distorted educational decisions | The reviewer contract and `decisions.py` require findings tied to public question IDs and evidence. Severity drives approval and difficulty findings identify the defect. | Advisory-only acceptance and planted ambiguity, unsupported inference, distractor, leakage, competency and difficulty cases |
| Invalid citations, partial synthesis and incorrect antecedents could pass projection | `assembly.py` and `validation.py` resolve the indexed sentence or exact excerpt, verify answer extraction, check matching-paragraph evidence, establish the target before its expression and require distinct synthesis paragraphs | Invalid paragraph and sentence IDs, unsupported extracts, invalid referent, missing synthesis spans and full-passage absence claims |
| Scoped correction could change unaffected questions or reuse the earlier review | `scope.py`, `bank.py` and the refinement prompt compute the affected dependency scope and enforce frozen prose, unchanged IDs and fresh review | Scoped replacement, immutable-passage and unrelated-slot regressions plus fresh full review and shared approval after repair |
| Passage repairs consumed calls without improving length | Historical B2 counts showed 314→311→311 and 280→280→280, followed by 345→373 with the last reply malformed. All eight responses ended with `stop`. `bank.py` measures progress toward the hard range and targets specific paragraphs. | Underlength, overlength, no-progress repair, immutable unaffected prose and complete rejection journals |
| Recovery could restart with changed limits or resend work without a durable reservation | `bank.py`, `worker.py` and `attempt_log.py` persist frozen input, budgets and operation reservations. Claim locks exclude concurrent owners. | Review and refinement recovery, deadline and retry exhaustion, concurrent claims, interruption, duplicate approval and failed journal persistence |
| Benchmark results conflated structure and educational correctness | `reviewer_benchmark.py` counts decisions from structured records and tracks inconclusive runs and error origins separately. | One-call and split-call mocks gave identical metrics across 12 cases. The split design used twice the review calls. [Benchmark results](reviewer-benchmark.md) |

## Verification

The regression suites ran with deterministic replies or mocked transport and isolated disposable PostgreSQL schemas. The listening fixtures used eSpeak from a cached image with networking disabled.

| Check | Result |
| --- | --- |
| Backend unit and integration suite | 438 passed, zero skipped. Starlette emitted one dependency deprecation warning. |
| Focused Reading contracts and attempt logging | 72 passed, covering malformed content, review gates, retry lineage, local time, interruption, refinement and the database upgrade |
| Complete offline Reading lifecycle | C1 generation through approval, weighted B2/C1 delivery and scoring, recovery, concurrent claims and duplicate rejection passed |
| Database upgrade | Fresh schema and migration of populated mixed-skill schemas passed using disposable PostgreSQL 16 |
| Shared skills | Combined diagnostics and roadmap practice passed, and the separate Writing skill suite passed all 10 tests |
| Browser | Standalone weighted Reading, standalone writing, and combined diagnostics with both writing configurations passed in local Chromium with synthetic fixtures. The combined journey also verified the Persian interface at a mobile viewport. |
| Journal storage | Shared Compose mount verified. A test marker persisted across two disposable containers using the same volume. The standalone inspection command found the approved C1 journal. |
| Static checks and build | Ruff, mypy for 100 source files, Python compilation, browser script syntax, ESLint, TypeScript and the network-disabled Next.js production build passed |
| Working tree | `reading-skill-revise` contains unstaged implementation changes. `git diff --check` and the staged whitespace check passed. Credentials, `.env`, `key.txt` and permanent provider settings were preserved. Runtime artifacts and credentials are ignored by Git. |

```text
Live inference requests: 0
External API credits consumed: $0
Live testing: NOT PERFORMED
```

## Remaining risks

Offline fixtures verify the backend's response to planted defects. Reviewer accuracy, evidence sufficiency, difficulty judgments and the value of splitting reviewer calls remain uncalibrated against real model output. Exact span validation establishes where the quoted text occurs. Semantic support for a non-extractive answer and whether synthesis requires both citations still depend on educational judgment. A provider crash boundary can leave the outcome of an already-dispatched request unknown. Recovery charges the reservation to the attempt budget. Journal retention depends on the configured volume and its backups. Applying migration 022 retires historical Reading records and requires restocking the weighted bank. Production databases were outside the verification scope.
