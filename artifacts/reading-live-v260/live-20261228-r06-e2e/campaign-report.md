# Live C1 Reading E2E — R06 Reference Identification campaign report

- **Date:** 2026-12-28 (logs in Asia/Tehran +0330 / UTC)
- **Repository:** `reading-skill-revise` @ `427769be39cecd3d6f9225bbd3c26c06f83f1d12` (clean worktree)
- **Blueprint / skill:** C1, blueprint 2.6.0, reading skill 2.6.0
- **Provider / route:** GapGPT `https://api.gapgpt.ir/v1`, model `deepseek-v4.1-flash`, chat completions, JSON output mode `json_object`, thinking off
- **Campaign directory:** `artifacts/reading-live-v260/live-20261228-r06-e2e/`

## 1. Final verdict

**FAIL — the complete C1 assessment was not approved.**

The campaign exhausted the allowed retry policy (initial candidate plus two candidate retries) without producing an approved R06 reference item. Consequently:

- `slot_plan_valid = false`
- `allocation_valid = false`
- `questions_projected = false`
- `evidence_validated = false`
- `independent_review_passed = false` (only preflight R06 reference reviews ran; the full module never reached independent review)
- `approval_prerequisites_satisfied = false`
- `bank_approval_completed = false`
- `outcome = blocking_structural_defect` on both lifecycle invocations
- `first_failing_stage = question_feasibility` (R06 slot)

No full questions were projected or approved because the R06 reference preflight gate failed before question writing. All 15 HTTP requests returned HTTP 200; there were no provider/transport/decoding failures.

## 2. Budget, retry policy, and aggregate accounting

- Verified starting GapGPT credit: **$0.191888** (limit $0.20)
- Campaign spending ceiling: **$0.05** ($0.14 balance floor preserved)
- Total live requests: **15**
- Total estimated spend: **$0.0208986**
- Remaining campaign budget: **$0.0291014**
- Estimated remaining GapGPT credit: **~$0.1709894**
- Retry policy applied: **maximum 2 candidate retries** (maximum 3 candidate attempts; `max_refinements` overridden at runtime only for this test, no source change)
- Total candidate attempts: **3** (initial + retry 1 + retry 2). No further inference was dispatched after reaching the cap.
- Note: The first lifecycle stopped after candidate 1 because the default `reading_max_calls_per_module=10` left only 3 calls after 7 used, which was below the 5-call reserve needed for a fresh candidate. The second lifecycle was launched with the call budget raised to 16 in the campaign wrapper and `max_refinements=1`, so it internally produced candidate retry 0 (campaign retry 1) and candidate retry 1 (campaign retry 2).

| Candidate attempt | Module ID | Attempt journal | Requests | Cost USD | Passage outcome | R06 outcome | Final status |
| --- | --- | --- | ---: | ---: | --- | --- | --- |
| 1 (initial) | `25ebc233-00c5-4783-bdda-073ad9ceb32d` | `0d08bc40-5f50-4ca1-8b30-6a48ad973033` | 1–7 (7) | 0.0106776 | 477 → 806 → 730 words; accepted after 2 length repairs | Slot `q-a-9`; 2 candidates; repair applied; fresh review run; still rejected | rejected `infeasible_question_slot` |
| 2 (retry 1) | `49a7f44a-869f-4893-b278-1c87ab828e68` | `eda305af-57df-4a2f-8202-5080e6f3d227` | 8–10 (3) | 0.00345045 | 372 → 1678 → 1037 words; rejected after 2 length repairs | None reached | rejected `passage_repair_no_progress` |
| 3 (retry 2) | `42f0d202-0472-41a7-92dc-1af4d6d13739` | `ccec4b70-920b-4cab-91fd-cf153e31b56f` (parent `eda305af…`, retry 1) | 11–15 (5) | 0.00677055 | Request 11 schema-rejected; request 12 accepted at 653 words | Slot `q-a-10`; repair applied; replacement failed exact-phrase gate before fresh review | rejected `infeasible_question_slot`, `repair-exhausted` |

## 3. Detailed chronology

