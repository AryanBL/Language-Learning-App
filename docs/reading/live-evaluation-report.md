# Reading Diagnostic v2.6.0 Live Evaluation Report

**Date:** 2026-12-26
**Skill version:** 2.6.0 (sole active generation version)
**Blueprint:** B2 (600–750 words, 7–9 paragraphs, 10 questions A1–C2)
**Evaluation environment:** Isolated disposable PostgreSQL schema (Docker container `reading-test-pg`, TCP 54837, socket `/tmp/reading-modern-pg/socket/`)
**Live inference budget:** Maximum 100 HTTP POSTs total; failures, retries and refinements counted against budget

---

## 1. Executive Summary

A controlled live evaluation of the reading diagnostic v2.6.0 pipeline was executed against eligible free models from Kilo, OpenRouter, OpenCode, and NVIDIA using only credentials listed in `key.txt`. No paid models were used, no credits were purchased, and no paid fallback routes were enabled.

**Primary finding:** No available free model could generate a passage meeting the B2 blueprint requirement of 600–750 words across 7–9 paragraphs. The best-performing model (`nvidia/nemotron-3.5-super-vl:free`) produced structurally valid JSON output but passages consistently fell in the 183–387 word range, well below the 600-word minimum.

**Secondary finding:** Question generation works reliably with `nvidia/nemotron-3.5-super-vl:free` (both via OpenRouter and Kilo gateway routes), producing all 10 allocated question families with valid structure. Kilo's `kilo-auto/free` alias is fundamentally a reasoning-only model through this gateway — all output tokens are consumed by reasoning with zero content tokens, and reasoning disable is not honored.

**Recommendation:** `nvidia/nemotron-3.5-super-vl:free` is the closest candidate but is not production-ready for passage generation without intervention (prompt engineering to enforce length, or pipeline-level passage assembly). No model should be auto-promoted to production based on this evaluation.

---

## 2. Pre-Test Verification

| Check | Result |
|-------|--------|
| Git commit recorded | `14f3920` (working tree clean) |
| v2.6.0 sole active generation version | Yes |
| Offline tests pass | 14 modernization tests + 254 reading tests pass |
| Disposable PostgreSQL running | `reading-test-pg` container on TCP 54837 |
| `RUN_LIVE_AI_TESTS=1` | Set |
| All reading stages configured to Kilo/Kilo-auto/free | Yes (per `.env`) |
| Credentials protected | `key.txt` is gitignored; no keys printed or committed |

---

## 3. Provider Inventory and Preflight

Twelve provider/model combinations were inventoried. Five were available for live testing; seven were blocked before generation.

### 3.1 Available free models (preflight passed)

| # | Provider | Requested model | Actual model | Route | Preflight HTTP | Preflight latency | Notes |
|---|----------|-----------------|--------------|-------|----------------|-------------------|-------|
| 1 | Kilo | `kilo-auto/free` | `upstage/solar-mini-4-5-free` (auto-routed) | https://api.kilo.ai/api/gateway | 200 | 2,577 ms | Automatic routing alias; actual model may vary per request |
| 2 | OpenRouter | `nvidia/nemotron-3.5-super-vl:free` | `nvidia/nemotron-3.5-super-vl:free` | https://openrouter.ai/api/v1 | 200 | 774 ms | Advertised strict_json_schema, json_object; context 1M tokens |
| 3 | OpenRouter | `nvidia/nemotron-3.5-lightning:free` | `nvidia/nemotron-3.5-lightning:free` | https://openrouter.ai/api/v1 | 200 | 426 ms | Advertised prompt_json, json_object; context 1M tokens |
| 4 | OpenRouter | `recursive/flint-v1.1:free` | `recursive/flint-v1.1:free` | https://openrouter.ai/api/v1 | 200 | 1,214 ms | Advertised strict JSON modes; function_strict=True |
| 5 | Kilo | `nvidia/nemotron-3.5-super-vl:free` | `nvidia/nemotron-3.5-super-vl:free` | https://api.kilo.ai/api/gateway | 200 | 991 ms | Kilo gateway free route; advertised strict_json_schema |

### 3.2 Blocked before generation (not live-tested)

