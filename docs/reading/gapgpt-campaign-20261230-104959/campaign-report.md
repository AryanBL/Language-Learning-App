# GapGPT Reading v2.6.0 Live Campaign Report — B2 and C1

## Outcome

- **Campaign ID:** `48eeb0f3-9a67-4ea2-b786-2f6484ad2fee`
- **Status:** `failed`
- **Approved sessions:** **0 / 2**
- **Bank approval completed:** `false`
- **Final result:** Both sessions ended at `question_feasibility` with `no_feasible_allocation` (`outcome: blocking_structural_defect`). Neither session reached question generation, distractor validation, independent blind question review, or final backend approval.
- **Live run only:** production `diagnostic.main()` invoked with `--live --campaign`; no offline tests and no fallback providers.
- **Repository state during run:** branch `reading-skill-revise`, commit `d5a2abee2b6a77e81ac5a7278b13d83a62cf9083`, clean working tree.
- **Run window:** `2026-12-30 10:50:11 +0330` to `2026-12-30 10:54:55 +0330` (`07:20:11Z` to `07:24:55Z`), B2 and C1 concurrent.
- **Exit code:** `1` from the campaign runner because neither session was approved; all HTTP exchanges themselves returned HTTP 200.

This is a **failed final campaign**, not a partial approval. All findings below are intermediate-stage results.

## Configuration Verified

- Provider: `gapgpt`, model `deepseek-v4.1-flash`, base URL `https://api.gapgpt.ir/v1` loaded in memory from root `key.txt`; credentials are not included in this report.
- Adapter: `deepseek`; transport `chat_completions`; output mode `json_object`; thinking disabled.
- Skill version: `2.6.0`
- Skill runtime hash: `78d12f61ee7adb0cefc6899f65a5a023bf00625c5098ba470c777be8cf9d2c48`
- B2 blueprint hash: `cd069751861f0a2bf3001b61001ebb57b2101f11a1838e38a395cc8568f5f083`
- C1 blueprint hash: `15f2a12aec56f4b767473a96893b64324023ad9900d6e944fef1f2eb5c4ddd37`
- Competency contract `1.0.0` hash: `3b773a853b459173d7542231a6da0bec57d3bec4e01b14f6089a29b5a46439e1`
- `generate.md`: `5718591d65cfa2d1e905590530b32a9ca6f8486777cdf184810d7ebccff8b435`
- `review.md`: `b3aa4de419747b1b532231591f6230ac2874e2c16fd0d0a2856d025d1746ab50`
- `refine.md`: `e5f75ff4404481b324a31e1ed1a2b55cf3ea98a920f918321294906d04575a64`
- `VERSION`: `6693435eadb673dda297a0652d241e293e361200bc40db949cf2501d18dd01ee`
- `difficulty.md`: `85bf2fbbad9f0b296e1e73dd6ff98b92b01e567c24e6d755d7399e6ec5a8b7ac`
- `levels.yaml`: `5fdcb476ece8323c2d9aacef78d3c08b261750c2f6339678a2b37e5e45d42f8a`
- `families.yaml`: `9d2e4d3236cea88844d6d2e22d3d42081af1b981778617aa2fcfc7d7afc2c612`
- English guidelines: `b942c6ce6eb1c8daa9b7a39a511b345797aad25bd8d7571d15db7b2a1c8bc826`
- Routing policy `reading-routing-7`; scoring policy `reading-objective-7`.
- Process-level retry limits were capped at 2 retries (3 attempts) per operation; passage/suitability/discovery/review attempts=3, length repairs=2, transport retries=2, question refinements=2. Default global request budget remained `10` per module with a `900s` module deadline. No application code or provider configuration was modified.

## Stage Matrix

