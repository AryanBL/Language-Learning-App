# December 27 Reading v2.6.0 post-fix live evaluation

## Final status

The controlled live campaign is **complete at exactly 60 attempted inference
POSTs** (60/60 budget, 0 remaining). No further inference was dispatched after
the cap, no 402 retry or paid fallback occurred, and no paid account or credit
was used. Only confirmed zero-cost OpenRouter `:free` and Kilo free-pool routes
were contacted; see the [free-provider inventory](free-provider-inventory.md).

Reading **v2.6.0 remains the sole active version**, with the production B2 and
C1 blueprints, weighted ten-slot allocation, local typed/evidence validation,
independent blind review, scoped refinement, duplicate detection, and shared
approval intact. No alternative pipeline, allocator, stricter requirement, or
production data change was introduced. The campaign produced **one approved B2
module** in an isolated disposable database using OpenRouter Super VL; all
other lifecycle candidates remained rejected or awaiting independent review.
No live reviewer benchmark case was accepted.

## Ledger and checkpoints

Preflight catalog discovery made eight separate GETs (not counted against the
POST cap). All 60 POSTs were initiated and recorded before dispatch; each
lifecycle/frozen case's ledger synchronized with its recorded attempts
(`sync.matched=true`).

| Measurement | Count |
| --- | ---: |
| Attempted inference POSTs | 60 |
| OpenRouter / Kilo POSTs | 30 / 30 |
| HTTP 200 | 51 |
| HTTP 400 | 4 |
| HTTP 429 | 3 |
| HTTP 404 | 2 |
| Wire outcomes: returned / invalid JSON | 50 / 1 |
| Wire outcomes: configuration / rate limit | 5 / 3 |
| Wire outcomes: routing parameters unsupported | 1 |
| Segments: review / passage / length repair / questions / refine | 27 / 12 / 9 / 6 / 6 |
| Provider-reported cost on returned usage | USD 0 |
| Input / output / total tokens | 269,079 / 53,844 / 322,923 |
| Reported reasoning tokens | 0 |

Non-200 outcomes were: four Kilo Intellect 400s (mandatory reasoning cannot be
disabled), three 429s (two OpenRouter Gemma 4 31B, one Kilo Particle), and two
404s (OpenRouter Lightning parameter-routing rejection; Kilo Ultra upstream
function/account failure). Lightning's compatibility retry returned HTTP 200
but content that failed JSON decoding. "Budget" outcomes in later cases were
the campaign's own per-case POST caps (for example 5 for frozen Kilo Super VL,
2 for Lightning smoke, 7 for B2 Solar, and 1 for frozen Solar) or the global
60-post cap, not provider quota failures.

| Checkpoint | POSTs | Cases included | Status/outcome at checkpoint |
| --- | ---: | --- | --- |
| 20 | 20 | `full-b2-or-supervl` (7), `full-b2-kilo-supervl` (9), first 4 of `review-bench-or-supervl` | 20 HTTP 200, all wire outcomes `returned` |
| 40 | 40 | Previous cases, `review-bench-or-supervl` complete (11), `full-c1-or-supervl` (8), `frozen-b2-kilo-supervl` (5) | 40 HTTP 200, all wire outcomes `returned` |
| 60 | 60 | All 14 campaign entries, including Lightning, Gemma, Solar, and final benchmark probes | 51 HTTP 200; 4×400, 3×429, 2×404 |

## Lifecycle and benchmark results