### Candidate attempt 1 (initial, lifecycle label `c1-r06-gapgpt-deepseek-v41-json-20261228`)

1. **Passage** (request 1): 477 words, rejected length (600–750 required). Two length repairs: 806 words (request 2), then 730 words (request 3, accepted, 8 paragraphs, version `7a85772706d2e87dcc1296098b93d34061905e7ebaf04aadc271205e249c1c23`).
2. **Question feasibility** (request 4): all non-R06 slots marked feasible. R06 slot was `q-a-9` (family `REFERENCE_IDENTIFICATION`, difficulty `A2`). Two candidates proposed:
   - `rc-q-a-9-1`: target **“It”** (`c4`, offsets 210–212), antecedent **“A job”** (`c3`), distractors `skill`, `usefulness`, `the work`.
   - `rc-q-a-9-2`: target **“The skills”** (`d7`, offsets 310–320), antecedent **“Work builds skill”** (`c2`), distractors `the factory job`, `some workers`, `a call center`.
3. **Independent reference review 1** (request 5): both candidates received `verdict = unique` and the correct resolved antecedent (`A job`; `Work builds skill`). However, the reviewer marked every distractor `grammatically_compatible=false`, `semantically_compatible=false`, `contextually_plausible=false` (while `ruled_out=true`, `difficulty_appropriate=true`). Backend mapped this to `grammatical_distractor_mismatch`, `semantic_distractor_mismatch`, and `implausible_distractor` for every distractor on both candidates.
4. **Targeted repair** (request 6): repair plan requested replacement/strengthening of all three distractors on both candidates. The patch kept `id`, `target`, `antecedent`, `context_sentence_ids` unchanged (null fields), changing only distractors:
   - `rc-q-a-9-1` → `pride`, `a routine`, `a shared schedule` (all exact passage phrases).
   - `rc-q-a-9-2` → `the plant`, `the town`, `the factory job` (`the plant` and `the town` are **not** exact: passage has `A plant` / `a town`).
5. **Validation after repair**:
   - `rc-q-a-9-2` rejected structurally with `distractor_missing_from_passage` for paths B and C (`the plant`, `the town`).
   - `rc-q-a-9-1` passed structural validation and **triggered a fresh independent review** (request 7). The reviewer again resolved **“A job”** correctly, but again marked compatibility/plausibility false for distractors (`a routine`: grammatical true, semantic false, contextual false; `a shared schedule`: all three false; `pride`: all three false), with `ruled_out=true`, `difficulty_appropriate=true`.
6. **Final result:** `infeasible_question_slot` for `q-a-9` with `no_defensible_reference`; no approved reference; candidate rejected. Full questions/evidence/module review/approval never started.

### Candidate attempt 2 (retry 1, lifecycle `…-retry1`, candidate `49a7f44a…`)

1. **Passage** (request 8): 372 words (too short). Length repair 1 (request 9): 1678 words (far too long). Length repair 2 (request 10): 1037 words (still above 750). Rejected `passage_repair_no_progress`. No R06 content generated.

### Candidate attempt 3 (retry 2, lifecycle `…-retry1`, candidate `42f0d202…`)

1. **Passage first response** (request 11): rejected at `draft_schema` with `schema_validation` (`extra_forbidden`), auto-retried within passage stage.
2. **Passage second response** (request 12): accepted, 653 words, 8 paragraphs, title *Rebuilding Work After the Factory Gates Close*, version `75165c190f4474a6999282436d8de963167b22e10ff2470bc30259ab91dcd3b2`.
3. **Question feasibility** (request 13): R06 slot was `q-a-10` (difficulty `A2`). One candidate proposed:
   - `q-a-10-rc1`: target **“she”** (`b4`, offsets 244–247), antecedent **“Rosa”** (`b4`), distractors `a clinic`, `medical records`, `inventory software`.
   - The paragraph contains repeated “she” at offsets 244 and 325; target is the first occurrence.
