# Reading v2.6.0 GapGPT B2/C1 End-to-End Live Campaign — 2026-12-29

- **Date:** 2026-12-29 (local `Asia/Tehran`, `+0330`, and UTC records preserved)
- **Branch:** `reading-skill-revise`
- **Tested commit:** `4dff9773a48420c3ddb576d17ccb7a93834537a5` (docs-only commit over code commit `3267d1ddba5f2d20d17f3aa052f9d01de1dbe234`; tracked worktree clean)
- **Skill / blueprints:** Reading skill 2.6.0, B2 blueprint 2.6.0, C1 blueprint 2.6.0
- **Final campaign ID / directory:** `gapgpt-b2c1-20261229` / `artifacts/reading-live-v260/live-20261229-gapgpt-b2c1/`
- **Preliminary aborted campaign:** `gapgpt-e2e-20261229` / `artifacts/reading-live-v260/live-20261229-gapgpt-e2e/`
- **Provider / route:** GapGPT only, `https://api.gapgpt.ir/v1`, model `deepseek-v4.1-flash`, adapter `deepseek`, chat completions, `json_object`, thinking disabled
- **Public sanitized artifacts:** `docs/reading/gapgpt-b2c1-20261229/`
- **Scope:** live production `diagnostic.run()` / `bank.generate()` lifecycles against a disposable PostgreSQL schema. No application code, schema, prompt, blueprint, validation rule, repository configuration, `.env`, or `key.txt` was modified. No offline test suite or unrelated diagnostics were run.

## 1. Final verdict

**FAIL — neither the B2 nor the C1 assessment was approved.** Approved B2 modules: **0 of 1**. Approved C1 modules: **0 of 1**. Total approved B2/C1 scoring units: **0 of 20** (each module requires 10 scoring units).

For every lifecycle and both blueprints in the final campaign:

- `approval_prerequisites_satisfied = false`
- `bank_approval_completed = false`
- `questions_projected = false`
- `evidence_validated = false`
- `independent_review_passed = false`
- `slot_plan_valid = false`
- `allocation_valid = false`

The closest attempt was **B2 candidate trial 2** (`b2-gapgpt-b2c1-20261229-r1`): its passage was repaired from 572 to 696 words and passed the passage-length gate, but both `question_feasibility` attempts timed out at the production 65-second request timeout with no decoded response. No opportunities could be read from a response, so allocation, questions, distractors, evidence review, refinement, and approval were never reached.

C1 never produced a length-valid passage in the final campaign. Across C1's three candidates:

1. 540 words → invalid repair response (extra paragraph `h` outside the `a–g` repair scope) → valid repair to **1,117 words** (far above 750) → `passage_repair_no_progress`.
2. 508 words → 826 words → **799 words** (still above 750) → `passage_length`.
3. 360 words → 1,072 words → invalid repair response (only paragraph `a` for an `a–h` scope) → `schema_validation` / `draft_schema` failure.

No question, distractor, answer key, opportunity, allocation, independent review, question-level repair, or backend approval exists to evaluate because the pipeline correctly stopped before those gates. All rejection and approval gates remained closed.

## 2. Environment, provider route, and scope

- **Runtime:** unmodified production `app.assessment.reading.diagnostic.run()` and `app.assessment.reading.bank.generate()` on a disposable PostgreSQL database; the temporary container used for the campaign was removed after completion.
- **Route:** credentials and base URL/model were read from root `key.txt` into process memory only. All stage routes were overridden only in the campaign process environment:
  - `passage`, `length_repair`, `questions`, `question_feasibility`, `opportunity_review`, `review`, and `refine` all resolved to provider `gapgpt`, model `deepseek-v4.1-flash`.
  - `output_mode = json_object`, thinking disabled (`false`), `reasoning_effort = null`, `reasoning_tokens = 0` on every returned response.
  - Stage maxima observed in the route configuration: generation / passage 3,000 tokens; generation questions 6,500; review 5,000; refinement 7,000; `question_feasibility` requests used 10,500 max completion tokens.
  - Generation timeout 65 s / deadline 75 s; review and refinement timeout 120 s / deadline 180 s.
- **Local route inspection:** `inspect_operations()` passed for every lifecycle (`route_validation.valid = true`). No provider-check or model-listing preflight was made.
- **Blueprint contracts:** B2 and C1 each require one passage of 8 paragraphs (7–9 allowed), **600–750 prose words** (target 675), and 10 scoring units.
- **Transport incident:** DNS returned two IPv4 addresses for `api.gapgpt.ir`; one address failed the TLS handshake at about 5.2–5.7 s. The preliminary directory captured those short transport timeouts. The final runner narrowed resolution process-locally to the working address (no system, repo, or application change). After that workaround, normal requests completed and the remaining timeouts were genuine 65-second production stage timeouts.
- **Runner-only controls:** the campaign wrapper bounded candidate retries by setting the production `profile.max_refinements` value at runtime to the remaining campaign allowance and by refusing fresh lifecycle launches after three candidate attempts per blueprint in the final campaign. No approval, validation, schema, prompt, or blueprint gate was bypassed.

## 3. Budget, retries, tokens, latency, and aggregate accounting

### 3.1 Inference and cost totals

Pricing uses the verified GapGPT `deepseek-v4.1-flash` rates: **USD 0.15/M input**, **USD 0.60/M output**; cached input is USD 0.015/M. "Estimated" below is the campaign's conservative flat-rate token calculation (input and output only). "Reported" is the sum of provider-returned cost metadata where present. Timed-out requests returned no usage or cost metadata.

| Metric | Final campaign `gapgpt-b2c1` | Preliminary `gapgpt-e2e` | Combined |
|---|---:|---:|---:|
| Inference POSTs | **19** | 10 | **29** |
| HTTP 200 / decoded responses | 15 | 6 | 21 |
| Timeouts (no response) | 4 | 4 | 8 |
| Input tokens | 35,791 | 13,797 | 49,588 |
| Output tokens | 14,037 | 5,075 | 19,112 |
| Total tokens | 49,828 | 18,872 | 68,700 |
| Cached input tokens reported | 4,224 | 2,048 | 6,272 |
| Reasoning tokens | 0 | 0 | 0 |
| Provider-reported cost (USD) | 0.01322000 | 0.00484000 | 0.01806000 |
| Estimated flat-rate cost (USD) | 0.01379085 | 0.00511455 | 0.01890540 |
| Total request latency (ms) | 331,974 | 92,998 | 424,972 |
| Average latency per POST (ms) | 17,472 | 9,300 | 14,654 |
| Returned responses actual model | `deepseek-v4.1-flash` ×15 | `deepseek-v4.1-flash` ×6 | `deepseek-v4.1-flash` ×21 |
| Returned finish reason | `stop` ×15 | `stop` ×6 | `stop` ×21 |

All 21 returned responses were HTTP 200 with actual model `deepseek-v4.1-flash` and `finish_reason = stop`; no fallback provider or alternate model was contacted. Four final-campaign timeouts occurred at the configured 65-second request timeout during `question_feasibility` (2 attempts) and at the broken-DNS transport phase (2 attempts by the first B2 candidate). No spend ceiling was imposed; the 80-POST safety cap was never approached.

### 3.2 Retry accounting (trace-authoritative)

Production candidate attempts are counted from lifecycle traces/summaries, not from raw passage HTTP attempts. A passage HTTP retry after a transport timeout belongs to the same candidate. The ledger's provisional per-request classification over-counted passage retries as candidate retries; the ledger now records `candidate_attempts_by_blueprint` and a note that traces are authoritative.

| Campaign | Blueprint | Candidate attempts | Retries used | Cap | Outcome |
|---|---|---:|---:|---:|---|
| Final `gapgpt-b2c1` | B2 | 3 | 2 | 2 | exhausted; passage length failure (trial 3) / feasibility timeout (trial 2) |
| Final `gapgpt-b2c1` | C1 | 3 | 2 | 2 | exhausted; passage length / repair / schema failures |
| Preliminary `gapgpt-e2e` | B2 | 3 | 2 | 2 | exhausted; one repair blocked by provisional wrapper guard |
| Preliminary `gapgpt-e2e` | C1 | 2 | 1 | 2 | stopped at lifecycle level after candidate 2 transport timeouts |

- Final campaign: **3 candidate attempts per assessment**, i.e. initial plus two retries, and **no further inference was dispatched after either cap was reached**. The final campaign recorded 0 wrapper-blocked dispatches.
- Preliminary campaign: one `campaign_retry_limit` blocked dispatch (B2 retry 1 `length_repair`) occurred because the initial wrapper used a provisional per-POST guard; that guard was corrected in the final campaign.
- **Cumulative caveat:** the preliminary directory was an aborted infrastructure/transport run retained for transparency. If every live attempt in both new directories is counted cumulatively as one assessment budget, B2 has 6 live candidate attempts and C1 has 5, which exceeds a strict two-retry total across directories. The final campaign itself does not exceed the cap. The report does not claim cumulative strict compliance across the aborted preliminary run.

## 4. Final campaign chronology — B2

All trials used the production `diagnostic.run()` lifecycle on a fresh disposable bank. Full per-request token/cost/latency rows are in Appendix B.

### Trial 1 — `b2-gapgpt-b2c1-20261229` (initial candidate; attempt `b911e3b9-b3fc-4259-886b-55ff61143fba`)

- Requests 1 and 2: `passage`, two passage attempts within the same production candidate. Both timed out at 5,697 ms and 5,256 ms at the transport layer with no HTTP status or response body (the dual-A-record TLS failure).
- Outcome: `provider_failure`; `passage_valid = false`; candidate rejected with `timeout`; no passage text.

### Trial 2 — `b2-gapgpt-b2c1-20261229-r1` (candidate retry 1; attempt `d19d1dc7-8439-4556-ba3e-a25e970f9c22`)

- Request 3: `passage` HTTP 200, 16,249 ms, 2,158 input / 759 output tokens, title **“The Quiet Work of Public Services”**, 8 paragraphs, **572 words** — rejected `passage_length` (below 600).
- Request 4: `length_repair` HTTP 200, 13,435 ms, refs `a,b,d,e,f,g,h`, repaired to **842 words** — marked `passage_repair_no_progress` because the distance from the 600–750 range worsened (7 → 92); the production repair loop still permitted the second configured repair.
- Request 5: `length_repair` HTTP 200, 10,431 ms, refs `a,b,d,e,f,g,h`, repaired to **696 words** — passed the length gate. Passage frozen at 696 words, 8 paragraphs.
- Requests 6 and 7: `question_feasibility` HTTP none, **65,493 ms** and **65,436 ms**, both `timeout` with no response, usage, or decoded opportunity set.
- Outcome: `provider_failure`; `passage_valid = true`; all downstream flags false. No opportunities were decoded; no allocation or questions were produced.

### Trial 3 — `b2-gapgpt-b2c1-20261229-r2` (candidate retry 2; attempt `990298cb-f0fe-4cf1-9b07-9860be50ef84`)

- Request 14: `passage` HTTP 200, 17,665 ms, 2,151 input / 1,327 output tokens, title **“The Slow Work of Deciding Together”**, 8 paragraphs, **1,017 words** — far above 750.
- Request 15: `length_repair` HTTP 200, 11,254 ms, all paragraph refs, repaired to **922 words**.
- Request 16: `length_repair` HTTP 200, 11,291 ms, all paragraph refs, repaired to **872 words** — still 122 words above the range.
- Outcome: `blocking_structural_defect`; `first_failing_stage = passage_length_check`; defect `passage_length`, observed 872 words (`improved = true`, distance 122). No downstream stage ran.

## 5. Final campaign chronology — C1

### Initial lifecycle `c1-gapgpt-b2c1-20261229` — two candidate attempts

