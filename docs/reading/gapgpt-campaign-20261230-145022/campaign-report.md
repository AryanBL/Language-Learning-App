# GapGPT Reading v2.6.0 Live Campaign Report — B2 and C1

## Outcome

- **Campaign ID:** `4df8bd6d-002c-4670-8b2d-90cac4a81421`
- **Status:** `failed`
- **Approved sessions:** **0 / 2**
- **Bank approval completed:** `false`
- **B2 outcome:** `blocking_structural_defect`; first failing stage `refinement`; reasons `opportunity_answer_changed`, `opportunity_answer_changed`, `refinement_unchanged`.
- **C1 outcome:** `blocking_contract_defect`; first failing stage `draft_schema`; reason `allocation`.
- **Live run only:** production entrypoint `python -m app.assessment.reading.diagnostic --live --campaign` invoked through the process-local launcher `run_gapgpt_campaign.py`. No offline tests, no source/config edits, no fallback providers.
- **Repository state during run:** branch `reading-skill-revise`, commit `d75214f2de269750b32bfb0ca2b259cc867bacaa` (`fix(reading): allow list values in defect observed field`), matching `origin/reading-skill-revise`; tracked working tree clean (`git status --porcelain` empty). All campaign artifacts and the launcher live under ignored `artifacts/`.
- **Run window:** `2026-12-30 14:51:00 +0330` to `2026-12-30 14:56:22 +0330` (`11:21:00Z` to `11:26:22Z`), B2 and C1 concurrent.
- **Exit code:** `1` from the campaign runner because neither session was approved. All 14 provider HTTP exchanges returned HTTP 200.

This is a **failed final campaign**, not a partial approval. Opportunity review success at B2/C1 must not be equated with assessment success: neither session reached independent blind question review or final backend approval.

## Configuration Verified

- Provider: `gapgpt`, model `deepseek-v4.1-flash`, base URL `https://api.gapgpt.ir/v1` loaded in memory from root `key.txt`; credentials are **not** included in this report.
- Adapter: `deepseek`; transport `chat_completions`; output mode `json_object`; thinking disabled (`thinking=false`; wire reasoning disabled).
- Skill version: `2.6.0`
- Skill runtime hash: `e6cba760ddd9e2390c00eacce52c7e1730ca1fd99c3a7af0b62a4d8b58b0981e`
- B2 blueprint version `2.6.0` hash: `daa98d62b2df40e601e7099f0b3b4416a98a096ff0612846ae99b0d13a3c22f8` (file and active-loader SHA match `True`)
- C1 blueprint version `2.6.0` hash: `608ce344bdf22b9fda2bd9ddc7491425183f760e28d4ff00fa6e35f538afbcee` (file and active-loader SHA match `True`)
- Competency contract `1.0.0` hash: `3b773a853b459173d7542231a6da0bec57d3bec4e01b14f6089a29b5a46439e1`
- Routing policy `reading-routing-7`; scoring policy `reading-objective-8`.
- `generate.md`: `7a4aaa127fa6d056a64383383f249874ea3acc9cedf1556240598619b05add50`
- `review.md`: `c0caf9306f4540bcaf7b85a47568f8e09bd236ed31f6fbe818ac79174d638954`
- `refine.md`: `e5f75ff4404481b324a31e1ed1a2b55cf3ea98a920f918321294906d04575a64`
- `difficulty.md`: `85bf2fbbad9f0b296e1e73dd6ff98b92b01e567c24e6d755d7399e6ec5a8b7ac`
- `levels.yaml`: `5fdcb476ece8323c2d9aacef78d3c08b261750c2f6339678a2b37e5e45d42f8a`
- `families.yaml`: `9d2e4d3236cea88844d6d2e22d3d42081af1b981778617aa2fcfc7d7afc2c612`
- English guidelines: `b942c6ce6eb1c8daa9b7a39a511b345797aad25bd8d7571d15db7b2a1c8bc826`
- `VERSION`: `6693435eadb673dda297a0652d241e293e361200bc40db949cf2501d18dd01ee`
- Every stage route (`generation`, `generation_questions`, `review`, `refinement`, `report`, `solver`) resolved to `gapgpt` / `deepseek-v4.1-flash`; no generation fallback model was configured.
- Process-level retry/request limits: at most 2 retries per operation (3 total attempts) for candidate, passage, suitability, discovery, review, questions, and independent review; length repairs `2`; transport retries `2`; question refinements `2`; global request budget `10` calls/module; module deadline `900s`; concurrency `2`. No application code or provider configuration was changed.