4. **Independent reference review** (request 14): complete 8-paragraph passage delivered with pinned `she` highlighted; reviewer resolved **“Rosa”** uniquely. Reviewer again marked every distractor incompatible/implausible (`false` for grammar/semantic/context) while marking all `ruled_out=true`, `difficulty_appropriate=true`, producing the same three mismatch defects on B/C/D.
5. **Targeted repair** (request 15): patch preserved `id`, `target`, `antecedent`, `context_sentence_ids`; replaced distractors with:
   - B `the benefits office` (exact, paragraph `a`),
   - D `the grocery warehouse` (not exact: passage has `a grocery warehouse`),
   - C `a former supervisor` (matches the preflight word-boundary regex inside `A former supervisor's` in paragraph `c`, though the passage surface has a possessive).
6. **Validation after repair:** `distractor_missing_from_passage` on path D (`the grocery warehouse`); `infeasible_question_slot` for `q-a-10`; `repair-exhausted`; no fresh review was dispatched because the repaired candidate failed eligibility. Candidate rejected; retry cap reached.

## 4. Independent review and exact highlighting verification

- **Complete passage delivered:** Every reference-review request included all 8 frozen paragraphs for each candidate; stripping `<u>…</u>` below the target reproduced the frozen passage exactly. Verified programmatically on all review exchanges.
- **Exact highlighting:**
  - `rc-q-a-9-1`: paragraph `c`, **`It`** at [210, 212) → `<u>It</u>`; original slice equals `It`.
  - `rc-q-a-9-2`: paragraph `d`, **`The skills`** at [310, 320) → `<u>The skills</u>`; original slice equals `The skills`. Paragraph `d` contains Unicode curly quotes (`“`, `”`) and other paragraphs contain em dashes (`—`); the full highlighted passage preserved all Unicode text unchanged.
  - `q-a-10-rc1`: paragraph `b`, first of two **`she`** occurrences at [244, 247) → `<u>she</u>`; the second occurrence at offset 325 was not highlighted; original slice equals `she`.
- **Occurrence numbering / prompts:** Deterministic tests `test_exact_highlight_with_repeated_unicode_and_punctuation[2]` and `[3]` cover repeated Unicode/punctuation occurrences and `reference_prompt` occurrence numbering, and all 20 tests in `backend/tests/test_reading_reference_quality.py` passed (`20 passed`).
- **Reviewer antecedent correctness:** All three live independent reviews (requests 5, 7, 14) correctly returned the unique antecedent: `A job`, `Work builds skill`, `Rosa`.
- **Reviewer rubric failure:** The reviewer never marked the distractors as grammatically/semantically compatible or contextually plausible, despite the review prompt describing compatibility as a competing interpretation that is then ruled out by passage evidence. The backend therefore rejected every reviewed candidate.

## 5. R06 distractor evaluation against the requested qualities

Legend: **Exact** = matches an occurrence in the frozen passage under the backend word-boundary / case-insensitive rule; **Grammar/semantic** = plausible as a competing antecedent for the target; **Context** = relevant to the target context; **Distinct** = independently distinguishable from the unique antecedent; **Difficulty** = appropriate for the allocated A2 slot (and note relative to C1 test level).

### Set 1 — `rc-q-a-9-1` initial (target `It` → antecedent `A job`)

| Distractor | Exact | Grammar/semantic | Context | Distinct | Difficulty | Evaluation |
| --- | --- | --- | --- | --- | --- | --- |
| `skill` | Yes (`c2`) | Weak: singular NP but abstract object, not plausible agent of “places” | High (same paragraph, work list) | Yes | A2 appropriate; easy at C1 | Backend review flagged grammatical/semantic/implausible mismatch |
| `usefulness` | Yes (`c3`) | Weak: abstract quality, not agent of “places” | High (immediately preceding sentence) | Yes | A2 appropriate; easy at C1 | Same three review defects |
| `the work` | Yes (substring of `the work being done`, `c3`) | Weak: object of “depend on”, not plausible agent | High (same paragraph) | Yes | A2 appropriate; easy at C1 | Same three review defects |

### Set 2 — `rc-q-a-9-2` initial (target `The skills` → antecedent `Work builds skill`)