**Candidate 1 (attempt `e79a3742-35ef-44f3-8fdc-ba726517002d`, retry 0):**

- Request 8: `passage` HTTP 200, 14,022 ms, title **“The Weight of What We Choose to Keep”**, 8 paragraphs, **540 words** — `passage_length`.
- Request 9: `length_repair` HTTP 200, 19,543 ms, returned replacements for refs `a–h`, but the requested repair scope was `a–g`. The extra paragraph `h` failed the scoped-repair schema check (`schema_validation`, path `replacements`, observed `repair_scope`); this response was not applied.
- Request 10: `length_repair` HTTP 200, 13,648 ms, refs `a–g`, applied to the 540-word passage, producing **1,117 words** — rejected `passage_repair_no_progress` (367 words above range, worsened).
- Candidate rejected; no feasibility or question stages ran.

**Candidate 2 (attempt `e1d822f8-1cc9-486a-8dc7-0029fc6e0df5`, retry 1):**

- Request 11: `passage` HTTP 200, 11,013 ms, title **“What We Choose to Keep”**, 8 paragraphs, **508 words** — `passage_length`.
- Request 12: `length_repair` HTTP 200, 10,296 ms, refs `a–h`, repaired to **826 words**.
- Request 13: `length_repair` HTTP 200, 7,828 ms, refs `a,b,c,d,e,h`, repaired to **799 words** — still above 750 (distance 49).
- Candidate rejected (`passage_repair_no_progress`, `passage_length`). The lifecycle stopped naturally after 6 calls because the production `reading_max_calls_per_module = 10` budget could not reserve a further candidate attempt. Outcome: `blocking_structural_defect`, first failing stage `passage_length_check`.

### Retry lifecycle `c1-gapgpt-b2c1-20261229-r1` — candidate retry 2 (attempt `55aa5b76-bfd6-45ef-9025-166d924eefc7`)

- Request 17: `passage` HTTP 200, 9,342 ms, title **“The Message and the Megaphone”**, 8 paragraphs, **360 words** — far below 600.
- Request 18: `length_repair` HTTP 200, 18,614 ms, refs `a–h`, applied to the original passage, producing **1,072 words** (far above 750).
- Request 19: `length_repair` HTTP 200, 5,461 ms, returned only paragraph `a` while the repair scope required `a–h`; rejected at `draft_schema` with `schema_validation` / `repair_scope`. The lifecycle ended `blocking_contract_defect`; no further repair was allowed.
- No C1 candidate passed the length gate in the final campaign. No feasibility, opportunity, allocation, question, review, refinement, or approval stage ran for C1.

## 6. Preliminary aborted campaign (`live-20261229-gapgpt-e2e`)

This separate, newly created campaign directory is preserved because it documents the transport-failure diagnosis and the provisional wrapper guard. It is not overwritten or merged into the final campaign ledger; its requests and cost are included in the combined accounting.

| Lifecycle label | Candidate | Requests | Generated passage / repairs | Outcome |
|---|---|---:|---|---|
| `b2-gapgpt-e2e-20261229` | B2 1 | 1–2 | **“The Bench by the Bus Stop”** 507 words; repair timed out at 5,263 ms (transport) | `provider_failure`, `timeout` |
| `b2-gapgpt-e2e-20261229-retry1` | B2 2 | 3 | **“The Slow Route to a Bus Pass”** 592 words; repair blocked by provisional wrapper `campaign_retry_limit` (no POST) | `provider_failure`, wrapper limit |
| `b2-gapgpt-e2e-20261229-retry2` | B2 3 | 4–5 | **“When the Council Writes Back”** 513 words; repair timed out at 5,255 ms | `provider_failure`, `timeout` |
| `c1-gapgpt-e2e-20261229` | C1 1 | 6–8 | **“The Quiet Craft of Public Speech”** 524 → 810 → **759 words**; still above 750 | candidate rejected `passage_length`; lifecycle later failed `provider_failure` |
| `c1-gapgpt-e2e-20261229` | C1 2 | 9–10 | two `passage` attempts timed out at 5,260 ms and 5,625 ms (same candidate) | `provider_failure`, `timeout` |

Preliminary totals: 10 POSTs (6 returned, 4 transport timeouts), 18,872 tokens, estimated USD 0.00511455 (provider-reported USD 0.00484), 5 attempt journals, 1 blocked dispatch. Full passages are in Appendix A2 and `artifacts/reading-live-v260/live-20261229-gapgpt-e2e/candidate-passages.json`.

## 7. Passage, repair, and schema evidence

### 7.1 Final campaign candidate summary

| Blueprint | Trial | Title | Initial words | Repair sequence | Final words | Terminal outcome |
|---|---:|---|---:|---|---:|---|
| B2 | 1 | — | — | — | — | transport timeout (2 passage attempts) |
| B2 | 2 | The Quiet Work of Public Services | 572 | 842 → 696 | **696** | passage accepted; `question_feasibility` timed out ×2 |
| B2 | 3 | The Slow Work of Deciding Together | 1,017 | 922 → 872 | 872 | `passage_length` (over by 122) |
| C1 | 1 | The Weight of What We Choose to Keep | 540 | (invalid `a–h` patch) → 1,117 | 1,117 | `passage_repair_no_progress` |
| C1 | 2 | What We Choose to Keep | 508 | 826 → 799 | 799 | `passage_length` (over by 49) |
| C1 | 3 | The Message and the Megaphone | 360 | 1,072 → (invalid `a`-only patch) | 1,072 | `schema_validation` / `draft_schema` |

**Key finding:** the final campaign made 10 length-repair requests; all 10 returned HTTP 200. Eight were applied; two were schema-invalid because the model violated the scoped paragraph set. Only one of five generated passages (B2 trial 2) reached the 600–750 range after repair. The model repeatedly overcorrected (540 → 1,117; 360 → 1,072; 1,017 → 872) or under-repaired. C1 failed at passage length in all three candidate attempts, before any opportunity or question work could start.

### 7.2 B2 trial 2 accepted passage and repair detail

- Initial 572 words, per-paragraph words: 36, 84, 87, 72, 68, 73, 71, 81.
- Repair 1 (request 4) to 842 words, per-paragraph: 94, 119, 87, 114, 110, 108, 106, 104 — marked no progress because distance increased from 7 to 92.
- Repair 2 (request 5) to **696 words** (all 8 paragraphs; frozen) — accepted. Full final passage in Appendix A.
- The passage was frozen and available to `question_feasibility`; the 10,500-token `question_feasibility` completion allowance was not reported as exceeded; the request simply timed out at 65 s with no usage recorded.

### 7.3 Schema-invalid repair responses

- **Request 9 (C1 candidate 1):** repair scope required paragraph refs `a,b,c,d,e,f,g` (7 paragraphs); the model returned `a,b,c,d,e,f,g,h` (8 replacements). The extra `h` failed `repair_scope`; the candidate state was not mutated by that response.
- **Request 19 (C1 trial 3):** repair scope required `a,b,c,d,e,f,g,h` (all 8 paragraphs); the model returned only `a` (1 replacement). The missing required refs failed `repair_scope`; the candidate was rejected at `draft_schema` and the lifecycle terminated.
- These failures were not repaired by weakening or editing validation; the production scoped-repair contract enforced rejection.

## 8. Opportunities, allocation, questions, distractors, reviews, repairs, and approval

No downstream content was generated in either the final or preliminary campaign. The following is the complete live-gate status, not a claim that the stage passed.

| Required pipeline stage / artifact | Final B2 | Final C1 | Evidence |
|---|---|---|---|
| Passage decoded and length-valid | Yes for trial 2 (696 words); no for trials 1/3 | **No** for all 3 candidates | Section 4/5; Appendix A |
| `question_feasibility` response decoded | **No** — 2 timeouts, 0 responses | Not reached | Requests 6–7; no opportunity payload |
| Opportunities discovered / rejected | None generated; none rejected | None generated | No feasibility payload exists to log |
| Opportunity review / qualification | Not reached | Not reached | No `opportunity_review` request |
| Slot plan / allocation (`10` scoring units) | Not reached; `slot_plan_valid=false`, `allocation_valid=false` | Not reached; same flags false | Lifecycle summaries |
| Questions / options / answer keys / evidence | None generated | None generated | `questions_projected=false`, `evidence_validated=false` |
| Distractor validation / repairs | Not reached | Not reached | No questions stage |
| Independent module review | Not reached; `independent_review_passed=false` | Not reached | No review request |
| Refinement / targeted question repair | Not reached | Not reached | No refine request |
| Backend approval / approved bank | **Not completed** | **Not completed** | `bank_approval_completed=false` in every summary |

The only live repairs exercised were full-passage length repairs (10 requests in the final campaign; 2 additional length repairs in the preliminary campaign). No question-level repair, distractor replacement, evidence repair, or fresh independent review occurred because no candidate reached the relevant stage.

## 9. Attempt logs, diagnostics, and artifact integrity

- **Final campaign attempt journals:** 6 rejected journals under `artifacts/reading-live-v260/live-20261229-gapgpt-b2c1/attempts/2026/12/29/`:
  - B2: `b911e3b9…` (timeout, 2 passage operations), `d19d1dc7…` (timeout at feasibility; 5 operations, 696-word frozen passage), `990298cb…` (passage length; 3 operations).
  - C1: `e79a3742…` (candidate 1, `passage_repair_no_progress`, 3 ops), `e1d822f8…` (candidate 2, `passage_length`, 3 ops, parent `e79a3742…`, retry 1), `55aa5b76…` (`schema_validation`, 3 ops).
- **Preliminary campaign attempt journals:** 5 rejected journals under `artifacts/reading-live-v260/live-20261229-gapgpt-e2e/attempts/2026/12/29/`: B2 `c1208687…`, `66cf10bc…`, `b0fa460c…`; C1 `4471d703…` (524→810→759), `481f4eb1…` (two passage timeouts).
- Each journal contains `attempt.json`, `README.md`, `timeline.md`, configuration stage routes, event JSON files, request/response wires, validation rejections, and final rejection status, with local `+0330` and UTC timestamps.
- Full manifests: `attempt-logs-manifest.json` in each campaign directory and copied to this report's artifact directory.
- **Credential check:** no GapGPT key appears in any artifact or public report; a post-run scan of both campaign directories and the public directory found zero key-token matches.
- **Cleanup:** the temporary PostgreSQL container was removed; the only repository changes are the new campaign documentation/artifact files. The tracked app/config tree remains clean at `4dff977…`.

## 10. Comparison with prior campaigns

| Campaign | Commit | Route / scope | Live POSTs | Reported / estimated cost | Candidate attempts | Result and decisive blocker |
|---|---|---|---:|---:|---:|---|
| `gapgpt-c1-passage-20261229` | `d8950bf5…` | GapGPT; C1 passage only | 1 | $0.000930 / $0.000930 | 1 | Passage passed at **713 words**; no downstream stages by design. |
| `gapgpt-c1-light-20261228` | `9af8e699…` | GapGPT; C1 full lifecycle | 7 | $0.008112 / $0.008113 | 2 | Passages repaired to 716 and 665 words; both failed `question_feasibility` at R06 `q-a-10` (`no_defensible_reference`). No questions/review/approval. |
| `gapgpt-c1-r06-e2e-20261228` | `427769be…` | GapGPT; C1 E2E retry campaign | 15 | $0.020899 / $0.020899 | 3 | Passages reached 730/653/653 words; failed R06 reference review/distractor gates and repair exactness; no full questions/review/approval. |
| `free-provider-live-20261229-passage-driven` | `3267d1dd…` (same code as this run) | Free Kilo/OpenCode; B2+C1 | 15 | $0 / $0 | B2 5 wrapper labels, C1 5 wrapper labels | 0/2 approved; all stopped at/before `question_feasibility` due 429/quota/timeout/reasoning constraints. B2 passage passed directly at 738; Super VL repaired 483→717. |
| **This campaign (final `gapgpt-b2c1-20261229` + preliminary `gapgpt-e2e-20261229`)** | `4dff9773…` (code `3267d1dd…`) | GapGPT only; B2+C1 full lifecycle | **19 final + 10 preliminary = 29** | Final $0.01322 / $0.01379; combined $0.01806 / $0.01891 | **3 B2 + 3 C1 in final**; 3 B2 + 2 C1 preliminary | **0/2 approved.** B2 trial 2 passage repaired 572→842→696 and passed passage length; `question_feasibility` timed out at 65 s twice. C1 failed passage length/schema in all three candidates. No opportunities/questions/review/approval. |