| Stage | B2 | C1 |
|---|---|---|
| Passage draft | Passed | Passed |
| Passage length / format validation | Passed (904 words, 9 paragraphs) | Passed (907 words, 9 paragraphs) |
| Advisory passage suitability | Passed after one schema correction; all 9 competencies retained, 0 unknown | Passed after one targeted schema correction; all 9 competencies retained, 0 unknown |
| Opportunity discovery | Passed (initial 25 raw, 20 valid; semantic revision 14 raw, 10 valid) | Passed (initial 23 raw, 12 valid; semantic revision 15 raw, 8 valid) |
| Independent opportunity review | Passed (initial 20 verdicts; revised 10 verdicts) | Passed (initial 12 verdicts; revised 8 verdicts) |
| Semantic opportunity revision | Performed; 14 targets, 10 valid replacements | Performed; 15 targets, 8 valid replacements |
| Deterministic allocation | **Failed — `no_feasible_allocation`** | **Failed — `no_feasible_allocation`** |
| Question generation | **Not reached (0 calls)** | **Not reached (0 calls)** |
| Distractor validation | **Not reached** | **Not reached** |
| Independent blind question review | **Not reached** | **Not reached** |
| Final backend bank approval | **Not reached** | **Not reached** |

## B2 Session

- Session: `ed2bd0d5-b92f-446f-8116-81a622a38608`
- Candidate: `4943ef73-d043-4525-8c3f-a608c60ee279`
- Attempt: `16a4cff6-8dc9-4740-b38a-5f4ca1bd073b`
- Started `2026-12-30 10:50:12 +0330`; finished `10:54:54 +0330` (282.3s).
- Topic: formal correspondence about technology in daily life.
- Passage: **“A Letter from the Facilities Office to All Staff on the New Scheduling System”** — 904 words, 9 paragraphs (paragraph word counts 70, 97, 119, 106, 117, 106, 106, 90, 93), within the 600–950 word and 7–11 paragraph ranges.

### Suitability

- First suitability response failed schema validation: two unexpected keys and all nine requested competency records missing (11 defects); no usable records were retained from that response.
- One schema-corrective retry returned valid records for R01–R09. Disposition: `complete discovery guided`, retained all 9, unknown none.
- All nine findings were rated `strong`. Viable-family counts were: R01=1, R02=4, R03=4, R04=2, R05=2, R06=2, R07=3, R08=6, R09=1. Suitability is advisory in v2.6.0 and did not block this session.

### Opportunity Discovery, Review, Revision, and Rejections

1. **Initial discovery:** 25 raw proposals, 20 valid, 5 rejected at discovery validation: `invalid_task_package` ×4, `candidate_limit` ×1.
2. **Independent opportunity review (initial):** 20 verdicts — 17 `strong`, 3 `adequate`; no review rejections. One conflict was recorded as `duplicate_concept` between `r01-main-message` and `r01-overall-stance`.
3. **Initial qualification:** 11 approved, 9 discarded: `unsupported_opportunity` ×5 and `invalid_extractive_span` ×4.
4. **Semantic revision:** 14 revision targets (the 9 discarded plus 5 discovery-rejected proposals); 14 replacement proposals returned, 10 valid, 4 rejected as `invalid_task_package`. One revised proposal (`revision-1`) was accepted after a recorded `candidate_limit` repair.
5. **Independent opportunity review (revision):** 10 verdicts — 8 `strong`, 2 `adequate`; no review rejections. One `duplicate_reasoning` conflict was recorded between `revision-9` and `revision-12`.
6. **Final qualification:** 12 approved total (11 retained + `revision-1`), 9 revised replacements discarded: `invalid_reference_positions` ×5 and `invalid_extractive_span` ×4.

Approved opportunity pool (12):

| ID | Competency | Difficulty | Family |
|---|---|---|---|
| `r02-booking-window` | R02 | A2 | SENTENCE_COMPLETION |
| `r03-trade-sense` | R03 | C1 | VOCABULARY_IN_CONTEXT |
| `r03-verdict-sense` | R03 | C1 | VOCABULARY_IN_CONTEXT |
| `r03-advertise-sense` | R03 | B2 | VOCABULARY_IN_CONTEXT |
| `r03-snap-up` | R03 | B2 | VOCABULARY_IN_CONTEXT |
| `r01-main-message` | R01 | B1 | MULTIPLE_CHOICE |
| `r01-overall-stance` | R01 | C1 | MULTIPLE_CHOICE |
| `r04-incomplete-records` | R04 | B2 | MULTIPLE_CHOICE |
| `r04-avoiding-negotiation` | R04 | B2 | MULTIPLE_CHOICE |
| `r04-residual-visibility` | R04 | C1 | MULTIPLE_CHOICE |
| `r09-fairness-versus-privacy` | R09 | C2 | MULTIPLE_CHOICE |
| `revision-1` | R09 | C2 | MULTIPLE_CHOICE |