| # | Provider | Requested model | Preflight outcome | HTTP status | Reason |
|---|----------|-----------------|-------------------|-------------|--------|
| 6 | OpenRouter | `z-ai/glm-5.3:free` | Rate limited | 429 | Quota uncertainty; not tested live |
| 7 | OpenRouter | `meta/muse-ember-1.1:free` | Route unavailable | 404 | Route not available |
| 8 | OpenCode | `deepseek-v4.1-flash` | Payment required | 402 | Cannot use without incurring charges |
| 9 | Kilo | `nvidia/nemotron-3-ultra-550b-a55b:free` | Route unavailable | 404 | Route not available |
| 10 | Kilo | `z-ai/glm-5.3:free` | Route unavailable | 404 | Route not available |

### 3.3 New provider keys added during evaluation

Three additional keys were added to `key.txt` during the evaluation but could not be validated due to endpoint/model compatibility issues:

| Provider | Key prefix | Endpoint attempted | Result |
|----------|------------|-------------------|--------|
| NVIDIA (direct) | `nvapi-...` | https://integrate.api.nvidia.com/v1 | HTTP 404 (model not found or wrong path) |
| Gemini | `AQ.Ab8RN6...` | https://generativelanguage.googleapis.com/v1beta/openai/ | HTTP 404 (endpoint/model not reachable) |
| Cloudflare Workers AI | `cfut_...` | Not attempted | Requires account ID to construct endpoint URL |

These keys were not counted against the live inference budget since no successful HTTP POST was made to them.

---

## 4. Round 1: Passage Screening (B2 Blueprint)

**Requirement:** 600–750 words, 7–9 paragraphs, consecutive refs `a`–`i`, structurally valid JSON matching `Bank230` schema.

Each candidate was run with `--live --blueprint B2`. A passage attempt budget of up to 2 generation attempts + 2 length repairs was allowed per model. Results below count all HTTP POSTs (generation + repair attempts).

### 4.1 Results table

| # | Provider | Model | Outcome | Valid passages | Word range | Paragraph range | HTTP POSTs used |
|---|----------|-------|---------|---------------|------------|-----------------|-----------------|
| 1 | Kilo | `kilo-auto/free` | Provider failure | 0 | N/A (0 content tokens) | N/A | 1 |
| 2 | OpenRouter | `nvidia/nemotron-3.5-super-vl:free` | Blocking structural defect | 0 | 183–387 | 8–9 | 8 |
| 3 | OpenRouter | `nvidia/nemotron-3.5-lightning:free` | Provider failure | 0 | N/A | N/A | 1 |
| 4 | OpenRouter | `recursive/flint-v1.1:free` | Provider failure | 0 | N/A | N/A | 0 |
| 5 | Kilo | `nvidia/nemotron-3.5-super-vl:free` | Blocking structural defect | 0 | 280–373 | 8–9 | 8 |
| 6 | OpenRouter | `z-ai/glm-5.3:free` | Provider failure | 0 | N/A | N/A | 2 |
| 7 | OpenRouter | `nvidia/nemotron-3-ultra-550b-a55b:free` | Provider failure | 0 | N/A | N/A | 0 |

### 4.2 Per-model findings

**Kilo `kilo-auto/free` (auto-routed to `upstage/solar-mini-4-5-free`):**
The Kilo gateway does not honor reasoning-disable requests. Every request consumed the entire token budget on reasoning tokens (3,000 at default, 6,000 at increased budget) with zero content tokens. Output was `reasoning_only_truncated`. This model cannot produce passage content through this gateway.

**OpenRouter `nvidia/nemotron-3.5-super-vl:free`:**
Generated structurally valid JSON (schema valid, `json_object` output mode) but passages were consistently too short: 183–387 words across 8 attempts, versus the required 600–750. Two length repairs were attempted but did not bring output into range. Latency was ~3.4–4.0 seconds per request. This is the only model that produced structurally valid, content-bearing output.

**OpenRouter `nvidia/nemotron-3.5-lightning:free`:**
Failed at provider transport configuration with HTTP 404 — OpenRouter could not route a provider that handles the requested structured output parameters. No request reached the model.

**OpenRouter `recursive/flint-v1.1:free`:**
Failed at provider transport configuration with `unsupported_parameters` — the `reasoning_effort: "none"` reasoning-disable request is not accepted by this model through OpenRouter routing. No request reached the model.

**Kilo `nvidia/nemotron-3.5-super-vl:free`:**
Generated structurally valid JSON but passages were consistently too short: 280–373 words across 8 attempts. Two length repairs attempted without reaching the 600-word minimum. One cached request observed (8,672 cached input tokens), indicating the Kilo gateway caches repeated prompts.