**What changed versus prior campaigns:**

- Compared with the 2026-12-29 GapGPT passage-only test, the full lifecycle still cannot get a B2/C1 module approved: B2 can now produce a length-valid repaired passage (696 words), but the next stage (`question_feasibility`) does not return within the production timeout; C1's passage-length repair is less reliable than the 2026-12-28 C1 light run (which reached 716/665 words).
- Compared with the same-commit free-provider campaign, GapGPT paid routing eliminated free-tier 429/quota failures and returned 15/19 final responses, but the blockers shifted to **C1/B2 length-repair calibration**, **repair-scope schema violations**, and **65-second `question_feasibility` timeouts** rather than rate limiting. No provider route reached questions, review, refinement, or approval on this code commit.
- Compared with the 2026-12-28 GapGPT C1 campaigns, this run did not even reach R06/reference review; the C1 passage-length gate remains the first unresolved blocker on this route.

## 11. Compliance, limitations, and retry-accounting note

- **Provider compliance:** only GapGPT `https://api.gapgpt.ir/v1` / `deepseek-v4.1-flash` was used for inference; no paid fallback, alternate provider, or model switch occurred.
- **No gate bypass:** production validation, allocation, independent-review, and approval gates were not modified or bypassed. Every lifecycle ended in a production failure/rejection outcome and `bank_approval_completed = false`.
- **No source/config edits:** campaign wrappers set process-local route environment variables and runtime profile/retry bounds; no `.env`, `key.txt`, application source, schema, prompt, blueprint, or repository configuration was edited.
- **Retry limitation:** within the final campaign, each assessment used the allowed initial candidate plus at most two candidate retries (3 candidate attempts each) and stopped when the cap was reached. The earlier aborted preliminary directory contains additional live attempts from the transport workaround phase; counting both directories cumulatively would exceed two retries per assessment. This is disclosed rather than hidden.
- **Timeout limitation:** the two `question_feasibility` timeouts returned no body or usage, so their token counts and costs are unknown and excluded; no inference was retried beyond the production/concurrency policy. Raising timeouts or lowering gates was not attempted.
- **No downstream evidence:** because no candidate passed passage length and feasibility, there are no live opportunities, allocations, questions, distractors, answer keys, evidence validations, independent reviews, refinements, or approvals in this campaign. Do not treat this report as evidence that those gates pass or fail under GapGPT.

## 12. Recommendations and artifact paths

1. **Do not promote any candidate** from this campaign; all approval flags are false.
2. Fix passage-length reliability before another full live run, especially for C1: enforce/augment scoped repair so the model cannot return out-of-scope or missing paragraph refs, and investigate why repairs overshoot by hundreds of words (540→1,117; 360→1,072) rather than converging on 675. Keep the 600–750 validation gate unchanged.
3. Investigate the `question_feasibility` 65-second timeout for the 10,500-token stage on B2. The passage was valid (696 words) and no usage was returned; a longer timeout or smaller prompt/schema may be required, but that is a configuration/product decision outside this campaign's no-config-change scope.
4. Re-run only after a route-level smoke test confirms passage-length convergence and a complete `question_feasibility` response within the production timeout and retry cap. Preserve the existing retry cap and approval gates.

### Artifact locations

**Final campaign private artifacts (gitignored):** `artifacts/reading-live-v260/live-20261229-gapgpt-b2c1/`

- `campaign.py` — final campaign runner (process-local resolver workaround, GapGPT-only route, trace-authoritative candidate accounting)
- `ledger.json` — all 19 requests, costs, latencies, blocked-dispatch record, candidate accounting
- `wire/request-001.json` … `request-019.json` — full sanitized request/response captures
- `lifecycles/*/summary.json` and `trace.json` — 5 final lifecycle summaries/traces
- `attempts/2026/12/29/attempt-*/` — 6 complete attempt journals (README, timeline, events, config, rejections)
- `candidate-passages.json` — reconstructed initial/final passages, repair sequences, outcomes
- `attempt-logs-manifest.json` — structured manifest
- `campaign-report.md` — this report copy

**Preliminary campaign private artifacts (gitignored):** `artifacts/reading-live-v260/live-20261229-gapgpt-e2e/`

- `campaign.py`, `ledger.json`, `wire/request-001.json` … `request-010.json`
- `lifecycles/*/summary.json` and `trace.json` — 4 preliminary lifecycle summaries/traces
- `attempts/2026/12/29/attempt-*/` — 5 attempt journals
- `candidate-passages.json`, `attempt-logs-manifest.json`

**Public sanitized artifacts:** `docs/reading/gapgpt-b2c1-20261229/`

- `campaign-report.md` — this report with appendices
- `ledger.json` — final campaign ledger copy
- `candidate-passages.json` — final campaign passages/repair reconstruction
- `lifecycle-results.json` — condensed summaries for final and preliminary lifecycles
- `attempt-logs-manifest.json` — final campaign attempt manifest
- `preliminary-e2e-ledger.json`, `preliminary-e2e-candidate-passages.json`, `preliminary-e2e-attempt-logs-manifest.json` — preliminary campaign sanitized evidence

---

## Appendix A — Complete passages — final campaign (`gapgpt-b2c1-20261229`)

Initial and final reconstructed passage states are shown for every candidate that returned decodable passage text. Intermediate repair renders are preserved in the campaign `wire/request-*.json` files; the structured initial/final states are also in `candidate-passages.json`.

### B2 trial 1 — `b2-gapgpt-b2c1-20261229` (lifecycle candidate 1, attempt log `b911e3b9-b3fc-4259-886b-55ff61143fba`)

- Requests: `1, 2`; trace outcome: `rejected`; rejection reasons: `timeout`.
- Passage content: **none** (all passage attempts timed out before any response body).

### B2 trial 2 — `b2-gapgpt-b2c1-20261229-r1` (lifecycle candidate 1, attempt log `d19d1dc7-8439-4556-ba3e-a25e970f9c22`)

- Requests: `3, 4, 5`; trace outcome: `rejected`; rejection reasons: `timeout`.
- Initial: **The Quiet Work of Public Services**, 572 words, 8 paragraphs.
- Final reconstructed state: **The Quiet Work of Public Services**, 696 words, 8 paragraphs.
- Repairs: request 4: replacement refs ['a', 'b', 'd', 'e', 'f', 'g', 'h'] → 842 words; request 5: replacement refs ['a', 'b', 'd', 'e', 'f', 'g', 'h'] → 696 words.

**Initial passage — The Quiet Work of Public Services (572 words)**

[a] The bus comes at seven. The library opens at nine. These two facts shape many mornings in my town. I want to argue that public services matter most in ordinary, repeatable moments, not in dramatic rescues.

[b] Public services are the everyday systems a community funds together: buses, libraries, clinics, waste collection, parks, and street lighting. They exist because markets alone rarely serve everyone equally. A private operator can deliver a route profitably at peak hours, but the same operator may abandon a village stop when passenger numbers fall. Taxpayers then carry a choice: subsidise the gap, reduce the service, or accept that some residents lose access. That tension between cost and coverage sits under nearly every debate about public provision.

[c] One strong reason to protect these services is that they lower the entry price of ordinary life. A frequent bus lets a low-paid worker reach a job without owning a car. A free library card lets a child read beyond the family bookshelf. Neither benefit appears on a balance sheet as a direct saving to the treasury, yet both reduce costs elsewhere. Health spending falls when people can reach appointments. Crime falls when teenagers have supervised places to go. The logic is not sentimental; it is practical.

[d] Consider a small example close to home. When our council merged two rural bus routes into one, the fare stayed the same but the journey grew by twenty minutes. Ridership dropped among shift workers, though it held steady among pensioners. The service survived, narrowly. The figures illustrate a general point: a cheaper network can still fail its users if reliability and timing deteriorate. Cost savings and service quality are not separate questions.

[e] Fairness demands that I take the opposing case seriously. Defenders of market provision argue that competition sharpens incentives: operators who waste money lose contracts, while public monopolies can become slow and self-serving. There is evidence for this. Some municipal services have been captured by staff interests, and some public projects run over budget with little public scrutiny. A blanket preference for state delivery ignores real failures of accountability.

[f] Yet this critique, though reasonable, has limits. Competition works best when several suppliers can serve the same area at similar quality; in thin rural markets, that condition often fails. A contract can also specify punctuality and coverage, but monitoring costs money, and weak enforcement quietly erodes the promised standard. Where competition cannot bite, public ownership is not a sentimental default but a second-best tool that still needs transparent targets and genuine user feedback.

[g] The two views therefore differ less about ends than about means. Both want reliable service at tolerable cost. One trusts rivalry to discipline providers; the other trusts public oversight. In practice, most successful systems mix the two, and the mix varies by context: dense cities can sustain contestable markets, while sparse regions need guaranteed funding. What matters is whether citizens can see the trade-offs and hold someone responsible for the result.

[h] So my conclusion is qualified. Public services deserve firm support, but not unconditional praise. Their value lies in steady access, and that value can be undermined by poor management as easily as by budget cuts. The test should be whether a service reaches the people who need it, at a standard they can rely on, without hidden costs passed to other budgets or future taxpayers. The seven o'clock bus, unglamorous and easily ignored, is where that test is taken every day.

**Final passage — The Quiet Work of Public Services (696 words)**

[a] The bus comes at seven. The library opens at nine. These two facts shape many mornings in my town. I want to argue that public services matter most in ordinary, repeatable moments, not in dramatic rescues. A dependable bus at the same minute each day and a warm reading room with free entry may look unremarkable, yet they quietly decide whether a shift starts on time and whether a child has somewhere to go after school. That is the question this article explores.

[b] Public services are the everyday systems a community funds together: buses, libraries, clinics, waste collection, parks, and street lighting. They exist because markets alone rarely serve everyone equally. A private operator can deliver a route profitably at peak hours, but the same operator may abandon a village stop when passenger numbers fall. Taxpayers then carry a choice: subsidise the gap, reduce the service, or accept that some residents lose access. That tension between cost and coverage sits under nearly every debate about public provision.

[c] One strong reason to protect these services is that they lower the entry price of ordinary life. A frequent bus lets a low-paid worker reach a job without owning a car. A free library card lets a child read beyond the family bookshelf. Neither benefit appears on a balance sheet as a direct saving to the treasury, yet both reduce costs elsewhere. Health spending falls when people can reach appointments. Crime falls when teenagers have supervised places to go. The logic is not sentimental; it is practical.

[d] Consider a small example close to home. When our council merged two rural bus routes into one, the fare stayed the same but the journey grew by twenty minutes. Ridership dropped among shift workers, though it held steady among pensioners. The service survived, narrowly. The figures illustrate a general point: a cheaper network can still fail its users if reliability and timing deteriorate. Cost savings and service quality are not separate questions. A route that looks efficient in a spreadsheet may still leave a nurse waiting at a cold stop after a late shift.

