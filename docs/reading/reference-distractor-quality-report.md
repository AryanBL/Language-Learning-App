# Reading v2.6.0 reference and distractor quality

## Campaign findings

Both GapGPT C1 candidates reached question feasibility and failed the allocated R06 slot, `q-a-10`. *What We Choose to Remember* passed the length gate at 716 words after one repair. *What the Streets Remember* passed at 665 words on its first draft. The lifecycle summary now reports `question_feasibility` as the first blocking stage and counts all seven operations across the two attempts. [Campaign chronology](gapgpt-c1-light-20261228/campaign-report.md) · [Corrected lifecycle results](gapgpt-c1-light-20261228/lifecycle-results.json)

- **What We Choose to Remember.** The reviewer correctly resolved the opening “It” in paragraph D’s sixth sentence to “The line.” “A new storm” supplies a later setting, “the reason” is the object of “supported,” and “later kindness” is an outcome. These alternatives were weak for different reasons. The response also put “The line” in the distractor array, so the former binary check collapsed the relation and option defects into `invalid_distractors`.
- **What the Streets Remember.** The threshold proposal cited lowercase “the threshold” in a sentence that begins “The threshold.” The museum proposal correctly resolved “Its” to “the little museum.” A valley town supplies the setting, and the cap and slate are contents of its display case. The third proposal named the second “it” in its explanation, and the former contract could identify only the sentence. Its “a small room” alternative also lacked a verbatim match in the passage.

## Occurrences and contracts

`ReferenceTarget` records the exact `text`, `paragraph`, `sentence_id`, `start`, and `end`. The two offsets count Unicode code points in the original paragraph, starting at zero. The end is exclusive. Feasibility receives a list of exact pronoun coordinates keyed by sentence so the author can copy the chosen occurrence. The backend verifies the passage version, declared sentence and paragraph, sentence boundaries, word boundaries, and exact substring. Repeated matches elsewhere in the sentence or passage can each have their own coordinates.

Each reference review gets the full passage with the chosen occurrence wrapped in `<u>` in a presentation copy. Final blind review also gets the highlighted paragraph beside the complete passage. Rendered markup never enters the frozen prose, the sentence index, its hash, or stored evidence coordinates. The question draft records the selected `candidate_id`; the public stem uses the occurrence number when the expression repeats within a sentence.

Each authoring distractor now carries exact passage text, initial plausibility, shared features, an elimination explanation, and frozen sentence IDs. Each independent distractor evaluation carries an `option_id`, `grammatically_compatible`, `semantically_compatible`, `contextually_plausible`, `ruled_out`, `difficulty_appropriate`, an explanation, and elimination sentence IDs. The independently resolved mention goes in `resolved_antecedent`. Reviewer labels identify the blind option order, and repair maps those labels back to the affected authoring fields. Approved references bind the review to the frozen passage version and allocated difficulty.

## Generation, evaluation, and approval

The feasibility instruction asks the author to resolve the target’s role, agreement, intended antecedent, and discourse relation, then find three competing interpretations that a reader could initially consider. Each alternative needs a reason it fits and a passage clue that removes it as a defensible answer. Feasibility can signal that the passage lacks three credible alternatives and supply a coherent paragraph-repair objective when available.

The existing reference-review call receives the allocated CEFR level and tests grammar, semantic role, contextual plausibility, elimination, and difficulty. A2 allows straightforward clues. B1 expects attention to nearby context. B2 expects careful interpretation. C1 expects discourse-level competition, while C2 expects precise linguistic discrimination. Each level requires understandable, grounded alternatives and one defensible answer using only the passage.

The backend independently requires four distinct grounded choices, exactly three evaluated incorrect option IDs, resolvable citations, and agreement on the exact antecedent. Every distractor must meet all five review criteria and carry a specific explanation. Conflicting antecedent judgments for the same occurrence block approval. A reply that evaluates all four option IDs with one redundant row for the independently resolved answer is journaled as received. The backend removes that one redundant row before canonical validation. Missing, duplicate, and substituted incorrect-option IDs still block approval.

## Targeted repair

| Defect | Repair |
| --- | --- |
| Invalid target or antecedent location | Correct the defective coordinates and recheck support against the frozen passage |
| Ambiguous target occurrence | Select one occurrence using exact offsets |
| Grammatical or semantic mismatch, implausibility, or difficulty mismatch | Replace the affected alternative with a supported competitor |
| Duplicate, overlapping, or unsupported alternative | Replace the defective option and cite its elimination evidence |
| Alternative remains defensible | Reassess the option and decline the opportunity if ambiguity remains |
| Multiple defensible antecedents | Reject the occurrence and use a coherent passage revision when the existing recovery path allows one |

An uncovered slot can use one scoped candidate repair and a fresh independent reference review within the remaining feasibility, review, HTTP, and module budgets. The backend limits edits to declared defects and retains valid mentions, the candidate ID, the slot and its allocation, and unaffected alternatives. A valid option set for the slot avoids the extra call. During Phase 4, a distractor-only repair can select a prequalified replacement set with the same relationship and supporting sentences, and the revised question still receives fresh blind review. Insufficient budget or a failed review leaves the question unapproved.

## Offline verification

The sanitized fixtures retain both exact frozen passages and the recorded proposals and review judgments. Offline annotations exercise the current contract and distinguish recorded observations from simulated repairs. Tests cover two and three repeated occurrences, repeated expressions across paragraphs, Unicode and punctuation, wrong offsets and sentence boundaries, stale versions, answer exclusion, option grounding and overlap, each quality dimension, A2 and C1 expectations, both campaign failures, and scoped repair success, drift, failure, and exhaustion. The regression suite also exercises existing B2 and C1 lifecycles, Phase 1–4 behavior, review recovery, and wire replay. [Reference quality regression tests](../../backend/tests/test_reading_reference_quality.py) · [Sanitized campaign fixtures](../../backend/tests/fixtures/reading_gapgpt_c1_references.json)

The Reading, diagnostics, routing, logging, and text transport suites passed **469 tests** with `RUN_LIVE_AI_TESTS=0` and disposable local PostgreSQL. Pytest reported one dependency deprecation warning from Starlette. Ruff and `git diff --check` passed on the changed files.

## Remaining limitations

Semantic plausibility, elimination strength, and CEFR fit remain independent reviewer judgments. The backend verifies identities, offsets, coverage, and whether citations resolve. Offline replays verify the gates and repair behavior. Live model reliability was outside this evaluation, and no provider requests or credits were used.

An antecedent quote must still be unique within its declared sentence. A Phase 4 distractor-only repair depends on an independently qualified replacement set for the same occurrence. Drafts and pending attempts saved with the older internal reference contract cannot resume under the new contract. The accepted public passage and evidence formats require no migration.