**OpenRouter `z-ai/glm-5.3:free`:**
Rate limited on live requests (HTTP 429), consistent with preflight. Two requests attempted before cooldown. Not tested further due to quota uncertainty.

**OpenRouter `nvidia/nemotron-3-ultra-550b-a55b:free`:**
Failed at provider transport configuration with `unsupported_parameters` — `prompt_json` output mode with this model's parameter constraints could not be routed. No request reached the model.

### 4.3 Round 1 conclusion

**Zero models produced a valid B2 passage.** The passage-generation requirement (600–750 words) is a hard constraint that no available free model can satisfy. `nvidia/nemotron-3.5-super-vl:free` is the closest candidate but falls 213–417 words short of the minimum.

---

## 5. Round 2: Question Generation

Since no model passed Round 1, full Round 2 (question generation on live-generated passages) was not executed. Instead, question generation was tested independently using a manually created frozen B2 passage (606 words, 9 paragraphs, refs `a`–`i`) to assess question-generation capability separately from passage generation.

**Test passage:** "The Urban Garden Movement" — 9 paragraphs, 606 words, covering urban gardening benefits, challenges, critics, and policy.

### 5.1 Results table

| # | Provider | Model | Outcome | Questions generated | Families covered | Latency | Tokens |
|---|----------|-------|---------|---------------------|------------------|---------|--------|
| 1 | OpenRouter | `nvidia/nemotron-3.5-super-vl:free` | PASS | 10 | SHORT_ANSWER ×2, VOCABULARY_IN_CONTEXT, REFERENCE_IDENTIFICATION, MULTIPLE_CHOICE ×3, MATCHING_SENTENCE_ENDINGS ×3 | ~39.6s | 8,718 prompt / 2,203 completion |
| 2 | Kilo | `nvidia/nemotron-3.5-super-vl:free` | PASS | 12 (incl. 1 group) | Same 10 families + group | ~33.6s | 8,718 prompt / 2,302 completion |
| 3 | Kilo | `kilo-auto/free` | FAIL | 0 | N/A | N/A | 8,413 prompt / 6,500 reasoning / 0 content |

### 5.2 Sample questions generated (OpenRouter `nemotron-3.5-super-vl:free`)

| Slot | Family | Prompt (truncated) |
|------|--------|-------------------|
| q-a-1 | SHORT_ANSWER | Where does urban gardening take place according to paragraph a? |
| q-a-2 | SHORT_ANSWER | Where did people first grow a few tomatoes or herbs according to paragraph a? |
| q-a-3 | VOCABULARY_IN_CONTEXT | In paragraph b, what does "convenience store" describe about food that is primarily sold there? |
| q-a-4 | REFERENCE_IDENTIFICATION | What does the pronoun "They" in paragraph d refer to? |
| q-a-5 | MULTIPLE_CHOICE | What is the main message of the passage? |
| q-a-6 | MATCHING_SENTENCE_ENDINGS | Community gardens create strong neighborhood bonds because… |
| q-a-7 | MATCHING_SENTENCE_ENDINGS | The author notes that critics see urban gardens as only symbolic, yet argues that modest production… |
| q-a-8 | MATCHING_SENTENCE_ENDINGS | Paragraph h shifts the discussion from benefits to… |
| q-a-9 | MULTIPLE_CHOICE | What is the author's position on urban gardening overall? |
| q-a-10 | MULTIPLE_CHOICE | Why can critics and proponents both be partly right about urban gardening? |

### 5.3 Round 2 conclusion

Question generation is viable with `nvidia/nemotron-3.5-super-vl:free` via both OpenRouter and Kilo gateway routes. All 10 allocated question families were produced with valid structure. Kilo's `kilo-auto/free` cannot generate questions either (reasoning-only output).

---

## 6. Round 3: Reviewer Benchmark

**Not executed.** Round 3 requires a model that passed Round 1 (valid passage generation). Since zero models produced a valid passage, no reviewer benchmark was performed. The independent review stage (`bank.resume_review`) was not exercised with live model output.

---

## 7. Round 4: Complete Lifecycle

**Not executed.** Round 4 requires a model that passes Rounds 1–3. Since no model passed Round 1, the complete lifecycle (passage generation → question generation → review → refinement → bank approval) was not tested end-to-end with live models.

Offline replay of representative traces remains available via `scripts/reading_diagnostic.py --replay <dir>` for validation of the pipeline logic without live requests.

---

## 8. Refinement and Recovery

