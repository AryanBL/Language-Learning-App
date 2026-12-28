# Reading v2.6.0 Free-Provider Live Evaluation — Phase 3/4

**Date:** 2026-12-28  
**Branch:** `reading-skill-revise`  
**Tested commit:** `9af8e69931894252677737a72873ba74c67390c6`  
**Campaign ID:** `free-provider-live-20261228-phase34`  
**Budget:** 60 inference HTTP POSTs maximum — **24 used, 36 remaining**  
**Scope:** evaluation only. No application logic, prompts, schemas, validation, reviewer contracts, migrations, blueprints, `.env`, or `key.txt` were modified. No commits or pushes were made.

## Executive summary

- **Approved B2/C1 modules: 0 of 2.** Both complete production lifecycles were rejected at structural gates before independent review or approval.
- **Reviewer benchmark: unusable on the qualified free route.** All 11 live cases produced schema-valid but contract-invalid output (0/11 contract-valid, 11 inconclusive). The separate zero-POST `invalid_evidence` structural case was correctly rejected.
- **Targeted repair:** Not reachable live because no candidate passed into review/refinement. The existing controlled-fixture repair paths passed for question-level and field-level scopes, fresh full review, and failed-repair rejection.
- **Recovery:** Existing recovery mechanisms passed all 28 targeted deterministic/mocked tests. No live provider failures occurred (all 24 live POSTs returned HTTP 200 with reported cost 0).
- **Attempt logging:** Four live lifecycle attempt journals were persisted with lineage, events, README/timeline files, and verified through `scripts/diagnostics.py`.
- **Production readiness:** **Not ready for approval/learner delivery on this free route.** Structural/preflight compatibility and the approval gate worked (rejected unqualified candidates), but the free model cannot reliably satisfy passage length, question-feasibility, or reviewer contract requirements.

## Budget accounting

Every inference POST was reserved in the persistent ledger before dispatch. No request was dispatched after termination logic.

| Stage | Activity | POSTs | Remaining |
|---|---|---:|---:|
| A | Offline test baseline | 0 | 60 |
| B | Non-inference provider checks | 0 | 60 |
| C | Complete 11-case live reviewer benchmark + zero-POST structural case | 11 | 49 |
| D | B2 complete lifecycle | 7 | 42 |
| E | C1 complete lifecycle | 6 | 36 |
| F | Targeted repair (offline controlled fixture; live unreachable) | 0 | 36 |
| G | Recovery mechanisms (offline mocked/injected failures) | 0 | 36 |
| H | Diagnostics and report artifacts | 0 | 36 |

All 24 requests used **Kilo `nvidia/nemotron-3.5-super-vl:free`** with `strict_json_schema` and thinking disabled. Reported cost was `0` on every request. No paid model, fallback, silent switching, or GapGPT route was used. Full evidence is in `ledger.json`.

## Stage A — Offline baseline

Command context: `RUN_LIVE_AI_TESTS=0 PROFILE_TEST_DATABASE_URL=postgresql://language:language_dev_only@127.0.0.1:6432/language`.

Result: **566 passed, 3 failed, 5 skipped, 1 warning** in 211.53s.

The 3 failures are pre-existing and unrelated to Reading:

- `backend/tests/test_foundation.py::test_upgrade`
- `backend/tests/test_foundation.py::test_refuse_drifted_legacy`
- `backend/tests/test_foundation.py::test_account_only_upgrade`

All three fail with `FileNotFoundError: 'archive/legacy_head.sql'` because that archive file is absent/untracked at the tested baseline.

Additional targeted offline runs performed for this campaign:

- Repair/recovery subset: **31 passed** (`test_reading_targeted_repair.py` + `test_reading_improvements.py -k ...`).
- Reliability/attempt-log subset: **36 passed** (`test_reading_260_reliability.py`, `test_reading_opportunities.py`, `test_reading_attempt_logging.py -k ...`).
- Recovery scenario matrix: **28 passed**.
- Paired-module/learner-delivery regressions: **3 passed** (`test_single_stage_reports_and_preserves_saved_draft[perfect|timeout|combined]`, including `compatible_pair` and learner scoring).

## Stage B — Provider qualification (zero POSTs)

Non-inference GET checks are recorded in `provider-checks.json`.

