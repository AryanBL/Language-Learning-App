# Reading opportunity discovery and blueprint verification

This report records an earlier v2.6.0 blueprint. See the [current Reading runtime guide](README.md) for active limits and recovery behavior.

## Verified blueprints

Both blueprints come from commit `055767f` on `reading-skill-revise`. Each specifies 600–800 prose words inclusive, with a target of 675, 7–9 paragraphs, and ten scoring units.

| Level | Canonical file | Version | SHA-256 |
| --- | --- | --- | --- |
| B2 | [B2.yaml](../../backend/app/skills/reading-diagnostic/blueprints/B2.yaml) | `2.6.0` | `3e0a14142083c657c52790e25c2fa1637793957d0ce30701f34228c0aff605ae` |
| C1 | [C1.yaml](../../backend/app/skills/reading-diagnostic/blueprints/C1.yaml) | `2.6.0` | `3d175bf372b3cd4a47745164bbbc897956a4c0e2343ed518bada608c80a404d9` |

The file loader verifies the raw bytes before parsing the named blueprint. It checks the ID, level, version, passage policy, quotas and competency constraints. The only other B2/C1 YAML files found belong to Writing. The Reading loader has one canonical path per level and shares file contents only during the construction of a configuration snapshot.

The worker, single-session runner, campaign and learner-session creation use the same loader. The campaign starts with a shared configuration snapshot and selects the corresponding blueprint for each level. Stored configurations must match the verified blueprint definitions, hashes and operation manifests. A same-version snapshot with a 750-word ceiling or older allocation rules fails validation. Pending review checkpoints from the prior opportunity contract cannot resume, and recorded wire traces use format 3. Historical artifacts remain available for analysis.

An in-flight generation uses its resolved operation contexts even if the files change on disk. A later generation or recovery resolves the files again and rejects a mismatch. Stale active learner attempts fail configuration validation. Completed learner reports retain their recorded history. Module provenance, attempt journals, campaign summaries and final reports identify the version and hashes used.

## Discovery and feasibility

Discovery receives the full frozen passage as indexed sentences, the current blueprint, the assessment constraints, and competency-to-family compatibility. Each candidate contains an ID, competency, one possible family, intended difficulty, distinct concept, reasoning operation, paragraph refs, supporting sentence IDs, a brief explanation and a preliminary feasibility status. A grouped item carries its task ID. The initial target is 12–16 and the hard cap is 16. A smaller pool is valid if it supports the assessment.

Independent feasibility review reads the complete passage and the candidates. It resolves the defensible answer, cites sufficient evidence, checks the competency, reasoning operation, format and difficulty, and determines whether the required alternatives are realistic. It returns a concise verdict or an actionable rejection code and reason. Duplicate reasoning, repeated concepts and answer leakage can be reported as conflicts between candidates. The backend checks stable IDs, evidence scope, answer format, and complete groups before allocation.

If an approved pool cannot satisfy the blueprint, a budgeted supplemental pass can add up to six fresh candidates across the same frozen passage. It receives prior IDs, approval and rejection outcomes, and directly identifiable coverage gaps. An independently justified passage revision is limited to one scoped patch after feasibility failure. A changed passage receives fresh discovery and review, with new sentence IDs in rewritten paragraphs.

## Allocation, authoring and repair

The backend selects ten approved opportunities using a bounded deterministic search. It preserves the exact difficulty quotas, competency coverage, format compatibility, scoring rules, family caps, extractive limits, and eligibility of complete grouped packages. Multiple selected questions may share a family. Unsupported families may be omitted. Conflicting concepts and questions that disclose one another’s answers are excluded from the same allocation.

| Item difficulty | B2 passage | C1 passage |
| --- | ---: | ---: |
| A1 | 2 | 2 |
| A2 | 2 | 1 |
| B1 | 2 | 1 |
| B2 | 1 | 2 |
| C1 | 1 | 2 |
| C2 | 2 | 2 |

B2 requires R04, R07 and R08, plus at least one of R01, R02, R03, R05 or R06. C1 requires R04, R05, R07, R08 and R09. Each blueprint retains its declared family and extractive limits, and each bank module still supplies ten scoring units to the twenty-unit weighted assessment.

Question authoring gets the selected concept, reasoning operation, evidence, format, difficulty and independently resolved answer. It writes the actual questions, distractors and shared matching banks. Distractors should reflect realistic learner errors at the assigned level. The final blind reviewer solves every question and checks each alternative against the stem and passage. The backend requires a structured determination and evidence for each incorrect option in a solved item. Reference alternatives additionally require grammatical and semantic fit.

For reference identification, feasibility checks the target and antecedent together. The backend resolves their exact text from indexed offsets and derives stable span IDs. Authoring proposes verbatim passage phrases as alternatives. Assembly extracts their text from the same passage and records the option-to-span mapping. The final reviewer checks whether each alternative fits and whether the context rules it out. A repair can change one distractor while retaining the target, antecedent and unaffected options.

A rejected opportunity or question records the error code, item ID, rejected content, explanation, relevant evidence, required correction, immutable fields and available approved alternatives. Scoped repairs preserve the passage, unaffected items and existing matching banks. A replacement keeps competency and difficulty, trying the current family first. A matching replacement must preserve its complete group and bank. Every semantic repair receives a fresh full independent review before approval.

## Expected inference and payload impact

A clean ten-item module still takes five logical calls. A clean B2/C1 campaign takes ten. One supplemental discovery and review adds up to two calls. A scoped question repair and fresh review add two. A passage revision after failed allocation adds up to three, for revision, rediscovery and feasibility review, before authoring resumes. All recovery draws on the existing per-module operation, HTTP and deadline budgets.

The combined default discovery and feasibility completion-token ceilings decreased from 21,000 to 9,000, about 57%. Discovery now returns a short concept record per candidate. Feasibility returns one concise verdict per candidate. The detailed alternatives and option-by-option judgments are confined to the ten selected questions. The stateless requests each carry the full indexed passage once. On a recoverable truncation or timeout, opportunity discovery can retry with a smaller bound and feasibility requests shorter verdicts. The pipeline records request and output size, latency, truncation, and the stage and code of a failure.

## Verification and limitations

Deterministic tests cover both blueprint identities and word policies, stale and swapped files, persisted snapshots, pinned generation, campaign parity, compact inventory bounds, evidence and full 800-word context, supplement and replacement, matching-group integrity, ambiguous and duplicate opportunities, exact reference spans, independent distractor review, scoped repair, timeouts and truncated JSON. The tests were prepared and left unexecuted. No inference, API preflight or credential access was performed.

Provider token usage, latency and acceptance rates were not measured. Semantic difficulty and plausibility depend on the independent reviewer. A bounded search may exhaust its budget before finding a legal allocation. A frozen shared bank limits grouped replacements. An incompatible saved checkpoint requires a new generation session.
