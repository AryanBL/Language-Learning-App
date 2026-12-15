# Question families

A scoring unit has one independently answerable response. A group can share a heading bank or instructions. Count each scorable match, never the group itself. Use the family constraints in the selected blueprint and the general [item-writing rules](item-writing-rules.md).

## MULTIPLE_CHOICE

Use exactly four options, with unique local option references `a`–`d` and exactly one defensible answer. The `options` array always holds those four entries and `answer` is always one of their references; an empty or short `options` array, or an `answer` of `TRUE`, `FALSE` or `NOT_GIVEN`, is invalid for this family because those codes belong to TRUE_FALSE_NOT_GIVEN. Make distractors plausible before reading, then demonstrably wrong or unsupported given the passage. Keep phrasing parallel and avoid grammatical, length, position or formatting cues, duplicate meanings, and catch-all choices such as “all of the above.” Return the selected option reference and anchor the distinction in the passage.

## TRUE_FALSE_NOT_GIVEN

Use the stable response codes `TRUE`, `FALSE` and `NOT_GIVEN`, with display labels supplied by Python. This family carries only `judgment`; it never carries `options` or `answer`. TRUE requires passage support. FALSE requires passage contradiction. NOT_GIVEN requires that the complete passage supplies neither. Preserve the proposition's subject, scope, time and qualifiers when checking. Record every searched paragraph reference and explain why neither relation holds for NOT_GIVEN. A missing quote or one isolated paragraph cannot justify absence. Outside knowledge supplies neither support nor contradiction.

## MATCHING_HEADINGS

Use passage-scoped paragraph and heading references. Each target paragraph produces one unit. Supply extra plausible headings, ensure one defensible heading per paragraph, and avoid unique-use or elimination cues where feasible. State whether headings can be reused. Prefer allowing reuse so one answer does not determine another. Evidence explains why the heading reflects the paragraph's overall function or main idea.

## SENTENCE_COMPLETION

Provide one clear gap. The backend attaches the blueprint word limit. The answer is a bounded extract that fits the sentence without requiring the learner to rewrite it. Supply the explicit frozen accepted normalized variants and an exact supporting excerpt.

## SHORT_ANSWER

Ask for a narrowly defined fact or phrase from the passage under the blueprint's public word limit. Provide an exact supporting excerpt and explicit accepted normalized variants. Require a short extract even when the passage is advanced.

## REFERENCE_IDENTIFICATION

Ask what a specific expression refers to. Public data identifies the source expression and the selectable choices or spans. Quote the exact expression and referent in their named paragraphs. The evidence must support the link, such as an expression span plus an antecedent span, rather than only naming the antecedent. Classify both selection modes as selected response.
