# Reading v2.6.0 GapGPT B2/C1 Live Campaign — 2026-12-30 (09:02–09:04 +0330)

- **Branch:** `reading-skill-revise` (matches `origin/reading-skill-revise`)
- **Tested commit:** `54e436b80337b181b35e35ee7296ecad9a37f490` (working tree clean)
- **Mode:** production `--live --campaign` with independent, concurrent B2 and C1 sessions
- **Provider / route:** GapGPT, `https://api.gapgpt.ir/v1`, adapter `deepseek`, model `deepseek-v4.1-flash`, `json_object`, thinking disabled
- **Credentials:** loaded in memory from root `key.txt`; no repository, provider-configuration, `.env`, or `key.txt` file was modified
- **Campaign ID:** `aa898713-f23d-49b7-b927-31505bc8b5c4`
- **Database:** disposable local PostgreSQL 16.8 schema at `127.0.0.1:65432`; temporary container removed after the run
- **Artifact directory:** `artifacts/reading-live-v260/live-20261230-gapgpt-campaign-090203/`
- **Sanitized record:** `docs/reading/gapgpt-campaign-20261230-090203/`

## Verdict

**FAILED — 0 of 2 sessions approved; final backend assessment approval was not completed.**

Both sessions generated valid 600–950-word passages that passed passage length and paragraph checks. Both then failed `passage_suitability` contract validation twice (one retry per session) and were rejected as `blocking_contract_defect` with reason `schema_validation`. The failures were provider schema defects, not transport, timeout, or rate-limit failures.

Because suitability never passed, opportunity discovery and validation, independent opportunity review, targeted schema repair of opportunities, difficulty reclassification, semantic revision, supplemental discovery, allocation, passage revision/regeneration, question generation, distractor validation, independent blind review, and final bank approval were **not reached**.

## Versions and SHA-256 hashes

| Artifact | Version | SHA-256 |
| --- | --- | --- |
| Reading skill runtime (`versions/2.6.0/SKILL.md`, `SKILL.md`) | `2.6.0` | `37452d7752bc8cad1b15ff2ef2c19705fe2c73841e1ce65c2b5fa38070ee8461` |
| `VERSION`, `versions/2.6.0/VERSION` | `2.6.0` | `6693435eadb673dda297a0652d241e293e361200bc40db949cf2501d18dd01ee` |
| B2 blueprint (`blueprints/B2.yaml`) | `2.6.0` | `cd069751861f0a2bf3001b61001ebb57b2101f11a1838e38a395cc8568f5f083` |
| C1 blueprint (`blueprints/C1.yaml`) | `2.6.0` | `15f2a12aec56f4b767473a96893b64324023ad9900d6e944fef1f2eb5c4ddd37` |
| Competencies contract (`references/competencies.yaml`) | `1.0.0` | `3b773a853b459173d7542231a6da0bec57d3bec4e01b14f6089a29b5a46439e1` |
| `versions/2.6.0/generate.md` | `2.6.0` | `ed5e59becc5cfd858689a92ca863809420d517234bbe2acefd33d91a7c9944df` |
| `versions/2.6.0/review.md` | `2.6.0` | `dd1e78f8e1622fb51a38a4f9950787fb4282dcdea68bbfe6e264eea13738d048` |
| `versions/2.6.0/refine.md` | `2.6.0` | `e5f75ff4404481b324a31e1ed1a2b55cf3ea98a920f918321294906d04575a64` |
| `versions/2.6.0/families.yaml` | `2.6.0` | `9d2e4d3236cea88844d6d2e22d3d42081af1b981778617aa2fcfc7d7afc2c612` |
| `versions/2.6.0/levels.yaml` | `2.6.0` | `5fdcb476ece8323c2d9aacef78d3c08b261750c2f6339678a2b37e5e45d42f8a` |
| `versions/2.6.0/difficulty.md` | `2.6.0` | `85bf2fbbad9f0b296e1e73dd6ff98b92b01e567c24e6d755d7399e6ec5a8b7ac` |

The live configuration snapshot (`snapshot_version` 6) carried the same skill, blueprint, competency, and source-manifest hashes. The loaded blueprints specify 600–950 words inclusive (target 750), 7–11 paragraphs, 10 scoring units, at least 6 competencies, at least 3 families, and no A1 difficulty quota.

## B2 results

- **Session:** `87e87d1b-0499-4e1c-89c5-2c9c02064383`
- **Module/candidate:** `f93e96d3-b7bf-47b3-9291-2507a6e45fdf`
- **Attempt log:** `72e76119-314e-4f72-8073-e525788a032f`
- **Passage:** “The Quiet Revolution in Your Pocket” — 609 words, 9 paragraphs (`[67, 67, 67, 83, 67, 61, 71, 63, 63]`), `feature_article`, topic `technology in daily life`
- **Passage validation:** passed 600–950-word policy, 7–11 paragraph policy, and schema gates (`passage_draft=passed`, `passage_length_check=passed`)
- **Outcome:** `blocking_contract_defect`, reason `schema_validation`; first failing stage `passage_suitability`; final backend approval false

