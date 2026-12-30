# Live Test Report: Reading v2.6.0 C1 (GapGPT)

## Outcome

- **Final status:** `rejected` (exit code `1`)
- **Bank approval completed:** `false`
- **Outcome field:** `blocking_structural_defect`
- **Reasons:** `no_feasible_allocation`
- **Last successful stage:** `opportunity_review_draft` (the `opportunity_review` stage returned)
- **First failing stage:** `question_feasibility` (allocation step)
- **Question authoring, semantic review, blind solving, independent review:** not reached

The candidate passage passed validation. The run failed at allocation, where no feasible set of 10 questions could be assembled from the approved opportunities. The recovery stages either skipped or exhausted their budget, so the candidate was rejected.

## Run identity

- **Pipeline:** Reading v2.6.0
- **Blueprint:** C1, version `2.6.0`, SHA-256 `608ce344bdf22b9fda2bd9ddc7491425183f760e28d4ff00fa6e35f538afbcee`
- **Attempt ID:** `46a2efef-d082-41aa-9384-4171fb3c80f7`
- **Session ID:** `ef7e6d09-dde7-4983-95f1-b052da4a13a7`
- **Started:** 2026-12-30 23:57:28 +0330 (20:27:28 UTC)
- **Completed:** 2026-12-31 00:00:53 +0330 (20:30:53 UTC)
- **Generation duration:** 204.5 s
- **Launcher:** `artifacts/reading-live-v260/live-20261230-235715-gapgpt-v260-c1-test/run_gapgpt_c1.py` (copied from the previous C1 run)
- **Recording:** `artifacts/reading-live-v260/live-20261230-235715-gapgpt-v260-c1-test/recording/`
- **Console output:** `run.stdout.log` (JSON report, 4,877 lines), `run.stderr.log` (empty)

## Provider and model

- **Provider:** `gapgpt`
- **Model:** `deepseek-v4.1-flash`
- **Base URL:** `https://api.gapgpt.ir/v1`
- **Adapter / transport / output mode:** `deepseek` / `chat_completions` / `json_object`
- **Thinking:** disabled
- Credentials were loaded from root `key.txt` into process memory only. They are not recorded here.

## Environment used for the run

- **Database:** disposable PostgreSQL `postgres:16.8-alpine`, started with `docker compose up -d db` inside WSL (Ubuntu-24.04) on `127.0.0.1:6432`. At the start of this session no PostgreSQL was listening on 6432 or 5432, so the container was started. It is still running.
- **Python:** `backend/.venv/bin/python` in WSL (Python 3.14.4, psycopg 3.2.13).
- **Command (inside WSL):** `backend/.venv/bin/python run_gapgpt_c1.py`, which runs `diagnostic.main()` with `--live --blueprint C1 --artifacts <recording> --database <DSN>` and `RUN_LIVE_AI_TESTS=1`.

## Provider calls

- **Total HTTP attempts:** 6, all HTTP 200 (`returned: 6`).
- **Stage breakdown:** passage 1, passage_suitability 1, question_feasibility 3, opportunity_review 1.
- **Decoded JSON responses:** 6 of 6.
- **Structurally valid responses:** 3 of 6. Three responses failed local validation.
- **Locally valid candidates at the end:** 0.
- **Tokens:** input 36,706, output 21,553, total 58,259, cached input 6,144, estimated cost USD 0.0184.
- **Retries:** candidate retries 0, transport retries 0, provider response retries 0, length repairs 0. Opportunity schema corrections 2, opportunity retries 2.

## Stage results

| Stage | Result | Detail |
| --- | --- | --- |
| `passage_draft` | passed | 658 words, 9 paragraphs (limits 600–950 words, 7–11 paragraphs) |
| `passage_length_check` | passed | No length repair needed |
| `passage_suitability_draft` | passed | Findings for R01, R02, R03, R05, R08, R09 (strong); R04, R06, R07 covered in later stages |
| `question_feasibility_draft` (1st call) | rejected | `candidate_limit`: 30 opportunities returned, limit 24 |
| `question_feasibility_draft` (2nd call) | rejected | `candidate_limit`: 25 opportunities returned, limit 24 |
| `question_feasibility_draft` (3rd call) | passed | 24 opportunities discovered (validated) |
| `opportunity_review_draft` | passed | Review returned; 3 opportunities discarded during qualification |
| `questions` / qualification | 18 approved, 3 discarded | See defect list below |
| `questions` / allocation | failed | `no_feasible_allocation` |
| Recovery: `combined-opportunity-revision` | skipped | `discovery_attempts_exhausted` |
| Recovery: `allocation` | exhausted | `discovery_attempts_exhausted` |
| Recovery: passage `paragraph-repair` | skipped | `no_verified_textual_deficiency` |
| `approval` | rejected | `no_feasible_allocation` |

