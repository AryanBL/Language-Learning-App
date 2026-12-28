# Reading v2.6.0 post-campaign remediation

This work used branch `reading-skill-revise`, implementation baseline `9c58fc8a40537bf0029890920a16debddbb23450`, and the December 28 corrected campaign. The next commit on the branch only recorded campaign artifacts. Verification used recorded responses, deterministic fixtures and a disposable local PostgreSQL database. Live inference requests and inference credits used during remediation were both **0**. [Corrected lifecycle results](free-provider-live-20261228-corrected/lifecycle-results.json) · [Corrected reviewer results](free-provider-live-20261228-corrected/reviewer-benchmark-results.json)

## Passage generation and repair

The B2 draft in requests 37–38 grew from 403 to 458 words, leaving a 142-word deficit. The C1 trace shows two candidates. Requests 50–52 produced 247, 532 and then **623 words**, which passed the length gate. The feasibility response then failed schema validation at `slots`. The 553-word count in the lifecycle summary belongs to the new draft in request 54. An earlier B2 draft also reached 609 words after repair and then failed feasibility. [Campaign request ledger](free-provider-live-20261228-corrected/ledger.json)

The short generations were a model and prompt problem. The original plan already summed to 675 words. The repair prompt framed the paragraph counts as advisory and gave an overall aim, leaving the model to infer the minimum required change and the resulting budget for each replacement. The affected replies ended with `stop`, used 409–821 of 3,000 completion tokens and reported zero reasoning tokens. Recounting the decoded responses and assembling the complete replacements located the shortfall in the returned prose.

The repair now measures how far the draft is outside 600–750 words, aims at 675, and budgets the net change across paragraphs eligible for expansion or compression. The prompt specifies each replacement's word target and the words retained outside the patch. It directs expansion toward concrete examples, consequences and qualifications that fit the text, and compression toward redundant material. The backend rechecks the full assembled draft before freezing it, carries the best measured draft and the previous repair result into the next attempt, and stops within the existing request and repair limits. Question feasibility and reference validation still run on the frozen result.

Deterministic tests cover underlength and overlength drafts, convergence, overshooting or regressing, repeated non-progress and exhausted repair. The sanitized C1 replay now reproduces 247 → 532 → 623 and verifies that the later 553-word draft is separate. Mock replies also exercise 403 → 458 → 675 and 810 → 790 → 675. The 247 → 532 → 553 synthetic sequence still fails length. These results verify repair control and accounting. Success rates for new prose remain unmeasured.

## Reviewer and approval

The six saved responses were shaped correctly for the campaign runner. All six returned empty findings, including the ambiguity, the unanswerable count question and the cross-question clue. In the first two cases, the model's explanation answered the original proposal question despite the changed stem. In the leakage case, it answered both items without reporting that one stem supplies the other item's answer. The wrong-key case was already caught by independent answer disagreement.

The reviewer prompt now requires checking exactly what each stem asks, testing alternative answers against the passage, grounding the selection, and making a second pass over the public questions for directional leakage. It asks for the reading operation actually required and its fit with the assigned competency and CEFR level. The split benchmark uses separate solve and critique instructions with the same blind input. The reviewer receives the public passage and questions, with their options and banks. Generator keys, justifications and selected evidence stay outside the reviewer input.

The shared backend approval also rejects three directly checkable patterns from the records. These are an underspecified topic question whose options all prescribe actions, a count question whose selected option supplies no count, and a long answer that another question states or explicitly attributes to the writer. Tests replay the six responses and exercise an independent critic that flags two defensible answers even when the solver agrees with the generator. The deterministic checks cover the recorded patterns. They cannot adjudicate arbitrary ambiguity, paraphrased leakage, competency fit or the educational accuracy of a new model response.

| Historical-scope replay of the same six responses | Baseline | After |
| --- | ---: | ---: |
| Schema-valid reviews | 6/6 | 6/6 |
| Contract-valid reviews under the campaign's evidence settings | 6/6 | 6/6 |
| Correct final decisions | 3/6 | 6/6 |
| Defective assessments accepted | 3 | 0 |
| Expected findings made by the model | 0/5 | 0/5 |