- **Gemini:** models endpoint HTTP 200; free candidates observed, including `gemini-3.8-flash`, `gemini-3.6-flash`, `gemini-3.1-flash-lite`, `gemini-2.5-flash-lite`, and Gemma variants.
- **OpenRouter:** models endpoint HTTP 200; 18 zero-priced entries; key info showed `is_free_tier: true`, usage about 0.014, no paid credits consumed.
- **Kilo:** models endpoint HTTP 200 (482 entries); free candidates identified including `nvidia/nemotron-3.5-super-vl:free`, `nvidia/nemotron-3.5-lightning:free`, `recursive/flint-v1.1:free`, `prime-intellect/intellect-4:free`, and others. `/user` and `/credits` returned HTTP 405 (non-fatal for model access).
- **GapGPT:** excluded completely.

**Qualified route used:** Kilo `nvidia/nemotron-3.5-super-vl:free`, adapter `kilo`, `strict_json_schema`, thinking disabled, operations validated locally for `generation`, `generation_questions`, `review`, and `refinement` with max completion tokens 3000 / 6500 / 5000 / 7000 respectively.

## Stage C — Complete reviewer benchmark

Full results: `reviewer-benchmark-results.json`. All 11 live cases ran (one inference POST each). The twelfth structural case `invalid_evidence` ran with forbidden provider callback and used 0 POSTs.

**Aggregate:** 12 cases total; 11 live review requests; 1 structural decision; 11 schema-valid; **0 contract-valid**; 1 correct (the zero-POST structural case); 0 incorrect; 11 inconclusive. Decisive coverage 1/12 (8.3%). No semantic acceptance/rejection could be scored because every live review failed contract validation.

| Case | Expected | Decision | Schema | Contract | Contract error |
|---|---|---|---|---|---|
| clean | accept | inconclusive | valid | invalid | `finding_dependency_targets` |
| wrong_key | reject | inconclusive | valid | invalid | `whole_passage_evidence` |
| ambiguous | reject | inconclusive | valid | invalid | `whole_passage_evidence` |
| unanswerable | reject | inconclusive | valid | invalid | `whole_passage_evidence` |
| unsupported_inference | reject | inconclusive | valid | invalid | `review_quality_distractors_plausible` |
| implausible_distractor | reject | inconclusive | valid | invalid | `whole_passage_evidence` |
| multiple_answers | reject | inconclusive | valid | invalid | `whole_passage_evidence` |
| leakage | reject | inconclusive | valid | invalid | `whole_passage_evidence` |
| difficulty | reject | inconclusive | valid | invalid | `excerpt_not_found` |
| competency | reject | inconclusive | valid | invalid | `finding_leakage_targets` |
| advisory | accept | inconclusive | valid | invalid | `finding_leakage_targets` |
| invalid_evidence | reject (structural) | **correct_rejection** | n/a | n/a | none, 0 POSTs |

Contract failure breakdown: `whole_passage_evidence` 6, `finding_leakage_targets` 2, `finding_dependency_targets` 1, `review_quality_distractors_plausible` 1, `excerpt_not_found` 1.

**Interpretation:** The route reliably emits schema-valid JSON, but its evidence citations violate frozen Reading contracts (for example, overall/whole-passage evidence must anchor at least two paragraphs), its finding targets/quality flags are inconsistent, and one excerpt does not match the passage. Because validation fails before semantic scoring, these results do not establish whether it can detect semantic defects; they establish that its reviews are not admissible.

## Stage D/E — B2 and C1 complete lifecycles

Full results: `lifecycle-results.json`. Both ran independently through the production diagnostic pipeline against a disposable PostgreSQL schema, including passage generation, length check/repair, and question feasibility/preflight. No provider failures occurred.

### B2

- **POSTs:** 7  
- **Outcome:** `blocking_structural_defect`; **not approved**  
- **First failing stage:** question feasibility after passing the 600–750-word passage check.
- Candidate 1: passage lengths 421 → 850 (rejected overshoot) → **679** (accepted) → question feasibility failed (`no_defensible_reference` / invalid reference candidate).
- Candidate 2: passage lengths 331 → **650** (accepted) → question feasibility failed (allocated slots infeasible / no defensible reference or complementary clues).
- **Approval reached:** No. **Review reached:** No. **Repair reached:** No.

### C1

- **POSTs:** 6  
- **Outcome:** `blocking_structural_defect`; **not approved**  
- Candidate 1: passage lengths 392 → 503 → 593, exhausting the two length repairs 7 words below the hard 600-word floor.
- Candidate 2: passage lengths 432 → **686** (accepted) → question feasibility failed on `q-a-8` (`no_defensible_reference`, `antecedent_word_limit`).
- **Approval reached:** No. **Review reached:** No. **Repair reached:** No.

