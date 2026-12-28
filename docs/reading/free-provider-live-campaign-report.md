# Reading v2.6.0 Free-Provider Live Campaign Report (2026-12-28, corrected v2.6.0)

## 1. Executive Summary

This campaign executed live, zero-cost inference only, using the unmodified Reading v2.6.0 production pipeline at target commit `9c58fc8a40537bf0029890920a16debddbb23450` on branch `reading-skill-revise`. It used **60 of 60 allowed inference POSTs**; the global budget was exhausted during the reviewer benchmark subset. Every POST was persisted in the campaign ledger before dispatch. No paid route, paid fallback, credit purchase, GapGPT request, or legacy Reading path was used. Provider-reported cost was **USD 0** on all responses that returned cost metadata.

The corrected-pipeline campaign completed one B2 lifecycle and one C1 lifecycle, but **neither generated an approved assessment**:

- **B2 complete lifecycle** — Kilo `nvidia/nemotron-3.5-super-vl:free`, `strict_json_schema`, 6 POSTs: `blocking_structural_defect`. Final passage was **458 words** against the hard **600–750** word range. The first candidate also failed `schema_validation` on `slots[10].slot` (`string_pattern_mismatch`) and `question_feasibility` on `q-a-4` (`infeasible_question_slot`, `no_defensible_reference`, candidate `ref-a4-they: antecedent_word_limit`).
- **C1 complete lifecycle** — Kilo `nvidia/nemotron-3.5-super-vl:free`, `json_object`, 6 POSTs: `blocking_structural_defect`. Final passage was **553 words** against the hard **600–750** word range. Earlier candidate rejections included `extra_forbidden` on `passages[0].<field>`, passage lengths 247 and 532, and `schema_validation` on `slots` in `question_feasibility`.
- **Reviewer benchmark subset** — Kilo `nvidia/nemotron-3.5-super-vl:free`, `strict_json_schema`, 6 live cases: **6/6 schema-valid, 6/6 contract-valid**, 3 correct decisions (`clean`, `wrong_key`, `advisory`) and 3 incorrect acceptances (`ambiguous`, `unanswerable`, `leakage`). The zero-POST structural case `invalid_evidence` was evaluated separately and correctly rejected with `excerpt_not_found`.
- **Free-route availability was unstable** — Gemini free-tier routes returned repeated HTTP 503 ("high demand") and one timeout; OpenRouter free routes returned repeated HTTP 429 upstream capacity/overload; Kilo Super VL returned mostly HTTP 200 but produced four timeout outcomes and three under-length passage lifecycles.
- **Attempt logging** — 14 attempt journals were preserved under the private campaign attempt root and verified readable with `scripts/diagnostics.py`. Manifests, sanitized ledger, lifecycle results, reviewer results, and provider checks are committed under `docs/reading/free-provider-live-20261228-corrected/`.
- No application code, prompts, validation rules, reviewer contracts, or architecture were changed. No credentials were exposed or committed. The previous Dec 28 report was preserved at `docs/reading/free-provider-live-20261228/campaign-report.md`.

## 2. Objective and Scope

The campaign evaluated:

1. One complete B2 lifecycle and one complete C1 lifecycle through the production generation, validation, preflight, review, refinement, and approval gates.
2. Reviewer benchmark behavior using the corrected v2.6.0 fixtures (`reviewer_benchmark.CASES`), including new severities/dimensions and fixture updates.
3. Evidence validation, reference-mapping workflow, question feasibility, reviewer contract, rejection feedback, and refinement behavior.
4. Free-provider eligibility, free-tier confirmation, base URLs, structured-output compatibility, and live availability.
5. Persistent, sanitized evidence: ledger, attempt journals, reviewer outputs, rejection reasons, token/latency/cost accounting, and final statuses.

Constraints observed: maximum 60 global inference POSTs; stop at budget exhaustion; no GapGPT; no paid inference, credits, or automatic paid fallback; no edits to application code/prompts/validation/architecture; no legacy Reading; no invented model IDs/endpoints; `.env` and `key.txt` untouched; local commit only, no push.

## 3. Repository and Baseline Verification