## Rejections, with exact details

### 1. Question feasibility: `candidate_limit` (twice)

These rejections happened in the discovery call, before any question was qualified.

| Event | Code | Observed | Expected constraint |
| --- | --- | --- | --- |
| `000032-...-question_feasibility-validation-rejected.json` | `candidate_limit` | returned 30 | "Return at most 24 opportunities, counting each task member separately." |
| `000041-...-question_feasibility-validation-rejected.json` | `candidate_limit` | returned 25 | same as above |

Both rejections were recoverable (`recoverability: retry_response`). The third call returned 24 opportunities and passed. The first two calls used two of the stage's three attempts, which removed the budget for later discovery recovery (see item 5).

### 2. Opportunity qualification: 3 discarded opportunities

Event `000065-...-question_feasibility-validation-rejected.json` lists these discarded opportunities. Their code and reason are quoted exactly.

**a. `q-r02-01`: `invalid_extractive_span` (SHORT_ANSWER, B1, competency R02)**

- **Field:** `answer` (path `verdicts → q-r02-01 → answer`)
- **Stored answer (17 words):** `the school on the hill, the football pitch behind the pub, the savings that let a family take a week by the sea`
- **Expected:** "Locate one exact, unambiguous passage span within the word cap or use a compatible non-extractive family."
- **Word cap:** 12 words for short answers.
- **Evidence:** sentence `b1`
- **Reviewer's `reason` field:** the reviewer counted the words, noted the answer was 17 words, and wrote "trimmed to 'the school on the hill, the football pitch behind the pub' (11 words)". It then added "Wait: I must count." **The corrected 11-word answer was never written to the `answer` field.** The 17-word answer was the one stored and rejected.

**b. `q-r06-01`: `invalid_reference_positions` (REFERENCE_IDENTIFICATION, C1, competency R06)**

- **Field:** `reference` (path `verdicts → q-r06-01 → reference`)
- **Expected:** "Reference checks failed (antecedent_word_limit, invalid_reference_type). Supply exact, uniquely identifiable phrases and their actual sentence IDs. The antecedent must identify the complete referent within 8 words."
- **Stored reference:** kind `pronoun`, target sentence `d4` ("In their place"), antecedent sentence `d3` with the text `the same colleagues each shift, the same sounds, the slow accumulation of skills that made her valuable to the people around her`. This antecedent is about 25 words, well above the 8-word limit.
- **Reviewer's `reason` field:** "the 8-word core is 'the same colleagues each shift, the same sounds, the slow' (too long). Use exact enclosing excerpt 'the same colleagues each shift, the same sounds' (8 words)... FINAL antecedent: 'the same colleagues each shift, the same sounds'." **The corrected antecedent was not written to the stored `reference` field.**
- **Note:** the `reference` error lists `invalid_reference_type` too. The stored record's `kind` was `pronoun`, and the reason in the record does not explain the type failure.

**c. `q-r08-01`: `invalid_extractive_span` (SHORT_ANSWER, C1, competency R08)**

- **Field:** `answer` (path `verdicts → q-r08-01 → answer`)
- **Stored answer (22 words):** `the transition is uneven: those who learn fastest move away, and those who cannot leave are left with qualifications that the local economy struggles to absorb`
- **Expected:** same as (a); word cap 12.
- **Reviewer's `reason` field:** "Answer is verbatim but exceeds 12-word limit (22 words). FINAL answer trimmed to ... (14 words — still over). Use 'the transition is uneven: those who learn fastest move away' (9 words)." **Neither corrected form was written to the `answer` field.**

### 3. Allocation: `no_feasible_allocation`

Event `000065-...-question_feasibility-validation-rejected.json`, code `no_feasible_allocation`, entity `passage-a`.

- **Approved (18):** `q-r02-02, q-r02-03, q-r02-04, q-r01-01, q-r01-02, q-r08-02, q-r05-01, q-r05-02, q-r05-03, q-r05-04, q-r07-01, q-r07-02, q-r07-03, q-r04-01, q-r04-02, q-r09-01, q-r09-02, q-r03-01`
- **Discarded (3):** `q-r02-01` (`invalid_extractive_span`), `q-r06-01` (`invalid_reference_positions`), `q-r08-01` (`invalid_extractive_span`)
- **Allocation deficits (event `000061`):**
  - Family counts: SENTENCE_COMPLETION 1, MULTIPLE_CHOICE 6, TRUE_FALSE_NOT_GIVEN 1, YES_NO_NOT_GIVEN 1, VOCABULARY_IN_CONTEXT 1
  - `families_at_cap`: `MULTIPLE_CHOICE` (6)
  - Difficulty counts: B1 3, B2 2, C1 3, C2 2
  - `difficulty_shortfall`: **A2 short by 1**. No A2 opportunity survived.
  - `competencies_covered`: R01, R02, R03, R05, R08, R09
  - `uncovered_competencies`: R04, R06, R07
  - `terminal_reason`: `discovery_attempts_exhausted`