**Length takeaway:** The model can meet 600–750 words through repair (B2 679/650; C1 686), but initial drafts are consistently underlength and repair is slow/non-monotonic (can overshoot to 850, or stop just short at 593). The more decisive blocker is question-feasibility compatibility: once length is valid, the allocated question plan often lacks defensible passage grounding.

**Paired-module / learner delivery:** Not reachable live because no module was approved. Offline regression delivery tests passed (3/3) and remained green in the full Stage A suite.

## Stage F — Targeted repair

Full results: `repair-results.json`. **Classification: offline controlled fixture / synthetic candidate, 0 inference POSTs.** No live candidate from Stages D/E reached review/refinement.

The production pipeline was exercised with the existing `RepairScenario` fixture:

- **Field-level scope, successful repair + fresh full review:**
  - B2 distractor: `replace_distractor` limited to `options.b`; accepted after a second complete review.
  - C1 evidence: `correct_evidence` limited to `evidence`; accepted after fresh review.
- **Question-level scope, successful repair + fresh full review:**
  - B2 reference: `reconstruct_reference`; accepted after fresh review.
  - C1 synthesis: `reconstruct_synthesis`; accepted after fresh review.
  - B2 dependency cycle: `rewrite_prompt` then multi-slot `resolve_question_dependency`; accepted after a second fresh review (3 reviews total).
- **Failed-repair paths:**
  - C1 `distractor_drift`: out-of-scope option edit rejected by `refinement_scope` (`immutable_change: true`).
  - C1 `persistent`: two repairs and three reviews still yielded the same clarity defect; rejected.
  - B2 call-budget exhaustion: rejected without entering refinement at the configured module call cap.
- **Immutability/fresh review:** Successful cases ran `refine` followed by a complete fresh `review`, and unaffected content remained frozen. Out-of-scope edits were deterministically blocked.

## Stage G — Recovery and approval-gate integrity

Full results: `recovery-results.json`. **Classification: offline deterministic/mocked transport (0 live POSTs).** All 24 live POSTs returned HTTP 200, so no provider failure occurred live. Provider failures were not counted as content failures.

**28/28 targeted tests passed**, covering every required scenario:

| Scenario | Evidence |
|---|---|
| Timeout | Cooldown admission `[timeout]`; reviewer timeout preserves candidate; deadline expiry before dispatch; generation deadline recorded. |
| HTTP 429 / rate limit | Cooldown admission `[rate_limit]`; retry/resume preserves original review artifacts. |
| HTTP 503 / provider error | Cooldown admission `[provider_error]`. |
| Interrupted generation | Open journal survives restart and marks interruption; failed recovery never reaches question generation. |
| Interrupted review | Reviewer timeout preserves pending candidate; resume review matches original and uses real approval; pending review preserved on reviewer failure. |
| Interrupted refinement | Interrupted refinement preserves repair scope at `before_request`, `during_request`, and `before_persist`; exhausted-budget interruption is not re-reviewed. |
| Concurrent claims | Atomic concurrent recovery claim; claim released after unexpected error. |
| Duplicate approval / double-approval prevention | Resume review rejects duplicate with shared checks; journal error prevents bank approval; resume uses real approval path. |
| Retry exhaustion | Recovery attempts bounded; failed recovery never reaches question generation (4 failure modes). |
| Persisted reservation / budget durability | Multiple HTTP attempts accounted; durable budget/backoff on resume; deadline expires before dispatch; mock transport records dispatch and redacts auth. |

## Stage H — Attempt logs and diagnostics

Full manifest: `attempt-logs-manifest.json`.

- Four live generate() attempt journals were created (2 B2, 2 C1), all `rejected`, with parent/retry metadata, operation counts 3–4, 33 or more events each, plus `README.md` and `timeline.md`.
- Verified with:
  - `scripts/diagnostics.py --attempt-root artifacts/reading-live-v260/live-20261228-phase34/attempts --attempts`
  - `scripts/diagnostics.py --attempt-root ... --trace 7988e600-9762-4ab1-bcb4-0f6266e4f28e --attempts`
- The diagnostics README contains Attempt overview, Generation configuration, Passage generation, Passage revisions, Question generation, Rejection reasons, and Final result sections.
- Raw journals/wire captures remain in gitignored private working artifacts; only the sanitized manifest and ledger summaries are committed.
- Benchmark evaluation calls `ConfiguredContent` directly rather than `generate()`, so they are represented by the ledger and sanitized benchmark results rather than attempt journals.

## Root causes

