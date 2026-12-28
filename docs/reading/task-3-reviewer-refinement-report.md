# Reading v2.6.0 reviewer, refinement and benchmark reliability

## December 28 contract audit

I decoded the SSE content in wire requests 002–012 and matched all 11 payloads to the saved benchmark case files. Each response contained `units`, all eight `quality` booleans and `findings`. Each contained exactly the ten requested slots, a family, an answer or judgment, an explanation, confidence and evidence for each slot. All 110 units used the solved branch. The slot-keyed transport deliberately omitted the inner `question` identifier. `unpack_review_slots` supplied it from the slot key. Assembly supplies the canonical contract ID, version, stable unit IDs and evidence provenance.

Reference and judgment evidence use different structures. A solved text unit cites exact paragraph excerpts or sentence IDs. A reference answer must locate the public expression and the selected option's antecedent. A NOT_GIVEN judgment requires a full-passage search and two absence explanations. Synthesis requires citations in separate paragraphs. The campaign's six duplicate errors came from supplying the same location once as an excerpt and once as a sentence ID. At the campaign commit the resolver incorrectly counted those as repeated spans. The Task 1 fix coalesces that verified pair and continues to reject two declarations of the same form.

The schema has one findings array. A leakage finding belongs there with `dimension: "leakage"`. A separate `cross_item_leakage_findings` field has no role in the canonical response. A leakage flag accompanied by an empty array, or an array containing only other dimensions, fails the contract. The original validator caught false flags without matching findings and missed true flags that contradicted findings.

| Wire | Case | First campaign failure | Replay with the current backend |
| --- | --- | --- | --- |
| 002 | clean | `free_of_cross_item_leakage=false` with the sole note classified as fairness | Inconclusive. Leakage is false without a leakage finding and fairness is true despite the fairness finding. |
| 003 | wrong_key | `free_of_cross_item_leakage=false` without a leakage finding | Inconclusive. In addition, CEFR is true despite CEFR findings. Some evidence refs use invented ranges, such as `d4-d6`. |
| 004 | ambiguous | `duplicate_span` on `q-a-1` from excerpt + `a1` | Inconclusive. `q-a-10` cites only paragraph g for a synthesis task. |
| 005 | unanswerable | Same `q-a-1` excerpt + `a1` collision | Incorrect acceptance. The explanation acknowledges that there is no recorded visit count, but the reviewer still selects a keyed option and reports no finding. |
| 006 | unsupported_inference | `free_of_cross_item_leakage=false` without a leakage finding | Inconclusive. Distractor quality is also true despite a distractors finding. Its `paragraph-f` evidence ref is outside the vocabulary. |
| 007 | implausible_distractor | Same `q-a-1` excerpt + `a1` collision | Incorrect acceptance. The reviewer ignores the implausible option about a railway under the moon. |
| 008 | multiple_answers | `fair_and_accessible=false` without a fairness finding | Inconclusive. Topic/genre and writing burden are also false without findings. The reviewer missed the duplicate defensible options in `q-a-5` and supplied invented evidence refs. |
| 009 | leakage | Same `q-a-1` excerpt + `a1` collision | Inconclusive. CEFR is true despite a CEFR finding. Its `paragraph-f-sentence-f4` ref is invalid, and it does not report the planted leakage. |
| 010 | difficulty | Same `q-a-1` excerpt + `a1` collision | Correct rejection by decision. The reviewer disagrees with the key on `q-a-6` and misses the planted difficulty defect on `q-a-10`. |
| 011 | competency | Same `q-a-1` excerpt + `a1` collision | Incorrect acceptance. The reviewer answers `q-a-10` from the passage without noticing the revised prompt only tests locating words. |
| 012 | advisory | `writing_burden_appropriate=false` without a writing-burden finding | Inconclusive. The distractors findings do not substantiate writing burden and one cites an invalid `stem` identifier. |
| — | invalid_evidence | Local `excerpt_not_found` on the deliberately fabricated author citation | Correct structural rejection without review. |

