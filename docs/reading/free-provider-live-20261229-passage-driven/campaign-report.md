# Reading v2.6.0 Passage-Driven Free-Provider Live Campaign — 2026-12-29

**Date:** 2026-12-29 (local `Asia/Tehran`, `+0330`, and UTC records preserved)  
**Branch:** `reading-skill-revise`  
**Tested commit:** `3267d1ddba5f2d20d17f3aa052f9d01de1dbe234`  
**Campaign ID:** `free-provider-live-20261229-passage-driven`  
**Scope:** evaluation only. No application code, prompts, schemas, validation rules, `.env`, `key.txt`, or legacy Reading paths were modified. No commits or pushes were made. No credentials are included in this report or its public artifacts.

## Executive summary

- **Approved B2/C1 modules: 0 of 2.** All 11 live lifecycle invocations terminated as `provider_failure` before opportunity discovery completed, question writing, independent review, refinement, or backend approval.
- **15 inference POSTs used** across two campaign wrappers (8 in the initial Kilo wrapper and 7 in the continuation wrapper). Every route/model was confirmed zero-priced by a read-only `/models` check before use. No paid model, paid fallback, credit purchase, or GapGPT request was used. Where cost metadata was returned, reported cost was `0`.
- **No candidate approached approval.** Every lifecycle has `bank_approval_completed: false`, `approval_prerequisites_satisfied: false`, and `independent_review_passed: false`. Two candidates were blocked specifically by the campaign retry guard (`campaign_retry_limit`) after earlier retries.
- **Passage length repair worked once:** Kilo `nvidia/nemotron-3.5-super-vl:free` produced 483 words (rejected as too short), and its scoped `length_repair` produced 717 words, which passed the 600–750-word B2 gate. A different B2 passage from Kilo `particle-ai/particle-1:free` passed directly at 738 words. Neither candidate got past `question_feasibility`.
- **Passage-driven planning remains unverified live.** The only `question_feasibility` request with streamed content was interrupted at the 75-second deadline after 15,673 characters of incomplete JSON. No opportunity set was decoded, validated, reviewed, or allocated into questions. Consequently this campaign cannot establish whether the passage-driven architecture resolves the prior feasibility or distractor failures.
- **Provider availability was the dominant blocker:** HTTP 429 rate limits/quotas, 75-second `question_feasibility` timeouts, a 400 requiring mandatory reasoning, `reasoning_only_truncated`, and reasoning output observed despite a disable request.
- **Retry-cap caveat:** the wrapper ledger counts only repeat/corrective POSTs within a lifecycle label as retries. Under a strict interpretation where each fresh lifecycle restarted after a provider failure is itself a transport retry, both assessments exceeded the two-retry allowance during earlier exploratory labels. This report does not claim strict cap compliance for those earlier restarts. No further inference was dispatched once the campaign was stopped.

## Provider qualification (zero inference POSTs from the checks)

Full evidence: `provider-checks.json` and `provider-inventory.json`.

- **Kilo gateway:** `GET /models` returned HTTP 200 with 482 entries, of which 19 were zero-priced at inspection time. Zero-price eligibility was confirmed and saved for every Kilo model used:
  - `particle-ai/particle-1:free` — prompt/completion `0`/`0`.
  - `nvidia/nemotron-3.5-super-vl:free` — `0`/`0`.
  - `reflection/beam-contributor` — `0`/`0`.
  - `prime-intellect/intellect-4:free` — `0`/`0`.
  - `recursive/flint-v1.1:free` — `0`/`0`.
- **OpenCode:** `GET /models` returned HTTP 200. `deepseek-v4.1-flash-free` was listed as `type: chat` with input, output, and cache prices all `0`. Both available key labels (`opencode1`, `opencode2`) were checked with zero POSTs.
- **Other configured providers at inspection:** direct OpenRouter models GET returned HTTP 403 (`Access denied by security policy`) for both keys; Gemini OpenAI-compatible models GET returned HTTP 403. Cloudflare Workers AI and NVIDIA direct were not used. GapGPT was never contacted.
- Local no-POST route validation (`inspect_operations`) passed for the OpenCode route and for the Kilo models used, including operation token/timeout configuration.

## Inference accounting