### Subject suitability

- **Attempt 1:** all nine competencies were marked worthwhile (7 `strong`: R02, R06, R01, R04, R08, R07, R09; 2 `moderate`: R03, R05). Projected viable families: `MATCHING_SENTENCE_ENDINGS`, `MULTIPLE_CHOICE`, `REFERENCE_IDENTIFICATION`, `SENTENCE_COMPLETION`, `SHORT_ANSWER`, `TRUE_FALSE_NOT_GIVEN`, `VOCABULARY_IN_CONTEXT`, `YES_NO_NOT_GIVEN` (8 families).
- **Rejection 1:** `schema_validation` on competency R02 — `paragraph_refs` cited `[a, c, d, f, h, i]`, but `sentence_ids` `[a2, a3, c3, d4, f3, i3]` did not include any sentence from paragraph `h`.
- **Retry:** one `opportunity_retries` retry was made to `passage_suitability`.
- **Attempt 2:** all nine competencies were again worthwhile (7 `strong`, 2 `moderate`; same projected 8 families).
- **Rejection 2:** same R02 inconsistency (`h` cited in `paragraph_refs` with no sentence from `h` in `sentence_ids`). `retrying_stage` was false because the configured passage-attempt bound was exhausted.
- **Discovery / approval:** 0 opportunities discovered, 0 validated, 0 independently reviewed, 0 repaired, 0 approved, 0 rejected, 0 allocated.

### Difficulty and families

- **Required blueprint difficulty quota:** A2 3, B1 2, B2 2, C1 1, C2 2, A1 0.
- **Actual difficulty distribution:** 0 scored questions; no allocation or question generation occurred.
- **Question-family coverage:** 0 families in final questions. Suitability projected 8 families, but no opportunity or question was validated.

## C1 results

- **Session:** `039d8570-2d86-4f22-bd56-a305c640e2d7`
- **Module/candidate:** `5831aae1-2882-44ca-9869-332b5e87c0d4`
- **Attempt log:** `f6be267c-c8f4-4d35-b82b-85865321a153`
- **Passage:** “Work, Change, and the Limits of Choice” — 827 words, 9 paragraphs (`[104, 96, 92, 103, 87, 93, 92, 76, 84]`), `analytical_essay`, topic `work and social change`
- **Passage validation:** passed 600–950-word policy, 7–11 paragraph policy, and schema gates (`passage_draft=passed`, `passage_length_check=passed`)
- **Outcome:** `blocking_contract_defect`, reason `schema_validation`; first failing stage `draft_schema`; final backend approval false

### Subject suitability

- **Attempt 1:** all nine competencies were marked worthwhile (8 `strong`; 1 `moderate`: R03). Projected viable families: `MATCHING_FEATURES`, `MATCHING_SENTENCE_ENDINGS`, `MULTIPLE_CHOICE`, `REFERENCE_IDENTIFICATION`, `SENTENCE_COMPLETION`, `SHORT_ANSWER`, `TRUE_FALSE_NOT_GIVEN`, `VOCABULARY_IN_CONTEXT`, `YES_NO_NOT_GIVEN` (9 families).
- **Rejection 1:** `schema_validation` on `competencies[7].sentence_ids` (R08) — list too long (13 entries, maximum 12).
- **Retry:** one `opportunity_retries` retry was made to `passage_suitability`.
- **Attempt 2:** all nine competencies were again worthwhile (7 `strong`; 2 `moderate`: R03 and R06; same projected 9 families).
- **Rejection 2:** `schema_validation` on `competencies[7].potential_concepts` (R08) — list too long (7 entries, maximum 6). `retrying_stage` was false because the configured passage-attempt bound was exhausted.
- **Discovery / approval:** 0 opportunities discovered, 0 validated, 0 independently reviewed, 0 repaired, 0 approved, 0 rejected, 0 allocated.

### Difficulty and families

- **Required blueprint difficulty quota:** A2 2, B1 2, B2 2, C1 2, C2 2, A1 0.
- **Actual difficulty distribution:** 0 scored questions; no allocation or question generation occurred.
- **Question-family coverage:** 0 families in final questions. Suitability projected 9 families, but no opportunity or question was validated.

## Recovery operations performed or skipped

