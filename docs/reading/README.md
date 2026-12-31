# Reading v2.6.0

A diagnostic pairs one B2 passage and one C1 passage in a single timed phase. Each passage contains 600–950 words in 7–11 paragraphs, with a target of 750 words, and has ten questions covering at least six of the nine Reading competencies. The bank chooses concepts and question families for the individual passage. Grouped tasks are allocated together. Each passage has at least two formats, up to six multiple-choice items and up to four extractive items. Extractive items can assess explicit detail, contextual vocabulary or argument.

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

`READING_MAX_CALLS_PER_MODULE` defaults to 16 operations and accepts 2 to 20. Authoring needs five content operations, and a module that can still be repaired after independent review needs three more for refinement, answer-meaning review and the blind solve. A run that spends one retry each on the passage draft, suitability and opportunity review reaches its first blind review in ten operations, so the default leaves room for that repair rather than exhausting the module on generation. A second discovery revision consequently runs only when the remaining operations can still hold that repair reserve; otherwise the module stops with the operations it used rather than spending them all on allocation. A refinement is admitted only when the whole post-refinement chain fits, so a module is never refined into a state where its answers cannot be re-checked. `READING_MAX_HTTP_ATTEMPTS` independently caps transport attempts, and `READING_MODULE_DEADLINE_SECONDS` bounds the whole module. Compose forwards all three, so raising the operation budget is an `.env` change rather than a code change.

Question authoring uses independently approved opportunities. When the wording of a keyed choice or matching option changes, a separate reviewer compares it with the approved answer in the context of the whole passage, the exact stem and competing options. The reviewer returns `equivalent`, `not_equivalent` or `ambiguous`, with the decisive sentence IDs. An equivalent result accepts the wording. A different or ambiguous answer triggers a repair scoped to the affected question. The approved meaning can change only through independently approved opportunity selection. The blind reviewer still solves and critiques the final set without access to the keys or wording verdicts.

Bank admission rejects exact duplicate passages. Exact identity uses case and whitespace normalization and preserves punctuation. Existing stored hashes are immutable, and candidate-to-archive comparisons recompute identity from frozen prose. A five-word shingle score at or above 0.72 triggers contextual comparison. The reviewer distinguishes materially repeated content from shared language. Pair eligibility uses contextual review for flagged similarities, overlapping questions or extractive answers, shared semantic clusters and a requested counterpart. Genre and topic labels can guide planning. Confirmed duplication, answer leakage or duplicated reasoning blocks the affected use. Required comparisons with no conclusive verdict remain unresolved and can resume within the pinned budget. Delivery uses stored pair verdicts and deterministic checks. The attempt journal records normalized answer comparisons, semantic verdicts, shingle scores and recovery decisions.

## Reading scope and evidence

Reading scope describes the context needed to solve the question. The backend assigns full-passage scope for overall meaning, synthesis, author stance or purpose, and judgment tasks. Decisive evidence uses sentence IDs or excerpts at known locations. The resolver tries exact wording first, then accepts a unique case-only match. A sentence ID or a longer exact surrounding quotation can disambiguate a repeated excerpt. Ambiguity produces a targeted repair with matching sentence IDs. Final offsets and text come from the frozen passage. Identical locations are deduplicated and conflicting span IDs are rejected. R09 synthesis requires decisive support from separate paragraphs. Absence judgments require a full search and explanations for the absence of both support and contradiction. Reference items support a later referent when both independent reviews identify the same grammatical relationship and frozen location.

## Typed answers

Short answer and completion remain extractive and allow up to twelve words. A short-answer key can gain an independently verified equivalent extract at generation time when the reviewer also confirms the approved answer and cites the passage wording. Scoring uses only frozen approved variants, normalized for casing, Unicode and typographic punctuation, spacing, and enclosing quotation marks on a learner transcription. Objective option and judgment keys still use exact IDs.

An optional future scoring path could target genuinely open-ended questions with explicitly authored rubrics. It would run only on unresolved responses to opted-in questions after deterministic checks, under a separate latency and request budget. A reviewer would assess the response against the question, frozen passage and approved rubric, cite evidence, and return a bounded correct, incorrect or unresolved result. Unresolved responses would need an adjudication policy. Calibration against labeled learner responses would precede use in placement.

## Compatibility and offline verification

Migration 023 updates bank eligibility and the database scoring guard. New attempts pin configuration snapshot 6, the revised B2 and C1 blueprint hashes, and the current scoring and routing policies. Pre-change bank stock, in-progress attempts, and full wire replay traces carry an earlier contract and cannot run under the revised pipeline. The migration fills the revised coverage fields on saved reports using their stored outcomes. Historical scores and placements keep their original policy. Archived provider recordings remain available for focused regression tests.

The system-local attempt journal records raw suitability responses, row validation and automatic corrections, targeted repair instructions, retained and unknown competencies, and the decision to continue. It also records discovery, qualification, allocation, questions and final review. Offline fixtures replay all four suitability responses from the December 30 GapGPT campaign.

Run `RUN_LIVE_AI_TESTS=0 pytest backend/tests/test_reading*.py` from the repository root. Set `PROFILE_TEST_DATABASE_URL` to a disposable local PostgreSQL database to exercise migrations, worker recovery and the learner API. The suite creates isolated schemas and blocks external network access in offline tests.

- [Deterministic and semantic validation audit](validation-audit.md)
- [Attempt logging and sanitized example](attempt-logging.md)
- [Provider settings](provider-compatibility.md)
- [Reviewer benchmark](reviewer-benchmark.md)
- [Historical reports](archive/README.md)
