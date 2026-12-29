# Reading v2.6.0

A diagnostic pairs one B2 passage and one C1 passage in a single timed phase. Each passage contains 600–950 words in 7–11 paragraphs, with a target of 750 words, and has ten questions covering at least six of the nine Reading competencies. The bank chooses concepts and question families for the individual passage. Grouped tasks are allocated together, and each passage has at least three families and one extractive question. Extractive items can assess explicit detail, contextual vocabulary or argument, so the extractive requirement does not make any single competency mandatory.

| Question difficulty | B2 passage | C1 passage | Points per correct answer | Placement cut |
| --- | ---: | ---: | ---: | ---: |
| A1 | 0 | 0 | — | 0 |
| A2 | 3 | 2 | 2 | 4 |
| B1 | 2 | 2 | 3 | 16 |
| B2 | 2 | 2 | 4 | 30 |
| C1 | 1 | 2 | 5 | 48 |
| C2 | 2 | 2 | 6 | 65 |

The maximum is 77 points. Placement uses the highest cut met with at least two correct answers at that band. Zero correct answers yields A1. If there are no valid answers, the report marks A1 as a fallback with insufficient assessment evidence. Competencies without valid response evidence appear as unassessed. The timing and thresholds remain provisional pending calibration with representative learners.

## Bank execution

The worker pins the active blueprint, then authors, measures and freezes the passage. Suitability identifies viable concepts and families. Discovery can examine overlooked pairings when the suitability estimate projects a shortfall. Initial discovery can return up to 24 candidates and supplemental discovery up to ten. Opportunity concepts allow 500 characters, reasoning and evidence explanations 600, and decisive evidence up to 12 sentence IDs. Suitability justifications allow 600 characters and opportunity review justifications allow 800.

Individual discovery records and review verdicts are validated against the frozen passage. A malformed record is logged with its original content, field, constraint, actual value and relevant passage sentences. Repairs address the affected records, including any members needed to re-form a grouped task. The independent reviewer solves opportunities from the passage and answer-neutral concept descriptions. A reviewer response correction includes the field and constraint without copying a prior answer into the review request. A semantic revision or difficulty reclassification must earn its own independent approval.

Allocation checks atomic task packages, difficulty quotas, competency coverage, the family mix, extractive limits and conflicts. When a full allocation fails, the backend finds a jointly selectable partial set and reports its gaps and blocked packages to guide supplemental discovery. The exact allocation and partial-set searches have separate limits. The attempt log identifies a search that reached its limit.

Recovery uses the remaining stage, operation, provider request and deadline budgets. The backend reserves a question-authoring call and final blind review after qualification. If the remaining calls can support a reviewer-directed paragraph repair and requalification, the worker can reserve that work in place of another discovery call. A passage edit retires sentence IDs in rewritten paragraphs. Opportunities with unchanged citations can be carried forward for fresh independent review against the revised whole. Full passage regeneration is the last passage recovery step.

Question authoring uses the selected, independently approved opportunities. The final blind reviewer receives the complete passage, question wording, options and response rules. The backend checks answer agreement, candidate validity and reviewer findings, then runs the duplicate and database compatibility gates. A final-review defect can trigger a scoped question edit or selection of another approved opportunity. The backend re-reviews the resulting module after a semantic edit.

## Reading scope and evidence

Reading scope describes the context needed to solve the question. The backend assigns full-passage scope for overall meaning, synthesis, author stance or purpose, and judgment tasks. Decisive evidence uses sentence IDs or exact excerpts at known locations. R09 synthesis requires decisive support from separate paragraphs. Absence judgments require the full search and explanations for the absence of both support and contradiction. Extractive items require a unique verbatim answer of at most six words within the cited evidence.

## Compatibility and offline verification

Migration 023 updates bank eligibility and the database scoring guard. New attempts pin configuration snapshot 6, the revised B2 and C1 blueprint hashes, and the current scoring and routing policies. Pre-change bank stock, in-progress attempts, and full wire replay traces carry an earlier contract and cannot run under the revised pipeline. The migration fills the revised coverage fields on saved reports using their stored outcomes. Historical scores and placements keep their original policy. Archived provider recordings remain available for focused regression tests.

The system-local attempt journal records raw discoveries, individual validation and verdicts, repair instructions, original and revised content, allocation deficits and conflicts, budget decisions, final questions and independent answers.

Run `RUN_LIVE_AI_TESTS=0 pytest backend/tests/test_reading*.py` from the repository root. Set `PROFILE_TEST_DATABASE_URL` to a disposable local PostgreSQL database to exercise migrations, worker recovery and the learner API. The suite creates isolated schemas and blocks external network access in offline tests.

- [Attempt logging and sanitized example](attempt-logging.md)
- [Provider settings](provider-compatibility.md)
- [Reviewer benchmark](reviewer-benchmark.md)
- [Historical reports](archive/README.md)
