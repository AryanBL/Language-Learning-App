# Reading v2.6.0 Free-Provider Live Campaign Report (2026-12-28)

## 1. Executive Summary

This campaign executed live, zero-cost inference against free routes only, using the unmodified Reading v2.6.0 production pipeline. It used **41 of the 60 allowed inference POSTs** (19 unused). Every POST was logged before dispatch in a persistent ledger; no POST was sent after choosing to stop. Reported provider cost was **USD 0** and reasoning tokens were **0**.

Live results:

- **OpenRouter** `nvidia/nemotron-3.5-super-vl:free`: one attempted reviewer POST returned **HTTP 429**, free-models-per-day limit with `X-RateLimit-Remaining: 0` and reset `2026-12-28T00:00:00Z`. No further OpenRouter POST was dispatched.
- **Kilo** `nvidia/nemotron-3.5-super-vl:free`: 39/39 HTTP 200 (one response body was invalid JSON), zero reported cost. The full reviewer benchmark was schema-valid in **11/11** model responses but contract-valid in **0/11**; all lifecycle attempts terminated as `blocking_structural_defect`.
- **Kilo** `recursive/flint-v1.1:free`: one probe POST returned **HTTP 400** because reasoning is mandatory and cannot be disabled; no retry or fallback was sent.
- **B2 lifecycles:** strict-schema attempt 6 POSTs (`duplicate_span`, `q-a-8`); JSON-object attempt 9 POSTs (`duplicate_span` across `q-a-3`–`q-a-8`, plus earlier `invalid_json`/schema and length failures).
- **C1 lifecycles:** strict-schema attempt 5 POSTs (`reference_target`, `q-a-6`); JSON-object attempt 8 POSTs (`passage_length`, final 508 words vs 600–750 required).
- **Attempt logging:** 7 candidate/retry journals persisted under the private campaign attempt root with local `Asia/Tehran` (`+0330`) timestamps. Reviewer wire, decoded, and normalized responses were preserved in private benchmark artifacts.
- No application code, prompts, validation rules, reviewer contracts, or architecture were changed. No credentials were exposed or committed. No paid inference or GapGPT route was used.

## 2. Objective and Scope

The campaign evaluated:

1. Complete B2 and C1 module lifecycles through the production generation, validation, refinement, review, and approval gates.
2. The production reviewer benchmark (`reviewer_benchmark`, 12 cases; 11 live cases plus the zero-POST `invalid_evidence` structural case).
3. Provider compatibility, specifically free-tier eligibility and non-reasoning route behavior under the current production configuration.
4. Persistent, sanitized evidence: inference ledger, attempt journals, reviewer outputs, rejection reasons, and final statuses.

Constraints observed: branch `reading-skill-revise`, baseline commit `3040f83b4386c3fa1ff83b0b217ef6cb9e9247e9`; maximum 60 inference POSTs; no GapGPT; no paid models, credits, or paid fallbacks; no invented model IDs/endpoints; no edits to `key.txt` or application source; local-only commit, no push.

## 3. Repository and Baseline Verification

- Branch: `reading-skill-revise`
- Baseline commit: `3040f83b4386c3fa1ff83b0b217ef6cb9e9247e9` (`docs(reading): record free-provider live evaluation status (offline baseline)`)
- Active Reading skill/version: v2.6.0, production blueprints B2 and C1.
- Working tree before the campaign was clean; `key.txt` was untracked/gitignored.
- Live testing was enabled only inside the campaign subprocesses (`RUN_LIVE_AI_TESTS=1`); the repository `.env` remains at `RUN_LIVE_AI_TESTS=0`.
- PostgreSQL was the local Compose service on `127.0.0.1:6432`; each lifecycle used an isolated disposable schema created and dropped by `diagnostic.disposable_bank`.

## 4. Free-Provider Inventory and Eligibility Verification

The live provider catalogues and the public free-provider list (`https://github.com/mnfst/awesome-free-llm-apis`) were checked before inference:

- **OpenRouter:** key info GET returned `is_free_tier: true`; catalogue GET returned 18 currently zero-priced `:free`/free routes; free-tier limits observed/documented as 20 RPM and 50 requests/day. Only `:free` routes were considered.
- **Kilo Code gateway:** `/models` GET returned 486 entries and 20 zero-priced entries at inspection time. The confirmed free pool included `nvidia/nemotron-3.5-super-vl:free`, `nvidia/nemotron-3.5-lightning:free`, `nvidia/nemotron-3-ultra-550b-a55b:free`, `recursive/flint-v1.1:free`, `z-ai/glm-5.3:free`, and others.
- **GapGPT:** excluded and never contacted.
- **Other providers:** Gemini, NVIDIA direct, OpenCode, and Cloudflare Workers AI were not used in this campaign (prior inventory/account/data-term findings and lack of a confirmed zero-cost route under the current configuration). No paid model or fallback was contacted.

