# Live Test Summary Report

All runs used `reading_v2_curl_test.py --live` (OpenRouter free models, 2-POST budget, no retries).

| # | Model | Route | Result | Rejection Reason |
|---|-------|-------|--------|------------------|
| 1 | meta/muse-ember-1.1:free | meta | FAILED / BLOCKED | Preflight: cURL failed (exit 6, HTTP 0) — network/DNS |
| 2 | meta/muse-ember-1.1:free | meta | FAILED / BLOCKED | Incorrect question slots (generation schema valid, projection failed) |
| 3 | meta/muse-ember-1.1:free | meta | FAILED / BLOCKED | Preflight: HTTP 404 (model/route not found) |
| 4 | google/gemma-4-26b-a4b-it:free | google | FAILED / BLOCKED | Selected free model/route not found |
| 5 | prime-intellect/intellect-4:free | primeintellect/mxfp8 | FAILED / BLOCKED | Incorrect question slots (generation schema valid, projection failed) |
| 6 | liquid/lfm-3-1.7b:free | liquid | FAILED / BLOCKED | Reasoning effort not verified |
| 7 | particle-ai/particle-1:free | particle-ai/fp8 | FAILED / BLOCKED | 01-generation: HTTP 429 (rate limited) |
| 8 | nvidia/nemotron-3.5-super-vl:free | nvidia | FAILED / BLOCKED | Reasoning effort not verified |
| 9 | z-ai/glm-5.3:free | decart/fp4 | FAILED / BLOCKED | 01-generation: HTTP 429 (rate limited) |

## Notes
- No model completed both passages with all local checks passing.
- Closest to success: `prime-intellect/intellect-4:free` and `meta/muse-ember-1.1:free` (run #2), both produced schema-valid generation but failed question-slot alignment during projection.
- Full per-run reports and raw request/response JSON are under `artifacts/reading-curl-test/`.
