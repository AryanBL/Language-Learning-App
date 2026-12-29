# Reading v2.6.0 runtime contract

A bank module contains one B2 or C1 passage and ten scoring units. A complete assessment pairs two independently authored modules for twenty scoring units. The blueprint specifies passage bounds, difficulty quotas, a six-competency coverage minimum, family caps and extractive limits. The worker initially assigns passage metadata only.

1. Write, measure and validate the passage. Freeze text and index its sentences.
2. Discover a compact inventory from the complete passage. Independently review concepts,
   resolve defensible answers from the passage, and assess whether alternatives are feasible.
   The backend checks evidence, difficulty, family compatibility and group integrity.
3. Select complete task packages and independent questions against the blueprint. Author
   selected questions and their detailed distractors in one batch.
4. Assemble and validate the draft. Send the complete passage, final wording, options and response rules to the blind reviewer. The reviewer supplies an independent answer and evidence for each item and evaluates the question set.
5. Freeze approved keys and public content. Repair affected fields or select an approved alternative when review rejects an item. Every semantic change goes through fresh independent review.

All model-authored question and evidence refs are resolved by the backend. Assessments retain their scoring and placement policies. The versioned opportunity artifact ties selection and qualification to a specific frozen passage. A prose revision invalidates the opportunity artifact and requires new discovery and qualification. Attempt journals are private and redact credentials.

The runtime verifies the exact committed B2 and C1 blueprint hashes and their 600–950 word range
with a target of 750. Sessions carry the selected blueprint ID, version and hash. Persisted
configurations must match the verified snapshot before delivery or generation recovery.