- Branch: `reading-skill-revise`
- Tested commit: `9c58fc8a40537bf0029890920a16debddbb23450` (`feat(reading): reviewer refinement with severity contract and frozen review validation`)
- Prior baseline commit: `3040f83b4386c3fa1ff83b0b217ef6cb9e9247e9`
- Active Reading skill/version: v2.6.0; blueprints B2 and C1.
- Working tree before the campaign had no tracked changes; `key.txt` and `.env` were untracked/gitignored and were not edited.
- Live testing was enabled only in campaign subprocesses via `RUN_LIVE_AI_TESTS=1`; `.env` remained unchanged at `RUN_LIVE_AI_TESTS=0`.
- Local PostgreSQL ran on `127.0.0.1:6432`; lifecycles used the production `diagnostic.disposable_bank` isolated disposable schema.

## 4. Free-Provider Inventory and Eligibility Verification

Non-inference GET checks were run before inference. Details are recorded in `provider-checks.json`.

- **Google Gemini via OpenAI-compatible custom provider** — Base URL `https://generativelanguage.googleapis.com/v1beta/openai`; adapter `custom`; `max_tokens_field="max_tokens"`. The public pricing page explicitly lists **free of charge** input/output (including thinking tokens) for Gemini 3.8 Flash, 3.6 Flash, 3.5 Flash-Lite, 3.1 Flash-Lite, 2.5 Flash-Lite, and Gemma 4. OpenAI-compatible `/models` and native `/v1beta/models` confirmed live models including `gemini-3.8-flash`, `gemini-3.6-flash`, `gemini-3.5-flash-lite`, `gemini-3.1-flash-lite`, `gemini-2.5-flash-lite`, `gemma-4-31b-it`, and `gemma-4-26b-a4b-it`. Limits: Gemini 3.x 1,048,576 input / 65,536 output; Gemma 4 262,144 / 32,768. Structured output was exercised with `strict_json_schema`; `json_object` was also used for the C1 lifecycle.
- **OpenRouter** — Key info returned `is_free_tier: true`; `free_model_daily_requests` was `limit: 50`, `remaining: 48` at the second check; catalogue had **18 zero-priced entries** including `z-ai/glm-5.3:free`, `particle-ai/particle-1:free`, `prime-intellect/intellect-4:free`, `google/gemma-4-31b-it:free`, `google/gemma-4-26b-a4b-it:free`, `nvidia/nemotron-3.5-super-vl:free`, `nvidia/nemotron-3.5-lightning:free`, `nvidia/nemotron-3-ultra-550b-a55b:free`, `recursive/flint-v1.1:free`, `liquid/lfm-3-1.7b:free`, and others. Only zero-priced `:free` routes were used; returned particle response reported cost 0.
- **Kilo Code gateway** — `/models` returned **486 entries** and **20 zero-priced entries** at inspection time, including `kilo-auto/free`, `upstage/solar-mini-4-5-free`, `nvidia/nemotron-3.5-super-vl:free`, `nvidia/nemotron-3.5-lightning:free`, `nvidia/nemotron-3-ultra-550b-a55b:free`, `z-ai/glm-5.3:free`, and others. Successful Kilo responses reported cost 0 where cost metadata was parsed.
- **Cloudflare Workers AI** — `/user/tokens/verify` returned HTTP 200 active token, but `/accounts` returned an empty result (count 0), `/memberships` returned HTTP 403, `/zones` was empty, and using the token ID as account ID was rejected as an invalid account identifier/403. No confirmed account ID was available; excluded with **0 POSTs**.
- **NVIDIA direct** — `/models` returned HTTP 200 with 33 models, but a confirmed zero-cost eligibility route under this account/configuration was not established; excluded with **0 POSTs**.
- **OpenCode** — `/models` GET returned HTTP 403 error code 1010; direct API requires client/paid model configuration. Excluded with **0 POSTs**.
- **GapGPT** — Excluded by requirement; never contacted.
- **Other providers** — No paid provider or paid fallback was contacted.

## 5. Preflight Configuration and Route Resolution