| Distractor | Exact | Grammar/semantic | Context | Distinct | Difficulty | Evaluation |
| --- | --- | --- | --- | --- | --- | --- |
| `the factory job` | Yes (`d3`) | Weak: singular vs plural target, job not skill | High (`d3–d4`) | Yes | A2 appropriate; easy at C1 | Flagged grammar/semantic/implausible |
| `some workers` | Yes (`d5`) | Moderate-weak: plural human group, people not capacities | High (`d5–d6`) | Yes (contrast with “skills remain/used”) | A2 appropriate; easy at C1 | Flagged grammar/semantic/implausible |
| `a call center` | Yes (`d9`) | Weak: singular place, appears after target (cataphoric) | High (`d9`) | Yes | A2 appropriate; easy at C1 | Flagged grammar/semantic/implausible |

### Set 3 — `rc-q-a-9-1` repaired (target `It` → antecedent `A job`)

| Distractor | Exact | Grammar/semantic | Context | Distinct | Difficulty | Evaluation |
| --- | --- | --- | --- | --- | --- | --- |
| `pride` | Yes (`c2`) | Weak: abstract feeling, not placing agent | Medium (same paragraph, earlier sentence) | Yes | A2 appropriate | Fresh review flagged grammatical/semantic/implausible |
| `a routine` | Yes (`a`) | Weak: abstract by-product, cannot place a person socially | Low-medium (paragraph `a` vs target `c4`) | Yes | A2 appropriate | Review: grammatical true, semantic/context false → semantic + implausible defects |
| `a shared schedule` | Yes (`c4`) | Weak: prepositional-object/adjunct, not subject agent | High (same sentence) | Yes | A2 appropriate | Review flagged all three compatibility/plausibility defects |

### Set 4 — `rc-q-a-9-2` repaired (target `The skills` → antecedent `Work builds skill`)

| Distractor | Exact | Grammar/semantic | Context | Distinct | Difficulty | Evaluation |
| --- | --- | --- | --- | --- | --- | --- |
| `the plant` | **No** (passage has `A plant`, `d2`) | Would be weak (singular place vs plural skills) | High (`d2`) | Yes | A2 simple | Structural rejection `distractor_missing_from_passage` |
| `the town` | **No** (passage has `a town`, `d2`) | Would be weak (place vs capacities) | Medium-high (`d2`) | Yes | A2 simple | Structural rejection `distractor_missing_from_passage` |
| `the factory job` | Yes (`d3`) | Weak: singular job, not skills | High (`d3–d4`) | Yes | A2 simple | Structurally valid; never reviewed because set failed on B/C |

### Set 5 — `q-a-10-rc1` initial (target `she` → antecedent `Rosa`)

| Distractor | Exact | Grammar/semantic | Context | Distinct | Difficulty | Evaluation |
| --- | --- | --- | --- | --- | --- | --- |
| `a clinic` | Yes (`b4`) | Very weak: singular inanimate place, cataphoric (appears after target) | High (same sentence) | Yes (gender/animacy/agency) | A2 appropriate; too easy at C1 | Review flagged grammar/semantic/implausible |
| `medical records` | Yes (`b4`) | Very weak: plural inanimate object of “learned” | High (same sentence) | Yes | A2 appropriate; too easy at C1 | Same three defects |
| `inventory software` | Yes (`b4`) | Very weak: singular inanimate mass/object immediately after target | High (same sentence) | Yes | A2 appropriate; too easy at C1 | Same three defects |

### Set 6 — `q-a-10-rc1` repaired (target `she` → antecedent `Rosa`)