## Stage Matrix

| Stage | B2 | C1 |
|---|---|---|
| Configuration / active-loader verification | Passed | Passed |
| Passage draft (schema/contract) | Passed after 1 repair (attempt 1 rejected `extra_forbidden`; attempt 2 passed) | Passed on attempt 1 |
| Passage length / paragraph validation | Passed (943 words, 9 paragraphs) | Passed (940 words, 9 paragraphs) |
| Advisory passage suitability | Passed (9/9 competencies `strong`, 0 unknown, 0 schema defects) | Passed (9/9 competencies `strong`, 0 unknown, 0 schema defects) |
| Opportunity discovery | Passed (25 raw, 22 valid, 3 rejected) | Passed (25 raw, 18 valid, 7 rejected) |
| Independent opportunity review | Passed with 1 schema-correction retry (22 verdicts, all `strong`, all distractor-feasible; malformed conflict metadata row corrected; retry returned 0 verdicts) | Passed (18 verdicts: 15 `strong`, 2 `adequate`, 1 `rejected`; 15 distractor-feasible, 3 not; 2 conflicts recorded) |
| Opportunity qualification | Passed (19 approved, 3 discarded) | Passed (14 approved, 4 discarded) |
| Deterministic allocation | Passed (10 selected from 19 approved; 6 competencies; 5 bands; ≥3 families) | Passed (10 selected from 14 approved; 6 competencies; 5 bands; ≥3 families) |
| Question draft / schema | Passed (10/10 slots, 0 matching groups) | **Failed at `draft_schema`** — code `allocation`, `actual_count=11`, `expected_count=10` |
| Question preflight | Passed | Passed (recorded as `question_preflight=passed`; `draft_schema` failed after it) |
| Reference resolution / extractive answer retention | **Failed** — `opportunity_answer_changed` on `q-a-3` (twice) | Not reached |
| Question refinement | **Failed** — after 2 refinements: `opportunity_answer_changed`, then `refinement_unchanged` | Not reached |
| Distractor feasibility review | Reached only as part of opportunity review (22/22 verdicts `distractors_feasible=true`) | Reached only as part of opportunity review (1 opportunity discarded for `infeasible_distractors`) |
| Independent blind question review | Not reached | Not reached |
| Final backend bank approval | Not reached | Not reached |

## B2 Session

- Session: `4a318515-f435-4c26-a439-95a56e914a72`
- Attempt: `f29a2f7e-8462-4626-a9fe-2ec70921be83`
- Opened `2026-12-30 14:51:01 +0330`; closed `14:56:22 +0330` (~321s).
- Blueprint: `B2` version `2.6.0`, hash `daa98d62b2df40e601e7099f0b3b4416a98a096ff0612846ae99b0d13a3c22f8`.
- Planned passage: `formal_correspondence`, topic `community decisions`.
- Passage: **“A Letter About the Library Garden Decision”** — **943 words**, 9 paragraphs (paragraph word counts `123, 143, 103, 93, 107, 92, 87, 94, 101`), within the 600–950 word and 7–11 paragraph requirements.
- Initial passage draft (attempt 1) was 720 words and rejected at `draft_schema` for `extra_forbidden` (extra untransported field in model response); this was a repair, not a content rewrite. `initial_words=720`, `final_words=943`.
- Candidate records: `cb35363a-04ad-4a7b-ac08-4a125847a85d` (initial, rejected), `bfdf6df7-5a5a-48e0-980e-36e77a1f9048` (refinement 1, rejected), `2642f65c-0956-474c-b776-0c074ff94b3f` (refinement 2, rejected). All `rejected`; `candidate`/`blind_review`/`public_module`/`frozen_keys` are `null`.

### Suitability (B2)

- One suitability call; schema validation passed with **0 defects, 0 automatic corrections**.
- Disposition: `complete`, `guided`; retained all 9 competency records (R01–R09), unknown none. All nine rated `strong`.
- Viable family counts (per competency): R01=1, R02=4, R03=4, R04=2, R05=2, R06=2, R07=3, R08=6, R09=1.

### Opportunity Discovery, Review, and Qualification (B2)