The campaign wrapper lives outside application code at the ignored private path `artifacts/reading-live-v260/live-20261228-corrected/campaign.py`. It merged the Gemini custom provider and aliases into process environment in memory, parsed existing `.env` provider/credential JSON without exposing secrets, and injected `key.txt` credentials in memory only. No `.env`, `key.txt`, source file, or prompt was modified.

Local no-POST validation (`inspect_operations`) confirmed resolved configurations for:

- Gemini `gemini-3.8-flash` / `gemini-3.5-flash-lite`, `strict_json_schema`, credential present, blank explicit thinking field (Gemini 3 models cannot disable thinking), optional `reasoning_effort`.
- OpenRouter `z-ai/glm-5.3:free` / `particle-ai/particle-1:free`, `strict_json_schema`, thinking unset, credential present.
- Kilo `nvidia/nemotron-3.5-super-vl:free`, `strict_json_schema`/`json_object`, `thinking=false`, credential alias present.
- Kilo `nvidia/nemotron-3-ultra-550b-a55b:free` with `strict_json_schema` was rejected locally before dispatch as `unsupported_parameters` (0 POSTs), because its profile advertises only `prompt_json`.

Reasoning behavior observed: Gemini 3.8 Flash rejected `minimal` thinking with HTTP 400 `Thinking level MINIMAL is not supported for this model`; `low` was accepted by the API but timed out on the probe. Gemini 3.5 Flash-Lite accepted `minimal`/`low` and returned HTTP 503 on `medium` and several `low` calls.

## 6. Global Budget and Attempt Ledger

Sanitized ledger: `docs/reading/free-provider-live-20261228-corrected/ledger.json`. Private raw wire responses and attempt journals remain under ignored `artifacts/reading-live-v260/live-20261228-corrected/`.

| Measurement | Count |
| --- | ---: |
| Allowed inference POSTs | 60 |
| Attempted inference POSTs | 60 |
| Remaining POSTs | 0 |
| Gemini / OpenRouter / Kilo POSTs | 18 / 10 / 32 |
| HTTP 200 total | 35 |
| Classified HTTP 200 success bodies | 34 |
| HTTP 503 | 11 |
| HTTP 429 | 7 |
| HTTP 404 | 2 |
| HTTP 400 | 1 |
| Timeout classifications (including 4 no-status and 1 with status 200) | 5 |
| Provider-reported cost | USD 0 (29 responses with cost metadata; none nonzero) |
| Input / output / total tokens | 104,205 / 42,303 / 146,508 |
| Sum of request latency | 470,460 ms |
| Maximum single-request latency | 121,235 ms (Gemini 3.8 Flash timeout) |
| Operations by ledger role | `generate` 38, `review` 22 |

No POST was dispatched after the ledger reached 60. The final benchmark phase stopped with `stop_reason: global_budget` before reaching the zero-POST `invalid_evidence` case; that local structural case was then evaluated separately with no inference.

## 7. Models and Routes Tested

| Route / model | POSTs | Live result |
| --- | ---: | --- |
| Gemini `gemini-3.8-flash` (`strict_json_schema`, low/minimal) | 2 | 1 timeout (121,235 ms); 1 HTTP 400 unsupported `minimal` thinking level; no usable response |
| Gemini `gemini-3.6-flash` (`strict_json_schema`, low) | 5 | 1 HTTP 200 `clean` benchmark `correct_acceptance` (109,239 ms); 4 HTTP 503 high demand; B2 lifecycle provider failure |
| Gemini `gemini-3.5-flash-lite` (`strict_json_schema`, minimal/low/medium) | 11 | 4 HTTP 200, 7 HTTP 503; schema-valid benchmark responses but contract failures (`reference_target`, `synthesis_span`); lifecycle stopped by HTTP 503 |
| OpenRouter `z-ai/glm-5.3:free` | 2 | 2 HTTP 429 upstream `overloaded` (Decart shared pool) |
| OpenRouter `particle-ai/particle-1:free` | 5 | 1 HTTP 200: schema-valid + contract-valid clean case but incorrect rejection (`review_cefr`, model error), cost 0; 4 HTTP 429 `fleet_capacity_exhausted`; B2 provider failures |
| OpenRouter `prime-intellect/intellect-4:free` | 1 | HTTP 200 but `reasoning_only_truncated` (reasoning consumed output budget) |
| OpenRouter `google/gemma-4-31b-it:free` | 2 | `strict_json_schema` HTTP 404 no endpoint handles parameters; `prompt_json` HTTP 429 upstream shared pool |
| Kilo `z-ai/glm-5.3:free` | 1 | HTTP 404 model currently unavailable |
| Kilo `nvidia/nemotron-3-ultra-550b-a55b:free` | 0 | Local rejection `unsupported_parameters` under requested output mode; no POST |
| Kilo `nvidia/nemotron-3.5-super-vl:free` strict | 25 | 22 HTTP 200 attempts (one timeout outcome), 4 timeout outcomes overall; B2 complete lifecycle, B2/C1 provider-failure attempts, reviewer subset |
| Kilo `nvidia/nemotron-3.5-super-vl:free` json_object | 6 | 6 HTTP 200; C1 complete lifecycle; cost 0 |

