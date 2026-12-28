# Reading v2.6.0 reference identification reliability

The December 28 C1 strict-schema lifecycle repeatedly rejected reference item `q-a-6` during assembly and refinement. The generator and refiner could select a new expression and antecedent based on textual occurrence. A quotation can be exact even when the passage provides no grammatical basis for the claimed relationship. The C1 JSON-object lifecycle ended during passage-length checks, before question generation. [December 28 campaign report](free-provider-live-campaign-report.md)

## Workflow

1. After passage-length validation and any passage repair, freeze the passage and build its sentence index once. Derive a passage version from the passage slot, title, ordered paragraph references and text, sentence-index version, and indexed spans.
2. Run a feasibility assessment for every allocated slot. Supply the entire frozen passage, the question family, competency, reading operation, difficulty, evidence scope, and any extractive word limit. The assessment identifies a distinct supported opportunity and cites indexed sentences. It also proposes reference candidates for the allocated R06 slot.
3. Resolve each proposed mention and its context locally before semantic review. Then ask the configured question model to resolve the target independently. The semantic review receives the full passage, target occurrence, supporting sentence IDs and four unlabeled options. It must identify the antecedent by text and location and explain why each distractor is plausible and ruled out.
4. Send the approved candidates and slot feasibility evidence to the question writer. Match each draft reference item to an approved target, antecedent, key, and exact distractor set for its slot. Assembly renders the learner prompt from the indexed occurrence and attaches the target, antecedent, supporting sentences, and reviewed explanation. The existing final blind item review remains an approval gate.
5. A passage that cannot support an allocated slot enters the existing bounded regeneration path with the same allocation. Scoped refinements keep the frozen passage and approved candidate set. A blind educational rejection retires the rejected relationship. If no approved alternative remains, the generation workflow seeks a new passage within its remaining budget.

## Contracts and validation

The preflight uses private response contracts for slot feasibility, reference proposals, and semantic verdicts. A proposal records its candidate and question slot IDs, pronoun or nominal reference type, exact target and antecedent mentions, paragraph and sentence IDs, supporting sentence IDs, and a grammatical explanation. The assessment and review responses echo the passage version. Recovery stores that version, the full sentence index, the feasibility rows, and the approved references and verdicts in the existing private review input.

The public module, scoring keys, database schema, question-slot assignments and weighted allocation retain their existing formats. Accepted modules continue to use their existing compatibility rules. A pending candidate without saved preflight evidence cannot complete approval through review recovery. The two preflight operations use the existing question model and count against the existing operation and HTTP budgets. A first pass for B2 or C1 now needs five operations, including passage generation and final review.

- Local checks require exact whole-word mentions in their declared sentences and paragraphs, unique target placement within the given sentence, antecedent order, valid context IDs covering both mentions, a supported reference type, and distinct passage-grounded option text. A narrow check rejects common weather uses of dummy `it`.
- Semantic checks reject ambiguity, unsupported relationships, insufficient context, independent antecedent disagreement, and distractors that either lack plausibility or remain defensible. An ambiguity finding or conflicting approved antecedents for the same occurrence blocks that occurrence.
- For R09 synthesis, feasibility and final evidence must span distinct paragraphs, and semantic review checks whether the contributions are necessary to the answer. R01 whole-passage items require distributed support. The complete passage and its original sentence IDs travel through authoring, refinement, and review.
- Assembly resolves spans against the same indexed text supplied during preflight. Recovery verifies the saved index against the frozen passage and checks that the stored reference item and scoring evidence still match an approved candidate.

## Offline verification

The regression fixtures cover valid pronouns and nominal references, incorrect and ambiguous antecedents, missing or clipped mentions, invalid evidence identifiers, unsupported relationships and dummy pronouns, competing plausible answers, invalid distractors, infeasible slots, cross-paragraph synthesis, and whole-passage interpretation. The synthetic lifecycle tests also exercise passage regeneration with the same allocation, a forged reference repair, selection of an approved alternative after review, and restoration of the saved index and evidence.

The offline Reading suite passed 197 tests. It skipped 40 PostgreSQL integration tests because `PROFILE_TEST_DATABASE_URL` was unset. Mocked transport tests covered strict JSON Schema and JSON-object responses for both preflight operations. Ruff and the Git whitespace check passed.

## Remaining semantic limitations

The local checks verify grounding and catch some obvious structural errors. Coreference, discourse interpretation, the plausibility of distractors, and the cognitive demand of a question still require semantic judgment. The preflight stages share the configured question model, so their errors can be correlated. The final blind reviewer provides another check. The supported reference shape is a uniquely locatable expression within a sentence with a short explicit prior antecedent. Cataphora, implicit or split antecedents, and some clause-level references fall outside that shape. Offline fixtures verify the gates and recovery behavior. Provider acceptance rates and semantic error rates after the change have not been measured.

**Live inference requests during this task were 0. No API credits were consumed.**