1. **Discovery (initial):** 25 proposals, 22 valid, 3 rejected: `q24` `candidate_limit`, `q15` `incompatible_task`, `q18` `incompatible_task`. Semantic revision was not performed (`opportunity_semantic_revisions=0`).
2. **Independent opportunity review (call 1):** 22 verdicts — all 22 `strong`, no rejection codes, all `distractors_feasible=true`. Recorded 4 conflicts (`q19a`/`q19b` `duplicate_reasoning`; `q06`/`q19b` `overlapping_evidence`; `q07`/`q08` `no_conflict`; `q11`/`q20a` `overlapping_evidence`) plus 1 malformed conflict metadata row (`q03`/`q21`) with an unexpected empty key, triggering one schema-correction retry.
3. **Opportunity review repair (call 2):** returned a structurally valid response with **0 verdicts**, 0 conflicts, 0 passage repairs (66 output tokens, 2048 cached input tokens). No additional retries were made (within the 2-retry cap). Qualification proceeded from the available review verdicts.
4. **Qualification:** **19 approved**, **3 discarded**: `q06` `invalid_reference_positions` (field `reference`), `q08` `invalid_extractive_span` (field `answer`), `q17` `invalid_extractive_span` (field `answer`). No repaired/revision proposals.

### Allocation (B2)

- Allocation succeeded: **10** opportunities selected, **6** distinct competencies, **5** difficulty bands.
- Selected slot mapping (`slot -> opportunity -> family`):
  - `q-a-1 -> q01 -> SHORT_ANSWER`
  - `q-a-2 -> q02 -> SENTENCE_COMPLETION`
  - `q-a-3 -> q03 -> VOCABULARY_IN_CONTEXT`
  - `q-a-4 -> q05 -> TRUE_FALSE_NOT_GIVEN`
  - `q-a-5 -> q07 -> MULTIPLE_CHOICE`
  - `q-a-6 -> q10 -> YES_NO_NOT_GIVEN`
  - `q-a-7 -> q12 -> MULTIPLE_CHOICE`
  - `q-a-8 -> q13 -> VOCABULARY_IN_CONTEXT`
  - `q-a-9 -> q21 -> VOCABULARY_IN_CONTEXT`
  - `q-a-10 -> q22 -> MULTIPLE_CHOICE`
- Selected competency coverage: R02, R03, R05, R07, R08, R09.
- Selected difficulty distribution: A2=2, B1=3, B2=2, C1=1, C2=2.
- Selected format distribution: SHORT_ANSWER=1, SENTENCE_COMPLETION=1, MULTIPLE_CHOICE=3, TRUE_FALSE_NOT_GIVEN=1, YES_NO_NOT_GIVEN=1, VOCABULARY_IN_CONTEXT=3.
- Unused approved opportunities (9): `q04, q09, q11, q14, q16, q19a, q19b, q20a, q23`.
- Passage retained/frozen with reason `approved_opportunities_satisfy_blueprint`.

### Questions and Answer Keys Generated (B2)

Question generation succeeded structurally: 10 questions for 10 slots, `schema_valid=true`, `matching_groups=0`. Full prompts/options/evidence are in the trace and attempt journal; concise key summary:

| Slot | Family | Prompt summary | Answer key |
|---|---|---|---|
| `q-a-1` | SHORT_ANSWER | For how long has a local business offered to sponsor the library garden? | `["three years"]` (evidence `b6`) |
| `q-a-2` | SENTENCE_COMPLETION | Many residents were surprised by the news because ___. | `["the garden has been a quiet reading area for almost thirty years"]` (evidence `a2`) |
| `q-a-3` | VOCABULARY_IN_CONTEXT | Meaning of `"returns"` in `"costs more to maintain than it returns"` | option `b`: `"gives back money or benefit"` (evidence `b2`) — **rejected; see below** |
| `q-a-4` | TRUE_FALSE_NOT_GIVEN | The garden has been a quiet reading area for almost thirty years. | judgment `TRUE` (evidence `a2`) |
| `q-a-5` | MULTIPLE_CHOICE | Why is the council's cost comparison not entirely fair? | option `a`: figures include a car park sign the sponsor would not pay (evidence `b8`) |
| `q-a-6` | YES_NO_NOT_GIVEN | Do the authors oppose the car park in every situation? | judgment `NO` (evidence `a4, e4, i3`) |
| `q-a-7` | MULTIPLE_CHOICE | Best description of the letter's overall position on the car park | option `a`: procedural objection, open to the project on evidence (evidence `a5, b3, c1, g3, g4`) |
| `q-a-8` | VOCABULARY_IN_CONTEXT | Meaning of `"declined"` in `"their request was declined"` | option `a`: `"refused or turned down"` (evidence `c5`) |
| `q-a-9` | VOCABULARY_IN_CONTEXT | What `"it closed a conversation that should have been opened"` suggests | option `a`: announcement prematurely ended a public process (evidence `c4, g5, i4`) |
| `q-a-10` | MULTIPLE_CHOICE | Main function of paragraph `h` | option `a`: extends argument to future consultation consequence (evidence `h1, h2, h3, h5`) |