Pool distributions:

- Competencies: R01=2, R02=1, R03=4, R04=3, R09=2.
- Difficulties: A2=1, B1=1, B2=4, C1=4, C2=2.
- Families: MULTIPLE_CHOICE=7, VOCABULARY_IN_CONTEXT=4, SENTENCE_COMPLETION=1.

### Allocation Feasibility Failure (B2)

- Recorded reason: `no_feasible_allocation`; `partial_search_exhausted=false`, `allocation_search_exhausted=false`.
- Selectable subset: 7 of 12 approved opportunities (`r01-main-message`, `r02-booking-window`, `r03-advertise-sense`, `r03-snap-up`, `r03-trade-sense`, `r09-fairness-versus-privacy`, `revision-1`).
- Allocated/selectable distributions: R01=1, R02=1, R03=3, R09=2; A2=1, B1=1, B2=2, C1=1, C2=2; MULTIPLE_CHOICE=3, VOCABULARY_IN_CONTEXT=3, SENTENCE_COMPLETION=1.
- Gaps against B2 quota (10 questions, A2=3/B1=2/B2=2/C1=1/C2=2, ≥6 competencies, ≥3 families):
  - `question_shortfall=3` (7/10).
  - Difficulty gaps: A2 missing 2, B1 missing 1; B2/C1/C2 met.
  - Competency coverage: 4 competencies (R01, R02, R03, R09), `distinct_competency_shortfall=2`; R04 and R05/R06/R07/R08 not covered.
  - Family minimum met (`minimum_family_shortfall=0`); `extractive_shortfall=0`.
- Five approved opportunities were blocked by selection constraints/family caps (`r01-overall-stance`, `r03-verdict-sense`, `r04-avoiding-negotiation`, `r04-incomplete-records`, `r04-residual-visibility`), leaving no compatible way to satisfy all difficulty and competency requirements.
- Recovery skip records: supplemental discovery skipped with reason `stage_attempts_or_provider_budget`; passage paragraph repair skipped with `no_supported_paragraph_targets`.

## C1 Session

- Session: `0e981c02-2827-4735-b13f-edb5bc760525`
- Candidate: `23542942-c005-4e50-b03c-82ec8754fb06`
- Attempt: `cb51e548-01ce-440f-adcf-d438942ded62`
- Started `2026-12-30 10:50:12 +0330`; finished `10:54:41 +0330` (269.8s).
- Topic: formal correspondence about work and social change.
- Passage: **“The Evening Shift Learns to Speak”** — 907 words, 9 paragraphs (paragraph word counts 77, 95, 95, 106, 112, 96, 98, 113, 115), within the 600–950 word and 7–11 paragraph ranges.

### Suitability

- First suitability response had 8 valid competency records and one schema defect: `incompatible_suitability_family` for R05, because it proposed `MATCHING_HEADINGS` outside the allowed `MULTIPLE_CHOICE`/`MATCHING_SENTENCE_ENDINGS` set. The other 8 records were retained.
- One targeted repair for R05 returned a valid record. Disposition: `complete discovery guided`, retained all 9, unknown none.
- Findings: 7 `strong` (R02, R04, R05, R06, R07, R08, R09) and 2 `moderate` (R01, R03). Viable-family counts were: R01=1, R02=5, R03=4, R04=3, R05=2, R06=2, R07=4, R08=6, R09=1. Suitability did not block this session.

### Opportunity Discovery, Review, Revision, and Rejections

