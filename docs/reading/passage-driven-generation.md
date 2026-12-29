# Passage-driven generation in Reading v2.6.0

A B2 or C1 bank module contains one original passage of 600–800 prose words, inclusive, 7–9 paragraphs, and ten scoring units. The complete assessment pairs one module at each passage level. Item difficulty is assigned separately from passage level and competency. The scoring weights, placement thresholds, and twenty-unit assessment are unchanged.

## Architecture and blueprint

The worker begins by choosing the genre and topic. It writes, measures and validates the passage, then freezes its text and sentence coordinates. Opportunity discovery examines the entire passage as one batch. Each proposal identifies its concept, required operation, competency, intended difficulty, potential families, correct answer, exact supporting locations, context scope, and any distractor misconceptions and elimination evidence.

Opportunity review receives the complete passage and independently solves the proposed probes. Its packet contains the candidate formats, task assignments, wording, target occurrence when relevant, and available options. The correct answer, proposed evidence, and distractor rationale stay outside this packet. The review estimates difficulty, identifies necessary reasoning, validates the answer and alternative interpretations, and flags duplicate concepts and clues between candidates. The backend checks the returned answers, evidence and option evaluations before admitting proposals to the approved pool.

The constrained search uses independently rated evidence and question quality to choose complete tasks and distinct opportunities. When several formats are viable, it uses the reviewer's format ranking within the overall assessment constraints. It enforces difficulty quotas, competency coverage, format compatibility, family limits, extractive limits, and at least three families. Families can repeat and formats with weak support can be omitted. For example, an authorial stance can be assessed through multiple choice or a writer-claim judgment when the passage supports that format.

| Item difficulty | B2 passage | C1 passage |
|---|---:|---:|
| A1 | 2 | 2 |
| A2 | 2 | 1 |
| B1 | 2 | 1 |
| B2 | 1 | 2 |
| C1 | 1 | 2 |
| C2 | 2 | 2 |

B2 still requires R04, R07 and R08, plus at least one of R01, R02, R03, R05 or R06. C1 still requires R04, R05, R07, R08 and R09. These are the existing declared blueprint groups. The old fixed blocks additionally sampled all nine competencies as a side effect of assigning formats in advance. Optional competencies now depend on the passage. For example, C1 still needs a genuine synthesis opportunity. A passage that cannot supply a required competency needs targeted revision or rejection.

## Authoring and blind review

Question authoring gets the selected blueprints and indexed passage in one batch. Local probes identify the target sentence and neighboring context. Cross-paragraph blueprints supply the relevant contributions. Main-argument, authorial-stance, synthesis and absence tasks can use the complete passage. The backend resolves answer spans from the frozen source, checks that the authored answer stays aligned with its blueprint, and checks pins, shared banks and evidence before review.

A selected blueprint could ask the generator to write a C1 multiple-choice item about whether the writer treats a rise in visits as evidence for expansion. It would specify R07, require distinguishing an observation from the writer's recommendation, cite the discussion of visits and the later qualification, and require an answer that preserves the writer's conditional support for a trial.

For that item, a scope-distortion option might claim that increased visits justify expanding to every branch. A reader who notices the rise and misses the qualification could choose it. The passage would need to limit the recommendation to a trial. An A2 explicit-detail item might instead offer a nearby appointment time attributed to the wrong service. The text must let the learner distinguish the two services directly. Distractors should reflect realistic errors at their intended difficulty.

Reference discovery evaluates the target and its competing antecedents together. The model identifies the sentence and character range for the target, antecedent and each distractor. The backend extracts their exact text and preserves the chosen occurrence. The reviewer checks agreement, semantic compatibility, contextual plausibility and uniqueness before an item can be authored.

The final reviewer sees the complete passage, final wording, response instructions and options. It solves every question independently and supplies evidence, ambiguity and difficulty findings, and option evaluations. The backend compares its answers with the author keys. A revised question always goes through this same full review.