### Reference Resolution / Refinement Failure (B2)

- First rejection at `reference_resolution` (candidate `cb35363a...`):
  - Entity/path: `q-a-3`, `["questions", "q-a-3"]`; code `opportunity_answer_changed`.
  - Independently determined expected answer from opportunity review `q03`: **`"the benefit or income the garden produces"`**, evidence `b2`.
  - Observed question answer: option `b` = **`"gives back money or benefit"`**, evidence `b2`.
  - Effect: reference/extractive answer-retention check failed even though the meaning matches; recoverability `repair_component`.
- **Refinement attempt 1** (candidate `bfdf6df7...`): returned changed option `b` = **`"produces in benefit or income"`**, justification rephrased `"returns" means the benefit or income the space yields`. Still rejected with `opportunity_answer_changed` (same expected phrase not retained).
- **Refinement attempt 2** (candidate `2642f65c...`): returned option `b` = **`"gives back money or benefit"`** and original justification, effectively identical to the pre-refinement question. Rejected at `refinement` with `refinement_unchanged`.
- Refinements exhausted at the configured cap of `2`; attempt ended with `reason=refinement_unchanged` at `14:56:22 +0330`.
- Summary flags: `response_decoded=true`, `schema_valid=true` (for the initial generation), `slot_plan_valid=false`, `allocation_valid=false`, `passage_valid=false` (session-level final state), `questions_projected=false`, `evidence_validated=false`, `independent_review_passed=false`, `approval_prerequisites_satisfied=false`, `bank_approval_completed=false`, `provider_failure=false`.
- Not reached: independent blind question review, final backend approval. B2 approved = **0**.

## C1 Session

- Session: `9857ae7e-80e5-4380-ae14-8650af440a7f`
- Attempt: `60b0782d-2401-4324-b8fc-1b8c0721c014`
- Candidate: `4c041693-fdd5-495d-8432-0c9438e7c17f` (status `rejected`).
- Opened `2026-12-30 14:51:01 +0330`; closed `14:55:46 +0330` (~283s).
- Blueprint: `C1` version `2.6.0`, hash `608ce344bdf22b9fda2bd9ddc7491425183f760e28d4ff00fa6e35f538afbcee`.
- Planned passage: `literary_sketch`, topic `work and social change`.
- Passage: **“The Long Shift at Ellerman's”** — **940 words**, 9 paragraphs (paragraph word counts `83, 108, 103, 101, 123, 97, 102, 105, 118`), within the 600–950 word and 7–11 paragraph requirements.
- `initial_words=940`, `final_words=940`; no passage repairs or refinements.

### Suitability (C1)

- One suitability call; schema validation passed with **0 defects, 0 automatic corrections**.
- Disposition: `complete`, `guided`; retained all 9 competency records (R01–R09), unknown none. All nine rated `strong`.
- Viable family counts (per competency): R01=1, R02=5, R03=4, R04=3, R05=2, R06=2, R07=4, R08=6, R09=1.

### Opportunity Discovery, Review, and Qualification (C1)

1. **Discovery (initial):** 25 proposals, 18 valid, 7 rejected: `schema_string_pattern_mismatch` ×2 (`c1-r08-reason-consequence-group-a`, `c1-r08-reason-consequence-group-b`), `candidate_limit` ×1 (`c1-r04-shrug-meaning`), `invalid_task_package` ×4 (`c1-r02-claim-support-group-a`, `c1-r02-claim-support-group-b`, `c1-r05-final-movement-second`, `c1-r05-order-group-second`).
2. **Independent opportunity review:** 18 verdicts — 15 `strong`, 2 `adequate`, 1 `rejected` (`ambiguous_opportunity`); `distractors_feasible=true` for 15 and `false` for 3. Two conflicts recorded: `c1-r06-replacement` vs `c1-r06-what-line-replaced` (`overlapping_evidence`) and `c1-r09-two-truths` vs `c1-r07-stance` (`overlapping_evidence`). No schema correction or retry.
3. **Qualification:** **14 approved**, **4 discarded**:
   - `c1-r02-bodily-comparison` — `invalid_extractive_span` (field `answer`)
   - `c1-r06-replacement` — `infeasible_distractors` (field `distractors_feasible`)
   - `c1-r06-line-as-system` — `ambiguous_opportunity` (field `concept`)
   - `c1-r06-what-line-replaced` — `unsupported_opportunity` (field `competency`)