- **Blocked packages (allocation cannot combine these):**
  - `q-r04-01` (MULTIPLE_CHOICE, difficulty cap C1), family cap MULTIPLE_CHOICE
  - `q-r04-02` (MULTIPLE_CHOICE, difficulty cap C1), family cap MULTIPLE_CHOICE
  - `q-r05-02`, `q-r05-03`, `q-r05-04` (MATCHING_SENTENCE_ENDINGS, difficulty caps B2 and C1)
  - `q-r07-01`, `q-r07-02`, `q-r07-03` (MATCHING_FEATURES, difficulty cap C1)

The main cause is the lack of an A2 opportunity, combined with MULTIPLE_CHOICE reaching its family cap. The matching and C1 packages were blocked by difficulty caps. Recovery could not repair this because the discovery attempts were already exhausted.

### 4. Approval rejection

Event `000067-...-approval-candidate-rejected.json`: `rejected`, code `no_feasible_allocation`. Attempt status changed to `rejected` (event `000068`).

### 5. Recovery decisions (why the candidate was not repaired)

| Event | Operation | Result | Reason |
| --- | --- | --- | --- |
| `000062` | `combined-opportunity-revision` | skipped | `discovery_attempts_exhausted` |
| `000063` | `allocation` | exhausted | `discovery_attempts_exhausted` |
| `000064` | passage `paragraph-repair` | skipped | `no_verified_textual_deficiency` |
| `000066` | passage disposition | reject | allocation shortfall |

Remaining budget at the passage recovery point (event `000064`): global operations remaining 4, global HTTP requests remaining 4, reserved downstream calls 4. The `question_feasibility` stage had **0 attempts remaining**, so the two `candidate_limit` rejections in item 1 left no discovery call for recovery.

## Problems found

1. **Reviewer self-corrections are not written to the answer or reference fields (model output, validation).** In three of three rejected qualifications, the reviewer computed a valid fix in its `reason` text and then kept the invalid value in the field the validator reads. The validator rejected the stored values, not the corrected ones. This is the main reason the discarded items could not be salvaged.
2. **Discovery output-count violations consumed the stage budget (contract).** The model returned 30 and then 25 opportunities against a limit of 24. Each rejection used one of the stage's three attempts, leaving no discovery budget for the recovery step after allocation failed.
3. **Allocation has no repair path for the A2 shortfall.** The discovery step returned no A2 opportunity, so the A2 quota could not be filled. Recovery was exhausted before any new A2 opportunity could be requested.
4. **Recovery reserved calls for downstream stages, not for allocation repair.** Passage repair was skipped as "no verified textual deficiency", although allocation failed. The 4 remaining global operations were reserved for downstream calls that were never reached.
5. **The `reference` error message does not match the record.** The `reference` rejection lists `invalid_reference_type`, but the stored record's reason does not identify which type check failed. The actual antecedent was far over the 8-word limit, so the type failure is unexplained.
6. **Local Windows Python cannot import `json`.** Running `C:\Python314\python` (from Git Bash) with `-c "import json"` fails with `ModuleNotFoundError: No module named 'json.decoder'`. The WSL Python worked. This is an environment problem, separate from the Reading pipeline. I worked around it by parsing the report with WSL Python.

## Comparison with the previous C1 run (`docs/reading/gapgpt-c1-20261230-165857/report.md`)

- The previous run was rejected earlier, at `passage_length` (candidate 1) and then at allocation (candidate 2). This run's passage passed on the first try (658 words), so the length failure did not recur.
- Both runs reached the same final failure category: `no_feasible_allocation`.
- Both runs had discovery and recovery budgets that could not repair the allocation.

## Files and state

- Report: `docs/reading/live-test-c1-gapgpt-v260-20261230.md` (this file)
- Run artifacts: `artifacts/reading-live-v260/live-20261230-235715-gapgpt-v260-c1-test/`
- The disposable PostgreSQL container (`language-writing-db-1`, port 6432) is still running. Stop it with `docker compose down` inside WSL when it is no longer needed.
- No application source or configuration was changed. Nothing was committed.