1. **Initial discovery:** 23 raw proposals, 12 valid, 11 rejected at discovery validation: `invalid_task_package` ×7, `incompatible_task` ×3, `insufficient_distributed_evidence` ×1.
2. **Independent opportunity review (initial):** 12 verdicts, all `strong`; no review rejections. One overlap note was recorded for `c1-blockage-target`/`f1-complaint-absorb` with no decisive overlap.
3. **Initial qualification:** 8 approved, 4 discarded, all `invalid_extractive_span`.
4. **Semantic revision:** 15 revision targets (the 4 discarded plus 11 discovery-rejected proposals); 15 replacement proposals returned, 8 valid, 7 rejected as `invalid_task_package` ×6 and `incompatible_task` ×1. Two revised proposals were accepted after targeted repairs: `revision-5` (`invalid_task_package`) and `revision-6` (`insufficient_distributed_evidence`).
5. **Independent opportunity review (revision):** 8 verdicts — 6 `strong`, 2 rejected: `revision-7` (`unsupported_opportunity`) and `revision-13` (`opportunity_difficulty_mismatch`). One `duplicate_reasoning` conflict was recorded between `revision-6` and `revision-7`.
6. **Final qualification:** 10 approved total (8 retained + `revision-5` + `revision-6`), 6 revised replacements discarded: `invalid_extractive_span` ×4, `unsupported_opportunity` ×1, `opportunity_difficulty_mismatch` ×1.

Approved opportunity pool (10):

| ID | Competency | Difficulty | Family |
|---|---|---|---|
| `a2-thu-quiet` | R02 | A2 | SENTENCE_COMPLETION |
| `c1-blockage-target` | R03 | C1 | VOCABULARY_IN_CONTEXT |
| `d1-modest-claim` | R08 | B2 | MULTIPLE_CHOICE |
| `e1-two-readings` | R07 | C1 | MULTIPLE_CHOICE |
| `i1-durable-bureau` | R03 | C2 | VOCABULARY_IN_CONTEXT |
| `c6-route-record` | R01 | B2 | MULTIPLE_CHOICE |
| `a3-ninth-attendee` | R02 | A2 | SHORT_ANSWER |
| `h1-attitude-dependence` | R04 | C1 | MULTIPLE_CHOICE |
| `revision-5` | R04 | C1 | MULTIPLE_CHOICE |
| `revision-6` | R09 | C2 | MULTIPLE_CHOICE |

Pool distributions:

- Competencies: R01=1, R02=2, R03=2, R04=2, R07=1, R08=1, R09=1.
- Difficulties: A2=2, B1=0, B2=2, C1=4, C2=2.
- Families: MULTIPLE_CHOICE=6, VOCABULARY_IN_CONTEXT=2, SENTENCE_COMPLETION=1, SHORT_ANSWER=1.

### Allocation Feasibility Failure (C1)

- Recorded reason: `no_feasible_allocation`; `partial_search_exhausted=false`, `allocation_search_exhausted=false`.
- Selectable subset: 7 of 10 approved opportunities (`a2-thu-quiet`, `a3-ninth-attendee`, `c1-blockage-target`, `c6-route-record`, `d1-modest-claim`, `e1-two-readings`, `i1-durable-bureau`).
- Allocated/selectable distributions: R01=1, R02=2, R03=2, R07=1, R08=1; A2=2, B1=0, B2=2, C1=2, C2=1; MULTIPLE_CHOICE=3, VOCABULARY_IN_CONTEXT=2, SENTENCE_COMPLETION=1, SHORT_ANSWER=1.
- Gaps against C1 quota (10 questions, A2=2/B1=2/B2=2/C1=2/C2=2, ≥6 competencies, ≥3 families):
  - `question_shortfall=3` (7/10).
  - Difficulty gaps: B1 missing 2, C2 missing 1; A2/B2/C1 met.
  - Competency coverage: 5 competencies (R01, R02, R03, R07, R08), `distinct_competency_shortfall=1`; R04/R05/R06/R09 not covered.
  - Family minimum met (`minimum_family_shortfall=0`); `extractive_shortfall=0`.