### Allocation (C1)

- Allocation succeeded: **10** opportunities selected, **6** distinct competencies, **5** difficulty bands.
- Selected slot mapping (`slot -> opportunity -> family`):
  - `q-a-1 -> c1-r01-main-message -> MULTIPLE_CHOICE`
  - `q-a-2 -> c1-r02-nine-seconds -> SENTENCE_COMPLETION`
  - `q-a-3 -> c1-r02-volatility -> TRUE_FALSE_NOT_GIVEN`
  - `q-a-4 -> c1-r02-workforce -> SHORT_ANSWER`
  - `q-a-5 -> c1-r04-authority -> MULTIPLE_CHOICE`
  - `q-a-6 -> c1-r05-order-group-first -> MULTIPLE_CHOICE`
  - `q-a-7 -> c1-r05-signpost -> MULTIPLE_CHOICE`
  - `q-a-8 -> c1-r07-progress-tfng -> TRUE_FALSE_NOT_GIVEN`
  - `q-a-9 -> c1-r09-pride-question -> MULTIPLE_CHOICE`
  - `q-a-10 -> c1-r09-two-truths -> MULTIPLE_CHOICE`
- Selected competency coverage: R01, R02, R04, R05, R07, R09.
- Selected difficulty distribution: A2=2, B1=2, B2=1, C1=3, C2=2.
- Selected format distribution: SHORT_ANSWER=1, SENTENCE_COMPLETION=1, MULTIPLE_CHOICE=6, TRUE_FALSE_NOT_GIVEN=2.
- Passage retained/frozen with reason `approved_opportunities_satisfy_blueprint`.

### Questions and Answer Keys Generated (C1) and Contract Failure

Question draft generation returned HTTP 200 and a decoded object with **11 entries under `questions`** (10 valid slot questions plus an extra key `q-a-1-note` whose value is `"placeholder"`). No dedicated `questions-decoded-response` event was written; the raw decoded content is in the `questions-wire-response` event. The answer content of the 10 slot questions:

| Slot | Family | Prompt summary | Answer key |
|---|---|---|---|
| `q-a-1` | MULTIPLE_CHOICE | Best expression of the passage's main message | option `a` (both physical improvement and lost judgement are real) |
| `q-a-2` | SENTENCE_COMPLETION | Fixed interval at which a panel reached Rosa | `["nine seconds"]` (evidence `d3`) |
| `q-a-3` | TRUE_FALSE_NOT_GIVEN | Continuous flow required steady orders; old system absorbed swings more easily | judgment `TRUE` (evidence `f2, f3, f4`) |
| `q-a-4` | SHORT_ANSWER | How many people Ellerman's once employed in the same town | `["three hundred"]` (evidence `b1`) |
| `q-a-5` | MULTIPLE_CHOICE | What Rosa's situation implies about the effect of the line | option `a` (expertise retained, authority removed) |
| `q-a-6` | MULTIPLE_CHOICE | Function of paragraph reporting workforce fall and social club closure | option `a` (establishes gradual decline before the new system) |
| `q-a-7` | MULTIPLE_CHOICE | Main function of paragraph beginning `"There was a further complication..."` | option `a` (qualifies earlier optimism with practical condition) |
| `q-a-8` | TRUE_FALSE_NOT_GIVEN | Passage presents Tomas's claim of progress as right only in a limited sense | judgment `TRUE` (evidence `h3, h4, h5`) |
| `q-a-9` | MULTIPLE_CHOICE | How closing question about surviving/belonging affects Rosa's `"small, complicated pride"` | option `a` (genuinely mixed pride) |
| `q-a-10` | MULTIPLE_CHOICE | How passage combines Tomas's defence and Rosa's sense of loss | option `a` (physical strain eased vs judgement replaced; neither simply wrong) |

Extra malformed entry: `questions["q-a-1-note"] = "placeholder"`.