The decision change comes from the approval checks. The saved model responses are identical. In the current benchmark, the frozen-index validator also requires distributed evidence for overall meaning. The saved clean review cited only paragraph `a` for that item, so it is inconclusive under the current contract. Historical-scope replay preserves the campaign comparison.

## Evidence quality

The original benchmark counted 14 true positives, 75 false positives and 60 false negatives using exact coordinate equality. The replay reproduced those counts. The index and exact-reference resolution were working. Many validated citations named whole sentences while the annotation named a shorter excerpt within the same sentence. Some responses supplied both forms. Other citations really were extraneous, omitted a necessary contribution, or used a different passage location that required adjudication. Two citations were supplied for items annotated as unsolved and are reported separately.

The benchmark keeps the original exact-coordinate score and adds an annotation-aligned score. It uses frozen sentence boundaries, allows a citation to cover the required excerpt, and uses an explicitly adjudicated alternative for the transport contribution to the synthesis item. Every distinct contribution must still be covered. Extra sentences count against precision, including sentences bundled into a longer quotation. The reviewer sees the entire passage and is directed to cite all necessary paragraphs and explain their relationship. Runtime checks still require exact passage ownership, offsets, quotation text and cross-paragraph synthesis.

| Evidence score on the same recorded responses | Exact coordinates | Annotation-aligned |
| --- | ---: | ---: |
| True positives | 14 | 67 |
| False positives | 75 | 12 |
| False negatives | 60 | 7 |
| Precision | 0.157 | 0.848 |
| Recall | 0.189 | 0.905 |
| F1 | 0.172 | 0.876 |

The score change reflects the measurement method. Regression tests cover contained and incomplete excerpts, extra sentences, a valid alternative from another paragraph, irrelevant citations in the right paragraph, a missing synthesis paragraph, invalid sentence IDs and the distributed whole-passage requirement. Equivalent support outside the curated annotations still requires adjudication. Passing the citation contract establishes that the cited text exists and is appropriately scoped. The reviewer still evaluates entailment.

## Provider failures and accounting

The corrected ledger contains 11 HTTP 503s, seven HTTP 429s and four recorded timeout outcomes. OpenRouter wrapped one upstream retry hint in the error body. The Gemini response reported that `minimal` thinking was unsupported, inside a single-item error array. Kilo reported a model as temporarily unavailable in a 404 response. These were availability or compatibility failures rather than reading quality verdicts. [Provider checks](free-provider-live-20261228-corrected/provider-checks.json)

Stage preflight validates configured routes and credentials before generation and consults existing cooldown state for a separately routed question stage before spending a passage request. The worker's status lists the passage, repair, question, review and refinement routes. Reading transport recognizes the recorded compatibility errors and keeps explicit reasoning settings intact. The existing bounded format negotiation stays on the configured model.

A 429 now opens the route cooldown immediately and ends immediate retries. Admission honors longer valid retry hints, including the nested OpenRouter delay, and releases the route for a probe when eligible. Timeout and 503 retries remain bounded by the existing limits and module deadline. Recovery scheduling respects both the cooldown and the module deadline. The journal tracks dispatched HTTP attempts separately from logical operations and budget reservations. Local tests verify a blocked route consumes zero additional requests, a dispatched failure consumes one, a compatibility retry accounts for both requests, and a successful probe clears the failure state.

Cloudflare returned an active token verification result and no accessible account ID. Its account list was empty and membership enumeration returned HTTP 403. The Workers AI route requires the authorized account ID, which the administrator can supply independently of the token identifier.

Availability preflight uses local capability settings and persisted observations. It cannot establish the real-time condition of a previously unused route offline. The campaign's provider incidents were replayed or mocked, with no external inference.

## Verification

The relevant Reading, text-AI and Writing text-AI test files were run against a disposable PostgreSQL instance with `RUN_LIVE_AI_TESTS=0`. The test fixtures blocked external connections. The suite exercised the real Reading preflight, freeze, independent-review, approval and recovery paths using recorded or mocked responses. The stage-order, generation-budget and usage-accounting assertions that predated the feasibility stages were updated to cover the current pipeline.

The final run passed 418 tests and failed three. Those same three weighted learner-delivery tests fail at the requested baseline. The pairing validator rejects the synthetic C1 module after deterministic candidate validation and before independent review. All added regressions passed. Ruff and the Git whitespace check also passed.
