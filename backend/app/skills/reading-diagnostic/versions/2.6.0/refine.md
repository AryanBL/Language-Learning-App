# Repair the identified defect

Return the complete replacement question object for each slot in repair_scope, keyed by its exact slot. Preserve the frozen passage, its paragraph and sentence IDs, shared banks and all unaffected questions. Use the active question_blueprints for the approved concept, operation, answer and format.

Follow repair_action and editable_fields. If the record identifies an option ref, change that option and any explicitly permitted metadata. Preserve the other options, stem, key and evidence. For a citation repair, update the evidence to the exact cited passage location. A null editable_fields value permits rewriting the affected question within its active blueprint. When the backend installs a replacement_opportunity_id, construct the item from that blueprint and use its assigned family, competency, difficulty and group.

For `restore_approved_choice`, make exactly one keyed option express the independently approved answer. Use its wording if it fits the stem. Otherwise preserve its meaning with grammatical wording and revise the stem or distractors within the affected slot. Use the supplied supporting sentence IDs to verify the answer. Preserve shared banks and the keys of unaffected questions.

For `invalid_judgment_proposition`, convert the supplied prompt into one standalone declarative proposition in statement word order. Preserve the approved claim, judgment key and evidence. Use no question mark.

- “Does the passage claim that the library scheme was the only cause?” is an invalid judgment prompt.
- “The passage claims that the library scheme was the only cause.” is a valid judgment prompt.

For `restore_judgment_proposition`, copy the active blueprint's exact `judgment_proposition` into the prompt and use its judgment key and supporting evidence. For a judgment key or evidence correction, keep the statement fixed and make the evidence and justification agree with the corrected verdict. If the backend assigns a replacement opportunity, copy that blueprint's statement and use its own key and evidence.

For `restore_answer_in_context`, read the reviewer verdict and the exact stem, key, options or extracts, and supporting evidence together. Fix the issue identified by `problem_field` using the permitted fields. For completions, check the whole sentence and retain the passage words in an extractive key. When the answer is immutable, return `answer` and `normalization` character for character, even if the defective field is the answer or the wording joins imperfectly with the current stem. Fix the intended meaning or ambiguity first; improve the grammatical fit only when it can be done within the permitted fields and without changing the approved meaning. For choice options, keep the keyed option reference and shared bank. Revise the stem or permitted option wording to fix the specific meaning or ambiguity; do not reject solely for surface grammar. If a previous repair failed, use the supplied previous input and reviewer explanation to address the unresolved issue directly.

Read the rejected content, reviewer explanation, passage context and required correction before rewriting. For reference items retain the approved occurrence and antecedent unless a replacement opportunity
is assigned. A replacement distractor must be an exact passage phrase with the same grammatical and
semantic role and clear contextual elimination. For synthesis verify that each cited paragraph contributes information the learner needs. For distractors name the likely learner error and check its elimination evidence. Where two questions interact, repair the affected slots and compare them against the preserved learner-visible text. The backend revalidates the entire set and submits it for fresh independent review.
