# Reading v2.6.0 GapGPT C1 Light Live Campaign

**Date:** 2026-12-28  
**Branch:** `reading-skill-revise`  
**Observed HEAD:** `7078d120b38be810ad2e4aff64d6728e8fa64904` (clean working tree; one docs-only commit after target; `git diff 9af8e699..HEAD -- backend scripts` is empty)  
**Target code commit:** `9af8e69931894252677737a72873ba74c67390c6`  
**Campaign ID:** `gapgpt-c1-light-20261228`  
**Provider/model:** GapGPT `deepseek-v4.1-flash` via `https://api.gapgpt.ir/v1`  
**Scope:** one controlled C1 lifecycle only. No application code, prompts, schemas, blueprints, validation rules, model configuration, `.env`, or `key.txt` changes. No B2 lifecycle, no full benchmark, no unrelated tests, no commits or pushes.

## Executive summary

- **Classification: `blocking_structural_defect` — NOT approved.** The single C1 lifecycle completed and terminated at question feasibility; no candidate reached question generation, independent review, refinement, or bank approval.
- **Approved-bank persistence: No.** Candidate 1 and candidate 2 were both rejected as `infeasible_question_slot` for `q-a-10` with reason `no_defensible_reference`. Approved candidates: **0 of 2**; `bank_approval_completed: false`.
- **Both passages satisfied the passage-length gate.** Candidate 1 was initially 563 words, passed after one length repair at **716 words**; candidate 2 passed directly at **665 words**. Both are within the required 600–750 words.
- **Inference usage:** **7 HTTP POSTs**, all **HTTP 200**, actual returned model `deepseek-v4.1-flash`, finish reason `stop` on every request. No provider transport failure, timeout, retry, HTTP 402, model switch, or fallback occurred.
- **Tokens:** **27,031 input / 6,764 output / 33,795 total**; reasoning tokens 0. **Cost:** USD **0.008113** (provider-account usage USD **0.008112**), well under the effective USD 0.05 spending limit.
- **Balance discrepancy:** The key in `key.txt` reports a verified starting limit/remaining balance of **USD 0.20** with USD 0 usage, not the previously expected USD 0.45. To preserve at least USD 0.15, campaign spending was capped at **USD 0.05** (also below the stated USD 0.30 ceiling). Actual endpoint usage was USD 0.008112, leaving **USD 0.191888** remaining; the USD 0.15 floor was preserved by USD 0.041888.
- **Attempt logging:** Two sanitized rejected attempt journals were persisted locally (initial attempt and one retry with parent linkage), including events, README, timeline, configuration, wires, rejection details, and final status.

## Provider and pricing qualification (zero inference POSTs)

Full evidence is in `provider-checks.json`. All pre-dispatch checks were non-inference GET requests.

| Check | Result |
|---|---|
| `GET /v1/models` with `key.txt` credential | HTTP 200; 125 models; `deepseek-v4.1-flash` present |
| Model adapter / capability | Existing custom provider `gapgpt`, adapter `deepseek`; `json_object` supported; explicit thinking disabled (`false`) |
| Route validation | Offline route inspection valid for generation (3000 max tokens), generation questions (6500), review (5000), and refinement (7000) |
| Pricing endpoint `GET https://gapgpt.ir/api/v1/pricing` | HTTP 200; exact model row `deepseek-v4.1-flash`: input **$0.15/M**, output **$0.60/M**, cached input **$0.015/M** |
| Public pricing page | Shows `gapgpt/deepseek-v4.1-flash` at $0.14 input / $0.014 cached / $0.55 output per million; campaign used the higher exact-API-model rates conservatively |
| `GET /v1/auth/key` | HTTP 200; limit **$0.20**, limit remaining **$0.20**, usage **$0**, `is_free_tier: false` |
| `GET /v1/dashboard/billing/subscription` | HTTP 200; soft/hard/system limits **$0.20** |
| `GET /v1/credits` | HTTP 200; total credits **$0.20**, total usage **$0** |
| Credential handling | `key.txt` credential injected into process environment only; differs from `.env`; never written to artifacts or output |