| Case | Provider / model | Kind | POSTs | Result |
| --- | --- | --- | ---: | --- |
| `full-b2-or-supervl` | OpenRouter `nvidia/nemotron-3.5-super-vl:free` | B2 full | 7 | 3 candidates. First two rejected for `cross_question_leakage` (`q-a-3`, then `q-a-2`). Passage expanded 409→549→656 words; two scoped refinements; third candidate passed blind review and isolated shared approval. 8 paragraphs, 10 units. |
| `full-b2-kilo-supervl` | Kilo `nvidia/nemotron-3.5-super-vl:free` | B2 full | 9 | 4 candidates, 0 approved. Passage attempts: schema-invalid draft, then 588→677 via accepted repair. Questions failed `excerpt_ambiguous` (`q-a-10`), refinement still ambiguous, then review `review_disagreement` (`q-a-10`), final refinement failed `schema_validation` on option types/missing refs. Ended `blocking_contract_defect`. |
| `review-bench-or-supervl` | OpenRouter `nvidia/nemotron-3.5-super-vl:free` | Reviewer benchmark, 12 variants | 11 | 10 schema-invalid responses (mostly `units` as an object instead of the required list, or `quality`/`findings` misplaced/missing). `invalid_evidence` correctly rejected locally (`excerpt_not_found`) with **0 POSTs**. `leakage` was schema-valid but rejected `accepted=false` after missing the expected finding (`review_disagreement`, 1 false negative). |
| `full-c1-or-supervl` | OpenRouter `nvidia/nemotron-3.5-super-vl:free` | C1 full | 8 | 1 candidate. Passage draft schema-invalid, then 361→570→719 via two repairs (accepted); questions returned. All three review attempts were schema-invalid (`units` not a list; `quality`/`findings` missing). Outcome `awaiting_independent_review`, reasons `schema_validation` and `review_pending`. |
| `frozen-b2-kilo-supervl` | Kilo `nvidia/nemotron-3.5-super-vl:free` | B2 frozen fixture | 5 | Fixture remained 674 words/8 paragraphs. First candidate: review returned `synthesis_span` (`q-a-2`), then `review_disagreement` (`q-a-5`) → rejected. Refinement preserved the frozen passage; next scoped review schema-invalid; next review hit the case budget. Outcome `awaiting_independent_review` with a `budget` defect. 0 approved. |
| `smoke-b2-or-lightning` | OpenRouter `nvidia/nemotron-3.5-lightning:free` | B2 full | 2 | First POST HTTP 404 `routing_parameters_unsupported` on `json_object`; bounded compatibility retry used `prompt_json` (HTTP 200) but produced invalid JSON. Stopped at case budget. |
| `full-b2-or-gemma31b` | OpenRouter `google/gemma-4-31b-it:free` | B2 full | 2 | Both POSTs HTTP 429 upstream rate limit; no content. |
| `full-b2-kilo-solar` | Kilo `upstage/solar-mini-4-5-free` | B2 full | 7 | Three passages were overlong: 952, 900, 830 words. Four compression repairs reduced only 952→914→894 and 900→825→814, all still outside 600–750. Third candidate stopped at case budget. 0 approved. |
| `frozen-b2-kilo-solar` | Kilo `upstage/solar-mini-4-5-free` | B2 frozen fixture | 1 | Question response schema-invalid (`questions[1].options[0]` extra field), then stopped at case budget. 0 approved. |

### Additional reviewer benchmark probes

| Case | Route | POSTs | Result |
| --- | --- | ---: | --- |
| `review-bench-kilo-intellect` | Kilo `prime-intellect/intellect-4:free` | 4 | All four HTTP 400 `configuration`: reasoning is mandatory and cannot be disabled. |
| `review-bench-kilo-particle` | Kilo `particle-ai/particle-1:free` | 1 | HTTP 429 rate limit. |
| `review-bench-kilo-lightning` | Kilo `nvidia/nemotron-3.5-lightning:free` | 1 | HTTP 200 but schema-invalid; returned plain answer strings instead of typed units. |
| `review-bench-kilo-solar` | Kilo `upstage/solar-mini-4-5-free` | 1 | HTTP 200 but schema-invalid; mostly structured output did not satisfy the review contract. |
| `review-bench-kilo-ultra` | Kilo `nvidia/nemotron-3-ultra-550b-a55b:free` | 1 | HTTP 404 upstream function not found for account. |

## Implemented fixes versus deferred work

Implemented in v2.6.0 and exercised by this campaign:

- **Bounded provider compatibility negotiation and provenance.** Lightning's
  404 triggered one weaker-mode retry under the same route and budget; both
  POSTs were accounted for. Effective wire mode, reasoning controls, requested
  and returned model, status, usage, and outcome were recorded per dispatch.
- **Passage development plan and typed paragraph length repair.** Expansion
  repairs succeeded where the model returned valid replacements:
  OpenRouter B2 409→549→656, Kilo B2 588→677, and C1 361→570→719. Hard
  600–750-word validation still rejected every out-of-range result.
- **Frozen passage preservation and scoped refinement.** Refinement in the
  frozen Kilo fixture retained the 674-word passage and 8 paragraphs. Scoped
  review and refinement ran only after blocking findings and preserved the
  original candidate boundary.
- **Review-safe recovery and pending state.** C1 and frozen Kilo Super VL ended
  as `awaiting_independent_review`/pending rather than being falsely approved.
  Local review shape repair recovered the narrow cases that matched v2.6.0's
  intended repairs, including the final approved OpenRouter B2 review.
- **Role configuration and pinned pending roles.** Stage overrides and role
  fingerprints were part of the production configuration path; no model was
  selected automatically on failure.
- **Deterministic reviewer benchmark and isolated accounting.** The B2
  benchmark used the manually authored source, audited keys, blind projection,
  and denominator-aware measurements. `invalid_evidence` exercised the
  zero-POST local projection boundary.

Deferred or not implemented (preserved as boundaries):

- Multi-stage passage assembly remains deferred; production still uses
  single-call passage generation with bounded targeted repair.
- Mid-generation resume after an interrupted pre-freeze repair was not added;
  telemetry persists the attempt/scope, but there is no new resume path.
- Broad reviewer schema coercion or alternative review contracts were not added;
  the observed object-vs-list and misplaced-field failures therefore remain
  blocking contract defects.