The five quality failures happened before evidence assembly in the campaign. The later invalid evidence refs were identified by inspecting the raw findings and replaying assembly separately. The other provider probes were execution failures. OpenRouter returned 429 and the Flint probe returned 400 over an incompatible reasoning setting. The four recorded B2/C1 generation lifecycles ended before independent review.

## Canonical review and approval

The production operation uses one call. Independent solving receives the full frozen passage, all questions and options including matching banks, and the paragraph and sentence identifiers. Educational criticism records findings separately within the same response. The reviewer packet omits generator answers, justifications, selected evidence and expectations. Reviewer retry feedback is built from the public projection and the reviewer response's own defects.

A quality flag is false exactly when its corresponding dimension has a finding. The backend rejects contradictions in either direction and reports the flag path and any matching finding indexes. A leakage finding must identify at least two distinct question slots, and the explanation must identify the clue and how it exposes the other answer. Targets and supplied evidence identifiers resolve against the frozen review packet. Unresolved or repeated identifiers fail the contract. The strict transport schema advertises the same available identifiers.

- **Blocking** rejects scoring-invalid items. Explicit ambiguity and answerability findings require this severity. UNSOLVED ambiguity, unanswerability, insufficient evidence and external knowledge also cause rejection.
- **Major** rejects a material educational defect even if the independent answers match.
- **Advisory** records a warning. A consistent advisory-only review can be approved after all other gates pass.
- A mechanically invalid review stays inconclusive. The backend checks coverage, evidence, evidence provenance and solved/unsolved consistency before using the response to judge the candidate. A contract-valid answer that disagrees with the key rejects the candidate.
- Archived `critical` and `minor` values decode as `blocking` and `advisory` with the same approval effect. No findings are inferred from flags or from free text. Backend approval also requires deterministic candidate validation, duplicate checks and bank compatibility.

## Rejection feedback and scoped refinement

Feedback records carry stage, code, affected object, field path, constraint, observed defect, passage context, available identifiers, correction, immutable fields and recoverability. Reference feedback includes the target expression, proposed antecedent and frozen paragraphs containing their grammatical context. Duplicate diagnostics preserve both citation paths and resolved spans with paragraph and sentence IDs and offsets. Synthesis feedback includes every frozen paragraph so a repair can find the necessary contributions.

A patch contains exactly the requested question slots. Scope comes from the rejected units and findings, with matching-group dependencies included where applicable. For leakage and duplicate prompts, the refiner also sees the fixed public questions and banks. The backend compares the complete passage and groups, verifies the original allocation and question IDs, and checks equality of unrelated public units and private answers. It validates the patched candidate before issuing a fresh blind review. Generation and resumed review both use the same bank approval gate.

Each unsuccessful repair records the affected before/after questions when available, output fingerprint, changed question slots, retained and newly observed defects, and immutable-field violations. Rewording justifications or changing only the case, spacing or terminal punctuation of a prompt does not count as a substantive edit. Exact changes to answers and citations can correct a defect. If fresh review continues to report the same defect, wording changes alone do not count as improvement. After two consecutive unsuccessful repairs with the same unresolved question defect and no other defect resolved or downgraded on that question, the backend stops that lineage and records the unresolved failure. Existing operation, review and refinement budgets still apply.

## Benchmark ground truth

The original `clean` label is inaccurate. The original `q-a-6` and `q-a-8` stems describe a trial, and `q-a-9` and `q-a-10` reinforce later closing and cautious expansion. Together they point to `q-a-5` option a before a learner needs to read the passage. The options alone do not declare which answer is correct. The combination of stems and options removes much of the main-proposal task. In forward order, the evening-bus option in `q-a-4` suggests the transport ending of `q-a-6`, although it does not establish that people can also get home. The condition in `q-a-9` also cues the earlier-service trade-off tested in `q-a-8` if learners preview or revisit questions. The shared no-reuse matching bank intentionally permits elimination within its group. Its three stems have distinct passage support and can each be solved directly.

