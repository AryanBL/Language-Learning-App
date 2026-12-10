# Item writing and evidence

- State the reading action clearly. A competent reader should need to use the passage, with the intended competency doing the work. Compare the item to the declared construct and difficulty as well as the passage.
- Attach evidence to the smallest sufficient stable span or set of spans. For gist or heading matching, cite the portion supporting the overall interpretation. For synthesis, cite separated spans in one passage and explain their relationship. For absence items, use the whole-passage search in [question types](question-types.md).
- Solve using the assigned passage alone. Inspect every other prompt, option, heading and passage for facts or wording that reveal the answer. Reject circular dependence and cues such as another item's keyed answer embedded in a distractor. Reusing the same fact for two different items can produce dependent evidence.
- Keep distractors comparable in language burden. Avoid accidental keyword matching, external facts, specialist jargon, or instructions that demand more language than the construct.

## Extractive answer normalization

For English and French, apply Unicode NFC, trim, and collapse repeated whitespace where harmless. Map ASCII and typographic apostrophes to the same form where harmless. Case-fold only when case does not change meaning, then preserve NFC in the result. Strip harmless surrounding punctuation only when the blueprint enables it and the frozen key permits the specific characters. Use the same comparison for the response and each accepted variant.

Preserve accents, ligatures, internal punctuation and lexical hyphens. A contiguous apostrophized or hyphenated word counts as one word. Use whitespace-delimited tokens for passage lengths and response limits, excluding standalone punctuation tokens and the optional passage title. The same count applies to every accepted variant. Represent permitted orthographic variants explicitly in the frozen key. Spelling approximations, unspecified synonyms, edit distance and semantic grading are outside this extractive contract. Where writing mechanics are incidental, accommodate them in the frozen key or redesign the question to use selection.