- **Defect:** stage `draft_schema`, code/rejection `allocation`, path `["questions"]`, entity `module`, category `contract`, recoverability `retry_response`.
- **Expected:** `actual_count=10` (use each supplied slot and its assigned family exactly once). **Observed:** `actual_count=11` because the response included `q-a-1-note` in addition to the 10 slot keys.
- Validation event recorded `retrying_stage=false`, `recovery=normalize_or_retry_contract`; no retry was executed (budget/eligibility logic did not retry after this rejection). The candidate was immediately rejected at `14:55:45 +0330`.
- Session summary flags: `response_decoded=true`, `schema_valid=false`, `slot_plan_valid=false`, `allocation_valid=false`, `passage_valid=true`, `questions_projected=false`, `evidence_validated=false`, `independent_review_passed=false`, `approval_prerequisites_satisfied=false`, `bank_approval_completed=false`, `provider_failure=false`.
- Difficulty/format counts recorded from the parsed questions: difficulties `A2=2, B1=2, B2=1, C1=3, C2=2`; formats `SHORT_ANSWER=1, MULTIPLE_CHOICE=6, SENTENCE_COMPLETION=1, TRUE_FALSE_NOT_GIVEN=2`.
- Not reached: reference resolution/extractive validation, question refinement, independent blind question review, final backend approval. C1 approved = **0**.

## Retry and Operation Accounting

### B2

- Logical operations started/completed: **9 / 9**
- HTTP requests / responses: **9 / 9**; all returned; `http_attempt_outcomes: {returned: 9}`.
- Call counts by stage: `passage=2`, `passage_suitability=1`, `question_feasibility=1`, `opportunity_review=2`, `questions=1`, `refine=2`.
- Retry counters:
  - `passage_draft_repairs=1`
  - `opportunity_retries=1`
  - `opportunity_review_schema_corrections=1`
  - `question_refinements=2`
  - All others `0` (`candidate_retries`, `passage_length_repairs`, `passage_opportunity_repairs`, `suitability_schema_corrections`, `opportunity_schema_corrections`, `opportunity_semantic_revisions`, `transport_retries`, `provider_response_retries`, `wire_compatibility_retries`, `question_generation_repairs`, `independent_review_repairs`).
- `candidate_attempts=1` (underlying generation attempt; 3 candidate records were produced across the 2 refinements).
- Validation failures recorded in session summary: **4** (passage schema, two reference-resolution answer-changed rejections, final refinement-unchanged rejection).
- No transport retries; no provider response retries; no wire compatibility retries; no calls exceeded the 2-retry cap; request budget used 9 of 10.

### C1

- Logical operations started/completed: **5 / 5**
- HTTP requests / responses: **5 / 5**; all returned; `http_attempt_outcomes: {returned: 5}`.
- Call counts by stage: `passage=1`, `passage_suitability=1`, `question_feasibility=1`, `opportunity_review=1`, `questions=1`.
- Retry counters: **all 0** (`candidate_attempts=1`; no repairs, retries, refinements, or schema corrections).
- Validation failures recorded: **1** (`allocation` at `draft_schema`).
- No transport/provider/wire retries; request budget used 5 of 10.

## API, Token, and Cost Accounting

All 14 `request` records in `calls.jsonl` used provider `gapgpt` and requested model `deepseek-v4.1-flash`; all 14 `response` records returned HTTP `200` from provider `gapgpt` with actual model `deepseek-v4.1-flash`, `reasoning_control=disable_requested`, `response_format_type=json_object`, and reasoning tokens `0`. No fallback provider or model appears in any trace, attempt journal, or diagnostic log.

| Scope | Operations | Requests / Responses | Input tokens | Output tokens | Total tokens | Cached input | Uncached input | Estimated cost (USD) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| B2 | 9 | 9 / 9 | 61,653 | 15,943 | 77,596 | 4,096 | 57,557 | $0.01881375 |
| C1 | 5 | 5 / 5 | 32,709 | 16,582 | 49,291 | 0 | 32,709 | $0.01485555 |
| **Total** | **14** | **14 / 14** | **94,362** | **32,525** | **126,887** | **4,096** | **90,266** | **$0.03366930** |