The reviewer's order concern was justified in part. Its note overstates what `q-a-4` reveals and gives examples of option text without specifying all of the clue-to-target relationships. Its fairness label was inconsistent with its leakage flag. Manual adjudication identifies leakage in the original clean and advisory variants, which share the same baseline. The archived inputs and original expected labels remain available through `run(..., campaign=True)` so campaign scores remain comparable.

The current benchmark varies the four proposal options within the trial frame, retargets the transport-dependent matching item to the staffing inference and uses a separate question about what first-evening turnout establishes. The seeded leakage case now explicitly supplies the main-proposal answer in another stem. The revised clean and advisory examples retain acceptance as the expectation. The current difficulty and competency examples are still solvable despite testing the wrong thing, so answer scoring expects a selected answer for those cases. The fixture retains the wrong-key, evidence, ambiguity and other planted defects independently of the corrected baseline.

## Offline metrics

The positive class is a defective assessment. Confusion-matrix precision, recall and F1 use decisive outcomes. Clean acceptance and defective rejection use all cases with the respective label, including inconclusive ones. The local invalid-evidence rejection counts toward end-to-end decisions. It does not count as a schema-valid or contract-valid review.

| Metric | Recorded campaign, original labels | Saved responses replayed, original labels | Corrected fixtures, deterministic clean response |
| --- | ---: | ---: | ---: |
| Total cases | 12 | 12 | 12 |
| Reviewer responses | 11 | 11 | 11 |
| Schema-valid responses | 11 | 11 | 11 |
| Contract-valid responses | 0 | 4 | 11 |
| Correct decisions | 1 | 2 | 4 |
| Incorrect decisions | 0 | 3 | 8 |
| Inconclusive | 11 | 7 | 0 |
| True positives | 1 | 2 | 2 |
| False positives | 0 | 0 | 0 |
| True negatives | 0 | 0 | 2 |
| False negatives | 0 | 3 | 8 |
| Precision | 1/1 | 2/2 | 2/2 |
| Recall | 1/1 | 2/5 | 2/10 |
| F1 | 1.000 | 0.571 | 0.333 |
| Clean-case acceptance | 0/2 | 0/2 | 2/2 |
| Defective-case rejection | 1/10 | 2/10 | 2/10 |
| Decisive coverage | 1/12 | 5/12 | 12/12 |

The original campaign's precision, recall and F1 describe its single local structural decision. The replay has seven contract failures and three model decision failures. The historical clean/advisory labeling problem is a benchmark failure independent of those counts, and both replay decisions stay inconclusive under the manually adjudicated labels. The corrected-fixture column deliberately reuses a clean response on every case to exercise scoring. It measures the harness and backend, with no inference about the model. The same saved synthetic solve and criticism produce identical decisions in combined and split modes.

## Verification and limits

Offline tests exercise clean acceptance, independently selected wrong answers, UNSOLVED ambiguity and unsupported inference, invalid reference evidence, leakage target and flag consistency, severity, feedback completeness, scope preservation, stable IDs, repeated output and defects, fresh review and the approval gate. Replay uses only campaign responses already saved in the workspace.

The offline Reading and text-AI test run passed 302 tests. It skipped 46 PostgreSQL integration tests because `PROFILE_TEST_DATABASE_URL` was unset. The focused lifecycle tests exercised foreground and resumed review with a recording database double and the actual approval code. Ruff and the Git whitespace check passed.

A valid evidence location and a coherent response cannot establish whether a model's explanation follows from the passage. The replay's incorrect acceptances illustrate that limit. The benchmark recognizes exact evidence location matches automatically. Alternative valid citations may need manual adjudication. A reference repair can exhaust the frozen passage's preflight-approved alternatives and then requires a new candidate. Replaying a recorded response tests current backend interpretation and cannot measure whether the revised schema and instructions would change future responses.

**Live inference requests were 0. API credits consumed were 0.**
