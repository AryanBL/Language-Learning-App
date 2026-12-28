# Reading v2.6.0 evidence validation

The six B2 `duplicate_span` rejections came from the resolver treating an exact quotation and its matching sentence ID as two duplicate declarations. The six questions now pass evidence assembly on the saved responses. Final validation still rejects the recorded B2 candidates for independent defects.

## What happened on December 28

I inspected the raw JSON and streaming response bodies, the frozen passages and sentence indexes in their requests, the normalized responses in the attempt journals, and the candidate defects. The records are under `artifacts/reading-live-v260/live-20261228/`. The B2 JSON-object question response and scoped patch are wire requests 031 and 032. The child journal `attempt-db778a21-5315-47da-a020-ee3748227f60` recorded the six failures at `reference_resolution` with `observed: null`.

The wire decoder unpacked slot-keyed questions and the refinement merge replaced the requested slots. Both preserved the evidence arrays. The paragraph resolver found each quotation in the declared paragraph, and the sentence resolver independently returned the same interval for its ID. Assembly appended both results and compared their paragraph IDs and offsets within each question. It rejected each matching pair before candidate validation. The terminal patch repeated the same pairings.

| Question | Quotation and sentence ID resolved to the same interval |
| --- | --- |
| `q-a-3` | `a4 [190, 322)`, `g2 [102, 209)` |
| `q-a-4` | `b5 [298, 418)`, `d5 [398, 472)` |
| `q-a-5` | `d4 [315, 397)` |
| `q-a-6` | `d1 [0, 112)`, `d2 [113, 227)` |
| `q-a-7` | `b6 [419, 491)` |
| `q-a-8` | `h2 [162, 288)` |

The nine sentence IDs point to nine distinct locations. Their offsets are half-open character ranges in the frozen paragraphs. The question and refinement requests agreed on the passage text, paragraph letters, and sentence IDs. The duplicate check had no cross-question state. The benchmark's six reviewer-side `duplicate_span` responses exercised the same mixed-form check.

The strict-schema B2 trace had the same mixed-form issue in `q-a-8` (`a1` during question generation and `a3` in later patches). One patch quoted a shortened sentence with a period where the frozen paragraph had a comma and continued with a clause. The quotation failed with `excerpt_not_found` even though `a3` was valid. The retry feedback also supplied reference-identification guidance for that short-answer slot. The feedback now checks the allocated family.

In the strict-schema C1 trace, `q-a-6` asked which word referred back to a named phrase and keyed the pronoun `it`. The contract asks the learner to identify the antecedent, which belongs in the selected option. Three responses failed `reference_target` for that reason. The remaining response failed `excerpt_not_found` because it quoted lowercase `the wider significance` where the frozen paragraph began with `The wider significance`. The exact quote and antecedent checks still reject those responses. The C1 JSON-object lifecycle ended at passage length before question evidence reached assembly.

## Changes

- Assembly and final validation use the existing passage ID, paragraph ID, and half-open character offsets as the canonical location. Different sentences in the same paragraph occupy different intervals. A quotation can also cross a sentence boundary, so diagnostics derive sentence IDs from the covered interval.
- Assembly coalesces one verified quotation and one verified sentence citation when their locations are identical. Repeating either citation form still fails. Final validation rejects a repeated canonical span within a question. It permits partial overlaps and shared evidence across questions, subject to the existing educational checks. Equal offsets in different passages represent distinct locations. An anchor owned by a different passage fails span validation before duplicate comparison.
- Duplicate diagnostics include both question identifiers, both references and paths, resolved spans with paragraph and sentence identifiers, offsets, classification, and rule. Same-question duplicates record that question on both sides. A canonical span-ID conflict specifies both owners. When a candidate has already been serialized, the available original references are the stored span IDs and paths.
- Excerpt diagnostics distinguish missing paragraph or sentence IDs, matches in another paragraph, ambiguous quotations, and text or case mismatches. The resolver checks each indexed sentence against the frozen paragraph slice. Recovery checks the frozen paragraph mapping against the canonical passage. Those checks identify passage-version mismatches where the source and projection are both available.
- Reviewer projection uses the same sentence index as resolution. Reference projection matches the selected option against the whole frozen paragraph and then checks that the reviewer cited the full occurrence. This prevents a clipped citation from manufacturing a word boundary. Reference diagnostics identify an omitted expression, unavailable or ambiguous antecedent evidence, the pronoun selected as the answer, and invalid antecedent order.

## Verification

`backend/tests/test_reading_evidence.py` exercises distinct paragraphs and sentences, exact location aliases, repeated declarations, partial overlaps, shared evidence through final candidate validation, equal offsets in different passages, canonical span-ID conflicts, invalid sentence IDs, stale passage text, and incorrect reviewer projections. It also checks the structured diagnostics for excerpt and reference failures.

The offline Reading suite passed 164 tests. It skipped 40 PostgreSQL integration tests because `PROFILE_TEST_DATABASE_URL` was unset. Ruff and the Git whitespace check passed for the changed code.

Offline replay of the saved question and refinement responses accepted all six mixed-form B2 items at evidence assembly. The JSON-object question response subsequently failed `duplicate_prompt` on `q-a-6` and the recorded terminal patch failed `count_variant` on `q-a-1`. The strict-schema replay surfaced cross-question leakage or duplicate prompts wherever assembly passed. The deliberately invalid reviewer benchmark excerpt still failed locally. Four saved reviewer responses passed the reviewer contract after replay, including three incorrect acceptances on benchmark cases that expected rejection.

## Remaining limitations

Wire citations contain passage-local references and carry no passage-version token. Resolution can identify stale projections when it has both versions or a mismatched canonical passage ID. A bare sentence ID from some other draft that happens to exist in the current passage is only resolvable against the current frozen index. Educational review still determines whether grounded spans establish the answer and whether a shared span supports each task independently.

**Live inference requests were 0. No API credits were consumed.**
