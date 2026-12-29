# Repair the identified defect

Return the complete replacement question object for each slot in repair_scope, keyed by its exact slot. Preserve the frozen passage, its paragraph and sentence IDs, shared banks and all unaffected questions. Use the active question_blueprints for the approved concept, operation, answer and format.

Follow repair_action and editable_fields. If the record identifies an option ref, change that option and any explicitly permitted metadata. Preserve the other options, stem, key and evidence. For a citation repair, update the evidence to the exact cited passage location. A null editable_fields value permits rewriting the affected question within its active blueprint. When the backend installs a replacement_opportunity_id, construct the item from that blueprint and use its assigned family, competency, difficulty and group.

Read the rejected content, reviewer explanation, passage context and required correction before rewriting. For reference items retain the approved occurrence and antecedent unless a replacement opportunity
is assigned. A replacement distractor must be an exact passage phrase with the same grammatical and
semantic role and clear contextual elimination. For synthesis verify that each cited paragraph contributes information the learner needs. For distractors name the likely learner error and check its elimination evidence. Where two questions interact, repair the affected slots and compare them against the preserved learner-visible text. The backend revalidates the entire set and submits it for fresh independent review.