Local timestamps are `Asia/Tehran` (`+0330`). `K` = `ledger-kilo-initial.json`; `O` = `ledger-opencode-wrapper.json`. Token columns are input/output/reasoning; `—` means no usage was returned by the provider. Latency values are as recorded in the sanitized ledger; timeouts are governed by the production 75-second stage deadline.

| Ledger | # | Local start | Lifecycle label | BP | Provider / model | Credential | Segment | Class / retry idx | HTTP | Outcome | Tokens in/out/reason | Latency ms |
|---|---:|---|---|---|---|---|---|---|---:|---|---|---:|
| K | 1 | 2026-12-29 09:57:45 | `b2-passage-driven-20261229` | B2 | kilo `particle-ai/particle-1:free` | kilo1 | passage | mandatory / 0 | 200 | returned | 1995/2992/1975 | 1899 |
| K | 2 | 2026-12-29 09:58:54 | `b2-passage-driven-20261229` | B2 | kilo `particle-ai/particle-1:free` | kilo1 | question_feasibility | mandatory / 0 | 200 | timeout | — | 10729 |
| K | 3 | 2026-12-29 10:00:10 | `b2-passage-driven-20261229` | B2 | kilo `particle-ai/particle-1:free` | kilo1 | question_feasibility | retry / 1 | 429 | rate_limit | — | 1185 |
| K | 4 | 2026-12-29 10:15:30 | `b2-passage-driven-r2-20261229` | B2 | kilo `particle-ai/particle-1:free` | kilo1 | passage | mandatory / 1 | 429 | rate_limit | — | 1860 |
| K | 5 | 2026-12-29 10:16:23 | `b2-passage-driven-supervl-20261229` | B2 | kilo `nvidia/nemotron-3.5-super-vl:free` | kilo1 | passage | mandatory / 1 | 200 | returned | 2026/685/0 | 2451 |
| K | 6 | 2026-12-29 10:16:45 | `b2-passage-driven-supervl-20261229` | B2 | kilo `nvidia/nemotron-3.5-super-vl:free` | kilo1 | length_repair | retry / 2 | 200 | returned | 2236/906/0 | 1611 |
| K | 7 | 2026-12-29 10:17:05 | `b2-passage-driven-supervl-20261229` | B2 | kilo `nvidia/nemotron-3.5-super-vl:free` | kilo1 | question_feasibility | mandatory / 2 | 200 | timeout | — | 2082 |
| K | 8 | 2026-12-29 10:19:46 | `b2-passage-driven-beam-20261229` | B2 | kilo `reflection/beam-contributor` | kilo1 | passage | mandatory / 2 | 200 | unsupported_parameters | 2002/2019/1250 | 2507 |
| O | 1 | 2026-12-29 10:36:05 | `c1-passage-driven-opencode-20261229` | C1 | opencode `deepseek-v4.1-flash-free` | opencode1 | passage | mandatory / 0 | 429 | rate_limit | — | 13232 |
| O | 2 | 2026-12-29 10:39:14 | `c1-passage-driven-opencode-20261229` | C1 | opencode `deepseek-v4.1-flash-free` | opencode2 | passage | retry / 1 | 429 | rate_limit (`FreeUsageLimitError`) | — | 5004 |
| O | 3 | 2026-12-29 10:46:43 | `c1-passage-driven-intellect4-20261229` | C1 | kilo `prime-intellect/intellect-4:free` | kilo1 | passage | mandatory / 1 | 400 | configuration (reasoning mandatory) | — | 8230 |
| O | 4 | 2026-12-29 10:49:20 | `c1-passage-driven-flint-20261229` | C1 | kilo `recursive/flint-v1.1:free` | kilo1 | passage | mandatory / 1 | 200 | reasoning_only_truncated | 1704/3000/0 | 5962 |
| O | 5 | 2026-12-29 10:55:07 | `b2-passage-driven-particle-nt-20261229` | B2 | kilo `particle-ai/particle-1:free` | kilo2 | passage | mandatory / 2 | 200 | returned | 1970/615/0 | 9830 |
| O | 6 | 2026-12-29 10:56:21 | `c1-passage-driven-particle-nt-20261229` | C1 | kilo `particle-ai/particle-1:free` | kilo2 | passage | mandatory / 1 | 429 | rate_limit | — | 5821 |
| O | 7 | 2026-12-29 10:57:45 | `c1-passage-driven-intellect4-think-20261229` | C1 | kilo `prime-intellect/intellect-4:free` | kilo1 | passage | mandatory / 1 | 429 | rate_limit | — | 6746 |