| Distractor | Exact | Grammar/semantic | Context | Distinct | Difficulty | Evaluation |
| --- | --- | --- | --- | --- | --- | --- |
| `the benefits office` | Yes (`a3`) | Very weak: singular place in earlier paragraph | Low-medium (paragraph `a`) | Yes | A2 simple | Structurally valid; not reviewed due set failure |
| `the grocery warehouse` | **No** (passage has `a grocery warehouse`, `b4`) | Weak semantically/place, same sentence after target | High | Yes | A2 simple | Structural rejection `distractor_missing_from_passage` (path D) |
| `a former supervisor` | Matches regex inside `A former supervisor's` (`c3`) — possessive surface, not standalone | Human singular could fit `she`, but later paragraph and different person | Low-medium (`c3`, after target paragraph) | Yes (Rosa named immediately before `she` in `b4`) | A2 simple | Not reviewed due set failure; possessive ambiguity remains a quality concern |

### Overall R06 distractor-quality conclusion

- **Exact phrase requirement:** All initial live candidate sets (Sets 1, 2, 5) satisfied exact-phrase lookup and the backend structural gate. Repairs broke exactness: `the plant`, `the town`, and `the grocery warehouse` were not exact passage phrases; `a former supervisor` is only a substring of a possessive surface. Therefore no final repaired set met “all three distractors exactly present”.
- **Plausibility/relevance/distinguishability:** All distractors were contextually relevant (drawn from target paragraph or nearby paragraphs) and distinguishable from the unique antecedent via grammar/agency/discourse order. However, they are generally weak semantic competitors (places/objects/abstract qualities for human or agent referents), and the independent reviewer consistently marked compatibility/plausibility false. No set achieved the backend’s five-criterion all-true pass.
- **Difficulty:** The C1 blueprint explicitly allocates R06 at `A2`; the items are consistent with that simple A2 elimination profile and the reviewer passed `difficulty_appropriate=true`. They would be **too easy for C1-level discourse discrimination**; the campaign did not produce a C1-challenging R06 despite the C1 paper context.

## 6. Remaining defects by pipeline stage

1. **Passage length/repair instability:** Model alternated between far-too-short and far-too-long outputs; candidate 2 was rejected after 372 → 1678 → 1037 words. Candidate 3’s first passage response also included extra top-level fields and was schema-rejected.
2. **R06 repair exactness failure:** Repair model paraphrased passage phrases (changed articles/possessives), violating `distractor_missing_from_passage`; this killed both repaired R06 attempts at structural validation.
3. **Independent R06 reviewer calibration/contract ambiguity:** Reviewer correctly resolves unique antecedents but systematically marks every competing distractor `grammatically_compatible=false`, `semantically_compatible=false`, `contextually_plausible=false`, causing mismatch defects on all distractors. Prompt/rubric or model adherence needs tightening (or reviewer contract clarification) before R06 items can pass at the reference-review stage.
4. **Repair/fresh-review gap on structural failure:** When the repaired candidate fails structural validation, no fresh review is requested (by design), so the iteration is wasted; the final attempt exhausted after one repair because `max_refinements=1` in the retry lifecycle.
5. **No downstream validation:** Because `question_feasibility` never passed for R06, no full question generation, evidence validation, full independent module review, or backend approval could run.
6. **Live difficulty vs C1 goal:** Even when valid A2 distractors are produced, they are substantially easier than C1-level items; the blueprint allocation should be considered if C1-level R06 discrimination is desired.

## 7. Artifact paths

- Campaign wrapper: `artifacts/reading-live-v260/live-20261228-r06-e2e/campaign.py`
- Ledger: `artifacts/reading-live-v260/live-20261228-r06-e2e/ledger.json`
- Provider checks: `artifacts/reading-live-v260/live-20261228-r06-e2e/provider-checks.json`
- All decoded generated content (all 15 responses): `artifacts/reading-live-v260/live-20261228-r06-e2e/all-generated-content.json`
- Raw wire captures: `artifacts/reading-live-v260/live-20261228-r06-e2e/wire/request-001.json` … `request-015.json`
- Lifecycle summaries/traces:
  - `artifacts/reading-live-v260/live-20261228-r06-e2e/lifecycles/c1-r06-gapgpt-deepseek-v41-json-20261228/summary.json` and `trace.json`
  - `artifacts/reading-live-v260/live-20261228-r06-e2e/lifecycles/c1-r06-gapgpt-deepseek-v41-json-20261228-retry1/summary.json` and `trace.json`