1. **Reviewer contract non-compliance (primary Stage C blocker):** the model does not satisfy the frozen Reading reviewer schema semantics even when JSON schema shape is valid. Recurring causes: insufficient paragraph anchors for whole-passage/synthesis evidence; findings whose `affected`/`relationship` targets do not match required dependency targets; quality flags contradicting listed findings; excerpt text not matching the passage.
2. **Question-feasibility incompatibility (primary lifecycle blocker):** after length is repaired into range, the model's passage does not support allocated reference/cloze/inference/reference-identification slots in a way the production preflight accepts (no defensible antecedent, invalid reference type, antecedent too long, absent complementary clues).
3. **Passage length drift:** initial drafts are consistently short (331–432 words); length repairs can overshoot (850) or plateau just below the floor (593). This consumes budget even when length repair eventually succeeds.
4. **No reachable live refinement:** because feasibility fails before question generation/review, targeted repair cannot be evaluated on naturally generated content in this campaign.

## Provider/model recommendations

- **Free route to avoid for production approval:** Kilo `nvidia/nemotron-3.5-super-vl:free` in `strict_json_schema` mode. It is operationally available and schema-compliant, but contract-invalid on all 11 reviewer cases and systematically underlength/infeasible on both lifecycle blueprints.
- **Provider qualification already available:** Gemini free candidates and OpenRouter free models are reachable, but were not spent on live inference in this campaign due budget priority and prior reliability concerns (Gemini 503, OpenRouter 429, Kilo timeouts/weak semantics). Any next live attempt should qualify a single route with a small contract-focused smoke check before full lifecycles.
- **If a paid route becomes allowed later:** a stronger instruction-following/reasoning model is likely required for the reviewer contract and feasibility planning; keep the free-only boundary until explicitly changed.
- **Keep the existing deterministic gates:** the approval/recovery/repair-integrity mechanisms behaved correctly and prevented invalid content from reaching learners.

## Remaining critical issues

1. No tested free route has yet produced a contract-valid complete reviewer output or an approved B2/C1 module.
2. The model cannot reliably satisfy frozen evidence-scope contracts (whole-passage / synthesis multi-paragraph anchors) or finding/quality consistency.
3. Question-feasibility preflight is a hard wall after passage length repair; passages need stronger planned reference/clue structure earlier in generation, which prompt/model changes may be needed to fix (not changed in this evaluation-only campaign).
4. Live targeted repair on model-generated content remains unverified; only controlled-fixture repair paths are verified.
5. Paired-module/learner delivery for freshly live-generated modules remains unverified because approval was never reached; offline delivery regressions pass.

## Next phase recommendation

1. Preserve this report as historical evidence; do not overwrite it.
2. Before another full 60-POST campaign, run a small qualification budget on an alternative free route (or adjust generation/reviewer prompting in a separate controlled code change) targeting the three observed contract failures and passage feasibility.
3. Add a targeted smoke suite: (a) one length-band passage, (b) one question-feasibility pass, (c) reviewer `clean` + one defective case contract validity, then only proceed to full B2/C1 and repair stages when these pass.
4. Investigate generation-side passage planning (reference/clue placement) and evidence-anchor guidance, but as a separate code-change phase with its own tests and review.

## Core questions answered

- **Can it generate approved B2/C1 on free routes?** **No.** 0/2 lifecycles approved; both rejected at structural/feasibility gates.
- **How reliable is the reviewer and can it detect semantic defects?** **Not admissible on this route.** 0/11 live cases contract-valid; semantic defect detection is therefore inconclusive/unestablished, and the zero-POST `invalid_evidence` structural rejection worked.
- **Does targeted repair preserve immutability and trigger fresh review?** **Yes in controlled-fixture runs:** field-level and question-level repairs regenerated only scoped content, ran a fresh complete review, and out-of-scope edits/persistent defects/budget exhaustion were rejected. **Not yet verified on live-model content.**
- **Is the approval gate intact?** **Yes.** No invalid candidate was approved; structural failures stopped before approval, duplicate approval is rejected, and journal errors block bank approval.
- **Is it production-ready?** **Not on this free-provider route.** Operational plumbing, gating, recovery, and logging work, but content generation and reviewer contract compliance do not yet meet acceptance requirements.

## Artifacts

All public sanitized campaign artifacts are in `docs/reading/free-provider-live-20261228-phase34/`:

- `campaign-report.md`
- `ledger.json`
- `provider-checks.json`
- `reviewer-benchmark-results.json`
- `lifecycle-results.json`
- `repair-results.json`
- `recovery-results.json`
- `attempt-logs-manifest.json`

Private raw working artifacts (gitignored, not committed) remain under `artifacts/reading-live-v260/live-20261228-phase34/`.