[e] Fairness demands that I take the opposing case seriously. Defenders of market provision argue that competition sharpens incentives: operators who waste money lose contracts, while public monopolies can become slow and self-serving. There is evidence for this. Some municipal services have been captured by staff interests, and some public projects run over budget with little public scrutiny. A blanket preference for state delivery ignores real failures of accountability, and critics are right to demand clearer evidence before promising that public bodies will always spend wisely.

[f] Yet this critique, though reasonable, has limits. Competition works best when several suppliers can serve the same area at similar quality; in thin rural markets, that condition often fails. A contract can also specify punctuality and coverage, but monitoring costs money, and weak enforcement quietly erodes the promised standard. Where competition cannot bite, public ownership is not a sentimental default but a second-best tool that still needs transparent targets and genuine user feedback, since a guarantee on paper is worthless if nobody checks whether the bus actually arrives.

[g] The two views therefore differ less about ends than about means. Both want reliable service at tolerable cost. One trusts rivalry to discipline providers; the other trusts public oversight. In practice, most successful systems mix the two, and the mix varies by context: dense cities can sustain contestable markets, while sparse regions need guaranteed funding. What matters is whether citizens can see the trade-offs and hold someone responsible for the result, rather than letting each side blame the other when the timetable quietly changes.

[h] So my conclusion is qualified. Public services deserve firm support, but not unconditional praise. Their value lies in steady access, and that value can be undermined by poor management as easily as by budget cuts. The test should be whether a service reaches the people who need it, at a standard they can rely on, without hidden costs passed to other budgets or future taxpayers. The seven o'clock bus, unglamorous and easily ignored, is where that test is taken every day, and where promises about efficiency and fairness are finally judged.

### C1 trial 1 — `c1-gapgpt-b2c1-20261229` (lifecycle candidate 1, attempt log `e79a3742-35ef-44f3-8fdc-ba726517002d`)

- Requests: `8, 9, 10`; trace outcome: `rejected`; rejection reasons: `passage_repair_no_progress`.
- Initial: **The Weight of What We Choose to Keep**, 540 words, 8 paragraphs.
- Final reconstructed state: **The Weight of What We Choose to Keep**, 1117 words, 8 paragraphs.
- Repairs: request 9: rejected schema (`repair_scope: replacement paragraph refs included h outside scope a-g`); request 10: replacement refs ['a', 'b', 'c', 'd', 'e', 'f', 'g'] → 1117 words.

**Initial passage — The Weight of What We Choose to Keep (540 words)**

[a] Every town has a square where people gather. In one market square, a stone plaque lists eight names. The names belong to workers who died in a factory fire in 1911. The fire lasted forty minutes. Nobody in the square today was alive then. Yet every April, a small ceremony takes place there.

[b] A collective memory is not the sum of individual recollections. It is a shared story that groups repeat, revise and pass on. Schools teach it. Museums display it. Families retell it at meals. Because the story is repeated, it feels as solid as the plaque itself. Nothing, however, guarantees that a repeated story is an accurate story. Repetition produces familiarity, and familiarity can quietly replace verification.

[c] How does a shared story survive? First, a group selects certain events and ignores others. Second, it finds a shape for those events: a victim, a villain, a lesson. Third, it attaches the shape to a place or a date. Return visits and anniversaries then renew the memory organically. Each retelling smooths rough details, and friction disappears with them: ambiguity loses to narrative neatness.

[d] Take the plaque. Records show that the factory owner was fined, but not imprisoned. Some workers had warned of blocked exits for months. Investigators disagreed about the final death toll, because several bodies were never identified. None of this complexity fits comfortably on eight lines of stone. So the plaque records grief and names, and leaves the argument to historians. Visitors often assume the case was simple, precisely because the monument is.

[e] Consider a contrasting case. A city demolished an old prison and built a memorial museum on the site. Curators preserved cells, letters and guards' uniforms. Critics said the museum risked turning pain into spectacle. Supporters answered that hidden history is more dangerous than displayed history. Both sides agreed on one thing: what a society commemorates reveals what it values. They disagreed about whether revelation heals or repeats harm.

[f] Collective memory also faces a structural limit. Groups remember what their current concerns make useful. A generation fighting for safer workplaces will emphasise the blocked exits. A generation celebrating civic pride may emphasise the rebuilding that followed. Neither generation is lying. They are selecting. Selection is not distortion, but it can drift toward it when a group treats its selection as the whole record.

[g] This explains why commemoration is contested rather than settled. If memory were merely a record, disputes would end when documents surfaced. They rarely do. The documents enter a pre-existing argument about identity. A new fact either fits the existing shape or threatens it, and threatening facts are often quarantined as technicalities. The plaque and the archive therefore coexist awkwardly: one convenes the community, the other unsettles it.

[h] The responsible posture, then, is not to reject shared memory but to hold two things together. One is loyalty to the group's story and to the grief it carries. The other is openness to the archive, which may revise the story without emptying it of meaning. A memory that can survive correction is stronger than one preserved by silence. What a society keeps, and what it agrees to reconsider, together define its honesty. The plaque can remain; the argument should not be buried beside the dead.

**Final passage — The Weight of What We Choose to Keep (1117 words)**

[a] Every town has a square where people gather. In one market square, a stone plaque lists eight names. The names belong to workers who died in a factory fire in 1911. The fire lasted forty minutes. Nobody in the square today was alive then. Yet every April, a small ceremony takes place there. The ceremony is simple: a few speeches, a bell, a reading of the eight names. Schoolchildren sometimes lay flowers beside the plaque. The plaque itself is modest, no taller than a child, and the lettering is worn at the edges. Because the square is also used for markets and buses, the memorial sits inside ordinary life rather than apart from it. That setting matters: the past is not kept in a museum here but brushed past daily by people buying bread or waiting for a bus. The names, the date and the place are fixed, and the ceremony repeats them without argument.

[b] A collective memory is not the sum of individual recollections. It is a shared story that groups repeat, revise and pass on. Schools teach it. Museums display it. Families retell it at meals. Because the story is repeated, it feels as solid as the plaque itself. Nothing, however, guarantees that a repeated story is an accurate story. Repetition produces familiarity, and familiarity can quietly replace verification. A fact repeated at ten annual ceremonies may feel proven even if no one has checked the record since the first one. Familiarity, in other words, is not evidence, although it often performs the same work in public life. The problem is not repetition itself but the confidence it manufactures, which can make later correction feel like disloyalty rather than honesty.

[c] How does a shared story survive? First, a group selects certain events and ignores others. Second, it finds a shape for those events: a victim, a villain, a lesson. Third, it attaches the shape to a place or a date. Return visits and anniversaries then renew the memory organically. Each retelling smooths rough details, and friction disappears with them: ambiguity loses to narrative neatness. A story told often becomes easier to tell, and ease is mistaken for truth. This process is efficient and even necessary, because no group can carry every detail forward. Yet the smoothing is selective: details that support the shape are kept, while details that complicate it are quietly dropped. The result is a story that feels complete precisely because the uneven parts have been removed. Survival, then, depends on simplification, and simplification always carries a risk.

[d] Take the plaque. Records show that the factory owner was fined, but not imprisoned. Some workers had warned of blocked exits for months. Investigators disagreed about the final death toll, because several bodies were never identified. None of this complexity fits comfortably on eight lines of stone. So the plaque records grief and names, and leaves the argument to historians. Visitors often assume the case was simple, precisely because the monument is. The stone cannot show that the exits were known to be blocked, that the fine was small, or that the number of dead was disputed. A visitor reading eight names may infer a clear story of innocent victims and a single guilty owner, when the record is more tangled. That inference is not stupid, but it is produced by the form of the memorial rather than by the evidence behind it. The plaque does not lie; it selects, and selection shapes what a visitor can easily conclude.

[e] Consider a contrasting case. A city demolished an old prison and built a memorial museum on the site. Curators preserved cells, letters and guards' uniforms. Critics said the museum risked turning pain into spectacle. Supporters answered that hidden history is more dangerous than displayed history. Both sides agreed on one thing: what a society commemorates reveals what it values. They disagreed about whether revelation heals or repeats harm. The critics worried that visitors would consume suffering as an experience and leave unchanged. The supporters replied that silence protects institutions rather than victims, and that a society which hides its violence is more likely to repeat it. Neither side disputed the facts of the prison; they disputed what displaying those facts would do to the people who saw them. The disagreement, therefore, was about effects, not evidence, and that is often where memory disputes become hardest to settle.

[f] Collective memory also faces a structural limit. Groups remember what their current concerns make useful. A generation fighting for safer workplaces will emphasise the blocked exits. A generation celebrating civic pride may emphasise the rebuilding that followed. Neither generation is lying. They are selecting. Selection is not distortion, but it can drift toward it when a group treats its selection as the whole record. The drift is usually gradual and rarely deliberate. A detail is omitted because it does not fit the current lesson; later, the omission is forgotten, and the remaining story is defended as complete. At that point, a challenge to the story feels like a challenge to the group's identity rather than a correction of its record. The limit is not memory's weakness but its dependence on present needs, which change without warning. What is useful to remember today may become inconvenient tomorrow, and the story may be adjusted accordingly.

[g] This explains why commemoration is contested rather than settled. If memory were merely a record, disputes would end when documents surfaced. They rarely do. The documents enter a pre-existing argument about identity. A new fact either fits the existing shape or threatens it, and threatening facts are often quarantined as technicalities. The plaque and the archive therefore coexist awkwardly: one convenes the community, the other unsettles it. The plaque offers a shared moment and a shared name; the archive offers dates, disputes and a death toll that may never be fixed. A community can hold both, but holding both requires tolerating the discomfort of a story that is not finished. When that discomfort is refused, the archive is dismissed as pedantry and the plaque is treated as the whole truth. The dispute, then, is not about whether the fire happened, but about what the community is willing to keep reconsidering.

[h] The responsible posture, then, is not to reject shared memory but to hold two things together. One is loyalty to the group's story and to the grief it carries. The other is openness to the archive, which may revise the story without emptying it of meaning. A memory that can survive correction is stronger than one preserved by silence. What a society keeps, and what it agrees to reconsider, together define its honesty. The plaque can remain; the argument should not be buried beside the dead.

### C1 trial 2 — `c1-gapgpt-b2c1-20261229` (lifecycle candidate 2, attempt log `e1d822f8-1cc9-486a-8dc7-0029fc6e0df5`)

- Requests: `11, 12, 13`; trace outcome: `rejected`; rejection reasons: `passage_repair_no_progress, passage_length`.
- Initial: **What We Choose to Keep**, 508 words, 8 paragraphs.
- Final reconstructed state: **What We Choose to Keep**, 799 words, 8 paragraphs.
- Repairs: request 12: replacement refs ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h'] → 826 words; request 13: replacement refs ['a', 'b', 'c', 'd', 'e', 'h'] → 799 words.

**Initial passage — What We Choose to Keep (508 words)**

[a] A town opens a new square. The stones come from an old market that burned down. On the opening day a woman finds her grandmother's name cut into one stone. She stands there a long time.

[b] This small scene points to a larger question. Groups often claim to remember together. They build monuments, hold ceremonies and repeat stories. But memory is not a single object that a whole people can hold in common. It is more like a set of conversations that change as they pass between people and generations.

[c] The process works through selection. No group can carry everything that happened. So it keeps some events, drops others and arranges what remains into a shape that feels meaningful. A defeat may become a lesson. A victory may become a duty. Over time the chosen version hardens into something that feels simply true, even though choices were made along the way, often by people with reasons of their own.

[d] Consider a national day of remembrance. The date is fixed and the speeches are repeated. Yet the meaning shifts. For some it is grief. For others it is pride or anger. A child hears the words as a story; an old soldier hears them as a wound. The same ceremony holds different memories at once, and the group's shared memory is really the overlap between them.