- Attempt journals (all attempts, failures, repairs, verdicts preserved):
  - `artifacts/reading-live-v260/live-20261228-r06-e2e/attempts/2026/12/28/attempt-0d08bc40-5f50-4ca1-8b30-6a48ad973033/`
  - `artifacts/reading-live-v260/live-20261228-r06-e2e/attempts/2026/12/28/attempt-eda305af-57df-4a2f-8202-5080e6f3d227/`
  - `artifacts/reading-live-v260/live-20261228-r06-e2e/attempts/2026/12/28/attempt-ccec4b70-920b-4cab-91fd-cf153e31b56f/`
- Deterministic regression: `backend/tests/test_reading_reference_quality.py` — **20 passed** (`RUN_LIVE_AI_TESTS=0 .venv/bin/python -m pytest tests/test_reading_reference_quality.py -q`)

## Appendix A — final passage state per candidate attempt

### Candidate attempt 1 final accepted passage (730 words, version `7a857727…`, from request 3)

**Work, Worth, and the Claims of Change**

[a] Factories close. Offices empty. A manager posts the news at noon, and within an hour the parking lot is half empty. Ana reads the message and calls her mother. This is the everyday face of economic change, often treated as progress that inevitably lifts everyone. I do not. Work is more than income: it gives a person a role, a routine, and a reason to be somewhere at eight in the morning. Take away the job, and something less visible disappears too. That view drives the argument here.

[b] For a century, steady jobs gave millions a firm footing. A single factory could support a whole town: the school, the church, the diner, the hardware store. Then automation and trade shifted the ground. Some gains went to owners and consumers, who enjoyed cheaper goods and higher returns. Some costs fell on workers and towns, which lost wages, population, and confidence. Both stories are true, and neither cancels the other. A fair argument must hold them together rather than choose the comfortable half.

[c] My first reason is simple but easily overlooked. Work builds skill, pride, and belonging. A job teaches a person how to be useful, and usefulness is confirmed by other people who depend on the work being done. It also places that person among others, in a shared schedule and a shared set of names. When the job goes, those goods often go too. They do not appear in paychecks, and no statistic records them. Yet they shape a life, and this loss is real even when the bank balance looks the same.

[d] Consider a concrete case. A plant closes in a town built around it. The factory job paid well. It also organized the week, from the Monday shift to the Friday whistle, and gave neighbors a shared purpose. Some workers retrain and move. Others stay and search, driving an hour for interviews that lead nowhere. The skills remain. They simply have no setting in which to be used. A call center opens with lower pay and watched, timed, scripted work. That is not the same. Ana learns this when her mother says, “Your father was somebody there.”

[e] An alternative view deserves a fair hearing. Economists say change creates new roles, and historically it often has. They point to cheaper goods for everyone, which help the poor most of all. They also note that workers can retrain, and many do, finding better-paid work in new sectors. This view has force: it explains why many gain and why blocking change can protect the wrong things. It does not explain why some places lose twice—first the work, then the young, who leave for cities and do not return. The claim is true in part but misses local weight.

[f] Yet I must qualify my own claim. Not every loss deserves a rescue, and nostalgia is a poor guide to policy. Sometimes a job is bad—dangerous, dull, or demeaning—and its disappearance may be a release rather than a wound. In that case, closing may help. The question is not “old or new,” nor “protect or adapt.” It is who bears the cost and who gets the gain, and whether anyone is counting. The argument must ask that question carefully. Otherwise it becomes sentiment, and sentiment persuades no one who was not already persuaded.

[g] The two views differ in implication. If work is only income, then cheaper goods and new jobs can settle the matter, and any remaining loss is merely transitional. If work is also identity, then a town can lose more than wages. It can lose its story: the way people describe themselves, the reasons they give for staying, the names on the memorial. The economist counts the first and calls it complete. The worker lives the second and is told it cannot be counted. A good reading must count both.

