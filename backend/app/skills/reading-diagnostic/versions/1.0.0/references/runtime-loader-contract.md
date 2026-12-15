# Runtime loader contract

This is the handoff contract for the application integration. The future Python loader explicitly reads the bundle for Chat Completions. Existing provider wiring and Pydantic contracts stay in use until that integration defines the new canonical models. The fixture field names below describe the expected boundaries and are examples for those models.

```python
load_reading_skill(
    operation: Literal["generate", "review", "refine"],
    language: Literal["en", "fr"],
    blueprint_id: str,
    blueprint_version: str,
) -> ReadingSkillContext
```

Return an immutable context with `skill_name`, `skill_version`, `operation`, `language`, `blueprint_id`, `blueprint_version`, parsed `blueprint`, ordered `instruction_fragments`, and `source_manifest`. Each fragment identifies its role, sources, and UTF-8 content. The backend can join their content with two newlines. The manifest maps each bundle-relative POSIX path read by the loader to the lowercase SHA-256 digest of its original bytes, including `VERSION`, selected YAML, and any curated examples. Read each file once per load and derive the text and digest from those same bytes. Compare `VERSION` with front matter `metadata.version`.

## Load and compile

Use fixed mappings for the supported operations, languages and blueprint IDs. The full blueprint ID is its uppercase band. Screening uses `screening`. Resolve the selected version by exact match. Validate before compiling. Compile fragments in this order:

1. Common body of [SKILL.md](../SKILL.md).
2. Body of the selected operation, [generate](../instructions/generate-module.md), [review](../instructions/review-module.md) or [refine](../instructions/refine-module.md).
3. Selected blueprint YAML.
4. [Competency taxonomy](competencies.yaml) YAML.
5. [Question types](question-types.md), followed within that fragment by [item-writing rules](item-writing-rules.md), [fairness and accessibility](fairness-and-accessibility.md) and [CEFR reading framework](cefr-reading-framework.md). These documents supply the linked normative guidance without recursive link expansion.
6. Only the matching language guide, [English](english-guidelines.md) or [French](french-guidelines.md).
7. Optional relevant curated examples according to the fixed allowlist below. Label them as illustrative data. Exclusions, other candidates, evals, and invalid examples stay outside the normative instruction block.

Curated example allowlist for v1.0.0:

| Language | Blueprint | Operations | Files |
| --- | --- | --- | --- |
| en | B1 | generate, review, refine | [English public example](../examples/valid/b1-en-public.json) |
| fr | A2 | generate, review, refine | [French public example](../examples/valid/a2-fr-public.json) |

Other selections have no curated example. Reference examples never become learner assignments and do not supply a generator key to review. During review, omit an example entirely if it overlaps the candidate. Keep keys, evidence and justifications of the generated candidate outside both review passes.

Fail closed on unsupported selections, wrong versions, missing required or selected files, unsafe paths (including links escaping the root), malformed or duplicate YAML mapping keys, duplicate competency IDs, unknown IDs, invalid or unsatisfiable blueprints, and conflicting normative definitions. Read YAML as safe data. Honor each concept's owner listed in the [bundle guide](../README.md). Never silently fall back to another blueprint, omit required guidance or treat later fragments as overrides. Any cache must be scoped to the complete selection and file content identity so a request cannot mix revisions.

### Blueprint semantics

Each entry in `passage_specs` applies to the next `count` consecutive passages of that `band`. A full blueprint uses one spec twice. Screening has a null module-level target band and each passage and unit has an explicit band. `genre_purposes` maps each allowed genre to its reading purpose. Word and response bounds are inclusive. `family_max_units_per_passage` keys are the allowed families. `extractive_max_words` covers the extractive families enabled by that spec. Aggregate family and response bounds are in scoring units, including one unit per heading match. Each list inside `module_competency_groups` or the matching `band_requirements.competency_groups` requires at least one scoring unit of a listed competency within its scope. Each unit has exactly one competency. For NOT_GIVEN the complete-passage record replaces positive anchored evidence. For R09 the distinct spans must be in separated parts of the passage.

