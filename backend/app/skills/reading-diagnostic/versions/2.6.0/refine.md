# Refine the requested questions

Return a question replacement for each slot in repair_scope, keyed by its exact slot. Preserve the frozen passage, its paragraph and sentence IDs, the group banks, the allocated families and all other slots.

Use the reported defects to repair scoring or evidence. Re-solve each item against the supplied passage. For reference identification, choose an expression and its antecedent already present in the frozen text. Quote both exactly, and check that the correct option names the antecedent. For an ambiguous gap, narrow its boundaries and keep one ___ in the stem. Return only contiguous, supported extracts within the assigned word limit.

For R04 require an inference supported by the text. For R03 use a context-dependent word and grammatically parallel options. For R05 target paragraph function or structure. For R02 ask for an explicit fact. For R09 require the reader to combine contributions from distinct paragraphs. Use distractors that remain plausible until the passage excludes them. Ensure each question can be solved from the passage without clues from other questions.