Pricing and balance were verified before the inference dispatch. The campaign used a conservative **USD 0.05** cap: `min($0.30 requested cap, $0.20 verified balance − $0.15 preserved floor) = $0.05`. Flat input/output rates were used for budget accounting (cached tokens conservatively charged at full input rate), and a pre-dispatch guard estimated worst-case request cost from serialized input bytes plus `max_completion_tokens`; no request was dispatched if that potential cost exceeded remaining budget. The ledger reserved every dispatch before sending it.

## Budget accounting

| Item | Value |
|---|---:|
| Stated maximum spend | USD 0.30 |
| Verified starting balance (`key.txt`) | USD 0.20 |
| Prior expected balance | USD 0.45 (does not match observed endpoint data) |
| Required floor to preserve | USD 0.15 |
| Effective campaign spend limit | **USD 0.05** |
| Inference POSTs used | **7 of 60** |
| Estimated cost from token usage | **USD 0.00811305** |
| Actual account usage after run | **USD 0.008112** |
| Ending limit remaining | **USD 0.191888** |
| Floor preserved | **Yes** (remaining above floor: USD 0.041888) |
| Retries performed | 0 transport retries; one lifecycle candidate retry (candidate 2) after candidate 1 failed feasibility |
| HTTP 402 encountered | No |
| Budget or retry guard blocked dispatches | No |

The candidate retry was a production `generate()` second candidate attempt, not a duplicate HTTP retry of the same operation; every POST request body was distinct, and no operation had more than one HTTP attempt.

## Lifecycle chronology

Pipeline: production `diagnostic.run` / `bank.generate` against a disposable PostgreSQL schema; blueprint `C1`; `json_object`; thinking disabled; passage length contract 600–750 words.

### Candidate 1 (attempt log `14670b8d-0146-4820-96f4-9df622d31029`) — REJECTED

| # | Stage/segment | HTTP | Latency | Input / output / total tokens | Cost estimate |
|---:|---|---:|---:|---:|---:|
| 1 | `passage` | 200 | 29,417 ms | 1,782 / 742 / 2,524 | $0.00071250 |
| 2 | `length_repair` | 200 | 10,906 ms | 2,598 / 899 / 3,497 | $0.00092910 |
| 3 | `question_feasibility` | 200 | 17,973 ms | 5,480 / 1,637 / 7,117 | $0.00180420 |
| 4 | `reference_review` | 200 | 6,990 ms | 4,988 / 499 / 5,487 | $0.00104760 |

- Passage title: **“What We Choose to Remember”**, 8 paragraphs, final **716 prose words**.
- Initial passage was **563 words**, rejected by `passage_length_check`; the length repair resolved it and the passage passed the length gate.
- Reference review (`reference_review`) was attempted as part of feasibility, then the candidate was rejected at `question_feasibility` for `q-a-10` (R06 reference-identification slot): `infeasible_question_slot` / `no_defensible_reference` (candidate reference `ref-1`: `invalid_distractors`).
- Approval reached: **No**. Independent review/refinement reached: **No**.

### Candidate 2 (attempt log `0406ec7d-3147-45fb-b82e-bed76b081557`, parent `14670b8d…`, retry number 1) — REJECTED

| # | Stage/segment | HTTP | Latency | Input / output / total tokens | Cost estimate |
|---:|---|---:|---:|---:|---:|
| 5 | `passage` | 200 | 13,718 ms | 1,951 / 860 / 2,811 | $0.00080865 |
| 6 | `question_feasibility` | 200 | 17,461 ms | 5,368 / 1,729 / 7,097 | $0.00184260 |
| 7 | `reference_review` | 200 | 6,865 ms | 4,864 / 398 / 5,262 | $0.00096840 |

- Passage title: **“What the Streets Remember”**, 8 paragraphs, **665 prose words**, passed length check directly.
- Rejected at `question_feasibility` for `q-a-10`: `infeasible_question_slot` / `no_defensible_reference` (candidate references: `ref-1: invalid_antecedent_location`, `ref-2: invalid_distractors`, `ref-3: invalid_target_location`).
- Approval reached: **No**. Independent review/refinement reached: **No**.