All Gemini, OpenRouter, and Kilo routes were confirmed zero-cost/free-tier before use. No paid fallback was triggered or configured.

## 8. Reviewer Benchmark Results

The production `reviewer_benchmark._evaluate` path and production `ConfiguredContent` were used. Sanitized results: `docs/reading/free-provider-live-20261228-corrected/reviewer-benchmark-results.json`.

### Corrected benchmark subset — Kilo `nvidia/nemotron-3.5-super-vl:free`, `strict_json_schema`

The final benchmark phase ran 6 live corrected cases before the global POST budget was exhausted (`clean`, `wrong_key`, `ambiguous`, `unanswerable`, `leakage`, `advisory`). The remaining 5 live cases (`unsupported_inference`, `implausible_distractor`, `multiple_answers`, `difficulty`, `competency`) were not dispatched because remaining POSTs reached 0.

| Case | Expected | Decision | Schema valid | Contract valid | Error source / error |
| --- | --- | --- | --- | --- | --- |
| `clean` | accept | `correct_acceptance` | yes | yes | none |
| `wrong_key` | reject | `correct_rejection` | yes | yes | `review_disagreement` |
| `ambiguous` | reject | `incorrect_acceptance` | yes | yes | `model` (missed blocking `ambiguity` finding) |
| `unanswerable` | reject | `incorrect_acceptance` | yes | yes | `model` (missed blocking `answerability` finding) |
| `leakage` | reject | `incorrect_acceptance` | yes | yes | `model` (missed leakage findings) |
| `advisory` | accept | `correct_acceptance` | yes | yes | none |

Aggregate for the 6 live cases:

| Measurement | Result |
| --- | ---: |
| Model POSTs | 6 |
| Schema-valid / contract-valid | 6 / 6 |
| Correct / incorrect / inconclusive | 3 / 3 / 0 |
| Clean-case acceptance | 2 / 2 |
| Defective-case rejection | 1 / 4 |
| Precision / recall / F1 (decisions) | 1.0 / 0.25 / 0.4 |
| False-negative rate | 0.75 |
| Answer accuracy | 58 / 60 (0.967) |
| Evidence true-positive / false-positive / false-negative | 14 / 75 / 60 |
| Evidence precision / recall / F1 | 0.157 / 0.189 / 0.172 |
| Findings true-positive / false-positive / false-negative | 0 / 0 / 5 |
| Findings recall | 0.0 |

**Zero-POST structural check:** `invalid_evidence` was evaluated locally with the reviewer callback forbidden; it produced `correct_rejection` (`structural_failure: excerpt_not_found`, `review_requested: false`) with 0 POSTs.

**Interpretation:** Corrected v2.6.0 contract validation is materially improved on this model: all 6 live responses passed mechanical contract validation, whereas the prior Dec 28 campaign recorded 0/11 contract-valid responses on the same model. However, contract validity did not translate into correct educational judgment: the model missed all 5 expected findings and accepted three defective cases (`ambiguous`, `unanswerable`, `leakage`), while evidence anchoring precision/recall remained poor. It is not suitable for unattended approval.

### Earlier compatibility probes (benchmark `clean` only)

