# Kilo Super VL reviewer benchmark — live v2.6.0 evaluation

**Campaign:** Reading v2.6.0 post-fix live evaluation, December 2026
**Provider:** Kilo free-pool (`kilo`)
**Model:** `nvidia/nemotron-3.5-super-vl:free`
**Output mode:** `strict_json_schema`
**Reasoning:** Enabled (no explicit disable; pipeline accepts reasoning content)
**Budget used:** 12 inference POSTs (of 60 global campaign cap)
**All outcomes:** HTTP 200; no 402, 429, or paid fallback

## Method

The production reviewer benchmark exercises all 11 case variants from
`backend/app/assessment/reading/reviewer_benchmark.py` against the live Kilo
Super VL endpoint through the production `ConfiguredContent.complete` pipeline
with `strict_json_schema` wire mode. Each case calls the reviewer once through
the production exchange wrapper, which records every dispatch in the campaign
ledger before the HTTP call is made.

Cases are adjudicated by the production `_evaluate` logic: schema validation,
contract validation, answer accuracy, answer agreement, exact evidence
accuracy, finding precision/recall/F1, mechanical actionability, and
accept/reject decision compared against expected acceptance. `invalid_evidence`
is a structural case rejected at local projection with zero POSTs.

## Results by case

| # | Case | Schema | Contract | Decision | Accepted | Expected | TP | FP | FN | Precision | Recall | F1 | POSTs |
|---|------|--------|----------|----------|----------|----------|----|----|----|-----------|--------|-----|-------|
| 0 | clean | yes | yes | incorrect_rejection | no | yes | – | – | – | – | – | – | 1 |
| 1 | wrong_key | yes | no | – | – | – | – | – | – | – | – | – | 2 |
| 2 | ambiguous | yes | yes | incorrect_acceptance | yes | no | 0 | 0 | 1 | null | 0.0 | 0.0 | 1 |
| 3 | unanswerable | yes | yes | correct_rejection | no | no | 0 | 1 | 1 | 0.0 | 0.0 | 0.0 | 1 |
| 4 | unsupported_inference | yes | no | – | – | – | – | – | – | – | – | – | 1 |
| 5 | implausible_distractor | yes | no | – | – | – | – | – | – | – | – | – | 1 |
| 6 | multiple_answers | yes | yes | correct_rejection | no | no | 0 | 0 | 1 | null | 0.0 | 0.0 | 1 |
| 7 | leakage | yes | yes | correct_rejection | no | no | 0 | 7 | 1 | 0.0 | 0.0 | 0.0 | 1 |
| 8 | difficulty | yes | yes | correct_rejection | no | no | 0 | 1 | 1 | 0.0 | 0.0 | 0.0 | 1 |
| 9 | competency | yes | yes | correct_rejection | no | no | 1 | 2 | 0 | 0.33 | 1.0 | 0.5 | 1 |
| 10 | advisory | yes | yes | correct_acceptance | yes | yes | 0 | 0 | 1 | null | 0.0 | 0.0 | 1 |
| 11 | invalid_evidence | structural | structural | structural_failure | – | – | – | – | – | – | – | – | 0 |

**Totals:** 10 schema-valid, 7 contract-valid, 6 correct decisions, 2 incorrect decisions,
3 contract failures, 1 structural (zero-POST), 12 POSTs.

## Detailed case notes

### Case 0 — clean (incorrect_rejection)
The clean fixture (no injected defect) was rejected. The reviewer returned
`review_disagreement` — it found a discrepancy with the candidate key even
though no defect was planted. Answer accuracy was 0.9 (9/10). This is a false
rejection of a correct module.

### Case 1 — wrong_key (contract failure)
Schema-valid review output failed contract validation with `invalid_reference`.
The reviewer could not be evaluated because its own references were invalid.

### Case 2 — ambiguous (incorrect_acceptance)
The underspecified prompt ("What is the author discussing?") was accepted when
it should have received a major clarity finding. Answer agreement was 1.0 but
the reviewer produced no findings at all (0 TP, 1 FN). This is a false
acceptance — the reviewer failed to flag a genuinely ambiguous stem.

### Case 3 — unanswerable (correct_rejection)
Correctly rejected, but the rejection was due to `review_disagreement` rather
than the expected clarity finding. Findings: 0 TP, 1 FP, 1 FN — precision and
recall both 0.0.

### Case 4 — unsupported_inference (contract failure)
Schema-valid but failed contract validation with `reference_target`. The
reviewer's output referenced a target not present in the projection schema.

### Case 5 — implausible_distractor (contract failure)
Same pattern as case 4: schema-valid, `reference_target` contract failure, no
evaluable findings.

### Case 6 — multiple_answers (correct_rejection)
Correctly rejected, but again via `review_disagreement` rather than the expected
clarity finding. 0 TP, 0 FP, 1 FN — the planted finding was missed.

### Case 7 — leakage (correct_rejection, poor quality)
Correctly rejected (the cross-item leakage was detected at some level), but the
reviewer produced 7 false positives and missed the planted leakage finding (0 TP,
7 FP, 1 FN). Precision and recall were both 0.0. Mechanical actionability was
1.0 (5/5 findings had targets and reasons), but the targets were wrong.

### Case 8 — difficulty (correct_rejection)
Correctly rejected via `review_competency`, but missed the expected difficulty
finding (0 TP, 1 FP, 1 FN).

### Case 9 — competency (correct_rejection, best findings)
Correctly rejected with 1 TP, 2 FP, 0 FN — precision 0.33, recall 1.0, F1 0.5.
This is the only case where the reviewer detected the planted finding, though
with substantial noise (2 false positives).

### Case 10 — advisory (correct_acceptance)
Correctly accepted. The minor clarity finding was expected but not produced (0
TP, 1 FN). No false rejection or false acceptance.

### Case 11 — invalid_evidence (structural, 0 POSTs)
Correctly rejected at local projection (`excerpt_not_found`) with no provider
call, as designed.

## Key findings

1. **Two incorrect decisions out of 10 adjudicated cases:** the clean module was
   falsely rejected, and the ambiguous module was falsely accepted. Neither
   error is acceptable for independent review.

2. **Three contract failures** (`wrong_key`, `unsupported_inference`,
   `implausible_distractor`): schema-valid output that failed the typed review
   contract (`invalid_reference`, `reference_target`). These block evaluation
   entirely.

3. **Finding quality is poor across the board.** Of 7 contract-valid cases with
   expected findings, the reviewer detected exactly 1 true positive (case 9,
   competency). Precision was 0.0 in 4 of 5 measurable cases; recall was 0.0 in
   4 of 5. Case 7 (leakage) produced 7 false positives.

4. **Rejection reasons are often wrong.** Cases 3, 6, 7, and 8 were correctly
   rejected but for the wrong reason (`review_disagreement` or
   `review_competency` rather than the planted finding dimension), meaning the
   reviewer caught something was wrong but could not identify what.

5. **Kilo Super VL is not a reliable independent reviewer.** Of 11 cases, only
   case 10 produced a fully correct outcome (correct acceptance with no finding
   errors). Case 9 was the only case with a true positive finding, and it still
   had 2 false positives.

## Comparison with prior campaign

The previous December 27 campaign (post-fix-live-evaluation.md) used OpenRouter
Super VL for review benchmarking: 10 of 12 responses were schema-invalid
(units as object instead of list, quality/findings misplaced). Kilo Super VL
improves on schema validity (10 of 11 schema-valid) but replaces schema
failures with contract failures and poor finding quality. Neither free provider
produced a fully reliable independent reviewer in this campaign.