### Approval and persistence result

| Gate | Result |
|---|---|
| Passage decoded / schema valid | Yes (7/7 responses decoded; 7/7 HTTP 200; 4 structurally valid responses) |
| Passage length valid for a candidate | Yes (candidate 1 repaired to 716; candidate 2 directly 665) |
| Question feasibility / references | **Failed for both candidates** (`infeasible_question_slot`, `no_defensible_reference`) |
| Question generation / projection | Not reached |
| Evidence validation | Not reached |
| Independent review passed | No |
| Refinement | Not reached |
| Approval prerequisites satisfied | No |
| Bank approval / approved-bank persistence | **No** (`bank_approval_completed: false`) |

The lifecycle ended naturally after the feasibility failures with `blocking_structural_defect`; no additional candidates, retries, or inference POSTs were dispatched after termination.

## Attempt logs and diagnostics

Full sanitized manifest: `attempt-logs-manifest.json`.

- Two rejected attempt journals were created under the private campaign directory:
  - `attempt-14670b8d-0146-4820-96f4-9df622d31029` — initial attempt, 4 operations, **39 events**, parent none, retry 0.
  - `attempt-0406ec7d-3147-45fb-b82e-bed76b081557` — second candidate, 3 operations, **29 events**, parent `14670b8d…`, retry 1.
- Both journals contain `README.md`, `timeline.md`, `attempt.json`, event JSON files, configuration/allocation records, wire bodies/responses, decoded/validated outputs, feasibility/reference-review events, rejection details, and final status.
- Local timestamps include timezone `Asia/Tehran` / `+0330` alongside UTC.
- Verified with:

```sh
backend/.venv/bin/python scripts/diagnostics.py \
  --attempt-root artifacts/reading-live-v260/live-20261228-gapgpt-c1/attempts --attempts
```

Result: both journals listed as `rejected` with 3 and 4 operations. Raw journals remain in private working artifacts because they contain generated educational content and answer keys; only the sanitized manifest and summaries are in this report directory.

## Compliance notes

- Used GapGPT only: base URL `https://api.gapgpt.ir/v1`, model `deepseek-v4.1-flash`; no fallback, automatic model switching, or other provider inference.
- Credential came from `key.txt`; injected only into process memory/environment; `.env` and `key.txt` were not modified; no credentials appear in public artifacts.
- Every inference POST was counted before dispatch (7/7); failures would have been counted, and potential cost was guarded before dispatch. No HTTP 402 occurred; had it occurred, the runner was configured to halt without retry.
- No `retry` beyond the single candidate-level lifecycle retry; per-operation identical-request retry limit was 2 and was not reached.
- No source files, prompts, schemas, blueprints, validation rules, or model configuration were changed. No commits or pushes were made.

## Artifacts

Public sanitized artifacts in `docs/reading/gapgpt-c1-light-20261228/`:

- `campaign-report.md`
- `ledger.json`
- `lifecycle-results.json`
- `provider-checks.json`
- `attempt-logs-manifest.json`

Private working artifacts (sanitized where noted, gitignored) are under `artifacts/reading-live-v260/live-20261228-gapgpt-c1/`: campaign runner, full ledger/wire captures, lifecycle trace, provider checks, and raw attempt journals.

## Conclusion and recommendations

GapGPT `deepseek-v4.1-flash` is operationally reachable, schema-decodable in `json_object` mode, produced within-range passages after at most one length repair, and kept total spend under one cent. However, it did **not** produce an approvable C1 module in this controlled lifecycle: both candidates failed the same question-feasibility bottleneck on `q-a-10` because no defensible reference/clue structure could be accepted. The approval gate correctly prevented invalid content from reaching review, refinement, learners, or approved-bank persistence.

Before another C1 attempt on this route, target generation-side planning for allocated reference/cloze/synthesis slots (especially the `q-a-10` reference-identification slot) or treat question-feasibility incompatibility as a prompt/model selection issue in a separate controlled change. Do not weaken validation gates.