## Rejection and recovery

The attempt journal records passage versions, proposals, option evaluations, discarded opportunities, chosen assignments, authored and independently derived answers, repairs, and verdicts. It keeps human-readable local-time timelines and redacts credentials.

A scoped repair packet can carry a record like this example.

```json
{
  "code": "review_distractor",
  "slot_id": "q-a-9",
  "option_id": "b",
  "opportunity_id": "o-16",
  "rejected_content": "The expansion should begin at every branch immediately.",
  "reviewer_explanation": "Paragraph D explicitly limits the proposal to a trial. The option is too broad for the C1 distinction this stem asks the reader to make.",
  "required_correction": "Replace option b with a defensible misconception that careful reading rules out.",
  "editable_fields": [["options", "b"]],
  "immutable_fields": ["passage_version", "competency", "difficulty", "unaffected_slots"],
  "alternative_opportunities": [
    {"id": "o-19", "concept": "Conditional support after the trial", "families": ["MULTIPLE_CHOICE"]}
  ]
}
```

The packet also carries passage context and independent evidence when available. Deterministic canonicalization handles unambiguous schema and extraction details. When possible, repair targets the affected field. Repeated defects can retire an opportunity and select an approved replacement. The backend tries the existing family before allowing a compatible alternative, while pinning unaffected slots and keeping the coverage and quotas. A reference option may be replaced using an independently approved variant of the same relationship. A shared task can be reassigned as a complete package when its bank stays intact. If the pool cannot satisfy the blueprint, the worker can make one targeted opportunity-related passage revision when the reviewer supplies a repair objective and the budget permits it. The revision invalidates the entire prior opportunity pool and retires sentence IDs in rewritten paragraphs.

The updated blueprint hashes and versioned opportunity checkpoint prevent reuse of earlier fixed-slot artifacts in generation and recovery. Replay traces use format 2. Earlier configuration snapshots that still embed fixed blocks require a fresh current configuration to generate or recover content.

## Inference operation counts

These counts are per ten-item bank module and assume valid responses with no transport retry.

| Path | Operations |
|---|---:|
| Clean acceptance | 5 |
| Complete B2/C1 pair accepted on the first attempt | 10 |
| Single passage-length patch, followed by acceptance | 6 |
| One question repair or opportunity replacement and re-review, followed by acceptance | 7 |
| One field repair, then a replacement and fresh reviews, followed by acceptance | 9 |
| Discovery returns no structurally valid probes | 2 before rejection |
| Qualification finishes with no feasible combination and recovery is unavailable | 3 before rejection |
| One opportunity-related passage patch, fresh discovery and qualification, then acceptance | 8 |
| Same path with the revised passage still unable to support allocation | Up to 6 before rejection |

The configured operation, HTTP, deadline and recovery limits still apply. The default module operation cap is ten. The discovery and qualification batches have separate configurable output token ceilings. Qualification uses the configured review role. Actual provider token usage and acceptance rates require separate live validation.

## Offline verification

The Reading and diagnostic-routing run passed **311 tests**. It skipped **55 PostgreSQL-dependent tests** because a disposable local database was unavailable. The passing tests cover both blueprint lifecycles with a mocked bank, independent wire packets, archived reference failures, exact spans, allocation constraints, scoped option edits, opportunity replacement, and fresh review after repair. Weighted scoring and placement cutoffs also passed. All verification used offline fixtures or mocks.

Ruff and the Git whitespace check passed. The targeted mypy check reported ten existing errors, compared with thirteen on the branch baseline.

## Limitations

The allocator searches a bounded pool of up to 32 opportunities and caps the number of search nodes. It keeps the best valid combination found within that bound. Semantic duplicates, plausibility and difficulty still depend on independent model judgment. The available pool and frozen group-bank rules limit the replacements the backend can make. Moderately overlapping evidence is allowed when each question serves a distinct purpose.