- Provider-facing semantic benchmarks and a separately authored C1 benchmark
  remain future work; only the B2 benchmark was used live.
- Automatic model switching or paid fallback remains absent; failed routes did
  not silently move to another model.

## Failure classification

1. **Provider availability, routing, and quota (10 POSTs without usable
   content).** Gemma and Particle 429s, Intellect's mandatory-reasoning 400s,
   Lightning's 404 routing rejection, Ultra's 404 account/function failure, and
   Lightning's 200-invalid-JSON response. These are compatibility/availability
   failures, not educational judgments.
2. **Contract and schema failures.** The dominant remaining blocker: 16 of 21
   returned review responses were schema-invalid. OpenRouter Super VL almost
   always returned `units` as an object rather than a list and omitted or
   misplaced `quality`/`findings`; C1 review failed 3/3; benchmark failed 10/12;
   Kilo Solar/Lightning review probes failed; Kilo Super VL's final scoped
   refinement had malformed options; Solar's frozen question had extra option
   fields.
3. **Model/semantic quality failures.** OpenRouter B2's first two question sets
   leaked across questions (resolved only after two refinements). Kilo Super VL
   repeatedly produced ambiguous excerpts (`q-a-10`) and review disagreements.
   Frozen Kilo Super VL had an evidence synthesis failure (`q-a-2`) and a
   disagreement on `q-a-5`. OpenRouter Super VL's schema-valid benchmark
   `leakage` response missed the planted leakage finding.
4. **Passage-length repair limits.** Expansion of short drafts now works for
   Super VL routes. Compression of Solar's persistently overlong drafts does
   not: four repairs left every passage above 750 words, showing a model-output
   mismatch rather than a repair-path crash.
5. **Budget exhaustion (campaign cap).** Several cases reached their configured
   per-case POST allowance while still in repair/refinement/review. These are
   accounting stops, not evidence that a further request would have succeeded;
   no extra request was made because the global cap was 60.

No blocking major/critical safeguard was bypassed or weakened: every local
schema, evidence, length, duplicate, review, and approval check remained in
force, and every non-completed candidate stayed rejected or pending.

## Role-specific model recommendations

| Role | Evidence-backed recommendation | Caveats |
| --- | --- | --- |
| Passage generation | **OpenRouter `nvidia/nemotron-3.5-super-vl:free`** | Only route in an approved full B2 lifecycle; C1 passage also validated after two repairs. Uses substantial POST budget and initial drafts were short. |
| Passage length repair | **OpenRouter Super VL** or **Kilo Super VL** | Expansion repairs were accepted on both routes (409→656, 361→719, 588→677). Solar's compression repairs failed repeatedly; do not rely on Solar where overlong output is likely. |
| Question generation and scoped refinement | **OpenRouter Super VL** | Only tested route that completed refinement to approval; required two refinements because of cross-question leakage. Kilo Super VL's question/refinement path produced ambiguous excerpts and a final schema failure. |
| Independent review | **No confirmed reliable free reviewer** | OpenRouter Super VL was schema-valid in only 2 of 15 review POSTs and missed a planted leakage finding. Kilo Super VL was schema-valid in 3 of 4 lifecycle review POSTs but every review produced a blocking defect/disagreement and had no passing benchmark run. Solar, Lightning, Intellect, Particle, and Ultra were unusable for review. Do not enable unattended shared approval on any free reviewer from this evidence; require strict validation and further authorized evaluation. |
| Fallback/exclusion | Exclude `kilo-auto/free`, Intellect, Lightning, Gemma, Particle, and Ultra for current roles | Their failures were policy, routing, quota, or contract failures observed within the test budget. |

## Offline replay and cleanup

Offline replay used recorded exchanges only with zero external requests and
matched original behavior:

- `full-b2-or-supervl`: `matches_original=true`, reproducing
  `completed_isolated_approval` across 7 exchanges.
- `full-b2-kilo-supervl`: `matches_original=true`, reproducing
  `blocking_contract_defect`.
- `frozen-b2-kilo-supervl`: reproduced `awaiting_independent_review` with the
  recorded budget defect across 5 exchanges and the re-applied cap.
- `review-bench-or-supervl`: all 12 benchmark variants, including the zero-POST
  `invalid_evidence` case, semantically matched recorded results.

Replay artifacts are stored with the sanitized campaign artifacts under the
ignored `artifacts/reading-live-v260/live-20261227/replay/` directory. The
disposable PostgreSQL service `reading-test-pg` was stopped and removed. The
ignored `.env` remains at `RUN_LIVE_AI_TESTS=0`; `key.txt` is untouched and
untracked; a scan of the campaign artifacts and reading reports found no
credential values or authorization-bearing patterns. Historical reports and
archives were preserved. Only this report and the provider inventory are added
to the repository; no source code was changed and no push was made.