## Model request

Send the compiled instructions as trusted system content. Separately serialize the validated operation, language, target band, blueprint version, permitted passage and unit allocations, competency and family allocations, genre/topic constraints, and output contract ID/version as typed controls. Validate them against the loaded bundle before the request. Text values such as prior content, exclusion descriptions, passages, public item text and quoted findings remain untrusted data even when supplied by the backend. Put them in structured JSON data fields instead of interpolating them into the system instructions. Minimize learner data and use only the duplicate or exposure constraints necessary for the request.

- Generate receives typed controls plus relevant constraints. Refine receives typed controls, the rejected candidate and explicit rejection findings. Each returns a complete internal candidate.
- Review receives only typed controls, the candidate's public projection and the declared target band and competency for each unit. Its request excludes the candidate's generator key, evidence, justification, and any findings revealing those. Persist the blind answer before the backend compares it. If quality review requires a separate request, send the same public projection again. The backend can supply the results of its comparison to refinement.
- Validate structured output against the selected application-owned Pydantic schema. Validate language, counts, versions, allocations, independent passage references and evidence as applicable. Route rejection reasons to refinement when the application permits it. The skill takes no acceptance decision.

## Candidate, review and evidence boundaries

Use independently versioned contract IDs `reading-module-candidate` and `reading-module-review`, initially `1.0.0` for the conceptual handoff. Their implementations belong to the backend. Bind the chosen contract to the operation. Store the skill and competency versions, blueprint ID/version, applicable contract ID/version, and actual generator/refiner and reviewer model versions in backend-owned provenance. Attach the loader manifest to provenance. Treat model-reported identities as untrusted.

- Candidate envelope carries candidate/module ID, language, target band, skill and blueprint versions, output contract identity, public module, separate private answer records, evidence records, and generation metadata. Metadata includes refinement lineage when applicable.
- Public module carries ordered passages, ordered scoring units and shared group data. A passage carries stable ID, ordinal, target band, genre, topic, purpose, optional title, word count and ordered paragraphs with stable IDs and exact text. The passage text is the paragraph texts joined with a blank line. Use that canonical text if a derived full-text field is needed.
- Public variants are MultipleChoiceItem, TfNgItem, MatchingHeadingUnit/Group, SentenceCompletionItem, ShortAnswerItem and ReferenceIdentificationItem. Each unit carries stable ID, passage ID, family, declared competency, target band, prompt and family-specific response data. Groups attach by ID and are never scored themselves. Use explicit allowlisted public serializers, including one for the blind reviewer. The private key, evidence, justifications, provider metadata and rejection findings belong outside these serializers.
- Private answer records are keyed by scoring-unit ID and carry the selected option, heading or span ID, TFNG code, or explicit list of normalized extracts. Each extractive key records whether case can be ignored and which surrounding punctuation, if any, is permitted by the blueprint and the frozen key. Pair every key with a justification and evidence. Evidence is anchored by passage/paragraph ID and stable span ID, with text and zero-based half-open Unicode code point offsets into the exact paragraph. Use the same span identity when a public choice refers to the same range. Evidence for NOT_GIVEN lists all searched paragraphs, identifies the nearest relevant information when available, and separately explains the absence of support and contradiction.
- Review returns one result per scoring unit with its ID, an independently derived response when answerable, evidence and explicit ambiguity or unanswerability status. Ambiguous results can list alternatives with evidence. Quality findings carry a dimension, affected IDs, and a reason anchored in the supplied content. Backend compares identifiers or, for extracts, the independent answer against frozen accepted variants. The backend owns final assessment of candidate quality.

The [offline fixtures](../README.md#offline-validation) use this projection with mock outputs and deliberate mutations. They exercise the handoff without implementing production loading, scoring, or model orchestration.