- Three approved opportunities were blocked by family caps (`h1-attitude-dependence`, `revision-5`, `revision-6`), leaving no compatible way to satisfy all difficulty and competency requirements.
- Recovery skip records: supplemental discovery skipped with reason `stage_attempts_or_provider_budget`; passage paragraph repair skipped with `no_supported_paragraph_targets`.

## API, Token, Retry, and Cost Accounting

All 14 requests used provider `gapgpt`, model `deepseek-v4.1-flash`, returned HTTP 200, `finish_reason=stop`, `actual_model=deepseek-v4.1-flash`, with zero reasoning tokens and zero transport/provider failures. `json_object` output mode and thinking disabled were respected. Credentials were never written to logs or this report.

### Session totals

| Session | Requests / responses | Input tokens | Output tokens | Total tokens | Cached input | Uncached input | Provider-reported cost (USD) | Campaign estimated cost (USD) | Validation failures |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| B2 | 7 / 7 | 57,723 | 13,492 | 71,215 | 5,504 | 52,219 | 0.01601000 | 0.01675365 | 1 |
| C1 | 7 / 7 | 61,849 | 13,961 | 75,810 | 2,048 | 59,801 | 0.01737800 | 0.01765395 | 1 |
| **Total** | **14 / 14** | **119,572** | **27,453** | **147,025** | **7,552** | **112,020** | **0.03338800** | **0.03440760** | **2** |

Campaign accounting reports the flat-rate USD estimate (`estimated_cost`), which is slightly higher than the provider's `usage.cost` because cached-input pricing differs in the two calculations. Both figures are shown above; no other billing source is included.

### Per-call usage

B2:

| Call | Input | Output | Total | Cached | Provider cost (USD) | Latency (ms) |
|---|---:|---:|---:|---:|---:|---:|
| Passage | 2,577 | 1,127 | 3,704 | 0 | 0.001062 | 18,158 |
| Suitability initial | 3,581 | 134 | 3,715 | 0 | 0.000618 | 4,351 |
| Suitability repair | 7,615 | 2,850 | 10,465 | 3,456 | 0.002386 | 31,807 |
| Discovery initial | 7,347 | 3,474 | 10,821 | 0 | 0.003186 | 26,757 |
| Opportunity review initial | 6,562 | 2,524 | 9,086 | 0 | 0.002498 | 18,478 |
| Discovery semantic revision | 23,342 | 1,894 | 25,236 | 0 | 0.004638 | 19,575 |
| Opportunity review revision | 6,699 | 1,489 | 8,188 | 2,048 | 0.001622 | 12,190 |

C1:

| Call | Input | Output | Total | Cached | Provider cost (USD) | Latency (ms) |
|---|---:|---:|---:|---:|---:|---:|
| Passage | 2,664 | 1,242 | 3,906 | 0 | 0.001144 | 16,578 |
| Suitability initial | 3,810 | 3,081 | 6,891 | 0 | 0.002420 | 35,613 |
| Suitability repair | 11,276 | 635 | 11,911 | 0 | 0.002072 | 9,828 |
| Discovery initial | 8,100 | 4,044 | 12,144 | 0 | 0.003642 | 38,208 |
| Opportunity review initial | 5,795 | 1,161 | 6,956 | 0 | 0.001566 | 8,957 |
| Discovery semantic revision | 23,814 | 2,629 | 26,443 | 0 | 0.005150 | 24,111 |
| Opportunity review revision | 6,390 | 1,169 | 7,559 | 2,048 | 0.001384 | 10,976 |

### Retry and recovery counters

Both sessions recorded:

- `candidate_attempts=1`, `candidate_retries=0`
- `passage_draft_repairs=0`, `passage_length_repairs=0`, `passage_opportunity_repairs=0`
- `suitability_schema_corrections=1`
- `opportunity_retries=2`
- `opportunity_schema_corrections=0`, `opportunity_review_schema_corrections=0`
- `opportunity_semantic_revisions=2`
- `transport_retries=0`, `provider_response_retries=0`, `wire_compatibility_retries=0`
- `question_generation_repairs=0`, `question_refinements=0`, `independent_review_repairs=0`

