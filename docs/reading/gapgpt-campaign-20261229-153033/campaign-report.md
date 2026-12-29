# Reading v2.6.0 GapGPT B2/C1 Live Campaign — 2026-12-29 (19:01–19:03 +0330)

- **Branch:** `reading-skill-revise`
- **Tested commit:** `a0a0265e417401a576ef6772cd8e24938d50aefc` (working tree clean)
- **Mode:** production `--live --campaign` with independent, concurrent B2 and C1 sessions
- **Provider / route:** GapGPT, `https://api.gapgpt.ir/v1`, adapter `deepseek`, model `deepseek-v4.1-flash`, `json_object`, thinking disabled
- **Credentials:** loaded in memory from root `key.txt`; no repository or provider configuration file was modified
- **Campaign ID:** `fcf85ecf-5855-4979-bd28-003ec50b68bc`
- **Artifact directory:** `artifacts/reading-live-v260/live-20261229-gapgpt-campaign-153033/`
- **Sanitized record:** `docs/reading/gapgpt-campaign-20261229-153033/`

## Verdict

**FAILED — 0 of 2 sessions approved; final backend bank approval was not completed.**

Both independent sessions produced valid 600–800-word passages and progressed through opportunity discovery and independent opportunity review, but both were rejected at `question_feasibility` with `no_feasible_allocation` (`blocking_structural_defect`). Only four opportunities per level survived backend validation/allocation prerequisites, which cannot supply the ten scoring units and required competency/difficulty quotas. Therefore allocation, question generation, distractor generation, reference resolution, final independent review, targeted repair, and backend bank approval were **not reached**.

No provider transport failure, rate-limit failure, or timeout occurred. All eight HTTP requests returned 200 with `deepseek-v4.1-flash`.

## Versions and SHA-256 hashes

| Artifact | Version | SHA-256 |
| --- | --- | --- |
| Reading skill runtime (`versions/2.6.0/SKILL.md`, `SKILL.md`) | `2.6.0` | `c855ec5ff37e4a0171c7d8cbaa4155e815e0f122f501e68478ad1ce1ce546647` |
| `VERSION`, `versions/2.6.0/VERSION` | `2.6.0` | `6693435eadb673dda297a0652d241e293e361200bc40db949cf2501d18dd01ee` |
| B2 blueprint | `2.6.0` | `3e0a14142083c657c52790e25c2fa1637793957d0ce30701f34228c0aff605ae` |
| C1 blueprint | `2.6.0` | `3d175bf372b3cd4a47745164bbbc897956a4c0e2343ed518bada608c80a404d9` |
| Competencies contract (`references/competencies.yaml`) | `1.0.0` | `3b773a853b459173d7542231a6da0bec57d3bec4e01b14f6089a29b5a46439e1` |
| `versions/2.6.0/generate.md` | `2.6.0` | `59efe01a36640ea7aa362d93eafa77fece862565210fc20a3249d8181ebcf4db` |
| `versions/2.6.0/review.md` | `2.6.0` | `409a3961dc0dad0be73d05867fb8bfcad63468f710b2f3968400813e172a1fee` |
| `versions/2.6.0/refine.md` | `2.6.0` | `e5f75ff4404481b324a31e1ed1a2b55cf3ea98a920f918321294906d04575a64` |
| `versions/2.6.0/families.yaml` | `2.6.0` | `1b7dfc7c98727004d61089bf60ea3f92730ee87d2521069a7e166176b4a75262` |
| `versions/2.6.0/levels.yaml` | `2.6.0` | `26c375f86c6c54aa3e54c84c8321958cba1041ecc1b5e1b457517a832323a483` |
| `versions/2.6.0/difficulty.md` | `2.6.0` | `0f917c79c9555ef23b18081290224c79ebc45d4746d3feb13297a5139e32006e` |

The recorded assessment configuration snapshot (`snapshot_version` 5) carries the same skill, blueprint, competency, and source-manifest hashes. Both blueprints declare 600–800 prose words inclusive (target 675), 7–9 paragraphs, and 10 scoring units per passage.

## B2 results

