# Reading v2.6.0

New diagnostics use one C1 passage in a 15-minute session with 8–10 questions. The passage contains 600–950 words in 7–11 paragraphs. Questions sample at least six Reading competencies and at least two formats. Existing two-passage attempts continue with their original B2 and C1 modules and 30-minute timer.

Correct answers are worth 2 points at A2, 3 at B1, 4 at B2, 5 at C1 and 6 at C2. The placement cut for each band adds the maximum points from lower bands to the points for two correct answers at that band. If the single passage delivers only one question at that band, one correct answer there is sufficient to meet the band requirement. The report uses A1 as the fallback when there are no valid answers. Timing and placement thresholds are provisional.

## Bank execution

The worker pins the active blueprint, then authors, measures and freezes the passage. Suitability ranks strong findings first, then moderate, unknown and unsuitable findings. Discovery can challenge any finding using passage evidence. Every legal competency and family remains available. When no usable suitability findings survive, discovery relies on the passage and assessment contract.

Suitability records are validated individually. The backend derives compatible families and paragraph references. A record can cite every valid sentence in the passage and include up to 20 concepts of 800 characters each and a justification of up to 1,200 characters. Prompts ask for concise observations. Duplicate citations and identical concepts are deduplicated. Repairs request only missing or defective records, retaining validated judgments. Remaining gaps are marked unknown.

Initial discovery can return up to 24 candidates and supplemental discovery up to ten. Opportunity concepts allow 500 characters, reasoning and evidence explanations 600, and decisive evidence up to 12 sentence IDs. Opportunity review reasons allow 800 characters. Discovery and qualification repairs carry the rejected record, exact field, actual value, expected constraint, relevant passage context, available identifiers and unaffected records. The reviewer independently solves answer-neutral proposals from the passage. Corrections can reference the reviewer's own rejected verdict. A semantic revision or difficulty reclassification must earn fresh independent approval.

Allocation checks atomic task packages, difficulty quotas, competency coverage, the family mix, extractive limits and conflicts. When a full allocation fails, the backend finds a jointly selectable partial set and reports its gaps and blocked packages to guide supplemental discovery. The exact allocation and partial-set searches have separate limits. The attempt log identifies a search that reached its limit.

Recovery gives passage authoring, suitability, discovery, qualification, question authoring and final review separate limits, defaulting to three attempts, including the initial call. Passage authoring, suitability, discovery, qualification and question authoring can use higher configured limits. The module operation, HTTP request and deadline budgets take precedence. Suitability reserves one call apiece for discovery, qualification, question authoring and final review. Final review recovery uses the remaining attempts for the frozen questions. If the remaining calls can support a reviewer-directed paragraph repair and requalification, the worker can reserve that work in place of another discovery call. A passage edit retires sentence IDs in rewritten paragraphs. Opportunities with unchanged citations can be carried forward for fresh independent review against the revised whole. Full passage regeneration is the last passage recovery step.

`READING_MAX_CALLS_PER_MODULE` defaults to 32 operations, `READING_MAX_HTTP_ATTEMPTS` defaults to 48 requests, and `READING_QUESTION_REFINEMENTS` defaults to 6. Each candidate retry starts a fresh session with a new session ID and reset operation, HTTP, deadline and stage-attempt budgets; earlier candidates do not consume its limit. These limits remain configurable and still bound each session. Before refining, the worker reserves enough calls to recheck revised answers and run an independent solve. The live diagnostic and manual replenishment default to C1. Use `--blueprint B2` for an explicit B2 run or `--campaign` in the live diagnostic to run both blueprints.

Question authoring uses independently approved opportunities. When the wording of a keyed choice or matching option changes, a separate reviewer compares it with the approved answer in the context of the whole passage, the exact stem and competing options. The reviewer returns `equivalent`, `not_equivalent` or `ambiguous`, with the decisive sentence IDs. An equivalent result accepts the wording. A different or ambiguous answer triggers a repair scoped to the affected question. The approved meaning can change only through independently approved opportunity selection. By default, the blind reviewer solves and critiques the final set without access to the keys or wording verdicts.

