# Refine the requested questions

Return a question replacement for each slot in repair_scope, keyed by its exact slot. Preserve the frozen passage, its paragraph and sentence IDs, the group banks, the allocated families and all other slots.

Follow the repair_action and editable_fields in the defect records. Return the complete question object while preserving the original values of fields outside the permitted paths. If the repair identifies a specific option ref, change that option's text and preserve all other options, the stem, the key and the evidence. When only evidence needs correction, preserve the stem, choices and key. A null editable_fields value permits rewriting the affected question within its allocated slot, family, competency, difficulty and group. Update the justification if the change requires it.

Use the reported defects to repair scoring or evidence. Re-solve each item against the supplied passage. For reference identification, use one of the supplied approved references, including the exact target, antecedent and option bank. For an ambiguous gap, narrow its boundaries and retain one ___ in the stem. Return only contiguous, supported extracts within the assigned word limit.

For R04 require an inference supported by the text. For R03 use a context-dependent word and grammatically parallel options. For R05 target paragraph function or structure. For R02 ask for an explicit fact. For R09 require the reader to combine contributions from distinct paragraphs. Use distractors that remain plausible until the passage excludes them. Ensure each question can be solved from the passage without clues from other questions or their answers.

Use the defect's field path, observed problem, cited passage context and required correction to address the underlying issue. For conflicting spans, compare both cited locations before replacing either. For synthesis, consult all supplied paragraphs and make each contribution necessary to the answer. Where two questions interact, repair the affected slots and check against the fixed learner-visible text. The backend revalidates the full item set and requests a fresh blind review.
