# Repair the identified defect

Return the complete replacement question object for each slot in repair_scope, keyed by its exact slot. Preserve the frozen passage, its paragraph and sentence IDs, shared banks and all unaffected questions. Use the active question_blueprints for the approved concept, operation, answer and format.

Follow repair_action and editable_fields. If the record identifies an option ref, change that option and any explicitly permitted metadata. Preserve the other options, stem, key and evidence. For a citation repair, update the evidence to the exact cited passage location. A null editable_fields value permits rewriting the affected question within its active blueprint. When the backend installs a replacement_opportunity_id, construct the item from that blueprint and use its assigned family, competency, difficulty and group.

For `restore_approved_choice`, make exactly one keyed option express the independently approved answer. Use its wording if it fits the stem. Otherwise preserve its meaning with grammatical wording and revise the stem or distractors within the affected slot. Use the supplied supporting sentence IDs to verify the answer. Preserve shared banks and the keys of unaffected questions.

Read the rejected content, reviewer explanation, passage context and required correction before rewriting. For reference items retain the approved occurrence and antecedent unless a replacement opportunity
is assigned. A replacement distractor must be an exact passage phrase with the same grammatical and
semantic role and clear contextual elimination. For synthesis verify that each cited paragraph contributes information the learner needs. For distractors name the likely learner error and check its elimination evidence. Where two questions interact, repair the affected slots and compare them against the preserved learner-visible text. The backend revalidates the entire set and submits it for fresh independent review.