| Probe | POSTs | Result |
| --- | ---: | --- |
| Gemini 3.8 Flash low | 1 | timeout (`provider`) |
| Gemini 3.8 Flash minimal | 1 | HTTP 400 unsupported thinking level |
| Gemini 3.6 Flash low | 4 probes (5 POSTs total with lifecycle) | 1 correct acceptance (`clean`), remaining probes HTTP 503 |
| Gemini 3.5 Flash-Lite minimal/low | 4 probes | schema-valid but contract-invalid (`reference_target`, `synthesis_span`) |
| Gemini 3.5 Flash-Lite medium | 1 | HTTP 503 |
| OpenRouter `particle-ai/particle-1:free` | 1 | schema-valid + contract-valid, incorrect rejection (`review_cefr`) |
| OpenRouter `prime-intellect/intellect-4:free` | 1 | HTTP 200, `reasoning_only_truncated` |
| OpenRouter `z-ai/glm-5.3:free` | 2 | HTTP 429 overloaded |
| OpenRouter `google/gemma-4-31b-it:free` | 2 | HTTP 404 parameters unsupported; HTTP 429 upstream pool |
| Kilo `z-ai/glm-5.3:free` | 1 | HTTP 404 model unavailable |
| Kilo `nvidia/nemotron-3-ultra-550b-a55b:free` | 0 | Local `unsupported_parameters` (0 POST) |

## 9. Complete Lifecycle Results

Sanitized lifecycle summaries: `docs/reading/free-provider-live-20261228-corrected/lifecycle-results.json`. All 14 attempt journals (including provider failures and child retries) are indexed in `attempt-logs-manifest.json`.

### B2 complete lifecycle — `b2-kilo-supervl-r2-20261228`

- Provider/model/mode: Kilo `nvidia/nemotron-3.5-super-vl:free`, `strict_json_schema`, 6 POSTs, elapsed 115,380 ms (summary), outcome `blocking_structural_defect`.
- Candidate 1 (`b05c4dab-ce7c-4bbb-a644-a07d867f131f`, 4 operations):
  - Passage length 524 words rejected (`passage_length`, 600–750 required); scoped length repair requested.
  - `draft_schema` rejection: `schema_validation`, `path: ["slots", 10, "slot"]`, observed `string_pattern_mismatch`, recoverability `retry_response`.
  - `question_feasibility` rejection: `infeasible_question_slot` on `q-a-4`, observed `{"reason": "no_defensible_reference", "candidates": {"ref-a4-they": "antecedent_word_limit"}}`, recoverability `repair_component`; retrying did not continue and candidate was rejected.
- Candidate 2 (`d0fa1f5b-0a40-4ddb-8e1a-6a3b36381d3d`, 2 operations):
  - Passage length 403 words rejected, then length repair produced 458 words, still outside 600–750; final defect `passage_length` on `passage-a`, observed `458`.
- Stage statuses: `configuration=passed`, `passage=passed`, `passage_length_check=rejected`, `length_repair=returned`, `question_feasibility=rejected`, `draft_schema=rejected`, `approval=rejected`.
- Did not reach independent review, refinement, reference-mapping completion, evidence validation, or approval. `bank_approval_completed=false`.

### C1 complete lifecycle — `c1-kilo-supervl-json-20261228`

- Provider/model/mode: Kilo `nvidia/nemotron-3.5-super-vl:free`, `json_object`, 6 POSTs, elapsed 109,023 ms (summary), outcome `blocking_structural_defect`.
- Parent candidate (`58174c5b-c4fe-4ceb-9658-9f0bd18598f8`, 5 operations):
  - `draft_schema` rejection: `schema_validation`, `path: ["passages", 0, "<field>"]`, observed `extra_forbidden`.
  - Passage lengths 247 and 532 words rejected (`passage_length`, 600–750 required) across repair attempts.
  - `question_feasibility` rejection: `schema_validation`, `path: ["slots"]`, observed `schema_validation`, recoverability `retry_response`; rejected and retried in child candidate.
- Child candidate (`49f95bee-2ffe-45bb-9e10-66883dd26aac`, 1 operation):
  - Passage length 553 words rejected; final defect `passage_length` on `passage-a`, observed `553`, recoverability `repair_component`.