Each session used 7 of the 10-request global budget. No operation exceeded 2 attempts, within the configured limit of 3 attempts (2 retries). No HTTP/transport retries were required. The only validation failures were the first suitability responses (one malformed schema in B2; one incompatible family in C1), both corrected within one targeted retry.

## Recovery Summary

- **Advisory suitability partial recovery:** B2 recovered from a completely schema-incompatible first response via one retry. C1 retained 8 valid records and repaired only R05 via one targeted retry. Both ended with all 9 competencies retained and no unknown competencies.
- **Opportunity semantic revision:** Both sessions had one semantic revision round after the first review/qualification cycle. B2 revised 14 targets, yielding 10 valid replacements and 1 accepted revised opportunity. C1 revised 15 targets, yielding 8 valid replacements and 2 accepted revised opportunities. Each session then ran a second independent opportunity review and a second allocation-feasibility check.
- **Supplemental discovery:** Not run in either session; recorded skip reason `stage_attempts_or_provider_budget`.
- **Passage repair:** Not run; recorded skip reason `no_supported_paragraph_targets` (passages already satisfied length/format requirements).
- **Question-stage recovery:** Not applicable; question generation was never reached.

## Exact Log and Report Locations

- Full campaign artifacts and immutable logs:
  - `artifacts/reading-live-v260/live-20261230-104959-gapgpt-v260/`
  - Campaign summary: `artifacts/reading-live-v260/live-20261230-104959-gapgpt-v260/recording/campaign.json`
  - B2 trace: `artifacts/reading-live-v260/live-20261230-104959-gapgpt-v260/recording/b2-ed2bd0d5-b92f-446f-8116-81a622a38608/trace.json`
  - C1 trace: `artifacts/reading-live-v260/live-20261230-104959-gapgpt-v260/recording/c1-0e981c02-2827-4735-b13f-edb5bc760525/trace.json`
  - B2 attempt journal (72 events): `artifacts/reading-live-v260/live-20261230-104959-gapgpt-v260/recording/attempts/2026/12/30/attempt-16a4cff6-8dc9-4740-b38a-5f4ca1bd073b/`
  - C1 attempt journal: `artifacts/reading-live-v260/live-20261230-104959-gapgpt-v260/recording/attempts/2026/12/30/attempt-cb51e548-01ce-440f-adcf-d438942ded62/`
  - Diagnostic logs: `artifacts/reading-live-v260/live-20261230-104959-gapgpt-v260/recording/diagnostic-logs/reading/calls.jsonl`, `.../performance.jsonl`, `.../errors.jsonl`
  - Launcher output: `artifacts/reading-live-v260/live-20261230-104959-gapgpt-v260/campaign.stdout.log` and `campaign.stderr.log`
  - Process-local launcher: `artifacts/reading-live-v260/live-20261230-104959-gapgpt-v260/run_gapgpt_campaign.py`
- Preserved/sanitized report bundle:
  - This report: `docs/reading/gapgpt-campaign-20261230-104959/campaign-report.md`
  - Campaign summary copy: `docs/reading/gapgpt-campaign-20261230-104959/campaign.json`
  - Reconstructed candidate passages: `docs/reading/gapgpt-campaign-20261230-104959/candidate-passages.json`
  - SHA-256 manifest of all 165 recording files: `docs/reading/gapgpt-campaign-20261230-104959/attempt-logs-manifest.json`
- Prior campaign report preserved untouched: `docs/reading/gapgpt-campaign-20261230-090203/campaign-report.md`.

## Bottom Line

The v2.6.0 live B2 and C1 pipeline produced valid 9-paragraph passages in the required length range and retained all nine competencies through advisory suitability and opportunity review. Both sessions failed **before question generation** at deterministic allocation feasibility because the reviewed opportunity pools could not supply the required 10-question quota: B2 lacked A2/B1 capacity and two competencies; C1 lacked B1/C2 capacity and one competency. No questions were generated, no blind question review occurred, and **0 of 2 sessions received final backend bank approval**.
