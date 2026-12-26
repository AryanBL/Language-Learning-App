# Muse Ember generation experiments: offline final analysis

All figures come from saved request and response artifacts. Corrected T1 has **four** object-schema responses in the directory, so all four are included. Earlier T1/T2 array-schema runs and requests without responses are excluded. No provider call was made for this analysis.

## Measurement and efficiency

System and schema lengths are Unicode character counts of the transmitted system message and compact JSON serialization of `response_format.json_schema.schema`. Input, completion, reasoning, total tokens and cost are the provider-reported `usage` fields. Nonreasoning completion = completion − reasoning. The script did not save a monotonic latency; latency below is the response-file mtime minus request-file mtime, an approximate end-to-end file interval. It includes local work and filesystem timing.

| Run | System chars | Schema chars | Input | Completion | Reasoning | Nonreasoning | Total | Latency est. s | Cost $ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 085600 T1 | 15,089 | 9,222 | 5,839 | 3,459 | 1,969 | 1,490 | 9,298 | 23.03 | 0.00 |
| 085925 T1 | 15,089 | 9,222 | 5,839 | 3,778 | 2,150 | 1,628 | 9,617 | 22.44 | 0.00 |
| 090048 T1 | 15,089 | 9,222 | 5,839 | 4,202 | 2,705 | 1,497 | 10,041 | 24.98 | 0.00 |
| 090421 T1 | 15,089 | 9,222 | 5,839 | 3,523 | 2,089 | 1,434 | 9,362 | 20.80 | 0.00 |
| 090835 T2 | 15,268 | 8,127 | 5,530 | 3,318 | 1,717 | 1,601 | 8,848 | 20.95 | 0.00 |
| 091015 T2 | 15,268 | 8,127 | 5,530 | 4,094 | 2,687 | 1,407 | 9,624 | 23.71 | 0.00 |
| 091150 T2 | 15,268 | 8,127 | 5,530 | 3,100 | 1,723 | 1,377 | 8,630 | 19.78 | 0.00 |
| 091726 T3 | 9,831 | 8,127 | 4,307 | 3,408 | 2,010 | 1,398 | 7,715 | 21.70 | 0.00 |
| 091954 T3 | 9,831 | 8,127 | 4,307 | 3,597 | 2,136 | 1,461 | 7,904 | 29.89 | 0.00 |
| 092054 T3 | 9,831 | 8,127 | 4,307 | 3,469 | 1,893 | 1,576 | 7,776 | 21.50 | 0.00 |


### Means and medians

| Metric | T1 mean / median (n=4) | T2 mean / median (n=3) | T3 mean / median (n=3) |
| --- | --- | --- | --- |
| System chars | 15,089 / 15,089 | 15,268 / 15,268 | 9,831 / 9,831 |
| Schema chars | 9,222 / 9,222 | 8,127 / 8,127 | 8,127 / 8,127 |
| Input | 5,839 / 5,839 | 5,530 / 5,530 | 4,307 / 4,307 |
| Completion | 3,740.5 / 3,650.5 | 3,504 / 3,318 | 3,491.3 / 3,469 |
| Reasoning | 2,228.2 / 2,119.5 | 2,042.3 / 1,723 | 2,013 / 2,010 |
| Nonreasoning | 1,512.2 / 1,493.5 | 1,461.7 / 1,407 | 1,478.3 / 1,461 |
| Total | 9,579.5 / 9,489.5 | 9,034 / 8,848 | 7,798.3 / 7,776 |
| Latency est. s | 22.81 / 22.73 | 21.48 / 20.95 | 24.36 / 21.70 |
| Cost $ | 0.00 / 0.00 | 0.00 / 0.00 | 0.00 / 0.00 |


### Percentage change (negative means fewer tokens or shorter interval)

| Metric | T2 vs T1 mean / median | T3 vs T2 mean / median | T3 vs T1 mean / median |
| --- | --- | --- | --- |
| System chars | +1.2% / +1.2% | -35.6% / -35.6% | -34.8% / -34.8% |
| Schema chars | -11.9% / -11.9% | +0.0% / +0.0% | -11.9% / -11.9% |
| Input | -5.3% / -5.3% | -22.1% / -22.1% | -26.2% / -26.2% |
| Completion | -6.3% / -9.1% | -0.4% / +4.6% | -6.7% / -5.0% |
| Reasoning | -8.3% / -18.7% | -1.4% / +16.7% | -9.7% / -5.2% |
| Nonreasoning | -3.3% / -5.8% | +1.1% / +3.8% | -2.2% / -2.2% |
| Total | -5.7% / -6.8% | -13.7% / -12.1% | -18.6% / -18.1% |
| Latency est. s | -5.8% / -7.8% | +13.4% / +3.6% | +6.8% / -4.5% |
| Cost $ | — | — | — |


T3 saves **1,223 mean input tokens (22.1%)** and **1,235.7 mean total tokens (13.7%)** versus T2. Versus T1, the savings are **1,532 input tokens (26.2%)** and **1,781.2 total tokens (18.6%)**. Reported cost is zero for all ten runs, so a cost percentage is undefined. The latency intervals do not show a reliable speed improvement with this small sample.

## Actual backend replay

Each object response was mapped to `GenerationDraft` deterministically using its saved allocation slots. T2/T3 mapping restored only slot, family, and the blueprint-fixed empty surrounding-punctuation setting. No generated educational text or answer was changed. Replay used `GenerationDraft.model_validate`, `assemble` (including reference resolution), and `validate_candidate(candidate, ctx, allocations)` with the current English screening context. The candidate ID was a deterministic UUID derived from the artifact directory.