- **Session:** `746fa48a-7095-43c5-92eb-ba0ed3e36a4f`
- **Module/candidate:** `fadf0b93-fdc5-45dd-a1dc-5e9fd7469413`
- **Attempt log:** `9c5a1f1e-1296-4c55-9f3d-93e31373649b`
- **Passage:** “The Slow Vote at Cedar Hall” — 717 words, 8 paragraphs (`[82, 73, 96, 85, 87, 78, 95, 121]`), `reflective_narrative`, topic `community decisions`
- **Passage validation:** passed 600–800-word policy, paragraph count, and schema gates (`passage_draft=passed`, `passage_length_check=passed`); passage version `4b9f4ae83c4c62e4ca935f1f4cd8af2b6890647f51e14f6ad2cc1cc4401c4938`
- **Outcome:** `blocking_structural_defect`, reason `no_feasible_allocation`; final backend approval false

### Opportunities

- **Discovery attempt 1:** returned 12 opportunities but failed contract validation (`extra_forbidden` on `opportunities[0]`); one schema retry.
- **Discovery attempt 2 (accepted):** returned 10 opportunities; discovery validation retained 7 (`op1`–`op7`) and rejected 3 (`op8-c1-concession`, `op9-c2-speed`, `op10-c2-count`) as `invalid_opportunity_evidence` (“Cite valid paragraphs and required scope.”).
- **Independent opportunity review:** 7 verdicts, 0 conflicts, 0 passage-repair proposals; all 7 verdicts were non-rejected/strong or adequate, with distractors feasible for all 7.
- **Backend qualification:** 4 approved (`op4-a2-funding`, `op5-b1-delay`, `op6-b1-deed`, `op7-b2-arithmetic`); 3 further discarded as `invalid_extractive_span` (`op1-a1-roof`, `op2-a1-time`, `op3-a2-offer`).
- **Approved coverage:** `MULTIPLE_CHOICE` only; R02/A2, R04/B1, R05/B1, R08/B2. Required B2 competencies R04 and R08 are present, but only 4 opportunities exist for 10 units and required difficulty quotas (A1 2, A2 2, B1 2, B2 1, C1 1, C2 2) are unmet.
- **Allocated:** 0.

## C1 results

- **Session:** `2dbf1be8-c29f-4691-9ec9-ac7633988703`
- **Module/candidate:** `709ffc0c-48b4-4b6a-b3f5-bf6d6f6bef81`
- **Attempt log:** `ac305c42-e901-45e7-949f-15e5d3796a1c`
- **Passage:** “The Weight of the Unspoken” — 655 words, 8 paragraphs (`[80, 89, 82, 79, 79, 87, 68, 91]`), `literary_sketch`, topic `collective memory`
- **Passage validation:** passed 600–800-word policy, paragraph count, and schema gates (`passage_draft=passed`, `passage_length_check=passed`); passage version `5081163d42172840905443d6db496d1f77b3bd05f17623449adf40ae2d77439d`
- **Outcome:** `blocking_structural_defect`, reason `no_feasible_allocation`; final backend approval false

### Opportunities

- **Discovery attempt 1:** returned 16 opportunities but failed contract validation (`too_long` on `evidence_sentence_ids` for opportunities 9 and 10); one schema retry.
- **Discovery attempt 2 (accepted):** returned 12 opportunities; discovery validation retained 5 (`bell-a1-when`, `bell-a2-signal`, `bell-b2-example`, `bell-c1-honest`, `bell-r06-this`) and rejected 7 at validation: `invalid_task_package` (`bell-a1-object`, `bell-c1-scholars`, `bell-r06-it`), `invalid_opportunity_evidence` (`bell-b1-purpose`, `bell-c2-question`, `bell-c2-carriers`), `incompatible_task` (`bell-b2-history`).
- **Independent opportunity review:** 5 verdicts, 0 conflicts, 0 passage-repair proposals; 4 non-rejected (3 strong, 1 adequate), 1 rejected (`bell-r06-this`, `ambiguous_opportunity`: “This way” cannot be uniquely fixed; distractors false).
- **Backend qualification:** 4 approved (`bell-a1-when`, `bell-a2-signal`, `bell-b2-example`, `bell-c1-honest`); discarded total 8 (7 at discovery validation + `bell-r06-this` at opportunity review).
- **Approved coverage:** `SHORT_ANSWER` R02/A1; `VOCABULARY_IN_CONTEXT` R03/A2; `MULTIPLE_CHOICE` R05/B2; `MULTIPLE_CHOICE` R04/C1. Required C1 competencies R04, R05, R07, R08 and R09 are incomplete (R07/R08/R09 missing); only 4 opportunities exist for 10 units.
- **Allocated:** 0.

## Capabilities reached / not reached

