# Kilo Super VL B2 live evaluation — v2.6.0 end-to-end

**Campaign:** Reading v2.6.0 post-fix live evaluation, December 2026
**Provider:** Kilo free-pool (`kilo`)
**Model:** `nvidia/nemotron-3.5-super-vl:free`
**Output mode:** `json_object` (generation), `json_object` (review)
**Blueprint:** B2 (weighted ten-slot allocation)
**Budget used:** 8 inference POSTs (of 60 global campaign cap)
**Outcome:** `blocking_structural_defect` — failed at passage length check

## Method

A single B2 lifecycle was executed through the production diagnostic entry point
(`app.assessment.reading.diagnostic.run`) with the disposable PostgreSQL
database, `RUN_LIVE_AI_TESTS=1`, and Kilo Super VL as both generation and
review provider. The pipeline performs: passage generation → length check →
question generation → review → scoped refinement → shared approval.

## Results

| Stage | Result |
|-------|--------|
| Passage draft | passed |
| Passage length check | **failed** (`passage_length`) |
| Question generation | not reached |
| Review | not reached |
| Approval | not reached |

**Defect:** `passage_length` — the generated passage prose was outside the
required 600–750 word range. The backend computes word_count from the prose and
enforces it as a hard constraint. The passage draft was structurally valid
(schema-valid JSON) but failed the length gate, so no questions were generated
and no review was requested.

**Resource accounting:** 8 content operations, 8 requests attempted, 8 responses
received, 0 validation failures at the wire level, 17,849 total tokens
(reported cost USD 0). All 8 POSTs returned HTTP 200.

## Interpretation

Kilo Super VL can produce schema-valid passage drafts but cannot reliably hit
the 600–750 word target in a single call. The previous December 27 campaign
observed the same pattern: OpenRouter Super VL passages could be repaired via
bounded targeted repair (e.g., 409→549→656 words), but Kilo Super VL's passage
length issues were not resolved within the case budget in prior runs.

The lifecycle stopped at the first structural defect — passage length — before
any review was invoked. This means no independent review evidence was collected
for Kilo Super VL in a full B2 lifecycle during this campaign.

## Comparison with prior campaign

| Metric | OpenRouter Super VL (prior) | Kilo Super VL (this campaign) |
|--------|----------------------------|-------------------------------|
| B2 lifecycle POSTs | 7 | 8 |
| B2 outcome | Approved (1 of 3 candidates) | Blocking structural defect (passage length) |
| Passage length | Repaired 409→549→656 | Failed length check |
| Review reached | Yes (2 refinements, then approved) | No (stopped at passage) |
| Approval achieved | Yes | No |

Kilo Super VL consumed more POSTs (8 vs 7) and reached an earlier blocking
stage than OpenRouter Super VL in the prior campaign. No Kilo Super VL B2
candidate has achieved shared approval in either campaign.