**Totals:** 15 inference POSTs; 8 Kilo-wrapper POSTs and 7 continuation-wrapper POSTs (including 2 OpenCode and 5 Kilo continuation calls). Outcomes: 4 returned HTTP 200 passage/repair responses, 2 stage timeouts, 1 `unsupported_parameters`, 1 `reasoning_only_truncated`, 1 configuration rejection, 6 HTTP 429 rate-limit/quota failures. Zero paid cost reported.

## Lifecycle results

Full structured results: `lifecycle-results.json`. All 11 lifecycles used the production diagnostic pipeline against the disposable PostgreSQL bank; none was mocked.

### B2

1. **`b2-passage-driven-20261229` — Kilo particle, `strict_json_schema`, thinking disabled (3 POSTs; 1 retry)**
   - Passage HTTP 200, title **“The Hall Road Decision: A Request for Careful Judgment”**, 8 paragraphs, **738 words** (within 600–750); passed length check.
   - `question_feasibility` timed out at the 75-second stage deadline with no usable decoded opportunity output.
   - Corrective retry returned HTTP 429 rate limit.
   - Outcome: `provider_failure`; no opportunities, questions, review, repair, or approval.

2. **`b2-passage-driven-r2-20261229` — Kilo particle (1 POST; 0 retry)**
   - Passage HTTP 429 rate limit immediately.
   - Outcome: `provider_failure`.

3. **`b2-passage-driven-supervl-20261229` — Kilo Super VL, `strict_json_schema`, thinking disabled (3 POSTs; 1 retry)**
   - Passage HTTP 200, title **“Letter on Neighbourhood Planning Decisions”**, 8 paragraphs, **483 words**; rejected locally for `passage_length` (600–750 required).
   - Scoped `length_repair` HTTP 200 returned 718 replacement words; repaired passage validation passed at **717 words**, 8 paragraphs, so the length-repair mechanism itself worked.
   - `question_feasibility` timed out at the 75-second deadline. Its stream contained 15,673 characters beginning with `passage_version` and `opportunities` objects, but the JSON was incomplete/truncated and was not decoded or validated; no opportunities were accepted.
   - A fresh feasibility retry was refused by the wrapper as `campaign_retry_limit` because the cumulative B2 retry count had reached 2/2.
   - Outcome: `provider_failure`.

4. **`b2-passage-driven-beam-20261229` — Kilo `reflection/beam-contributor` (1 POST; 0 retry)**
   - HTTP 200 returned a complete passage JSON body, title **“The Quiet Bargain of Everyday Technology”**, 8 paragraphs, **578 words** (underlength), but the response also emitted 1,250 reasoning tokens/reasoning deltas despite the thinking-disable request.
   - The production transport contract recorded `unsupported_parameters`; the lifecycle failed at `draft_schema` before length repair.
   - Outcome: `provider_failure`.

5. **`b2-passage-driven-particle-nt-20261229` — Kilo particle via continuation wrapper (1 POST; 0 retry)**
   - HTTP 200 passage, title **“The Park Bench Vote”**, 8 paragraphs, **368 words**, requiring length repair.
   - The next `length_repair` dispatch was refused by `campaign_retry_limit` (B2 prior retry count 2/2), and no wire response was sent for that blocked stage.
   - Outcome: `provider_failure`.

### C1

1. **`c1-passage-driven-opencode-20261229` — OpenCode `deepseek-v4.1-flash-free`, `prompt_json` (2 POSTs across two runs; 1 retry)**
   - First run with `opencode1`: HTTP 429 `FreeUsageLimitError` from OpenCode free-usage quota.
   - Second run with `opencode2`, explicitly classified as retry 1: HTTP 429 same `FreeUsageLimitError`.
   - Outcome: `provider_failure`.

2. **`c1-passage-driven-intellect4-20261229` — Kilo Intellect-4, thinking disabled (1 POST; 0 retry)**
   - HTTP 400: `Reasoning is mandatory for this endpoint and cannot be disabled.`
   - Outcome: `provider_failure` (`configuration`).