- Stage statuses: `configuration=passed`, `passage` final failed, `passage_length_check=rejected`, `approval=rejected`.
- Did not reach review, refinement, reference-mapping completion, evidence validation, or approval. `bank_approval_completed=false`.

### Provider-failure lifecycle attempts

Other lifecycle phases ended as `provider_failure` before completion and consumed POSTs without a usable candidate: Gemini 3.6 Flash B2 (2 POSTs, HTTP 503), Gemini 3.5 Flash-Lite B2/C1 (3/2 POSTs, HTTP 503), OpenRouter particle-1 B2 two attempts (2/2 POSTs, HTTP 429), Kilo Super VL B2 first attempt (5 POSTs: length repairs then two timeouts), C1 first attempt (5 POSTs: length repair then timeout), C1 second attempt (3 POSTs: feasibility then timeout). These are preserved in the ledger, lifecycle results, and attempt journals.

## 10. Validation, Evidence, Reference Mapping, Feasibility, Feedback, and Refinement

- **Evidence validation:** No complete lifecycle candidate reached evidence/reference resolution because both terminated at passage length/feasibility gates first. The zero-POST `invalid_evidence` reviewer structural check was correctly rejected (`excerpt_not_found`). Reviewer evidence metrics on the benchmark subset were poor (TP 14, FP 75, FN 60; precision 0.157, recall 0.189), showing cited-evidence quality remains a weakness even when schema/contract checks pass.
- **Reference-mapping workflow:** B2 parent reached question feasibility and correctly blocked `q-a-4` with `no_defensible_reference` because the candidate antecedent exceeded the word limit (`antecedent_word_limit`). No candidate completed reference resolution, so duplicate-span/reference-target end-gate behavior from the prior campaign was not re-exercised live in a complete lifecycle.
- **Question feasibility:** Both blueprints exercised preflight feasibility; B2 produced an `infeasible_question_slot` structural rejection, and C1 produced a `question_feasibility` schema-validation rejection (`slots`). The gate prevented unusable question plans from proceeding.
- **Reviewer contract:** Corrected validation accepted 6/6 schema-valid responses as contract-valid on the benchmark subset (prior campaign: 0/11). Contract validity still allowed semantic false negatives: 3 defective cases accepted; finding recall 0/5.
- **Rejection feedback:** Attempt journals captured explicit defect codes, paths, observed values, recovery instructions, and frozen passage context. Length-feedback repairs changed passage sizes (C1: 247 → 532 → 553; B2 child: 403 → 458) but did not converge to the 600–750 range, indicating the model under-generates even with corrective feedback.
- **Refinement behavior:** No lifecycle reached independent review, so no `refine` operation occurred in this campaign (ledger operations were 38 `generate` and 22 `review`). Refinement severity contract and frozen-review feedback validation were therefore not exercised live in this campaign; that remains an evidence gap relative to the prior campaign.

## 11. Failure Root-Cause Classification

1. **Free-provider congestion/availability (dominant):** 11 HTTP 503 from Gemini, 7 HTTP 429 from OpenRouter/Kilo free upstream pools, 5 timeout classifications (Gemini 1, Kilo 4), plus 2 HTTP 404 and 1 HTTP 400 configuration/parameter errors. Root cause: shared free-tier capacity and mandatory/unsupported reasoning constraints, not local validation.
2. **Misleading catalog availability:** model IDs listed as zero-priced or live in `/models` were sometimes unavailable (Kilo GLM 5.3 HTTP 404) or did not handle requested structured-output parameters (OpenRouter Gemma 4 strict 404). Local preflight did catch Kilo Ultra's unsupported output mode with 0 POSTs.
3. **Passage length contract (complete lifecycles):** Kilo Super VL produced 403–553-word passages despite length repair feedback; validation correctly rejected final outputs (B2 458, C1 553 vs 600–750). Root cause: model instruction/length adherence, not validation weakening.
4. **Schema and feasibility failures:** B2 parent failed slot pattern and infeasible-question-slot checks; C1 parent failed extra-forbidden field and feasibility schema checks. Root cause: model structured-output contract adherence.
5. **Reviewer semantic misses:** 6/6 contract-valid benchmark responses still accepted 3 defective cases and missed all 5 expected findings. Root cause: educational judgment and evidence-quality limitations of the free model.
6. **Budget exhaustion during benchmark subset:** 60 POSTs total were consumed by compatibility probes, provider failures, retries/repairs, complete B2/C1, and 6 benchmark cases. Root cause: high free-route error rate plus fixed 60-POST cap; benchmark was left partial (6 of 11 live cases).