| Capability | B2 | C1 |
| --- | --- | --- |
| Passage generation + 600–800-word validation | passed (717) | passed (655) |
| Opportunity discovery | 10 raw → 7 retained (after 1 schema retry) | 12 raw → 5 retained (after 1 schema retry) |
| Independent opportunity qualification | passed operationally, 4 approved | passed operationally, 4 approved |
| Feasibility review / allocation prerequisites | failed `no_feasible_allocation` | failed `no_feasible_allocation` |
| Competency-aware allocation | not reached (0 allocated) | not reached (0 allocated) |
| Multiple questions per family / authoring | not reached | not reached |
| Distractor generation / validation | not reached | not reached |
| Reference resolution / validation | not reached (no approved reference opportunity) | not reached (only reference candidate rejected `ambiguous_opportunity`) |
| Final independent module review | not reached | not reached |
| Targeted repairs | not reached | not reached |
| Final backend bank approval | false | false |

## Provider usage, retries, failures, cost

GapGPT only; no fallback provider or alternate model was contacted. All 8 HTTP requests returned HTTP 200, actual model `deepseek-v4.1-flash`, with `reasoning_tokens = 0`. Estimated cost uses GapGPT `deepseek-v4.1-flash` rates: USD 0.15/M input, USD 0.60/M output.

| Level | Logical ops | Requests attempted | Responses received | Schema/opportunity retries | Other retries | Input tokens | Output tokens | Total tokens | Est. cost |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| B2 | 4 | 4 | 4 | 1 (`opportunity_retries`) | 0 | 14,424 | 4,893 | 19,317 | $0.00509940 |
| C1 | 4 | 4 | 4 | 1 (`opportunity_retries`) | 0 | 13,999 | 4,539 | 18,538 | $0.00482325 |
| **Total** | **8** | **8** | **8** | **2** | **0** | **28,423** | **9,432** | **37,855** | **$0.00992265** |

- Request budgets: 4/10 per module used; no HTTP, transport, length-repair, question-refinement, or candidate retry occurred.
- Retry caps honored: candidate attempts capped at 3 (max 2 retries), question refinements capped at 2, transport retries capped at 2, independent-review attempts capped at 3; only one schema retry per session was actually used.
- Failures: 0 provider/transport failures; 2 blocking structural rejections at `question_feasibility` (`no_feasible_allocation`).
- First failing stage for both sessions: `question_feasibility`.

## Artifacts and logs

**Private campaign artifacts:** `artifacts/reading-live-v260/live-20261229-gapgpt-campaign-153033/`

- `campaign.json` — full campaign summary, including stage statuses, defects, resource accounting, and retry counters
- `README.md` — auto-generated campaign summary
- `b2-746fa48a-7095-43c5-92eb-ba0ed3e36a4f/trace.json` — complete B2 request/response trace and configuration snapshot
- `c1-2dbf1be8-c29f-4691-9ec9-ac7633988703/trace.json` — complete C1 request/response trace and configuration snapshot
- `attempts/2026/12/29/attempt-9c5a1f1e-1296-4c55-9f3d-93e31373649b/` — B2 attempt journal: `timeline.md`, `attempt.json`, and 39 JSON events including passages, discovery, review, and rejection
- `attempts/2026/12/29/attempt-ac305c42-e901-45e7-949f-15e5d3796a1c/` — C1 attempt journal: `timeline.md`, `attempt.json`, and 39 JSON events
- `diagnostic-logs/reading/calls.jsonl` — 54 structured reading call/rejection records
- `diagnostic-logs/performance.jsonl` and `diagnostic-logs/errors.jsonl` — diagnostic performance/error logs
- `run_gapgpt_campaign.py` — process-local launcher (loads GapGPT credential/base URL/model from `key.txt` in memory; no files modified)
- `campaign.stdout.log`, `campaign.stderr.log` — runner stdout/stderr

**Sanitized documentation copy:** `docs/reading/gapgpt-campaign-20261229-153033/`

- `campaign-report.md` — this report
- `campaign.json` — sanitized campaign summary
- `candidate-passages.json` — full B2 and C1 generated passages
- `attempt-logs-manifest.json` — SHA-256 manifest of 88 campaign artifact files

**Prior logs/reports:** left untouched (including `docs/reading/gapgpt-campaign-20261229/` and all earlier artifact directories).

No application code, schema, prompt, blueprint, validation rule, provider configuration, `.env`, or `key.txt` was modified. A secret scan of the new campaign artifacts and sanitized docs found no GapGPT or other provider credential. The temporary local PostgreSQL container `reading-campaign-db-1531` was removed after the run.