All inference POSTs in this campaign went to preferences resolved from the existing application configuration and confirmed zero-priced catalogue entries. No model ID or endpoint was invented.

## 5. Preflight Configuration and Route Resolution

Local validation (`python -m app.assessment.reading validate` equivalent via the campaign runner) passed with no inference:

- OpenRouter `nvidia/nemotron-3.5-super-vl:free` (`json_object`) resolved all stages with credential present, `thinking=false`, and expected token caps.
- Kilo `nvidia/nemotron-3.5-super-vl:free` (`strict_json_schema`) resolved all stages with credential present, `thinking=false`, and expected token caps.
- Kilo `recursive/flint-v1.1:free` was probed only after catalogue confirmation of zero price and response-format support; the provider rejected disabling mandatory reasoning with HTTP 400.

Stage settings used: generation/passage/repair/questions, review, and refinement explicitly routed to the selected provider/model; existing `.env` sampling and budget limits were kept; credential aliases were selected appropriately per provider (OpenRouter direct key; Kilo aliases). No `.env` or credential file content was edited.

## 6. Global Budget and Attempt Ledger

The campaign ledger is committed as sanitized JSON at `docs/reading/free-provider-live-20261228/ledger.json`; private raw evidence remains under the ignored `artifacts/reading-live-v260/live-20261228/` directory.

| Measurement | Count |
| --- | ---: |
| Allowed inference POSTs | 60 |
| Attempted inference POSTs | 41 |
| Remaining POSTs | 19 |
| OpenRouter / Kilo POSTs | 1 / 40 |
| HTTP 200 | 39 |
| HTTP 400 | 1 |
| HTTP 429 | 1 |
| Kilo Super VL HTTP 200 | 39 |
| Wire outcomes: returned | 27 |
| Wire outcomes: schema-valid but contract-invalid (benchmark) | 11 |
| Wire outcomes: invalid JSON (Kilo Super VL, B2 JSON passage) | 1 |
| Wire outcomes: rate limit / configuration | 1 / 1 |
| Segments: review / passage / length repair / questions / refine | 13 / 9 / 9 / 3 / 7 |
| Provider-reported cost | USD 0 |
| Input / output / total tokens | 130,056 / 39,458 / 169,514 |
| Reported reasoning tokens | 0 |

No retry was sent for payment, authentication, unsupported-model, or mandatory-reasoning errors. The only compatibility retry mechanism present in production is for explicit request-format/mode negotiation; no such retry was triggered in this campaign. The global budget check refuses dispatch at 60; the campaign stopped at 41 because further free routes were unavailable or incompatible under the non-reasoning configuration.

## 7. Attempt Logging and Persistence

The existing `AttemptLog` implementation was used unchanged through `READING_ATTEMPT_LOG_DIRECTORY` pointed at the private campaign root `artifacts/reading-live-v260/live-20261228/attempts/`. No duplicate logging system was created.

- 7 attempt journals were persisted (candidate/retry journals for the four lifecycle runs).
- Each journal contains `README.md`, `attempt.json`, `timeline.md`, and immutable `events/` entries covering creation, configuration, passage drafts/revisions, frozen passage, question generation, validation/rejections, refinement, HTTP results, raw wire body/response, normalized responses, and final status.
- Local timestamps use the process timezone **Asia/Tehran (+0330)**; journals pin `timezone: Asia/Tehran`, with both `timestamp_local` and `timestamp_utc`.
- Persistence was verified during and after execution; the sanitized manifest is committed at `docs/reading/free-provider-live-20261228/attempt-logs-manifest.json`.

The full private attempt journals were retained and not committed because they contain generated educational material and answer keys.

## 8. Reviewer Benchmark Results

The production benchmark was run with the production `ConfiguredContent` path and `reviewer_benchmark._evaluate`; the private case files retain raw decoded, wire, and normalized responses, while the sanitized result summary is committed at `docs/reading/free-provider-live-20261228/reviewer-benchmark-results.json`.

### Kilo `nvidia/nemotron-3.5-super-vl:free`, `strict_json_schema`