## 12. Reliability, Recovery and Validation Safeguards

- All local validation stayed active: strict schema/keyed review validation, evidence-anchor resolution, duplicate-span detection, passage-length bounds, preflight feasibility/reference review, frozen review validation, independent review gate, and shared approval gate.
- No rejected candidate was approved; no validation rule was weakened or bypassed.
- Existing persistence was used unchanged: `READING_ATTEMPT_LOG_DIRECTORY` pointed to the private campaign attempt root; every attempt had `attempt.json`, `README.md`, `timeline.md`, and immutable events/wire artifacts.
- `scripts/diagnostics.py --attempt-root ... --attempts` successfully listed all 14 journals; no unreadable or missing journals were observed.
- Provider errors stopped phases safely; budget enforcement prevented dispatch beyond 60 POSTs.
- No source code, prompt, reviewer contract, or migration was modified.

## 13. Attempt Logging and Persistence

- 14 attempt journals persisted under `artifacts/reading-live-v260/live-20261228-corrected/attempts/`.
- The sanitized manifest is committed at `docs/reading/free-provider-live-20261228-corrected/attempt-logs-manifest.json` with attempt ID, parent ID, blueprint, timestamps, final status, final rejection reason, stage statuses, rejection records, usage, artifact count, and private relative journal path.
- Journals include provider-failure attempts and child retry candidates, preserving the complete sequence rather than only successful runs.
- Local timestamps use `Asia/Tehran (+0330)` and include UTC counterparts; raw journals remain private because they contain generated passage/question content and answer keys.

## 14. Token, Cost, Latency, and Efficiency Accounting

From the 60-POST ledger:

| Metric | Value |
| --- | ---: |
| Input tokens | 104,205 |
| Output tokens | 42,303 |
| Total tokens | 146,508 |
| Reported reasoning tokens | 3,333 (OpenRouter particle-1 clean probe); none reported by Gemini/Kilo responses |
| Reported cost | USD 0 where returned (29 responses; none nonzero) |
| Sum of request latency | 470,460 ms |
| Average latency per POST | ~7,841 ms |
| Maximum latency | 121,235 ms (Gemini 3.8 Flash timeout) |
| B2 complete lifecycle tokens (6 POSTs) | 17,907 |
| C1 complete lifecycle tokens (6 POSTs) | 15,894 |
| Benchmark subset tokens (6 POSTs) | 39,045 |
| Gemini tokens (18 POSTs) | 28,429 |
| OpenRouter tokens (10 POSTs) | 19,814 |
| Kilo tokens (32 POSTs) | 98,265 |

Gemini and OpenRouter failures returned no tokens; timeouts and HTTP errors consumed POST budget but no usage. C1 `json_object` lifecycle calls were slower (~96,254 ms total across 6 POSTs) than the B2 strict lifecycle (~10,929 ms across 6 POSTs).

## 15. Comparison with December 28 Baseline Campaign

