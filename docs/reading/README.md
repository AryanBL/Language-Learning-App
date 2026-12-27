# Reading v2.6.0

Reading v2.6.0 serves a single timed assessment with a B2 passage and a C1 passage. Each passage supplies ten scoring items allocated across A1 through C2. The learner submits one saved revision. The backend computes the weighted score and records the evidence before requesting feedback.

## Bank execution

The foreground worker rechecks demand while holding a PostgreSQL band lock. A new generation attempt creates a private journal and resolves v2.6.0 stage configuration and a pinned blueprint. The block allocator chooses feasible question families, ties each slot to its competency and difficulty, and validates family, extraction, selection and coverage constraints before authoring begins. B2 and C1 use the expanded definitions in the skill's `blueprints/` directory.

The authoring stages generate, measure and if necessary repair a passage. The worker freezes the validated passage and its sentence index before asking for the allocated questions. It stores raw responses before decoding and typed responses before proceeding. The backend assembles stable IDs and validates the passage, allocation, keys and evidence before blind review.

The reviewer gets the complete passage, the indexed sentences, all public questions, options and the competency definitions. It solves every slot first and then evaluates the assessment. The same response carries independently anchored answers and severity-classified findings. Finding targets and evidence references must resolve against the public packet. Minor findings appear as advisory feedback.

A question-level defect may trigger a scoped patch. The backend computes scope from the affected slots and their matching-bank dependencies. Patches contain only the requested question slots. A new candidate is needed when the passage contains the defect. Each revision of a frozen candidate goes through full blind review and the same approval function as the first version. Approval rechecks the allocation, candidate and reviewer verdict, then runs the duplicate and database compatibility gates.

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