| Operation | B2 | C1 | Reason |
| --- | --- | --- | --- |
| Passage length repair | skipped | skipped | Passage passed length check on first draft (609 and 827 words; both within 600–950). |
| Suitability contract retry | performed once | performed once | First suitability response failed `schema_validation` with recoverability `retry_response`; second response also failed and the configured passage-attempt limit (`READING_PASSAGE_ATTEMPTS=2`) prevented another retry. |
| Candidate retry / regeneration | skipped | skipped | Session terminated as `blocking_contract_defect`; `candidate_attempts=1`, `candidate_retries=0`. |
| Opportunity discovery and individual validation | not reached | not reached | Suitability contract never passed. |
| Independent opportunity review | not reached | not reached | No validated opportunities. |
| Targeted schema repair / difficulty reclassification / semantic revision | not reached | not reached | Session stopped before discovery. |
| Allocation-driven supplemental discovery | not reached | not reached | No allocation attempt or gaps. |
| Passage revision | not reached | not reached | No feasibility/allocation failure. |
| Question generation, distractor validation, reference resolution | not reached | not reached | No approved opportunities or allocation. |
| Independent blind question review | not reached | not reached | No authored module. |
| Final backend bank approval | not reached | not reached | Candidate rejected at suitability; `bank_approval_completed=false`. |

## Provider usage, retries, failures, cost

GapGPT only; no fallback provider or alternate model was contacted. All 6 HTTP requests returned HTTP 200 with actual model `deepseek-v4.1-flash`, `reasoning_tokens = 0`, and cached input tokens `0`. Estimated cost uses GapGPT `deepseek-v4.1-flash` rates: USD 0.15/M input and USD 0.60/M output.

| Level | Logical ops | Requests attempted | Responses received | Retries | Input tokens | Output tokens | Total tokens | Est. cost | Latency |
| --- | ---: | ---: | ---: | --- | ---: | ---: | ---: | ---: | ---: |
| B2 | 3 | 3 | 3 | 1 suitability retry (`opportunity_retries=1`); 0 transport | 9,283 | 5,236 | 14,519 | $0.00453405 | 51,014 ms |
| C1 | 3 | 3 | 3 | 1 suitability retry (`opportunity_retries=1`); 0 transport | 9,747 | 4,894 | 14,641 | $0.00439845 | 59,123 ms |
| **Total** | **6** | **6** | **6** | **2 suitability retries; 0 transport** | **19,030** | **10,130** | **29,160** | **$0.00893250** | **110,137 ms** |

- Request budgets: 3/10 per module used.
- Configured operation bounds: candidate attempts 3 (max 2 retries), passage attempts 2 (max 1 retry), question attempts 2, length repairs 2, transport retries 2, question refinements 2, independent review attempts 3. No bound was exceeded.
- Retry counters (each level): `candidate_attempts=1`, `candidate_retries=0`, `passage_draft_repairs=0`, `passage_length_repairs=0`, `passage_opportunity_repairs=0`, `opportunity_retries=1`, `transport_retries=0`, `provider_response_retries=0`, `wire_compatibility_retries=0`, `question_generation_repairs=0`, `question_refinements=0`, `independent_review_repairs=0`.
- Validation failures: 2 rejected responses per level (4 total); `provider_failure=false` for both sessions.
- Failures: 0 provider/transport failures; 2 blocking contract rejections (one per level).

## Complete logs and recordings

**Private campaign artifacts:** `artifacts/reading-live-v260/live-20261230-gapgpt-campaign-090203/`

- `recording/campaign.json` — full campaign summary, stage statuses, defects, recovery fields, resource accounting, and retry counters
- `recording/README.md` — auto-generated campaign summary
- `recording/b2-87e87d1b-0499-4e1c-89c5-2c9c02064383/trace.json` — complete B2 request/response trace and configuration snapshot
- `recording/c1-039d8570-2d86-4f22-bd56-a305c640e2d7/trace.json` — complete C1 request/response trace and configuration snapshot
- `recording/attempts/2026/12/30/attempt-72e76119-314e-4f72-8073-e525788a032f/` — B2 attempt journal: `README.md`, `timeline.md`, `attempt.json`, and 30 JSON events including passage, suitability responses, rejections, and final status
- `recording/attempts/2026/12/30/attempt-f6be267c-c8f4-4d35-b82b-85865321a153/` — C1 attempt journal: `README.md`, `timeline.md`, `attempt.json`, and 28 JSON events
- `recording/diagnostic-logs/reading/calls.jsonl` — 44 structured call/rejection records
- `recording/diagnostic-logs/performance.jsonl` and `recording/diagnostic-logs/errors.jsonl` — diagnostic performance/error logs
- `run_gapgpt_campaign.py` — process-local launcher (loads GapGPT credential/base URL/model from `key.txt` in memory)
- `campaign.stdout.log`, `campaign.stderr.log` — runner stdout/stderr (`stderr` empty)

**Sanitized documentation copy:** `docs/reading/gapgpt-campaign-20261230-090203/`

- `campaign-report.md` — this report
- `campaign.json` — sanitized campaign summary
- `candidate-passages.json` — full B2 and C1 generated passages
- `attempt-logs-manifest.json` — SHA-256 manifest of campaign recording files

Previous logs and recordings were left untouched. No application code, schema, prompt, blueprint, validation rule, provider configuration, `.env`, or `key.txt` was modified.
