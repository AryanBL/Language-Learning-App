# Offline reviewer benchmark

`reviewer_benchmark.run` passes the blind public packet to a caller-supplied reviewer. No provider is configured by default. The fixtures cover a clean assessment, an incorrect key, ambiguity, unanswerability, unsupported inference, implausible distractors, multiple valid answers, leakage, difficulty, competency, advisory wording and invalid evidence.

`reviewer_benchmark.summarize` derives totals from per-run records. The positive class is a defective module. Correctness requires a decisive validated verdict. Inconclusive cases remain in the clean and defective denominators and outside the confusion matrix. The report includes provider, contract, model, backend projection and ground-truth categories. Exact evidence scoring compares source locations with adjudicated fixture spans. Alternate correct evidence can require human adjudication.

The production implementation uses one blind call with separate solving and criticism sections. Splitting a deterministic fixture response into two calls can exercise the same backend decisions without measuring changes in educational judgment. The archived live results do not establish that a second call improves accuracy enough to justify an additional dispatch.

The comparison reused the same clean response on 12 cases so both architectures received identical fixture output. One case was rejected for invalid author evidence before review. The combined and split designs made 11 and 22 mock calls, respectively, and produced identical measures.

| Measure | Both designs |
| --- | ---: |
| Schema-valid and contract-valid cases | 11 each |
| Correct, incorrect, inconclusive decisions | 4, 8, 0 |
| True positives, false positives, true negatives, false negatives | 2, 0, 2, 8 |
| Decision precision, recall and F1 | 100%, 20%, 33.3% |
| Clean acceptance and defective rejection | 2/2 and 2/10 |
| False-positive and false-negative rates | 0% and 80% |
| Answer accuracy | 103/110 |
| Evidence precision and recall | 123/123 each |
| Finding precision and recall | Undefined, 0/9 |

The clean fixture returns no findings. Its missed defects exercise false-negative accounting. Separate tests supply targeted fixture findings and assert the resulting rejection or advisory decision.

[Archived Kilo benchmark](archive/reviewer-benchmark-kilo-supervl-20261227.md)