[e] Some scholars argue that collective memory is imposed from above. Rulers, they say, choose what the public will recall and let the rest fade. Others reply that ordinary people resist and reshape what they are given. They keep private photographs, tell jokes at the edge of official events and quietly correct the record. Both views capture part of what happens. Official versions matter, but they rarely control memory completely.

[f] There is a further complication. Memory can be sincere and still be mistaken. A community may honour a founding figure who never did what the story claims, not because anyone lies but because the tale grew useful and pleasant, and usefulness slowly edged out accuracy. When this happens, correcting the record can feel like an attack on identity rather than a service to truth, which is why accurate accounts are often resisted even by people who value honesty in private life.

[g] This does not mean that all versions are equally valid. A memory that erases the suffering of others is not just a different perspective; it does harm, and it can be challenged with evidence. The difficult task is to hold two ideas together: that shared memory is always constructed, and that some constructions are more faithful to what occurred than others.

[h] So the woman in the square is not merely remembering. She is taking part in a process that will continue after her. What her town keeps, and what it quietly lets go, will shape what its children treat as obvious. Collective memory, then, is neither a storage room nor a lie. It is an ongoing argument about who we were, carried on by people who cannot fully agree and cannot stop deciding.

**Final passage — What We Choose to Keep (799 words)**

[a] A town opens a new square. The stones come from an old market that burned down. On opening day a woman finds her grandmother's name cut into one stone. She stands there a long time, one hand flat against the carved letters. Around her, children run across the paving and a politician praises the square as a bridge between past and future. She is not listening. The name is small and easy to miss, but to her it is the only thing in the square that matters. The stone was laid by a committee to honour a market, not a woman; it carries her name because someone, years ago, paid for a paving slab, perhaps to mark a family stall. What the town intended as decoration she receives as a message and a summons. She begins asking who else is written here and who decided which names would stay.

[b] This small scene points to a larger question. Groups often claim to remember together. They build monuments, hold ceremonies and repeat stories. But memory is not a single object that a whole people can hold in common. It is more like a set of conversations that change as they pass between people and generations. When townspeople gather at a monument, each carries a slightly different version of what it means, and the version they share aloud is a compromise shaped by the occasion and the audience.

[c] The process works through selection. No group can carry everything that happened. So it keeps some events, drops others and arranges what remains into a shape that feels meaningful. A defeat may become a lesson; a victory, a duty. Over time the chosen version hardens into something that feels simply true, even though choices were made along the way, often by people with reasons of their own. A school textbook must fit many lives into few pages, and its editors choose which battles, inventions and names will survive long enough to be examined by children. Their choices are rarely neutral: they reflect what the society currently finds useful to admire, and later generations may quietly revise them.

[d] Consider a national day of remembrance. The date is fixed and the speeches repeat, yet the meaning shifts. For some it is grief; for others, pride or anger. A child hears a story; an old soldier hears a wound. The same ceremony holds different memories at once, and the group's shared memory is really the overlap between them. A mayor may praise sacrifice while a widow hears only her husband's name, and a teenager records the whole thing on a phone without sensing its weight; all three are present, and none of their versions cancels the others.

[e] Some scholars argue that collective memory is imposed from above. Rulers, they say, choose what the public will recall and let the rest fade. Others reply that ordinary people resist and reshape what they are given. They keep private photographs, tell jokes at the edge of official events and quietly correct the record. Both views capture part of what happens. Official versions matter, but they rarely control memory completely: a government can rename a street, yet the old name survives in neighbourhood speech, and within a generation the new sign may mean something quite different from what officials intended.

[f] There is a further complication. Memory can be sincere and still be mistaken. A community may honour a founding figure who never did what the story claims, not because anyone lies but because the tale grew useful and pleasant, and usefulness slowly edged out accuracy. When this happens, correcting the record can feel like an attack on identity rather than a service to truth, which is why accurate accounts are often resisted even by people who value honesty in private life.

[g] This does not mean that all versions are equally valid. A memory that erases the suffering of others is not just a different perspective; it does harm, and it can be challenged with evidence. The difficult task is to hold two ideas together: that shared memory is always constructed, and that some constructions are more faithful to what occurred than others. A town can be proud of its founders and still acknowledge the people its founders displaced.

[h] So the woman in the square is not merely remembering. She is taking part in a process that will continue after her. What her town keeps, and what it quietly lets go, will shape what its children treat as obvious. Collective memory, then, is neither a storage room nor a lie. It is an ongoing argument about who we were, carried on by people who cannot fully agree and cannot stop deciding. Her small discovery may enter that argument or fade from it, depending on whether anyone else chooses to pick it up.

### B2 trial 3 — `b2-gapgpt-b2c1-20261229-r2` (lifecycle candidate 1, attempt log `990298cb-f0fe-4cf1-9b07-9860be50ef84`)

- Requests: `14, 15, 16`; trace outcome: `rejected`; rejection reasons: `passage_length`.
- Initial: **The Slow Work of Deciding Together**, 1017 words, 8 paragraphs.
- Final reconstructed state: **The Slow Work of Deciding Together**, 872 words, 8 paragraphs.
- Repairs: request 15: replacement refs ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h'] → 922 words; request 16: replacement refs ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h'] → 872 words.

**Initial passage — The Slow Work of Deciding Together (1017 words)**

[a] The village hall was full on a Tuesday evening. Seventy-three residents came to discuss the future of the old railway yard. The council had offered the land to the community for a symbolic rent. In return, residents had to agree on a plan by the end of the year. The meeting began at seven o'clock. By half past seven, two clear groups had formed: one wanted a car park, the other a small park with trees. The chair, a retired teacher named Margaret, asked everyone to sit in mixed pairs. Each pair had ten minutes to list three things they both valued about the yard. The mood shifted. People listened more than they spoke.

[b] This approach is called deliberative decision-making. It does not aim for unanimous agreement. Instead, it asks participants to justify their preferences in terms that others can accept. The method has roots in older practices of town meetings and jury deliberation. Unlike a simple vote, which counts heads, deliberation weighs reasons. A proposal may be popular but poorly justified. Another may be unpopular but rest on strong evidence about safety or cost. In the railway yard case, the car park group pointed to a shortage of parking near the station. The park group cited the lack of green space for children. Both claims were true. Neither side had to abandon its concern. They had to rank them together.

[c] The process works through a sequence of structured conversations. First, a neutral facilitator presents the facts: land size, soil condition, budget limits. Next, small groups discuss and produce a short written statement of their priorities. Then a larger assembly compares statements and looks for overlaps. Finally, a vote may be held, but only after the assembly has agreed on the criteria for judging proposals. Those criteria might include cost per user, maintenance burden, or access for disabled residents. The criteria matter because they shape which facts count as relevant. If cost per user is the main criterion, the car park may win. If access for children is the main criterion, the park may win. The community must decide which question matters most before it chooses an answer.

[d] Consider how this played out in the railway yard. After the paired discussions, the facilitator asked each pair to write one sentence on a card. One card read: "We want a safe place for young children to play, but we also need parking for the health centre." Another read: "Parking brings traffic and noise; a park brings quiet and birds." The facilitator grouped the cards on a wall. Three themes emerged: safety, traffic, and green space. The assembly then voted on the order of these themes. Safety came first, traffic second, green space third. That order did not decide the outcome. It decided what evidence would be presented next. A traffic engineer was invited to speak. A landscape designer came the following week. The final proposal combined a small car park with a fenced play area. No one got everything. Most got something they had named as important.

[e] Not every community uses this method. In a nearby town, residents tried a similar process for a school closure. The deliberation broke down. One group refused to accept the facilitator's facts, claiming the budget figures were distorted. Another group walked out when the criteria were set. The meeting ended without a decision. The difference was not the method itself but the trust in the people running it. In the railway yard, Margaret had lived in the village for forty years. She had no personal stake in either option. In the school case, the facilitator was a council employee with a known preference for closure. Participants sensed this and treated every fact as a tactic. Deliberation requires not only good rules but also credible neutral parties. Without them, the same procedure can produce gridlock or resentment.

[f] Even with trusted facilitators, deliberation has limits. It takes time. The railway yard group met five times over three months. Each meeting lasted two hours. Not everyone could attend all sessions. Parents with young children, shift workers, and elderly residents with health problems were underrepresented. The final vote was taken by thirty-one people, not seventy-three. The chair acknowledged this gap. She noted that the outcome was legitimate only if the absent residents accepted it later. To address this, the group published a short newsletter summarizing the arguments and the final plan. They also held a drop-in session on a Saturday morning. Twelve more people came. Some disagreed with the plan. But the process had made the reasoning visible. Visibility does not guarantee agreement, but it makes disagreement more specific and less personal.

[g] The railway yard case suggests a broader point about community decisions. A decision is not just a choice between options. It is also a choice about how to choose. When a community argues only about outcomes, it often splits into winners and losers. When it argues about criteria, it can sometimes find a shared standard. That standard may be imperfect. It may exclude some voices. It may favour those who can attend meetings or speak confidently. But it gives people a way to challenge a decision without rejecting the whole process. They can say: "You used the wrong criterion" or "You ignored this fact." That kind of challenge keeps the conversation open. A simple vote closes it.

[h] Margaret retired from chairing the group after the final meeting. She said she was proud not of the plan but of the way people had argued. They had disagreed about parking and trees. They had disagreed about evidence and priorities. But they had not called each other enemies. That, she suggested, was the real achievement. The railway yard now has a small car park and a fenced play area. The birds have not returned yet. The traffic has not disappeared. The community will likely revisit the decision in a few years. When it does, it will have a record of how it reasoned last time. That record is not a perfect guide. But it is more useful than a simple list of who won and who lost.

**Final passage — The Slow Work of Deciding Together (872 words)**

[a] The village hall was full on a Tuesday evening. Seventy-three residents came to discuss the old railway yard. The council offered the land for a symbolic rent. In return, residents had to agree on a plan by year's end. By half past seven, two groups had formed: one wanted a car park, the other a small park with trees. Margaret, a retired teacher chairing the meeting, asked everyone to sit in mixed pairs and list three things they valued about the yard. People listened more than they spoke.

[b] This is called deliberative decision-making. It does not aim for unanimous agreement. Instead, it asks participants to justify preferences in terms others can accept. A vote counts heads; deliberation weighs reasons. A proposal may be popular but poorly justified; another may be unpopular but rest on strong evidence about safety or cost. The car park group pointed to a shortage of parking near the station. The park group cited the lack of green space for children. Both claims were true. Neither side had to abandon its concern; they had to rank them together.

[c] The process works through structured conversations. First, a neutral facilitator presents the facts: land size, soil condition, budget limits. Next, small groups produce a short written statement of priorities. Then a larger assembly compares statements and looks for overlaps. Finally, a vote may be held, but only after the assembly agrees on criteria for judging proposals, such as cost per user, maintenance burden, or access for disabled residents. Criteria shape which facts count as relevant. If cost per user is the main criterion, the car park may win. The community must decide which question matters most before choosing an answer.

[d] Consider how this played out in the railway yard. After the paired discussions, the facilitator asked each pair to write one sentence on a card. One read: "We want a safe place for young children to play, but we also need parking for the health centre." Another read: "Parking brings traffic and noise; a park brings quiet and birds." The facilitator grouped the cards on a wall. Three themes emerged: safety, traffic, and green space. The assembly voted on the order of these themes. That order did not decide the outcome; it decided what evidence would come next. The final proposal combined a small car park with a fenced play area. No one got everything.

[e] Not every community uses this method. In a nearby town, residents tried a similar process for a school closure. The deliberation broke down. One group refused the facilitator's facts, claiming budget figures were distorted. Another walked out when criteria were set. The meeting ended without a decision. The difference was not the method but trust in the people running it. In the railway yard, Margaret had lived in the village for forty years and had no personal stake in either option. In the school case, the facilitator was a council employee with a known preference for closure. Participants sensed this and treated every fact as a tactic. Deliberation requires not only good rules but credible neutral parties.