[h] My conclusion is therefore qualified. I do not oppose change, nor pretend that old jobs can be frozen in place. I oppose cost-blind change that records the gains and forgets the losses. Policy should protect income and dignity together, not one at the expense of the other. It should help people move, but also help places last through the transition. It should treat work as a material fact and a social one at the same time. Change is welcome. Its costs must be named, and named before the damage is done.

### Candidate attempt 2 last generated passage after second length repair (1037 words, from request 10; rejected out of range)

**The Quiet Muscle of Work**

[a] Maya worked at a shoe factory. She glued soles for eight hours a day. The plant made sturdy work boots for miners and farmers. Each finished pair moved down a long line, boxed and stamped for shipment. Maya and her coworkers often said the boots were built to last. When the company announced that the factory would move to a new town, many workers learned the news at the same time. Maya lost her job. The machines were loaded onto trucks within a month. The building that had once hummed with activity stood quiet by the end of the year.

[b] When a plant shuts down, the shock is personal as well as economic. Maya had helped build that factory for twelve years. She knew every crack in the floor and every shortcut between departments. She had trained younger workers and learned to read the machines by their sounds. The company said the move would cut costs and bring production closer to new markets. For Maya, however, the move cut her life in two. "Before" meant steady pay and a schedule she could plan around; "after" meant uncertainty about rent, groceries, and school supplies for her two children. The closure did not simply erase a job. It also weakened the routines and relationships that had supported her family for more than a decade.

[c] Retraining programs often promise a bridge to better work. They offer short courses in coding, welding, or elder care, sometimes lasting only a few weeks. For some workers, such courses do lead to new jobs. But the bridge works best for people who can afford to walk across it. It assumes reliable transport, flexible hours, and money for tuition, supplies, and childcare. Maya had two children and no car. The nearest training center was a bus ride and a long walk away. Evening classes clashed with her children's dinner and bedtime, and weekend sessions cut into the only hours she could earn cash. Even when the course was free, the hidden costs made attendance difficult. The problem was not a lack of willingness to learn. It was a lack of the practical conditions that make learning possible.

[d] Her neighbor, a former steelworker named Tom, did retrain. After his plant closed, he completed a certificate program in home health care. He became a home health aide and now visits elderly clients, helping them bathe, eat, and take medicine. The pay was lower than his old union wage, and the hours were sometimes unpredictable. Still, he said he liked the work. He said he now helped people instead of machines, and he valued the gratitude of families who depended on him. Yet he also admitted he could not have done it without his wife's steady job. Her salary covered the mortgage and health insurance while he studied and built a new schedule. Tom's experience shows that retraining can work. It also shows that it usually works when another income, another person, or another public support holds the bridge steady.

[e] Some economists argue that such transitions are natural. They call the process creative destruction. Old jobs vanish; new ones appear; the economy renews itself. This view has real evidence behind it. Entire industries have disappeared while new ones, from software to renewable energy, have grown. But the destruction is often fast, while creation is slow and uneven. A factory can close in a single afternoon; new firms may take years to hire at the same scale. The new jobs often pay less than the old ones. They may be part-time, temporary, or located in different regions. Workers who built their skills over decades cannot always wait for the theory to deliver. Nor can they easily move to where the new jobs are. The economist's clock and the worker's clock rarely tick at the same speed.

[f] Critics of retraining say it shifts blame onto workers. A person cannot retrain her way out of a collapsing local economy. If the jobs are not there, a certificate will not create them. Better policies, these critics argue, would protect wages, fund childcare, and support unions. Such measures address the structure of the problem rather than the individual's effort. Yet even sympathetic critics disagree about the best remedy. Some want universal basic income, which would provide a floor without tying support to work. Others prefer public jobs that guarantee employment in care, construction, or environmental repair. Still others emphasize stronger unemployment insurance and portable benefits. Each approach has strengths and risks. No single fix fits every town, and the disagreement itself shows how difficult it is to move from criticism to a workable plan.

