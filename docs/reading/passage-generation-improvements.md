# Reading v2.6.0 passage generation and repair

The saved OpenRouter Super VL prose contained 183–351 words at a 6,000 completion
limit. The saved Kilo Super VL prose contained 280–373 words at a 3,000 limit.
Both had eight or nine paragraphs. All 16 Super VL responses finished with
`stop`, and the reported completions were 339–583 tokens. These recordings
support short developed output and ineffective expansion as observed failures.
They do not establish that increasing the ceiling or changing the wire format
would fix length. Kilo Auto's reasoning-only length termination is a separate
budget and routing failure. See the [operation ledger](live-evaluation-reconciliation.md).

The recorded requests used `response_format.type=json_object`. The system
prompt included the 600–750 word band, a 675 target, genre/topic, paragraph
range and allocation guidance. The injected schema's root was `passages`;
it contained passage slot, title and paragraphs. The user packet carried a
compact slot reference. The full-passage repairs included the previous prose,
actual counts in the instructions, a requested net addition and preservation
guidance. Nine such repairs were dispatched; none reached 600 words and two
failed typed validation. Some returned the same word count or reduced it.
Two further OpenRouter passage responses failed JSON decoding. The archive
cannot establish that either local normalization or structured output caused
the length failure. `Passage230` and `Bank230` are inherited class names.
The former was used for these passage packets. `Bank230` represents the
separate question and group wire shape within v2.6.0.

The word count was independently recomputed from decoded paragraph prose and
matched the recorded counts. The production implementation splits on
whitespace, counts tokens containing at least one alphanumeric character and
excludes the title. No paragraph-level word minimum was added.

The weighted allocator supplies the topic, genre, purpose and competencies.
The first passage request carries a development plan with an opening, related
content objectives, transitions, a conclusion, the allocated reading operations,
and advisory word targets that sum to 675 for the current blueprints. Narrative
plans develop events and consequences. Opinion and analytical plans develop
claims, qualifications and implications. Explanatory plans develop causes and
examples. The plan is generated locally and carried in the existing passage
request. The hard requirements remain 600–750 words, seven to nine consecutive
paragraph references, and strict v2.6.0 validation followed by blind review.

Length repair computes the distance to the blueprint target. For expansion it
favours paragraphs with the largest deficits against their advisory targets.
For compression it selects the paragraphs with the largest excess. Each selected
paragraph receives an advisory word change and a development objective. The
reply contains exactly those references and their replacement text. Missing,
duplicate and unexpected replacements fail. Stable references and unchanged
paragraphs survive assembly. Production rechecks full paragraph structure and
passage length before freezing and retains the original count, target, requested
scope, returned refs, new count, validation outcome and resource use. If a
replacement fails or the resulting passage is still out of range, subsequent
attempts remain within the existing repair, deadline and resource limits.
Questions use only the validated frozen text.

The 2,500 passage and repair defaults and 5,000 question default were retained.
A 600–750-word English passage usually fits comfortably inside 2,500 tokens
with its title, JSON and paragraph references when reasoning is controlled.
That is an engineering estimate, not model-specific tokenization evidence.
Reasoning can share the completion budget, as the Kilo Auto trace illustrates.
The local capability table provides documented limits for named routes.
Provider-reported usage, advertised ceilings, requested limits and inferred
usage remain separate.

Multi-stage assembly is deferred. A future bounded design can allocate
disjoint contiguous ref ranges from one shared plan, carry a common topic,
chronology, terminology and reading-operation map across sections, reject
missing, overlapping and unexpected ranges, then validate the assembled
passage before questions. It would require explicit stage budgets, durable
section checkpoints and review of cross-section cohesion. Single-call passage
generation with bounded targeted repair is the active v2.6.0 path.