[f] Even with trusted facilitators, deliberation has limits. It takes time. The railway yard group met five times over three months, each meeting lasting two hours. Not everyone could attend. Parents with young children, shift workers, and elderly residents with health problems were underrepresented. The final vote was taken by thirty-one people, not seventy-three. The chair acknowledged this gap and noted the outcome was legitimate only if absent residents later accepted it. To address this, the group published a short newsletter summarizing arguments and the final plan. They also held a Saturday drop-in session. Twelve more people came. Some disagreed with the plan. But the process had made reasoning visible. Visibility does not guarantee agreement, yet it makes disagreement more specific and less personal.

[g] The railway yard case suggests a broader point. A decision is not just a choice between options. It is also a choice about how to choose. When a community argues only about outcomes, it often splits into winners and losers. When it argues about criteria, it can sometimes find a shared standard. That standard may be imperfect. It may exclude some voices and favour those who can attend meetings or speak confidently. But it gives people a way to challenge a decision without rejecting the whole process. They can say: "You used the wrong criterion" or "You ignored this fact." That kind of challenge keeps the conversation open. A simple vote closes it.

[h] Margaret retired from chairing the group after the final meeting. She said she was proud not of the plan but of the way people had argued. They had disagreed about parking and trees, evidence and priorities. But they had not called each other enemies. That, she suggested, was the real achievement. The railway yard now has a small car park and a fenced play area. The birds have not returned yet. The traffic has not disappeared. The community will likely revisit the decision in a few years. When it does, it will have a record of how it reasoned last time. That record is not a perfect guide, but it is more useful than a simple list of who won and who lost.

### C1 trial 3 — `c1-gapgpt-b2c1-20261229-r1` (lifecycle candidate 1, attempt log `55aa5b76-bfd6-45ef-9025-166d924eefc7`)

- Requests: `17, 18, 19`; trace outcome: `rejected`; rejection reasons: `schema_validation`.
- Initial: **The Message and the Megaphone**, 360 words, 8 paragraphs.
- Final reconstructed state: **The Message and the Megaphone**, 1072 words, 8 paragraphs.
- Repairs: request 18: replacement refs ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h'] → 1072 words; request 19: rejected schema (`repair_scope: response supplied only paragraph a while scope required a-h`).

**Initial passage — The Message and the Megaphone (360 words)**

[a] The town council met on Tuesday. It voted to remove the old notice board from the square. The board had stood there for forty years. It held a simple wooden frame and a sheet of glass.

[b] Before the internet, such boards carried school timetables and market days. People stopped to read them on the way to work. The information was public because the place was public. You did not need an account to see it.

[c] Today, official messages often travel through platforms owned by private companies. The council posts a road closure on a social media page. Residents who follow the page learn about it. Residents who do not may drive into the works.

[d] Consider the case of the missing bus route. Last spring, the transport office announced a change online. It used a clear graphic and a short caption. Regular passengers saw the post and adjusted. An elderly man without a smartphone arrived at the old stop and waited an hour.

[e] Some officials argue that this is simply a matter of personal choice. They say anyone can create an account, and the service is free. Critics reply that free access is not the same as equal reach. A platform can deliver a message efficiently to the already connected while missing the disconnected entirely.

[f] The complication is that no single channel reaches everyone. A printed leaflet costs money and labor. A radio spot covers drivers but not the deaf. A website serves the literate and the online. Each option excludes someone, and the choice of channel is therefore a choice of whom to exclude.

[g] This does not mean that digital tools are harmful. It means that a public message is only as public as its weakest channel. The council's notice board was slow, local, and limited. It was also unavoidable for anyone who walked through the square.

[h] The real question is not whether to modernize but how to combine old and new reach. A notice in a shop window and a post on a screen can carry the same words. They do not carry the same people. Public communication succeeds when it treats access as a duty, not a feature.

**Final passage — The Message and the Megaphone (1072 words)**

[a] The town council met on Tuesday. It voted to remove the old notice board from the square. The board had stood there for forty years. It held a simple wooden frame and a sheet of glass. The meeting itself was short, and the decision attracted little attention. A few residents noticed the empty frame the following morning, but most walked past without looking up. The board had never been beautiful, and no one had campaigned to save it. Yet its removal marked the end of an arrangement that had quietly shaped how local news reached people. For four decades, anyone standing in the square could see what the council wanted them to know. There was no login, no algorithm, and no subscription. The message was simply there, in the open air, available to whoever happened to pass.

[b] Before the internet, such boards carried school timetables and market days. People stopped to read them on the way to work. The information was public because the place was public. You did not need an account to see it. A farmer checking the date of the livestock auction and a teenager scanning for cancelled classes drew on the same sheet of paper. The medium was slow, but it was shared. Because the board stood in a common thoroughfare, reading it required nothing more than attention. That simple condition, that seeing and knowing were the same act, is what later arrangements would complicate. The old board did not compete for attention; it waited to be consulted. This is an important difference, since a message that waits can be found by anyone who walks by, while a message that arrives must first be invited.

[c] Today, official messages often travel through platforms owned by private companies. The council posts a road closure on a social media page. Residents who follow the page learn about it. Residents who do not may drive into the works. The mechanics are straightforward and, to many administrators, convenient: a single post reaches thousands at once, costs nothing, and can be edited within seconds. But the conditions attached to that convenience are rarely stated. To receive the message, a resident must have an account, a device, a connection, and the habit of checking the page regularly. Each condition is ordinary on its own. Together they form a filter that the council did not design and cannot inspect. The platform decides who is likely to see the post, and the council learns only how many people clicked.

[d] Consider the case of the missing bus route. Last spring, the transport office announced a change online. It used a clear graphic and a short caption. Regular passengers saw the post and adjusted. An elderly man without a smartphone arrived at the old stop and waited an hour. He was not careless or uninformed in any general sense; he simply stood outside the channel through which the information travelled. A neighbour eventually explained the change, but by then the hour was gone. The office had done everything a modern communicator is taught to do. It had chosen an attractive format and timed the release well. What it had not done was ask who could not receive the message, and the answer to that question was visible at the old stop.

[e] Some officials argue that this is simply a matter of personal choice. They say anyone can create an account, and the service is free. Critics reply that free access is not the same as equal reach. A platform can deliver a message efficiently to the already connected while missing the disconnected entirely. The official position treats adoption as a decision made by an individual, and for many people it is. For others, the decision has already been made by cost, disability, language, or age, long before the council posts anything. The disagreement, then, is not about whether the service is free. It is about whether a channel that requires voluntary adoption can carry a message that is meant to be unavoidable. Framed that way, the two sides are answering different questions, which is why the argument rarely resolves.

[f] The complication is that no single channel reaches everyone. A printed leaflet costs money and labor. A radio spot covers drivers but not the deaf. A website serves the literate and the online. Each option excludes someone, and the choice of channel is therefore a choice of whom to exclude. This is not a temporary failure that better technology will repair. It is a structural feature of communication itself, since every medium has conditions attached to it. The practical question shifts accordingly, from finding a perfect channel to combining imperfect ones so that the excluded groups do not overlap too neatly. A council that posts online and also prints a notice and also tells the shopkeepers is not being nostalgic. It is spreading the risk of exclusion across several channels rather than accepting it in one.

[g] This does not mean that digital tools are harmful. It means that a public message is only as public as its weakest channel. The council's notice board was slow, local, and limited. It was also unavoidable for anyone who walked through the square. Its weakness and its strength came from the same source: it occupied a physical place that people already used. The modern post is faster, wider, and searchable, but it occupies no shared place at all. It lives inside accounts, and accounts are private rooms. The lesson is not that one era was better. It is that reach and accessibility are different measures, and a system can score well on the first while failing the second without anyone noticing.

[h] The real question is not whether to modernize but how to combine old and new reach. A notice in a shop window and a post on a screen can carry the same words. They do not carry the same people. Public communication succeeds when it treats access as a duty, not a feature. This means asking, before every announcement, who will not receive it, and then adding a channel for them even when the extra step seems redundant. The phrase seems redundant is the warning sign, because redundancy is precisely what protects the unreachable. The digital post is not wrong, and the printed notice is not obsolete. What matters is whether the two are treated as alternatives or as layers, and that decision tells us what the council believes its public actually is.

## Appendix A2 — Complete passages — preliminary aborted campaign (`gapgpt-e2e-20261229`)

Initial and final reconstructed passage states are shown for every candidate that returned decodable passage text. Intermediate repair renders are preserved in the campaign `wire/request-*.json` files; the structured initial/final states are also in `candidate-passages.json`.

### B2 trial 1 — `b2-gapgpt-e2e-20261229` (lifecycle candidate 1, attempt log `c1208687-9be1-40dd-ad8a-5564892bd72c`)

- Requests: `1, 2`; trace outcome: `rejected`; rejection reasons: `timeout`.
- Initial: **The Bench by the Bus Stop**, 507 words, 8 paragraphs.
- Final reconstructed state: **The Bench by the Bus Stop**, 507 words, 8 paragraphs.
- Repairs: request 2: timeout.

**Passage (unchanged; no applied repair) — The Bench by the Bus Stop (507 words)**

[a] The bus stop on Mill Street has a bench. The bench is green. It sits between the pharmacy and the bakery. People wait there every morning. They wait for the number 14 bus. The bench is important to them. It is a small part of the town.

[b] Last spring, the town council said it would remove the bench. They wanted to widen the pavement. More people were walking to the new health centre. The council said the narrow pavement was unsafe. A notice appeared on the pharmacy window. It said the bench would go in June.

[c] Mira saw the notice on a Tuesday. She is seventy-eight. She uses the bench every day. Without it, she would stand for ten minutes. Her knees hurt. She told her neighbour, Tom. Tom is a retired teacher. He said the council was probably right about the pavement. He also said the council had not asked the people who used the bench.

[d] Mira did not write a letter. Instead, she started standing near the bench each morning. She asked people to sign a simple page. The page said: keep the bench, make the pavement safe. At first, only a few people signed. Then the bakery owner put the page on her counter. The pharmacist did the same. By Friday, the page had ninety names.

[e] The council looked at the page. One officer said ninety names was not many. He said the town had thousands of people. Mira replied that the bench had fewer than ten regular users. For them, the loss was daily and personal. The officer was not being cruel; he was measuring the town as a whole. Still, his measure missed the point. A small number of people can have a real need.

[f] Then a new problem appeared. The health centre asked for a second bus shelter nearby. A shelter would need space. The council now had two requests: a safer pavement and a new shelter. The budget was small. The council said it could not do everything. Someone suggested moving the bench to the bus stop across the road. But that stop had no roof, and the bench there would face the wind.

[g] Mira remembered something Tom had said in April. He had mentioned that the council often solves two problems with one plan. She asked the council to widen the pavement on one side only. That would keep the bench on the other side. The council engineer checked the idea. He said it was possible but slower. The council agreed to try it. The work would take three months instead of one.

[h] In September, the pavement was wider. The bench stayed green. A new shelter rose across the road, paid for by the health centre. Mira sat on the bench and watched the number 14 arrive. She had not won a big argument. She had changed a small decision. Tom said the council had learned to ask earlier next time. Mira said she had learned that a page of names is not a petition. It is a conversation.

### B2 trial 2 — `b2-gapgpt-e2e-20261229-retry1` (lifecycle candidate 1, attempt log `66cf10bc-c5f2-41ad-aa83-60bc9117c489`)