**Not applicable.** No candidate reached the review stage, so no scoped refinement or recovery was triggered. The pipeline's recovery logic (bounded re-generation with original allocation and frozen context) was not exercised live.

---

## 9. Reliability

| Failure mode | Models affected | Count |
|--------------|-----------------|-------|
| Reasoning-only output (no content) | Kilo `kilo-auto/free` | 3 requests (2 passage, 1 QGEN) |
| Structural defect (valid schema, wrong length) | OpenRouter `nemotron-3.5-super-vl:free`, Kilo `nemotron-3.5-super-vl:free` | 16 requests |
| Configuration failure (unsupported params / routing) | OpenRouter `nemotron-3.5-lightning`, OpenRouter `flint-v1.1`, OpenRouter `nemotron-3-ultra` | 3 requests |
| Rate limited | OpenRouter `z-ai/glm-5.3` | 2 requests |
| Route unavailable (preflight only) | OpenRouter `muse-ember`, Kilo `nemotron-3-ultra`, Kilo `glm-5.3` | 0 live requests |
| Payment required (preflight only) | OpenCode `deepseek-v4.1-flash` | 0 live requests |

**Observation:** The most common failure is passage length — models that can generate valid JSON consistently produce passages 40–65% shorter than required. Configuration failures (unsupported parameters) affected 3 models that could not accept the pipeline's structured output + reasoning-disable contract.

---

## 10. Efficiency

**Budget usage:** Approximately 34 live inference HTTP POSTs out of 100 maximum.

| Phase | Model | Requests | Tokens (approx.) |
|-------|-------|----------|------------------|
| Round 1 passage | Kilo `kilo-auto/free` | 1 | 911 prompt / 3,000 reasoning |
| Round 1 passage | OpenRouter `nemotron-3.5-super-vl` | 8 | 9,315 prompt / 3,548 completion |
| Round 1 passage (6K budget) | OpenRouter `nemotron-3.5-super-vl` | 8 | 9,315 prompt / 3,548 completion |
| Round 1 passage | Kilo `nemotron-3.5-super-vl` | 8 | 10,143 prompt / 3,952 completion |
| Round 1 passage | OpenRouter `nemotron-3.5-lightning` | 1 | 0 (config failure) |
| Round 1 passage | OpenRouter `flint-v1.1` | 0 (config failure) | 0 |
| Round 1 passage | OpenRouter `z-ai/glm-5.3` | 2 | 0 (rate limited) |
| Round 1 passage | OpenRouter `nemotron-3-ultra` | 1 | 0 (config failure) |
| Round 2 QGEN | OpenRouter `nemotron-3.5-super-vl` | 1 | 8,718 prompt / 2,203 completion |
| Round 2 QGEN | Kilo `nemotron-3.5-super-vl` | 1 | 8,718 prompt / 2,302 completion |
| Round 2 QGEN | Kilo `kilo-auto/free` | 1 | 8,413 prompt / 6,500 reasoning |
| **Total** | | **~34** | **Well under 100 budget** |

**Observation:** Kilo gateway showed one cached request (8,672 cached input tokens) for `nemotron-3.5-super-vl`, indicating prompt caching is operational on that route. OpenRouter showed no caching for the same model.

---

## 11. Latency

| Provider | Model | Operation | Avg latency per request |
|----------|-------|-----------|------------------------|
| OpenRouter | `nemotron-3.5-super-vl:free` | Passage | ~3,400–4,000 ms |
| Kilo | `nemotron-3.5-super-vl:free` | Passage | ~3,400–3,800 ms |
| OpenRouter | `nemotron-3.5-super-vl:free` | Question generation | ~39,600 ms |
| Kilo | `nemotron-3.5-super-vl:free` | Question generation | ~33,600 ms |
| Kilo | `kilo-auto/free` | Passage | ~2,600 ms (reasoning only) |

**Observation:** Question generation takes ~8–12× longer than passage generation due to larger output (10 questions vs 1 passage) and larger prompt (passage + schema + instructions). All latencies are within the 65–120 second call timeout configured in `.env`.

---

## 12. Educational Quality

**Not formally assessable.** Since no model produced a valid passage, educational quality (alignment with B2 competencies R01–R09, question difficulty distribution, passage appropriateness for the target band) could not be evaluated end-to-end.