- B2 cost breakdown by operation (estimated from usage at configured input $0.15/M and output $0.60/M, cached-input rate null): passage attempt 1 `$0.00093495`, passage attempt 2 `$0.00110310`, suitability `$0.00259215`, feasibility `$0.00373620`, review 1 `$0.00288855`, review 2 `$0.00126045`, questions `$0.00322095`, refine 1 `$0.00151830`, refine 2 `$0.00155910`; sum `$0.01881375`.
- C1 cost breakdown: passage `$0.00110070`, suitability `$0.00247830`, feasibility `$0.00476130`, review `$0.00314025`, questions `$0.00337500`; sum `$0.01485555`.
- Cached input occurred only on B2 opportunity-review retry (2,048) and B2 refine 2 (2,048); all other calls had 0 cached input.
- Reported cost field in status events was `"Not available"`; the campaign/attempt usage ledgers contain the estimated USD cost values above.

## Log and Recording Paths

Artifact root (ignored by git): `artifacts/reading-live-v260/live-20261230-145022-gapgpt-v260/`

- **This report:** `artifacts/reading-live-v260/live-20261230-145022-gapgpt-v260/campaign-report.md`
- **Runner stdout:** `artifacts/reading-live-v260/live-20261230-145022-gapgpt-v260/campaign.stdout.log`
- **Runner stderr:** `artifacts/reading-live-v260/live-20261230-145022-gapgpt-v260/campaign.stderr.log` (0 bytes)
- **Process-local launcher:** `artifacts/reading-live-v260/live-20261230-145022-gapgpt-v260/run_gapgpt_campaign.py`
- **Campaign result JSON:** `artifacts/reading-live-v260/live-20261230-145022-gapgpt-v260/recording/campaign.json`
- **Recording overview:** `artifacts/reading-live-v260/live-20261230-145022-gapgpt-v260/recording/README.md`
- **B2 trace:** `artifacts/reading-live-v260/live-20261230-145022-gapgpt-v260/recording/b2-4a318515-f435-4c26-a439-95a56e914a72/trace.json`
- **C1 trace:** `artifacts/reading-live-v260/live-20261230-145022-gapgpt-v260/recording/c1-9857ae7e-80e5-4380-ae14-8650af440a7f/trace.json`
- **B2 attempt journal:** `artifacts/reading-live-v260/live-20261230-145022-gapgpt-v260/recording/attempts/2026/12/30/attempt-f29a2f7e-8462-4626-a9fe-2ec70921be83/`
  - `attempt.json`, `timeline.md`, `README.md`, and `events/000001…000100-*.json` (100 events)
- **C1 attempt journal:** `artifacts/reading-live-v260/live-20261230-145022-gapgpt-v260/recording/attempts/2026/12/30/attempt-60b0782d-2401-4324-b8fc-1b8c0721c014/`
  - `attempt.json`, `timeline.md`, `README.md`, and `events/000001…000055-*.json` (55 events)
- **Per-call diagnostic log:** `artifacts/reading-live-v260/live-20261230-145022-gapgpt-v260/recording/diagnostic-logs/reading/calls.jsonl` (91 lines: 14 request, 14 response, 14 attempt/attempt_end, plus validation/progress events)
- **Diagnostic performance log:** `artifacts/reading-live-v260/live-20261230-145022-gapgpt-v260/recording/diagnostic-logs/performance.jsonl` (91 lines)
- **Diagnostic error log:** `artifacts/reading-live-v260/live-20261230-145022-gapgpt-v260/recording/diagnostic-logs/errors.jsonl` (13 lines)

## Conclusion

The live GapGPT Reading v2.6.0 campaign completed both concurrent sessions without provider or transport failures, but **neither B2 nor C1 achieved final backend approval (0/2 approved; `bank_approval_completed=false`)**.

- **B2** passed configuration, passage repair/length validation, suitability, opportunity discovery/review/qualification, allocation, and question generation (10 questions with recoverable keys), then failed at `reference_resolution`/`refinement` because `q-a-3` never retained the independently determined answer phrase `"the benefit or income the garden produces"`; the final refinement reverted unchanged.
- **C1** passed configuration, passage validation, suitability, opportunity discovery/review/qualification, allocation, and question preflight, then failed at `draft_schema` because its question draft included an extra `q-a-1-note: "placeholder"` key (11 `questions` entries vs 10 expected slots). It did not retry, refine, or reach review/approval.
- Both sessions consumed only GapGPT `deepseek-v4.1-flash`; total usage was 14 requests, 126,887 tokens (94,362 input / 32,525 output), estimated cost **$0.03366930 USD**. No source, blueprint, or provider configuration files were modified.