- Requests: `3`; trace outcome: `rejected`; rejection reasons: `campaign_retry_limit`.
- Initial: **The Slow Route to a Bus Pass**, 592 words, 8 paragraphs.
- Final reconstructed state: **The Slow Route to a Bus Pass**, 592 words, 8 paragraphs.

**Passage (unchanged; no applied repair) — The Slow Route to a Bus Pass (592 words)**

[a] My mother applied for a free bus pass on 3 March. She received it on 19 June. In between, the council sent two letters, one asking for proof of address and one confirming that her photograph was acceptable. The process looked simple. It was not.

[b] The scheme itself is straightforward. Residents over a certain age, or with a qualifying disability, may travel free on local buses after 9:30 in the morning. The council administers the scheme on behalf of the regional transport authority, which sets eligibility rules and reimburses operators for lost fare revenue. Applications are processed in a central office, but supporting documents are verified by a local team, and the two units do not share a single database. That separation explains much of the delay.

[c] When an application arrives, a clerk enters the applicant's details into one system and scans the documents into another. A local officer then checks the scan against the original, usually within ten working days. If the scan is unclear, the officer requests a fresh copy. Only after this check does the central office issue the pass. In principle, the sequence takes about three weeks. In practice, each handover adds time, because a file must wait until a batch is ready before it moves.

[d] My mother's case illustrates the pattern. Her first letter, dated 14 March, asked for a utility bill. She sent one the same week. It reached the local team, was scanned, and then sat in a tray for eleven days awaiting a batch. Her second letter, dated 2 May, confirmed her photograph. She waited another six weeks for the pass itself. No single stage was slow. The total was.

[e] A friend of mine applied in a neighbouring district and received her pass in twelve days. Her council uses a single shared database and a digital upload tool. Applicants photograph their documents at home, and a clerk validates them on screen. The difference is not staff effort. It is system design. Where records are shared, handovers disappear. Where they are not, every transfer creates a gap that no individual can close.

[f] None of this means the staff are careless. The local officer I spoke to described a genuine dilemma. Checking originals protects against fraud, and the council is rightly cautious with public money. But the checking rule, applied uniformly, also slows down applicants who pose no risk. A more proportionate approach might sample high-risk cases and fast-track the rest. That would require a policy decision, not just a technical fix, and it would expose the council to criticism if a fraudulent pass slipped through.

[g] There is a further complication. The regional authority reimburses operators only for journeys made after 9:30, so a pass issued in June still costs the authority the same as one issued in March. The delay saves nothing. It merely postpones the benefit. Meanwhile, applicants who cannot easily travel must arrange alternative transport, often at their own expense. The council's caution is defensible in principle, but its cost falls on the people least able to bear it.

[h] Seen from a distance, the bus pass is a small public service. Yet it exposes a larger question about how councils treat administrative friction. A rule designed to protect public money can quietly transfer a burden to residents, and no one is held responsible because each step is defensible. The fix is not dramatic. It is a shared record, a risk-based check, and a willingness to measure the whole journey rather than each stage. Until then, the slow route will remain the only route.

### B2 trial 3 — `b2-gapgpt-e2e-20261229-retry2` (lifecycle candidate 1, attempt log `b0fa460c-9d75-460a-b9db-162e3f74647d`)

- Requests: `4, 5`; trace outcome: `rejected`; rejection reasons: `timeout`.
- Initial: **When the Council Writes Back**, 513 words, 8 paragraphs.
- Final reconstructed state: **When the Council Writes Back**, 513 words, 8 paragraphs.
- Repairs: request 5: timeout.

**Passage (unchanged; no applied repair) — When the Council Writes Back (513 words)**

[a] Last Monday I got a letter from the council. It said my housing benefit would stop in April. The letter gave a phone number and a date: 14 April. I read it twice.

[b] The letter was short but not simple. It referred to a 'change in circumstances' without naming the change. I had reported my new part-time job in January. The form included a reference number. I assumed the two were connected, though nothing in the letter said so directly.

[c] The council's process, as far as I could reconstruct it, works like this: a form is scanned, a clerk checks it against records, and a decision is posted. If the clerk finds a mismatch, a standard letter is generated. That letter lists the consequence—the benefit stopping—before it lists the cause. This ordering may reflect how the software templates were designed rather than any intent to confuse, but the effect on the reader is the same.

[d] A neighbour had a similar letter last year. Hers mentioned a missed appointment she never received. She phoned the number three times. On the third call, a officer said the appointment had been cancelled by the office and not by her. The letter had not been updated. Her benefit resumed after six weeks. She showed me the letters. The first one looked almost identical to mine.

[e] Some argue that such letters protect the council: a clear deadline and a clear consequence discourage delay. Others, including the local advice centre, counter that the wording places the burden of interpretation on the claimant. Both positions contain a grain of truth. The deadline is real. The explanation is not. A letter can be formally correct and still fail its reader.

[f] The complication is that not all unclear letters are mistakes. Data protection rules limit what a clerk may put in writing before identity is verified. A letter that withholds the reason may be following procedure, not hiding it. This does not excuse every vague phrase, but it means the problem cannot be fixed by better templates alone. The constraint is legal as well as technical.

[g] If the reason is absent from the letter, the reader must supply it—or phone. That phone call carries its own cost: waiting time, repeated explanations, and the risk of being told something different each time. Seen this way, the letter is not the end of the process but a step that shifts effort from the office to the household. The shift is invisible in any budget, yet it is paid in hours.

[h] I now keep every letter, note the date I receive it, and write down the name of anyone I speak to. This is not distrust exactly, more a recognition that a formal document can be accurate in its parts and misleading as a whole. The council writes to thousands of households each month. If even a minority of those letters leave the reason implicit, the cumulative effect is a quiet, widespread transfer of interpretive work. The question is not whether the council communicates, but whether its communication leaves room for the person reading it.

### C1 trial 1 — `c1-gapgpt-e2e-20261229` (lifecycle candidate 1, attempt log `4471d703-5b4b-4c12-9dc2-11cd20de65a2`)

- Requests: `6, 7, 8`; trace outcome: `rejected`; rejection reasons: `passage_length`.
- Initial: **The Quiet Craft of Public Speech**, 524 words, 8 paragraphs.
- Final reconstructed state: **The Quiet Craft of Public Speech**, 759 words, 8 paragraphs.
- Repairs: request 7: replacement refs ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h'] → 810 words; request 8: replacement refs ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h'] → 759 words.

**Initial passage — The Quiet Craft of Public Speech (524 words)**

[a] At six in the evening, the town hall opens its doors. The room is small. Rows of folding chairs face a lectern. Tonight's topic is the new bus route. A retired teacher named Marta will speak first. She has five minutes.

[b] Public communication, at this scale and at any other, is the effort to make a shared understanding possible among people who do not already agree. It is not the same as announcing a decision. It requires a speaker to guess at what listeners know, what they fear, and what they will accept as fair. Marta's advance work began days earlier: she read the schedule, talked to neighbors, and wrote her points on index cards.

[c] Her method is unglamorous. She states one point at a time. She repeats the clock time of the first morning bus, then the last. She gives one reason for a change: the hospital shift ends at seven. She pauses. That pause is not hesitation. It is space for the audience to fit her words against their own mornings.

[d] Consider how the pause works. A father who catches the six-forty bus hears 'hospital shift' and thinks of his sister, a nurse. He does not need Marta to explain the connection. He makes it himself. This is the quiet labor of public speech: the speaker leaves room, and the listener completes the thought. When it works, agreement feels discovered rather than imposed.

[e] A different speaker might reject this approach. The transport official who speaks after Marta prefers numbers. He shows a graph of ridership and a budget line. He is not wrong. His case is strong on cost. But his voice carries a tone of settled conclusion, as if the decision were already closed. Listeners lean back. Marta's careful pauses, by contrast, invited them forward. The official's facts may outweigh hers, yet the room feels divided.

[f] This does not mean that warmth should always defeat evidence. Marta's method has limits. If her facts were wrong, her pauses would merely give error more room to spread. Deliberation needs accuracy as much as it needs openness. The official's graph, had it been presented as a question rather than a verdict, might have earned the same forward lean. The problem was not the data. It was the posture toward the audience.

[g] We can now see why the small town hall rewards close attention. The bus route is local, but the exchange is not. Every public message, whether a notice on a door or a speech in a chamber, asks listeners to fit new words into old experience. When the speaker supplies only conclusions, the fit is refused. When the speaker supplies enough structure for listeners to build the conclusion themselves, the fit is often accepted.

[h] Marta sits down. The chair scrapes. No one claps at first, then a few do. What has changed is not the budget. What has changed is the room. A shared understanding, fragile and partial, now exists where there was only a schedule and a disagreement. That small shift is the whole point of public communication, and it is why the quiet craft deserves more respect than it usually receives.

**Final passage — The Quiet Craft of Public Speech (759 words)**

[a] At six in the evening, the town hall opens its doors. The room is small. Rows of folding chairs face a lectern. A bus route notice is taped beside the door. Tonight's topic is the new route. A retired teacher named Marta will speak first. She lives two streets away. She has five minutes. About thirty people come in from the rain. The meeting is free. Marta knows most of the faces; she taught some of them years ago. The subject is local, but the room feels as if it could decide something larger.

[b] Public communication, at this scale and beyond, makes a shared understanding possible among people who do not already agree. It is not the same as announcing a decision. It requires a speaker to guess what listeners know, fear, and accept as fair. Two details matter. The first morning bus is at six forty. The hospital shift ends at seven. Marta prepared days earlier: she read the schedule, talked to neighbors, and wrote points on index cards. Her cards are not a script, but a way of listening before she speaks.

[c] Her method is unglamorous. She states one point at a time. She repeats the clock time of the first morning bus, then the last. She gives one reason for a change: the hospital shift ends at seven. She pauses. That pause is not hesitation. It is space for the audience to fit her words against their own mornings. She does not ask for a vote yet, only a minute of attention. The pause is short, but it has a shape: it tells listeners that their own picture of the route matters to what she is saying.

[d] Consider how the pause works. A father who catches the six-forty bus hears 'hospital shift' and thinks of his sister, a nurse. He does not need Marta to explain the connection; he makes it himself. A shopkeeper hears the last bus time and remembers a late delivery. Both listeners are inside the argument before she finishes it. This is the quiet labor of public speech: the speaker leaves room, and the listener completes the thought. When it works, agreement feels discovered rather than imposed, and more durable, because the listener helped build it.

[e] A different speaker might reject this approach. The transport official who speaks after Marta prefers numbers. He shows a graph of ridership and a budget line. There is a chart of rising costs on a screen. He is not wrong; his case is strong on cost. But his voice carries a tone of settled conclusion, as if the decision were already closed. Listeners lean back, not because the numbers are false, but because the way they are offered leaves nothing for the room to do. Marta's pauses invited them forward. His facts may outweigh hers, yet the room feels divided.

[f] This does not mean warmth should always defeat evidence. Marta's method has limits. If her facts were wrong, her pauses would merely give error more room to spread. Deliberation needs accuracy as much as openness. The official's graph, had it been presented as a question rather than a verdict, might have earned the same forward lean. The problem was not the data but the posture toward the audience. A graph can open a conversation or close it, depending on who holds the pen and how the room is invited to read it.

[g] We can now see why the small town hall rewards close attention. The bus route is local, but the exchange is not. Every public message, whether a notice on a door or a speech in a chamber, asks listeners to fit new words into old experience. When the speaker supplies only conclusions, the fit is refused. When the speaker supplies enough structure for listeners to build the conclusion themselves, the fit is often accepted. The notice by the door does the same work: it must be read before the bus is caught. The room is where that reading becomes a shared decision.