3. **`c1-passage-driven-flint-20261229` — Kilo Flint, reasoning effort `low` (1 POST; 0 retry)**
   - HTTP 200 but `finish_reason: length` with the full 3,000-output-token cap consumed and no recoverable JSON content; pipeline reported `reasoning_only_truncated`.
   - Outcome: `provider_failure`.

4. **`c1-passage-driven-particle-nt-20261229` — Kilo particle (1 POST; 0 retry)**
   - Passage HTTP 429 rate limit.
   - Outcome: `provider_failure`.

5. **`c1-passage-driven-intellect4-think-20261229` — Kilo Intellect-4, reasoning effort `low` (1 POST; 0 retry)**
   - Passage HTTP 429 rate limit.
   - Outcome: `provider_failure`.

## Evaluation against the required architecture checks

Because no lifecycle got past `question_feasibility`, the following requirements were **not exercised live** and remain unverified by this campaign:

| Required behavior | Live status |
|---|---|
| Passage-wide opportunity discovery | Not completed. One partial stream was truncated at timeout; no decoded/validated opportunity set. |
| Reject unsuitable opportunities | Not reached. |
| Prevent repeated families / preserve omitted-family quotas | Not reached. |
| Do not force reference identification into unsuitable passages | Not reached. |
| Preserve competency, difficulty, and scoring quotas | Blueprint/allocation contracts loaded at configuration, but opportunity-to-question allocation was never reviewed or completed. |
| Evidence-grounded questions | Not reached. |
| Realistic difficulty-appropriate distractors | Not reached. |
| Exact spans and highlighting | Not reached. |
| Duplicate / leakage prevention | Not reached. |
| Blind independent review packet | Not reached. |
| Independent solving, evidence, and quality checks | Not reached. |
| Scoped repairs preserving unaffected content | Only the full-passage length repair was exercised (483 → 717 words, accepted); question/content repair scopes were not reached. |
| Fresh review after semantic repairs | Not reached. |
| No bypassed approval gates | **Verified closed:** all 11 candidates rejected as `provider_failure`; 0 approved; `bank_approval_completed: false` throughout. |

**Answer to the architecture question:** this campaign does **not** show that the passage-driven architecture failed feasibility or distractor checks; it shows that no free provider completed the first planning stage reliably enough to reach those checks. The only positive architectural signal is that the passage-length gate and scoped length repair worked as intended on the Super VL candidate (483 → 717 words), and one particle B2 passage passed directly at 738 words.

## Retry accounting and cap compliance

Each wrapper used the same retry policy: the first request of each normal mandatory stage (`passage`, `question_feasibility`, `opportunity_review`, `questions`, `review`) was classified mandatory; repeat/corrective/refinement requests within a label counted as retries; the B2 counter was seeded with two retries from the earlier Kilo-wrapper ledger. On that ledger accounting, B2 ended at 2 retries and C1 at 1 retry, and two additional dispatches were refused by `campaign_retry_limit`.

However, a fresh lifecycle label after a provider failure is still a new inference attempt for the same assessment. Under the strict requirement that transport retries count toward the two-retry allowance, the exploratory fresh-label restarts already exceeded two retries for both B2 and C1. The ledger and wrapper classification are preserved as-is and are not relabeled; this report explicitly records the ambiguity and does not claim strict compliance for those earlier restarts. No additional inference POSTs were sent after the final failure.

## Comparison with prior campaigns