[g] Maya eventually found part-time work at a grocery store. She stocked shelves and sometimes worked the register. She earned less than she had at the factory and lost her health insurance. The store offered no pension and few guaranteed hours. She said she felt invisible, as if the years she had spent building something had been erased from the record. Her coworkers were kind, but the work was not enough to restore what she had lost. Her story shows that retraining is not a cure. It is a tool, and tools work only in the right hands and under the right conditions. For Maya, the tool was available in theory but out of reach in practice. The gap between the promise and the result was not a personal failure. It was a failure of the supporting system around her.

[h] The real question is not whether workers can change. They can. Tom changed, and Maya kept searching for new ways to support her family. The question is whether society will change with them. A just transition would treat retraining as one piece of a larger puzzle. It would also address housing, transport, and bargaining power. It would make sure that a course leads to a job, that a job pays enough to live on, and that a town has not been abandoned by the industries it once depended on. Without those pieces, the bridge remains a promise that many cannot cross. The image is exact: a bridge is useful only if both ends are held up. If one end is missing, the bridge becomes a barrier rather than a path.

### Candidate attempt 3 final accepted passage (653 words, version `75165c19…`, from request 12)

**Rebuilding Work After the Factory Gates Close**

[a] Rosa turned off the sewing machine and heard the plant hooter die. That was at four o'clock on a Friday. By six, she had signed for a severance envelope and joined the queue at the benefits office. Her town, named Meridan, once made upholstery fabric for half the furniture chains in the country. The mill counted three thousand workers in 1990 and now counts none.

[b] Carmakers automated. Cheap imports arrived by container. Furniture firms moved their orders to towns where labour was cheaper and unions weaker, and Meridan's advantage in skilled hands dissolved almost overnight. Rosa herself retrained twice: she learned inventory software, then medical records, before a clinic closed and she returned to short shifts at a grocery warehouse. Her story is not unusual, and that is precisely what makes it a public problem rather than a private misfortune.

[c] The question that policy tends to frame as a shortage of jobs is in fact a shortage of transition. When a single employer collapses, the skills of hundreds of people do not become worthless; they become unreadable to the systems that hire. A former supervisor's twenty years of coordinating shifts rarely appears on an online application form, because the form asks for keywords, not judgment. What Meridan lacked was not capability but a mechanism for converting capability into recognisable credentials and credible introductions.

[d] Consider the training centre that opened beside the old mill in 2004. It promised to 'future-proof' the town with courses in coding and logistics. Enrolment was high for two years; completion was low. Trainees who had spent decades on production lines found sitting at screens all day alien, and local employers rarely hired graduates over applicants with recent experience. The centre's director later admitted that the curriculum had been designed by consultants who had never visited the town, a mistake that turned a reasonable idea into a wasted building.

[e] Contrast this with the credit union two streets away. It began offering small loans to laid-off workers in the same year. The staff knew every borrower; they assessed character and repair skills rather than credit scores alone. Several of those borrowers started small repair garages and upholstery workshops that survived when the large plants did not. The credit union did not create more jobs in the aggregate, but it changed who got to try, and that changed who succeeded.

[f] This is not an argument for cutting job-search obligations, nor for sentimentalising small business. Some workers cannot retrain, some towns cannot diversify, and the credit union's loans carried real risk. What it suggests is narrower but sharper: transition programmes succeed when they preserve a person's history instead of asking them to discard it. A curriculum aimed at strangers may raise enrolment figures while quietly wasting both public money and the remaining working years of people who were never given a fair assessment of what they already knew.

[g] Rosa eventually became a shift leader at the warehouse, the same role she had held at the mill under a different name. The work did not pay enough, and it did not restore the town. Yet it preserved her habits of planning and teaching others, and those habits kept a crew together through two difficult winters. Her dignity survived not because a programme rescued her but because one employer, briefly and imperfectly, recognised what her previous employers had trained and then abandoned.

[h] Places like Meridan are often discussed as problems of economic geography: capital moves, workers stay, and the two drift apart. A more honest account treats the gap as a failure of translation. The skills are there; the forums, references and institutions that once made them legible have gone. Rebuilding them is slower, less photogenic and more dependent on local judgment than most policy announcements admit. Yet without that work, the next plant closure will not merely end jobs. It will render the next Rosa unreadable to every employer who might have hired her.