[h] Marta sits down. The chair scrapes. No one claps at first, then a few do. What has changed is not the budget but the room. A shared understanding, fragile and partial, now exists where there was only a schedule and a disagreement. That small shift is the point of public communication, and it is why the quiet craft deserves more respect than it usually receives. The bus will still run on its timetable. But for a moment, the people in the room hold a version of the route that they made together.

### C1 trial 2 — `c1-gapgpt-e2e-20261229` (lifecycle candidate 2, attempt log `481f4eb1-4415-4698-94e5-9f8bd2614dba`)

- Requests: `9, 10`; trace outcome: `rejected`; rejection reasons: `passage_length, timeout`.
- Passage content: **none** (all passage attempts timed out before any response body).

## Appendix B — Final campaign request ledger (`gapgpt-b2c1-20261229`)

| # | Local start | Lifecycle label | Trial | BP | Segment | HTTP / outcome | Error | In / out / total tokens | Latency ms | Reported USD | Estimated USD |
|---:|---|---|---:|---|---|---|---|---:|---:|---:|---:|
| 1 | 13:13:53 | `b2-gapgpt-b2c1-20261229` | 1 | B2 | `passage` | — / timeout | timeout | — | 5697 | — | — |
| 2 | 13:14:03 | `b2-gapgpt-b2c1-20261229` | 1 | B2 | `passage` | — / timeout | timeout | — | 5256 | — | — |
| 3 | 13:16:52 | `b2-gapgpt-b2c1-20261229-r1` | 2 | B2 | `passage` | 200 / returned | — | 2158 / 759 / 2917 | 16249 | 0.00078 | 0.0007791 |
| 4 | 13:17:14 | `b2-gapgpt-b2c1-20261229-r1` | 2 | B2 | `length_repair` | 200 / returned | — | 2363 / 1003 / 3366 | 13435 | 0.000956 | 0.00095625 |
| 5 | 13:17:32 | `b2-gapgpt-b2c1-20261229-r1` | 2 | B2 | `length_repair` | 200 / returned | — | 2443 / 766 / 3209 | 10431 | 0.00055 | 0.00082605 |
| 6 | 13:17:48 | `b2-gapgpt-b2c1-20261229-r1` | — | B2 | `question_feasibility` | — / timeout | timeout | — | 65493 | — | — |
| 7 | 13:18:58 | `b2-gapgpt-b2c1-20261229-r1` | — | B2 | `question_feasibility` | — / timeout | timeout | — | 65436 | — | — |
| 8 | 13:20:54 | `c1-gapgpt-b2c1-20261229` | 1 | C1 | `passage` | 200 / returned | — | 2201 / 741 / 2942 | 14022 | 0.000774 | 0.00077475 |
| 9 | 13:21:13 | `c1-gapgpt-b2c1-20261229` | 1 | C1 | `length_repair` | 200 / returned | — | 2360 / 1483 / 3843 | 19543 | 0.001244 | 0.0012438 |
| 10 | 13:21:38 | `c1-gapgpt-b2c1-20261229` | 1 | C1 | `length_repair` | 200 / returned | — | 2389 / 1328 / 3717 | 13648 | 0.001156 | 0.00115515 |
| 11 | 13:21:57 | `c1-gapgpt-b2c1-20261229` | 2 | C1 | `passage` | 200 / returned | — | 2361 / 661 / 3022 | 11013 | 0.00075 | 0.00075075 |
| 12 | 13:22:13 | `c1-gapgpt-b2c1-20261229` | 2 | C1 | `length_repair` | 200 / returned | — | 2310 / 997 / 3307 | 10296 | 0.000944 | 0.0009447 |
| 13 | 13:22:28 | `c1-gapgpt-b2c1-20261229` | 2 | C1 | `length_repair` | 200 / returned | — | 2692 / 780 / 3472 | 7828 | 0.000872 | 0.0008718 |
| 14 | 13:27:01 | `b2-gapgpt-b2c1-20261229-r2` | 3 | B2 | `passage` | 200 / returned | — | 2151 / 1327 / 3478 | 17665 | 0.001118 | 0.00111885 |
| 15 | 13:27:23 | `b2-gapgpt-b2c1-20261229-r2` | 3 | B2 | `length_repair` | 200 / returned | — | 2914 / 1137 / 4051 | 11254 | 0.00112 | 0.0011193 |
| 16 | 13:27:40 | `b2-gapgpt-b2c1-20261229-r2` | 3 | B2 | `length_repair` | 200 / returned | — | 2873 / 1086 / 3959 | 11291 | 0.001082 | 0.00108255 |
| 17 | 13:28:09 | `c1-gapgpt-b2c1-20261229-r1` | 3 | C1 | `passage` | 200 / returned | — | 2202 / 492 / 2694 | 9342 | 0.000332 | 0.0006255 |
| 18 | 13:28:23 | `c1-gapgpt-b2c1-20261229-r1` | 3 | C1 | `length_repair` | 200 / returned | — | 2146 / 1284 / 3430 | 18614 | 0.001092 | 0.0010923 |
| 19 | 13:28:47 | `c1-gapgpt-b2c1-20261229-r1` | 3 | C1 | `length_repair` | 200 / returned | — | 2228 / 193 / 2421 | 5461 | 0.00045 | 0.00045 |

**Segment/outcome totals:** `passage` timeout 2, returned 5; `length_repair` returned 10; `question_feasibility` timeout 2.

## Appendix B2 — Preliminary campaign request ledger (`gapgpt-e2e-20261229`)

| # | Local start | Lifecycle label | Trial | BP | Segment | HTTP / outcome | Error | In / out / total tokens | Latency ms | Reported USD | Estimated USD |
|---:|---|---|---:|---|---|---|---|---:|---:|---:|---:|
| 1 | 13:04:18 | `b2-gapgpt-e2e-20261229` | 1 | B2 | `passage` | 200 / returned | — | 2154 / 675 / 2829 | 13031 | 0.000728 | 0.0007281 |
| 2 | 13:04:31 | `b2-gapgpt-e2e-20261229` | 1 | B2 | `length_repair` | — / timeout | timeout | — | 5263 | — | — |
| 3 | 13:05:37 | `b2-gapgpt-e2e-20261229-retry1` | 2 | B2 | `passage` | 200 / returned | — | 2151 / 788 / 2939 | 13332 | 0.000796 | 0.00079545 |
| 4 | 13:09:25 | `b2-gapgpt-e2e-20261229-retry2` | 3 | B2 | `passage` | 200 / returned | — | 2151 / 769 / 2920 | 12743 | 0.000508 | 0.00078405 |
| 5 | 13:09:38 | `b2-gapgpt-e2e-20261229-retry2` | 3 | B2 | `length_repair` | — / timeout | timeout | — | 5255 | — | — |
| 6 | 13:10:45 | `c1-gapgpt-e2e-20261229` | 1 | C1 | `passage` | 200 / returned | — | 2202 / 802 / 3004 | 11183 | 0.000812 | 0.0008115 |
| 7 | 13:11:01 | `c1-gapgpt-e2e-20261229` | 1 | C1 | `length_repair` | 200 / returned | — | 2365 / 1088 / 3453 | 10260 | 0.001008 | 0.00100755 |
| 8 | 13:11:16 | `c1-gapgpt-e2e-20261229` | 1 | C1 | `length_repair` | 200 / returned | — | 2774 / 953 / 3727 | 11046 | 0.000988 | 0.0009879 |
| 9 | 13:11:32 | `c1-gapgpt-e2e-20261229` | 2 | C1 | `passage` | — / timeout | timeout | — | 5260 | — | — |
| 10 | 13:11:43 | `c1-gapgpt-e2e-20261229` | 2 | C1 | `passage` | — / timeout | timeout | — | 5625 | — | — |

**Segment/outcome totals:** `passage` returned 4, timeout 2; `length_repair` timeout 2, returned 2.

## Appendix C — Attempt-log manifest — final campaign (`gapgpt-b2c1-20261229`)

| Attempt ID | BP | Created (local) | Status | Final reason | Ops | Requests | Recoveries | Parent / retry | Artifact directory |
|---|---|---|---|---|---:|---:|---:|---|---|
| `b911e3b9-b3fc-4259-886b-55ff61143fba` | B2 | 2026-12-29T13:13:52.564448+03:30 | rejected | `timeout` | 2 | 2 | 0 | — | `attempts/2026/12/29/attempt-b911e3b9-b3fc-4259-886b-55ff61143fba` |
| `d19d1dc7-8439-4556-ba3e-a25e970f9c22` | B2 | 2026-12-29T13:16:52.355684+03:30 | rejected | `timeout` | 5 | 5 | 0 | — | `attempts/2026/12/29/attempt-d19d1dc7-8439-4556-ba3e-a25e970f9c22` |
| `e79a3742-35ef-44f3-8fdc-ba726517002d` | C1 | 2026-12-29T13:20:54.419771+03:30 | rejected | `passage_repair_no_progress` | 3 | 3 | 0 | — | `attempts/2026/12/29/attempt-e79a3742-35ef-44f3-8fdc-ba726517002d` |
| `e1d822f8-1cc9-486a-8dc7-0029fc6e0df5` | C1 | 2026-12-29T13:21:52.588896+03:30 | rejected | `passage_length` | 3 | 3 | 0 | `e79a3742…` / 1 | `attempts/2026/12/29/attempt-e1d822f8-1cc9-486a-8dc7-0029fc6e0df5` |
| `990298cb-f0fe-4cf1-9b07-9860be50ef84` | B2 | 2026-12-29T13:27:00.783639+03:30 | rejected | `passage_length` | 3 | 3 | 0 | — | `attempts/2026/12/29/attempt-990298cb-f0fe-4cf1-9b07-9860be50ef84` |
| `55aa5b76-bfd6-45ef-9025-166d924eefc7` | C1 | 2026-12-29T13:28:08.674904+03:30 | rejected | `schema_validation` | 3 | 3 | 0 | — | `attempts/2026/12/29/attempt-55aa5b76-bfd6-45ef-9025-166d924eefc7` |

## Appendix C2 — Attempt-log manifest — preliminary campaign (`gapgpt-e2e-20261229`)

| Attempt ID | BP | Created (local) | Status | Final reason | Ops | Requests | Recoveries | Parent / retry | Artifact directory |
|---|---|---|---|---|---:|---:|---:|---|---|
| `c1208687-9be1-40dd-ad8a-5564892bd72c` | B2 | 2026-12-29T13:04:17.955929+03:30 | rejected | `timeout` | 2 | 2 | 0 | — | `attempts/2026/12/29/attempt-c1208687-9be1-40dd-ad8a-5564892bd72c` |
| `66cf10bc-c5f2-41ad-aa83-60bc9117c489` | B2 | 2026-12-29T13:05:36.559732+03:30 | rejected | `campaign_retry_limit` | 2 | 1 | 0 | — | `attempts/2026/12/29/attempt-66cf10bc-c5f2-41ad-aa83-60bc9117c489` |
| `b0fa460c-9d75-460a-b9db-162e3f74647d` | B2 | 2026-12-29T13:09:24.967987+03:30 | rejected | `timeout` | 2 | 2 | 0 | — | `attempts/2026/12/29/attempt-b0fa460c-9d75-460a-b9db-162e3f74647d` |
| `4471d703-5b4b-4c12-9dc2-11cd20de65a2` | C1 | 2026-12-29T13:10:44.754852+03:30 | rejected | `passage_length` | 3 | 3 | 0 | — | `attempts/2026/12/29/attempt-4471d703-5b4b-4c12-9dc2-11cd20de65a2` |
| `481f4eb1-4415-4698-94e5-9f8bd2614dba` | C1 | 2026-12-29T13:11:28.236734+03:30 | rejected | `timeout` | 2 | 2 | 0 | `4471d703…` / 1 | `attempts/2026/12/29/attempt-481f4eb1-4415-4698-94e5-9f8bd2614dba` |