| Measurement | Result |
| --- | ---: |
| Cases in benchmark | 12 |
| Model POSTs | 11 |
| Schema-valid responses | 11 / 11 |
| Contract-valid responses | 0 / 11 |
| Correct decisions | 1 (only zero-POST `invalid_evidence` correct rejection) |
| Inconclusive decisions | 11 |
| Incorrect decisions | 0 |
| Clean acceptance | 0 / 2 |
| Defective rejection | 1 / 10 (structural `invalid_evidence` only) |
| Normalization applied | `unpack_review_slots` on all 11 decoded responses |

Failure distribution for the 11 live responses:

- `duplicate_span`: 6 cases (`ambiguous`, `unanswerable`, `implausible_distractor`, `leakage`, `difficulty`, `competency`).
- Contradictory review quality flags: 5 cases:
  - `review_quality_free_of_cross_item_leakage` on `clean`, `wrong_key`, `unsupported_inference`;
  - `review_quality_fair_and_accessible` on `multiple_answers`;
  - `review_quality_writing_burden_appropriate` on `advisory`.
- `invalid_evidence` was correctly rejected locally with `excerpt_not_found` and **0 POSTs**.

The model produced schema-valid keyed objects and was recovered successfully by the intended producer normalization, but failed the production contract/quality checks. No benchmark case was accepted or scored as a valid reviewer decision, so answer/evidence/finding metrics remain undefined rather than being treated as success.

### OpenRouter benchmark attempt

One `clean` case POST returned HTTP 429 (`free-models-per-day`, remaining 0, reset `2026-12-28T00:00:00Z`). The benchmark phase stopped immediately; no further OpenRouter cases were attempted.

### Free-route probe

One `clean` benchmark POST to Kilo `recursive/flint-v1.1:free` returned HTTP 400: `Reasoning is mandatory for this endpoint and cannot be disabled.` It was recorded as a provider configuration failure and not retried.

## 9. B2 Lifecycle Results

### Strict JSON Schema (`full-b2-kilo-supervl-20261228`)

- Provider/model: Kilo `nvidia/nemotron-3.5-super-vl:free`
- POSTs: 6
- Outcome: `blocking_structural_defect`
- Passage draft: 517 words, rejected locally for `passage_length` (600–750 required); one scoped length repair was accepted and passage validation passed.
- Questions were generated and projected, then scoped refinement ran three times.
- Terminal defect: `reference_resolution` / `duplicate_span` on `q-a-8`; prior refinement rejections included `excerpt_not_found` and repeated `duplicate_span`.
- Stage statuses: `refine_draft=passed`, `reference_resolution=failed`; `slot_plan_valid=false`, `evidence_validated=false`, `bank_approval_completed=false`.
- Attempt journal: `e64896ff-b6e0-4071-b06a-f170ecdfe029` (6 operations, 24,054 total tokens).

### JSON Object (`full-b2-kilo-supervl-json-20261228`)

- Provider/model: Kilo `nvidia/nemotron-3.5-super-vl:free`
- POSTs: 9
- Outcome: `blocking_structural_defect`
- First candidate: one HTTP 200 response contained invalid JSON (`invalid_json`), followed by passage-length and schema failures; rejected and retried in a child journal.
- Child candidate: passage length rejections, passage expected-length retry, then `duplicate_span` on `q-a-3` through `q-a-8` (six final defects); refinement did not remove the duplicate evidence spans.
- Attempt journals: `c18c3460-e3bf-4ed3-9fa0-4ea900e1aa63` (rejected, schema_validation), `db778a21-5315-47da-a020-ee3748227f60` (rejected, duplicate_span).

Neither B2 lifecycle reached independent review or shared approval because candidate construction and educational/evidence validation correctly blocked invalid output.

## 10. C1 Lifecycle Results

### Strict JSON Schema (`full-c1-kilo-supervl-20261228`)

- Provider/model: Kilo `nvidia/nemotron-3.5-super-vl:free`
- POSTs: 5
- Outcome: `blocking_structural_defect`
- Passage and questions were produced and validated; the candidate entered scoped refinement.
- Terminal defect: `reference_resolution` / `reference_target` on `q-a-6` (cite the public expression and exact selected option text), with repeated `reference_target` and one `excerpt_not_found` across three refinements.
- Attempt journal: `f3ca907a-b371-487d-9279-70c31d0dbe79` (5 operations, 22,190 total tokens).

### JSON Object (`full-c1-kilo-supervl-json-20261228`)