Set `READING_INDEPENDENT_REVIEW_ENABLED=false` to skip the final provider solve and use the authored keys. The bank records the bypass and still checks answer wording, evidence and duplicates. The frontend receives the same assessment payload in either mode.

Bank admission rejects exact duplicate passages. Exact identity uses case and whitespace normalization and preserves punctuation. Existing stored hashes are immutable, and candidate-to-archive comparisons recompute identity from frozen prose. A five-word shingle score at or above 0.72 triggers contextual comparison. The reviewer distinguishes materially repeated content from shared language. Pair eligibility uses contextual review for flagged similarities, overlapping questions or extractive answers, shared semantic clusters and a requested counterpart. Genre and topic labels can guide planning. Confirmed duplication, answer leakage or duplicated reasoning blocks the affected use. Required comparisons with no conclusive verdict remain unresolved and can resume within the pinned budget. Delivery uses stored pair verdicts and deterministic checks. The attempt journal records normalized answer comparisons, semantic verdicts, shingle scores and recovery decisions.

## Reading scope and evidence

Reading scope describes the context needed to solve the question. The backend assigns full-passage scope for overall meaning, synthesis, author stance or purpose, and judgment tasks. Decisive evidence uses sentence IDs or excerpts at known locations. The resolver tries exact wording first, then accepts a unique case-only match. A sentence ID or a longer exact surrounding quotation can disambiguate a repeated excerpt. Ambiguity produces a targeted repair with matching sentence IDs. Final offsets and text come from the frozen passage. Identical locations are deduplicated and conflicting span IDs are rejected. R09 synthesis requires decisive support from separate paragraphs. Absence judgments require a full search and explanations for the absence of both support and contradiction. Reference items support a later referent when both independent reviews identify the same grammatical relationship and frozen location.

## Typed answers

Short answer and completion remain extractive and allow up to twelve words. A short-answer key can gain an independently verified equivalent extract at generation time when the reviewer also confirms the approved answer and cites the passage wording. Scoring uses only frozen approved variants, normalized for casing, Unicode and typographic punctuation, spacing, and enclosing quotation marks on a learner transcription. Objective option and judgment keys still use exact IDs.

An optional future scoring path could target genuinely open-ended questions with explicitly authored rubrics. It would run only on unresolved responses to opted-in questions after deterministic checks, under a separate latency and request budget. A reviewer would assess the response against the question, frozen passage and approved rubric, cite evidence, and return a bounded correct, incorrect or unresolved result. Unresolved responses would need an adjudication policy. Calibration against labeled learner responses would precede use in placement.

## Compatibility and offline verification

Migration 026 adds single-passage delivery to configuration snapshot 6. Attempts already pinned to snapshot 6 without a delivery mode keep their B2/C1 pairing and placement rules. Generation still uses the pinned blueprint and skill hashes for both bands. Archived provider recordings remain available for focused regression tests. Full wire replay also requires the resource and recovery settings stored in its recording.

The system-local attempt journal records raw suitability responses, row validation and automatic corrections, targeted repair instructions, retained and unknown competencies, and the decision to continue. It also records discovery, qualification, allocation, questions and final review. Offline fixtures replay all four suitability responses from the December 30 GapGPT campaign.

Run `RUN_LIVE_AI_TESTS=0 pytest backend/tests/test_reading*.py` from the repository root. Set `PROFILE_TEST_DATABASE_URL` to a disposable local PostgreSQL database to exercise migrations, worker recovery and the learner API. The suite creates isolated schemas and blocks external network access in offline tests.

- [Deterministic and semantic validation audit](validation-audit.md)
- [Attempt logging and sanitized example](attempt-logging.md)
- [Provider settings](provider-compatibility.md)
- [Reviewer benchmark](reviewer-benchmark.md)
- [Historical reports](archive/README.md)
