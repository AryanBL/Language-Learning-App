# Reading v2.6.0

Reading v2.6.0 serves a single timed assessment with a B2 passage and a C1 passage. Each passage supplies ten scoring items allocated across A1 through C2. The learner submits one saved revision. The backend computes the weighted score and records the evidence before requesting feedback.

## Bank execution

The foreground worker rechecks demand while holding a PostgreSQL band lock. A new generation attempt creates a private journal and pins its blueprint. The worker authors, measures, validates and freezes the passage before discovering question opportunities across the text. An independent pass resolves defensible answers and checks feasibility. The backend selects a legal combination of approved opportunities, then the author writes the selected questions and their distractors.

The final blind reviewer receives the complete passage, the question wording, options and response rules. It independently solves all ten items, anchors evidence and reports severity-classified findings. Approval checks answer agreement, candidate validity and reviewer findings, then runs the duplicate and database compatibility gates.

A defect can trigger a scoped field edit or selection of another approved opportunity. The backend preserves unaffected questions and re-reviews the full module after each semantic edit. A passage repair requires fresh discovery and qualification against the revised text.

See the [passage-driven generation report](passage-driven-generation.md) for the blueprint contract, example authoring and repair instructions, and inference operation counts.

## Evidence

Citations use the existing paragraph letters and sentence IDs. A quotation must match the text within its named paragraph. A sentence ID resolves using its indexed offsets, including when a sentence appears twice. Negative absence claims require a search of every paragraph. Extractive evidence must contain the answer within its allowed word limit. Reference evidence must locate the expression and the selected antecedent. R09 synthesis must cite distinct paragraphs. Deterministic validation checks these requirements. The reviewer evaluates semantic support, alternative answers, synthesis sufficiency, difficulty, competency alignment and cross-item clues.

## Persistence and offline tests

The migration keeps the weighted bank, one timed phase per learner attempt, phase save receipts, accommodations, report queue and provider cooldown state. It removes older bank contents and obsolete Reading deliveries, draft tables and speculative challenge jobs. The migration retains profile and account rows, writing and listening attempts and the existing IDs of combined reports referenced by roadmaps. Historical combined placements with retired Reading evidence are marked withheld.

Review recovery uses the stored configuration, allocation, frozen document and prior candidate. PostgreSQL claim locks and the attempt directory lock exclude concurrent recovery. Call reservations are persisted before dispatch. The original operation, HTTP and deadline budgets constrain recovery.

- [Attempt logging and sanitized example](attempt-logging.md)
- [Provider settings](provider-compatibility.md)
- [Reviewer benchmark](reviewer-benchmark.md)
- [Archived passage repair analysis](passage-generation-improvements.md)
- [Runtime audit](legacy-audit.md)
- [Implementation report](implementation-report.md)
- [Historical reports](archive/README.md)

From `backend/`, run `RUN_LIVE_AI_TESTS=0 pytest`. Set `PROFILE_TEST_DATABASE_URL` to a disposable local PostgreSQL database to exercise migrations, worker recovery and the learner API. The test suite creates isolated schemas and blocks external network access in offline tests.