- Provider/model: Kilo `nvidia/nemotron-3.5-super-vl:free`
- POSTs: 8
- Outcome: `blocking_structural_defect`
- Three candidate attempts; every attempt ended at `passage_length_check`, including initial and repair outputs. Final observed length was 508 words against the hard 600–750 range.
- Attempt journals: `65c296f5-97d4-497f-8458-cb510afe0d42`, `86403cb3-25ec-42aa-a28c-fc30c2d50a57`, `f30465f9-2490-48b1-8d6f-312fb103fd6c`.

Neither C1 lifecycle reached independent review or shared approval.

## 11. Provider Compatibility Findings

| Route | Live observation | Compatibility conclusion |
| --- | --- | --- |
| OpenRouter `nvidia/nemotron-3.5-super-vl:free` | 1 POST → HTTP 429; free daily limit remaining 0; reset `2026-12-28T00:00:00Z` | Free-tier route is real but quota-exhausted for this key/day; unusable for the campaign window. No paid credits added and no retry. |
| Kilo `nvidia/nemotron-3.5-super-vl:free` | 39/39 HTTP 200; 38 usable responses plus 1 HTTP-200 invalid-JSON body; `thinking=false` honored (`disable_requested`); reported cost USD 0 | Transport-compatible and zero-cost, but unreliable for strict Reading contracts, references, and passage length; no approved module or valid benchmark decision. |
| Kilo `recursive/flint-v1.1:free` | 1 POST → HTTP 400; reasoning mandatory and cannot be disabled | Incompatible with the current non-reasoning stage configuration; excluded without retry. |
| Other free-pool entries (e.g. Lightning, Intellect, Ultra, Solar, etc.) | Not retried in this campaign; prior campaign evidence and live catalogue reviewed | Not selected for additional spend of the POST budget; prior evidence showed mandatory-reasoning, schema, length, or routing failures. |

All 40 Kilo POSTs avoided fallback to paid providers; reported cost was 0 on every returned response.

## 12. Failure Root-Cause Classification

Every failed attempt was mapped to a root cause without weakening any validation:

1. **Provider quota/availability (1 POST):** OpenRouter daily free-model quota exhausted (HTTP 429). Root cause: shared free-tier daily limit, not model or pipeline behavior.
2. **Provider configuration/policy incompatibility (1 POST):** Kilo Flint route requires reasoning; production configured `thinking=false`. Root cause: mandatory reasoning unsupported by current non-reasoning route policy.
3. **Malformed model output (2 POSTs):** one HTTP 200 invalid-JSON passage response in B2 JSON, plus several schema-validation/schema-rejection events in retry attempts. Root cause: model response did not conform to the required structured contract.
4. **Passage length contract (9 passage/length-repair POSTs across lifecycle attempts):** underlength drafts and repairs, including B2 first draft 517 words and C1 JSON final 508 words against 600–750. Root cause: model cannot reliably hit hard length bounds; repair attempts sometimes helped B2 strict but not C1 JSON.
5. **Reference/evidence contract (strict B2 and C1 refinements):** repeated `duplicate_span`, `excerpt_not_found`, and `reference_target` on specific slots (`q-a-8`, `q-a-6`). Root cause: model-refinement loop did not produce unique, exact anchors/selected-option references; the production validators correctly rejected them.
6. **Reviewer quality/contract failures (11 benchmark cases):** schema-valid responses were rejected for repeated evidence spans or contradictory quality flags. Root cause: model educational-judgment contract adherence, not transport or schema decoding.
7. **Refinement/retry budget exhaustion:** B2 JSON used 2 candidate journals (9 POSTs) and C1 JSON used 3 candidate journals (8 POSTs); B2/C1 strict exhausted refinement attempts with the same semantic defects. Root cause: bounded refinement budget plus non-converging model output, not a crash or hidden retry.

## 13. Reliability, Recovery and Validation Safeguards

- All local checks remained active: strict schema/keyed review validation, passage-length checks, evidence-anchor resolution, reference-target validation, duplicate/leakage/review-quality contracts, independent-review gating, and shared bank-approval gating.
- No rejected candidate was approved; no validation rule was weakened or bypassed.
- Recovery behavior worked as designed: B2 JSON created a successor journal after initial rejection; length repairs ran only when called for; invalid review/evidence responses stayed rejected; `invalid_evidence` benchmark case was rejected locally with zero POSTs.
- The production compatibility mechanism was not abused for paid fallback or repeated failures; provider errors triggered immediate phase stop.
- No application source, skill prompt, reviewer contract, or migration was modified. Only a campaign wrapper outside application code, private evidence, sanitized docs artifacts, and this report were produced.