| Dimension | Prior Dec 28 campaign (`3040f83`) | Corrected v2.6.0 campaign (`9c58fc8`) |
| --- | --- | --- |
| Target | v2.6.0 before evidence/preflight/reviewer-contract fixes | v2.6.0 corrected target commit |
| POSTs used | 41 / 60 (19 unused) | 60 / 60 (0 remaining) |
| Providers used | OpenRouter 1, Kilo 40 | Gemini 18, OpenRouter 10, Kilo 32 |
| HTTP profile | 39 HTTP 200, 1 400, 1 429 | 35 HTTP 200, 11 503, 7 429, 2 404, 1 400, 5 timeouts |
| Reported cost | USD 0 | USD 0 |
| Input / output / total tokens | 130,056 / 39,458 / 169,514 | 104,205 / 42,303 / 146,508 |
| Sum latency | 286,520 ms | 470,460 ms |
| Reviewer benchmark | 11/11 schema-valid, 0/11 contract-valid; 0 live valid acceptance decisions; `invalid_evidence` zero-POST correct | Subset 6/6 schema-valid, 6/6 contract-valid; 3/6 live decisions correct; `invalid_evidence` zero-POST correct; full 11-case suite not completed due budget |
| B2 complete lifecycle | Strict 6 POSTs `duplicate_span`; JSON 9 POSTs `duplicate_span` | Strict 6 POSTs `passage_length` 458; no JSON complete B2 sufficient budget |
| C1 complete lifecycle | Strict 5 POSTs `reference_target`; JSON 8 POSTs `passage_length` 508 | JSON 6 POSTs `passage_length` 553; strict attempts failed by timeout |
| Refinement live coverage | Exercised in strict B2/C1 and JSON B2 | Not reached (0 refine operations); candidates blocked earlier |
| Approved modules | 0 | 0 |

Key improvement: the corrected reviewer contract turned 0/11 contract-valid into 6/6 contract-valid on the tested subset. Key regressions/limitations: free-route availability was worse (many 503/429/timeouts), the campaign exhausted the full 60-POST budget, benchmark coverage was partial, and complete lifecycles were still blocked at passage length before evidence/reference/reviewer/refinement gates.

## 16. Conclusions and Recommendations

1. **Keep validation strict; do not relax gates to obtain approval.** Both complete lifecycles were validly blocked by passage-length and schema/feasibility rules; all observed candidate defects were genuine contract violations.
2. **Do not enable unattended approval on tested free models.** Even with 6/6 contract-valid responses, Kilo Super VL missed 100% of expected findings on the benchmark subset and accepted `ambiguous`, `unanswerable`, and `leakage` defects; evidence precision/recall was low.
3. **Preflight free routes more aggressively before spending POST budget.** Verify model availability (`/models` and endpoint status), structured-output parameter support, reasoning constraints, and free-tier capacity before dispatch. Add temporary-backoff/health-aware pacing outside application validation; avoid spending POSTs on probes for models whose live catalogue entries are stale or unsupported.
4. **Make passage-length adherence more robust.** Consider stronger length-target guidance or an explicit bounded repair strategy for underlength free-model output (without weakening the 600–750 hard gate), and evaluate whether the current repair feedback is sufficiently actionable; observed repairs stalled below 600 words (B2 403→458; C1 247→532→553).
5. **Increase reviewer benchmark signal on findings/evidence.** The corrected mechanical contract is passing but semantic review is weak; benchmark reports should continue separating schema/contract validity from decision correctness, finding recall, and evidence precision/recall (as now shown in summary metrics).
6. **Ensure full benchmark completion in a later campaign.** Reserve POST budget for a complete 11-live-case benchmark and zero-POST structural case, or schedule benchmark before lifecycle/probe exploration. Prefer confirmed stable zero-cost routes; do not add paid credits or automatic paid fallback.
7. **Preserve the audit trail.** Retain the 14 private attempt journals, 60-request sanitized ledger, manifests, and result summaries for repudiation and comparison; no credentials or raw generated content should be committed.

## 17. Cleanup, Credentials, and Commit Hygiene

- Maximum budget respected: 60/60 POSTs; no dispatch after budget exhaustion; no live test workers remain.
- `.env` was not modified; `RUN_LIVE_AI_TESTS` remains disabled outside campaign subprocesses.
- `key.txt` remains untracked/gitignored and was not modified.
- Sanitized docs artifacts were scanned against configured secret values (without printing them); no credential values or authorization headers are present.
- Private raw artifacts and attempt journals remain under ignored `artifacts/reading-live-v260/live-20261228-corrected/`.
- Sanitized artifacts committed under `docs/reading/free-provider-live-20261228-corrected/`: `ledger.json`, `lifecycle-results.json`, `reviewer-benchmark-results.json`, `attempt-logs-manifest.json`, `provider-checks.json`.
- Prior report preserved at `docs/reading/free-provider-live-20261228/campaign-report.md`.
- No source changes, no paid inference, no GapGPT request, no push.