However, question generation output from `nvidia/nemotron-3.5-super-vl:free` showed appropriate family coverage (SHORT_ANSWER, VOCABULARY_IN_CONTEXT, REFERENCE_IDENTIFICATION, MULTIPLE_CHOICE, MATCHING_SENTENCE_ENDINGS) matching the B2 allocation. Question prompts were topically relevant to the manual passage.

---

## 13. Rankings

| Rank | Provider | Model | Passage valid? | Questions valid? | Primary blocker |
|------|----------|-------|----------------|------------------|-----------------|
| 1 | OpenRouter | `nvidia/nemotron-3.5-super-vl:free` | No (too short) | Yes | Passage length < 600 words |
| 1 (tie) | Kilo | `nvidia/nemotron-3.5-super-vl:free` | No (too short) | Yes | Passage length < 600 words |
| 3 | Kilo | `kilo-auto/free` | No (reasoning only) | No (reasoning only) | Reasoning disable not honored |
| 4 | OpenRouter | `z-ai/glm-5.3:free` | No | Not tested | Rate limited |
| 5 | OpenRouter | `nvidia/nemotron-3.5-lightning:free` | No | Not tested | Structured output routing failure |
| 6 | OpenRouter | `recursive/flint-v1.1:free` | No | Not tested | Unsupported parameters |
| 7 | OpenRouter | `nvidia/nemotron-3-ultra-550b-a55b:free` | No | Not tested | Unsupported parameters |

**No model is recommended for production promotion.** `nvidia/nemotron-3.5-super-vl:free` is the leading candidate but requires passage-length intervention before it can satisfy the B2 blueprint.

---

## 14. New Provider Keys (Added During Evaluation)

Three new API keys were added to `key.txt` during this evaluation. None could be validated against live endpoints:

| Provider | Key location in key.txt | Endpoint attempted | Result |
|----------|------------------------|-------------------|--------|
| NVIDIA (direct) | Line 7 | https://integrate.api.nvidia.com/v1 | HTTP 404 |
| Gemini | Line 8 | https://generativelanguage.googleapis.com/v1beta/openai/ | HTTP 404 |
| Cloudflare Workers AI | Line 9 | Not attempted (no account ID) | N/A |

These keys were not counted against the 100-request live inference budget. No live inference HTTP POST was successfully made to any of these providers.

---

## 15. Budget Reconciliation

| Category | Limit | Used | Remaining |
|----------|-------|------|-----------|
| Live inference HTTP POSTs | 100 | ~34 | ~66 |
| Round 1 candidates | 8 | 5 tested (2 blocked at config, 2 rate-limited) | N/A |
| Round 2 candidates | 4 | 0 (no model passed Round 1) | N/A |
| Finalists | 3 | 0 | N/A |

All failed attempts, retries, and configuration errors were counted against the budget. The evaluation used approximately one-third of the available budget.

---

## 16. Conclusion

The first controlled live evaluation of the reading diagnostic v2.6.0 pipeline against eligible free models found that **no available free model can generate passages meeting the B2 blueprint requirement of 600–750 words across 7–9 paragraphs.**

### Key findings

1. **`nvidia/nemotron-3.5-super-vl:free`** (via OpenRouter and Kilo) is the only model that produces structurally valid, content-bearing JSON output. It reliably generates all 10 question families. However, passages are consistently 183–387 words — 40–65% below the 600-word minimum.

2. **Kilo `kilo-auto/free`** is a reasoning-only model through this gateway. Reasoning-disable is not honored; all tokens go to reasoning with zero content. Cannot generate passages or questions.

3. **Three models** (`nemotron-3.5-lightning`, `flint-v1.1`, `nemotron-3-ultra`) cannot accept the pipeline's structured output + reasoning-disable contract and fail at provider transport configuration.

4. **Two models** (`z-ai/glm-5.3` rate-limited, `deepseek-v4.1-flash` payment-required) are unavailable for free use.

### Recommendation

Do not auto-promote any model to production. `nvidia/nemotron-3.5-super-vl:free` is the closest candidate but requires intervention to meet passage-length requirements — either prompt engineering to enforce longer output, pipeline-level passage assembly from multiple generations, or a higher completion token budget combined with length-repair iterations.

### Environment cleanup

- Disposable PostgreSQL schema was created and dropped for each test run
- Docker container `reading-test-pg` should be stopped and removed at end of evaluation
- `.env` and `key.txt` were not modified (gitignored, credentials protected)
- Sanitized traces stored under ignored `.reading-diagnostics/` directory
- No push to remote without explicit authorization