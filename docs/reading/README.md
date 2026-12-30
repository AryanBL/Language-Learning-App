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

The worker pins the active blueprint, then authors, measures and freezes the passage. Suitability ranks strong findings first, then moderate, unknown and unsuitable findings. Discovery can challenge any finding using passage evidence. Every legal competency and family remains available. When no usable suitability findings survive, discovery relies on the passage and assessment contract.

Suitability records are validated individually. The backend derives compatible families and paragraph references. A record can cite every valid sentence in the passage and include up to 20 concepts of 800 characters each and a justification of up to 1,200 characters. Prompts ask for concise observations. Duplicate citations and identical concepts are deduplicated. Repairs request only missing or defective records, retaining validated judgments. Remaining gaps are marked unknown.

Initial discovery can return up to 24 candidates and supplemental discovery up to ten. Opportunity concepts allow 500 characters, reasoning and evidence explanations 600, and decisive evidence up to 12 sentence IDs. Opportunity review reasons allow 800 characters. Discovery and qualification repairs carry the rejected record, exact field, actual value, expected constraint, relevant passage context, available identifiers and unaffected records. The reviewer independently solves answer-neutral proposals from the passage. Corrections can reference the reviewer's own rejected verdict. A semantic revision or difficulty reclassification must earn fresh independent approval.

Allocation checks atomic task packages, difficulty quotas, competency coverage, the family mix, extractive limits and conflicts. When a full allocation fails, the backend finds a jointly selectable partial set and reports its gaps and blocked packages to guide supplemental discovery. The exact allocation and partial-set searches have separate limits. The attempt log identifies a search that reached its limit.

Recovery gives passage authoring, suitability, discovery, qualification, question authoring and final review independent limits of up to three attempts, including the initial call. The module operation, HTTP request and deadline budgets take precedence. Suitability reserves one call apiece for discovery, qualification, question authoring and final review. Final review recovery uses the remaining attempts for the frozen questions. If the remaining calls can support a reviewer-directed paragraph repair and requalification, the worker can reserve that work in place of another discovery call. A passage edit retires sentence IDs in rewritten paragraphs. Opportunities with unchanged citations can be carried forward for fresh independent review against the revised whole. Full passage regeneration is the last passage recovery step.

Question authoring uses the selected, independently approved opportunities. The final blind reviewer receives the complete passage, question wording, options and response rules. The backend checks answer agreement, candidate validity and reviewer findings, then runs the duplicate and database compatibility gates. A final-review defect can trigger a scoped question edit or selection of another approved opportunity. The backend re-reviews the resulting module after a semantic edit.

## Reading scope and evidence

Reading scope describes the context needed to solve the question. The backend assigns full-passage scope for overall meaning, synthesis, author stance or purpose, and judgment tasks. Decisive evidence uses sentence IDs or exact excerpts at known locations. R09 synthesis requires decisive support from separate paragraphs. Absence judgments require the full search and explanations for the absence of both support and contradiction. Extractive items require a unique verbatim answer of at most six words within the cited evidence.

## Compatibility and offline verification

Migration 023 updates bank eligibility and the database scoring guard. New attempts pin configuration snapshot 6, the revised B2 and C1 blueprint hashes, and the current scoring and routing policies. Pre-change bank stock, in-progress attempts, and full wire replay traces carry an earlier contract and cannot run under the revised pipeline. The migration fills the revised coverage fields on saved reports using their stored outcomes. Historical scores and placements keep their original policy. Archived provider recordings remain available for focused regression tests.

The system-local attempt journal records raw suitability responses, row validation and automatic corrections, targeted repair instructions, retained and unknown competencies, and the decision to continue. It also records discovery, qualification, allocation, questions and final review. Offline fixtures replay all four suitability responses from the December 30 GapGPT campaign.

Run `RUN_LIVE_AI_TESTS=0 pytest backend/tests/test_reading*.py` from the repository root. Set `PROFILE_TEST_DATABASE_URL` to a disposable local PostgreSQL database to exercise migrations, worker recovery and the learner API. The suite creates isolated schemas and blocks external network access in offline tests.

- [Attempt logging and sanitized example](attempt-logging.md)
- [Provider settings](provider-compatibility.md)
- [Reviewer benchmark](reviewer-benchmark.md)
- [Historical reports](archive/README.md)