| Run | Pydantic draft | Assembly / reference resolution | Canonical candidate | Exact rejection |
| --- | --- | --- | --- | --- |
| 20261214T085600Z-T1 | pass | pass | pass | none |
| 20261214T085925Z-T1 | fail | not_run | not_run | 15 × `string_pattern_mismatch`: MC option refs A–D and answer refs, in q-a-1, q-a-2, q-b-1 |
| 20261214T090048Z-T1 | pass | pass | pass | none |
| 20261214T090421Z-T1 | pass | pass | pass | none |
| 20261214T090835Z-T2 | pass | pass | pass | none |
| 20261214T091015Z-T2 | pass | pass | pass | none |
| 20261214T091150Z-T2 | pass | pass | pass | none |
| 20261214T091726Z-T3 | fail | not_run | not_run | 15 × `string_pattern_mismatch`: MC option refs A–D and answer refs, in q-a-1, q-a-2, q-b-1 |
| 20261214T091954Z-T3 | fail | not_run | not_run | 15 × `string_pattern_mismatch`: MC option refs A–D and answer refs, in q-a-1, q-a-2, q-b-1 |
| 20261214T092054Z-T3 | fail | not_run | not_run | 15 × `string_pattern_mismatch`: MC option refs A–D and answer refs, in q-a-1, q-a-2, q-b-1 |


The `Ref` contract requires `^[a-z][a-z0-9-]{0,31}$`. Four runs use uppercase multiple-choice references (`A`–`D`) and uppercase answer references. Each has 12 invalid option refs and three invalid answer refs. The exact failing locations in each rejected run are `questions[0,1,4].MULTIPLE_CHOICE.options[0..3].ref` and `questions[0,1,4].MULTIPLE_CHOICE.answer`; every error type is `string_pattern_mismatch`. The full per-error paths are in [validation-results.json](validation-results.json). Assembly and candidate validation are not runnable on those drafts without changing the model output. In the other six runs, assembly/reference resolution and full canonical candidate validation pass. Structural completeness (two passages, eight questions) alone therefore overstates backend compatibility.

### Remaining defects and limits

- The strict transport adapter removes string patterns from the model-facing schema. The reference case rule is therefore enforced only when Pydantic replays the output. T3 had this failure in all three runs, despite saving roughly 22% input tokens versus T2.
- The current screening allocation has five `R01` slots, one `R03`, one `R04`, and one `R05`. Several `R01` true/false prompts test a stated detail or local inference rather than overall meaning; `R03` sentence completions are often direct copying rather than vocabulary-in-context, and `R05` sentence completions are often factual lookup rather than organization. Examples: T2 q-a-3 asks whether returns occur only during opening hours (`R01`); T2 q-b-4 asks who a walking group is intended for (`R05`).
- Canonical candidate validation checks structural and deterministic content rules, including length, references, evidence, coverage and answer leakage. It does not establish semantic answer correctness, distractor quality, competency alignment, originality or fairness. No independent review or repair was run.

## Allocation mechanism and proposed improvement

`select_allocations` enumerates four-family multisets per passage subject to per-passage family caps and extractive quotas. It chooses the first two-passage family combination satisfying distinct-family, multiple-choice and selected/extractive mix rules. Independently, it enumerates competency multisets per passage and chooses the first combination satisfying band and module competency groups. It chooses genre/topic separately. Finally it zips each family tuple with its competency tuple by index. The independent enumeration and alphabetical multiset ordering cause recurring family–competency mismatches. Randomized mode shuffles choices but does not couple the two decisions.

Proposed initial compatibility matrix (✓ = permitted; an item must still prove the assigned reading action):

| Competency | MC | TFNG | MH | SC | SA | RI |
| --- | --- | --- | --- | --- | --- | --- |
| R01 gist | ✓ |  | ✓ |  |  |  |
| R02 explicit detail | ✓ | ✓ |  | ✓ | ✓ |  |
| R03 vocabulary in context | ✓ |  |  | ✓ | ✓ |  |
| R04 inference | ✓ | ✓ |  |  |  |  |
| R05 organization | ✓ |  | ✓ |  |  |  |
| R06 reference/cohesion |  |  |  |  |  | ✓ |
| R07 attitude/stance/purpose | ✓ | ✓ |  |  |  |  |
| R08 argument | ✓ | ✓ |  |  |  |  |
| R09 synthesis | ✓ | ✓ |  |  |  |  |


MC = multiple choice; TFNG = true/false/not given; MH = matching headings; SC = sentence completion; SA = short answer; RI = reference identification. For R09, require separated evidence spans; for R03, the wording must test meaning in context rather than copying. The matrix is a necessary compatibility filter, not a semantic validator.

Recommended allocator: enumerate feasible family tuples as today, then assign competencies **jointly to each family slot** using this matrix. Apply the existing per-passage and module competency coverage, family caps, extractive quotas, minimum distinct families, maximum MC units, and independent genre/topic rules before choosing a result. Shuffle feasible joint candidates for seed variation rather than shuffling families and competencies independently. Keep the allocation and seed in the request artifact.

An offline backtracking feasibility check used the proposed matrix, existing `family_counts`, `family_mix`, and `covers` predicates. It found a valid family–competency assignment for **10/10 seeds for each of the seven blueprints in both English and French (140/140 cases)**. Existing genre/topic selection can remain independent and was already feasible for these blueprints. This establishes existence under current structural constraints; it does not prove item-writing quality or that every arbitrary random draw succeeds without search.

## Recommended generation architecture

Keep the required slot-keyed object schema and deterministic reconstruction from T2. Retain the T2 prompt as the safer baseline until the uppercase-reference regression seen in T3 is addressed in model-facing constraints or instructions and then remeasured. Use the proposed joint allocator, followed by the existing Pydantic, assembly, and canonical candidate checks; a separate educational review remains necessary for semantic correctness and fairness. No production change is included in this report.