## 14. Token, Cost, Latency and Efficiency Accounting

From the persistent ledger (41 POSTs):

| Metric | Value |
| --- | ---: |
| Input tokens | 130,056 |
| Output tokens | 39,458 |
| Total tokens | 169,514 |
| Reasoning tokens | 0 |
| Reported cost | USD 0 |
| Sum of request latency | 286,520 ms |
| Average latency per POST | ~6,988 ms |
| Kilo benchmark tokens (11 POSTs) | 70,164 |
| B2 strict tokens (6 POSTs) | 24,054 |
| C1 strict tokens (5 POSTs) | 22,190 |
| B2 JSON tokens (9 POSTs) | 36,114 |
| C1 JSON tokens (8 POSTs) | 16,992 |

JSON-object lifecycle runs were slower and more retry-heavy (B2 JSON 156,002 ms total; C1 JSON 85,889 ms total) than strict-schema runs. All token usage came from Kilo free-pool responses except the one OpenRouter 429 and one Kilo Flint 400, which returned no usable content.

## 15. Concise Model Comparison Table

| Model / route | Free-tier verification | Live availability this campaign | Reviewer benchmark | B2 lifecycle | C1 lifecycle | Overall recommendation |
| --- | --- | --- | --- | --- | --- | --- |
| Kilo `nvidia/nemotron-3.5-super-vl:free` | Live catalogue price `0/0`; 39 HTTP 200; cost USD 0 | Available; one HTTP-200 invalid-JSON body | 11/11 schema-valid, 0/11 contract-valid | Strict: 6 POSTs, `duplicate_span`; JSON: 9 POSTs, `duplicate_span` | Strict: 5 POSTs, `reference_target`; JSON: 8 POSTs, `passage_length` | Experimental only; not reliable enough for approval or unattended use; validation must remain strict |
| OpenRouter `nvidia/nemotron-3.5-super-vl:free` | Key info `is_free_tier=true`; catalogue price `0/0`; free daily cap 50 | HTTP 429 daily quota exhausted (remaining 0) | Not completed (1 POST, rate limit) | Not executed | Not executed | Unavailable within campaign window; do not add credits or retry on free quota |
| Kilo `recursive/flint-v1.1:free` | Live catalogue price `0/0` | HTTP 400 mandatory reasoning | Probe 1 POST failed configuration | Not executed | Not executed | Excluded under non-reasoning policy |

## 16. Cleanup, Credentials and Commit Hygiene

- `RUN_LIVE_AI_TESTS` remains `0` in `.env`; live mode was only process-scoped during the campaign.
- No background workers, long-running inference processes, or disposable database schemas remain.
- `key.txt` was not modified and remains untracked/gitignored. No credential values, authorization headers, or secret-bearing URLs appear in the report or committed sanitized artifacts (checked by scanning the artifacts against configured secret values without printing them).
- Private raw responses and attempt journals remain under the ignored `artifacts/reading-live-v260/live-20261228/` tree; sanitized ledger/result/manifest artifacts are committed under `docs/reading/free-provider-live-20261228/`.
- No paid inference, paid fallback, credits, GapGPT request, or network call to a paid model occurred. No source code changed, and no push was performed.

## 17. Conclusions and Recommendations

1. **Keep v2.6.0 validation strict.** Every observed defect was caught by existing local gates; relaxing contracts would convert schema-valid but incorrect model output into falsely accepted material.
2. **Do not enable unattended shared approval on tested free reviewers.** Kilo Super VL produced schema-valid responses but zero contract-valid benchmark decisions, and neither B2 nor C1 reached independent review in live lifecycles.
3. **OpenRouter free pool needs a fresh daily quota window.** This campaign confirmed the route and quota behavior but could not use it due the 50/day free limit. Do not purchase credits or fall back to paid models to bypass this.
4. **Non-reasoning policy blocked reasoning-only free routes.** Routes requiring mandatory reasoning (for example Kilo Flint) were correctly rejected by the configured capability checks; keep excluding them unless policy explicitly changes.
5. **Use the remaining 19 POSTs only in a later authorized campaign** with a fresh quota window or another confirmed zero-cost, non-reasoning structured-output model. Prefer strict JSON Schema for generation and review contracts, and preserve strict passage/reference validators.
6. **Retain the existing attempt-log and ledger trail.** The 7 local-timezone journals and 41-request ledger provide complete repudiation evidence for future comparison and replay without re-dispatching inference.
