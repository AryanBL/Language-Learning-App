# Offline reviewer benchmark

`reviewer_benchmark.run` passes the blind public packet to a caller-supplied reviewer. No provider is configured by default. The fixtures cover a clean assessment, an incorrect key, ambiguity, unanswerability, unsupported inference, implausible distractors, multiple valid answers, leakage, difficulty, competency, advisory wording and invalid evidence.

`reviewer_benchmark.summarize` derives totals from per-run records. The positive class is a defective module. Correctness requires a decisive validated verdict. Inconclusive cases remain in the clean and defective denominators and outside the confusion matrix. Schema validity, contract validity, the final decision, and the reviewer's findings are recorded independently.

`evidence` scores the adjudicated support covered by each citation. A sentence ID can cover a shorter annotated excerpt from the same frozen location. Longer citations are split at frozen sentence boundaries, so an unrelated sentence still counts against precision. An annotated equivalent can satisfy a particular contribution without replacing the other evidence needed for synthesis. `exact_evidence` preserves the old coordinate comparison for replay. `evidence_on_unsolved` counts citations supplied for items that should have been marked unsolved. Scoring happens only after reference validation. Other plausible excerpts may still require human adjudication.

The production implementation uses one blind call with separate solving and criticism sections. Splitting a deterministic fixture response into two calls can exercise the same backend decisions without measuring changes in educational judgment. The archived live results do not establish that a second call improves accuracy enough to justify an additional dispatch.

The offline comparison reused the same clean response on the 12 corrected fixtures so both architectures received identical fixture output. One case was rejected for invalid author evidence before review. The combined and split designs made 11 and 22 mock calls, respectively, and produced identical measures.

| Measure | Both designs |
| --- | ---: |
| Schema-valid and contract-valid cases | 11 each |
| Correct, incorrect, inconclusive decisions | 4, 8, 0 |
| True positives, false positives, true negatives, false negatives | 2, 0, 2, 8 |
| Decision precision, recall and F1 | 100%, 20%, 33.3% |
| Clean acceptance and defective rejection | 2/2 and 2/10 |
| False-positive and false-negative rates | 0% and 80% |
| Answer accuracy | 106/110 |
| Evidence precision and recall | 135/135 each |
| Finding precision and recall | Undefined, 0/10 |

The clean fixture returns no findings. Its missed defects exercise false-negative accounting. Separate tests supply targeted fixture findings and assert the resulting rejection or advisory decision.

For historical comparisons, `historical_scope=True` reproduces the benchmark's earlier evidence scope, which omitted the frozen-index requirement for distributed whole-passage citations. The current benchmark supplies the frozen index to the shared validator. `campaign=True` selects the archived inputs and labels from the earlier benchmark. The Task 3 report documents their original replay. [Task 3 report](task-3-reviewer-refinement-report.md)

[Archived Kilo benchmark](archive/reviewer-benchmark-kilo-supervl-20261227.md)