| Campaign | Commit / route | Result | Key difference / cause |
|---|---|---|---|
| `free-provider-live-20261228-phase34` | `9af8e699…`; Kilo Super VL strict | 0/2 approved; reviewer 0/11 contract-valid | Failed at passage length, feasibility (`no_defensible_reference`), and reviewer contract validation. |
| `free-provider-live-20261228-corrected` | `9c58fc8a…`; Gemini/OpenRouter/Kilo mixed | 0/2 approved; reviewer subset 6/6 contract-valid but 3 wrong decisions | Repeated 503/429 outages and underlength/infeasible passages; new campaign adds OpenCode/Intellect-4/Flint attempts, all blocked by quota, timeout, or reasoning constraints. |
| `gapgpt-c1-light-20261228` | GapGPT paid route (not used in this campaign) | C1 not approved | Reached feasibility with within-range repaired passages but failed R06 `q-a-10` with `no_defensible_reference`. This free campaign never reached feasibility completion. |
| `gapgpt-c1-r06-e2e-20261228` | GapGPT paid route (not used in this campaign) | C1 not approved after repair/manual retries | Exercised reference repair and fresh review but R06 distractor/reviewer gates still failed. Free routes here could not reach that stage. |
| **`free-provider-live-20261229-passage-driven` (this campaign)** | `3267d1dd…`; Kilo particle/Super VL/Beam/Intellect-4/Flint + OpenCode DeepSeek free | **0/2 approved; 0 opportunities/questions/reviews** | Passage gate passed on two attempts (738 words; 483→717 repair), but provider timeouts/rate limits/quotas and mandatory-reasoning behavior stopped every lifecycle at or before `question_feasibility`; no live evidence for or against passage-driven opportunity and distractor architecture. |

## Root causes

1. **Free-route quota/rate instability:** OpenCode returned `FreeUsageLimitError` on both available keys; Kilo particle and Intellect-4 returned HTTP 429 at passage or retry stages.
2. **`question_feasibility` timeout:** the only two attempts to enter the stage (particle and Super VL) timed out at the 75-second deadline; Super VL's streamed JSON was incomplete at cutoff, leaving no decoded opportunity set.
3. **Reasoning-mode incompatibility:** Intellect-4 requires reasoning (`HTTP 400` when disabled; HTTP 429 when enabled); Flint hit `reasoning_only_truncated`; Beam emitted reasoning tokens despite disable and triggered `unsupported_parameters`.
4. **Underlength passage drafts:** Super VL 483 words and the continuation particle draft 368 words required length repair; repair succeeded for Super VL but the retry guard blocked the continuation particle repair because B2's retry budget was already spent.
5. **No downstream reachability:** without a completed feasibility/opportunity plan, no question generation, distractor validation, independent review, scoped repair, or approval could be tested live.

## Artifacts

Public sanitized artifacts in this directory:

- `campaign-report.md` — this report.
- `ledger-kilo-initial.json` — initial Kilo-wrapper ledger (8 POSTs, local and UTC timestamps, sanitized wire paths).
- `ledger-opencode-wrapper.json` — continuation-wrapper ledger (7 POSTs, blocked dispatches, local and UTC timestamps).
- `provider-checks.json` — all zero-cost `/models` qualification checks.
- `provider-inventory.json` — read-only zero-priced catalogue snapshot and current provider reachability checks.
- `lifecycle-results.json` — condensed results for all 11 lifecycle invocations, including stages, defects, halt reasons, and attempt log IDs.
- `attempt-logs-manifest.json` — manifest of all 11 rejected attempt journals with local `+0330`/UTC timestamps, event counts, and human-readable README/timeline presence.

Private raw working artifacts remain under the gitignored artifact roots:

- `artifacts/reading-live-v260/live-20261229-passage-driven/` — Kilo wrapper ledger, `wire/`, `provider-checks*.json`, all Kilo lifecycle `summary.json`/`trace.json`, and `attempts/` journals.
- `artifacts/reading-live-v260/live-20261229-passage-driven-opencode/` — continuation-wrapper ledger, `wire/`, provider checks/inventory, all continuation lifecycle `summary.json`/`trace.json`, and `attempts/` journals.

All 11 attempt journals were verified with `scripts/diagnostics.py` and contain `attempt.json`, `events/`, `README.md`, and `timeline.md` with local `Asia/Tehran (+0330)` plus UTC timestamps. No credentials or key material were written into artifacts; a post-run scan of both private roots and this public directory found no key tokens.

## Recommendation

Do not treat this campaign as evidence that the passage-driven pipeline is broken, and do not promote any candidate. Before another live run, require a route qualification smoke test that completes `passage` → `question_feasibility` (with a completed opportunity set) within the existing timeout and strict retry budget on a currently free model, then test `opportunity_review` and one question/review cycle. Until a reliable zero-cost model exists, keep the approval gates unchanged and preserve this report/artifacts as historical evidence.
