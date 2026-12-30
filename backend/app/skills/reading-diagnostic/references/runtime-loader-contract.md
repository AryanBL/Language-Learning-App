# Reading v2.6.0 runtime contract

A bank module contains one B2 or C1 passage and ten scoring units. A complete assessment pairs two independently authored modules for twenty scoring units. The blueprint specifies passage bounds, difficulty ranges, a six-competency coverage minimum, at least two formats, up to six multiple-choice questions and up to four extracts of twelve words. The worker initially assigns passage metadata only.

1. Write, measure and validate the passage. Freeze text and index its sentences.
2. Classify each competency's suitability from the frozen passage to guide discovery. The backend
   retains valid records and marks missing or invalid ones unknown. Discovery may challenge every
   classification using passage evidence and can proceed independently across the full contract.
3. Discover a compact inventory from the complete passage. Independently review concepts,
   resolve defensible answers where possible, and assess whether alternatives are feasible. Extract wording may be deferred to authoring. Reference reviewers identify exact expressions and antecedents by sentence ID and explain their relationship. The backend resolves offsets and derives the key.
   The backend checks evidence, difficulty, family compatibility and group integrity.
4. Select complete task packages and independent questions against the blueprint. Author
   selected questions and their detailed distractors in one batch. Keep approved opportunities when allocation fails and request targeted fixes and additional opportunities together. Review new and changed candidates before retrying allocation.
5. Assemble and validate the draft. Send the complete passage, final wording, options and response rules to the blind reviewer. The reviewer supplies an independent answer and evidence for each item and evaluates the question set.
6. Freeze approved keys and public content. Repair affected fields or select an approved alternative when review rejects an item. Every semantic change goes through fresh independent review.

All model-authored question and evidence refs are resolved by the backend. Weighted scoring uses the difficulty counts of the delivered questions. Placement requires two correct responses in the target band and enough weighted points given the actual distribution below that band. The floor is A1. The versioned opportunity artifact ties selection and qualification to a specific frozen passage. A prose revision invalidates the opportunity artifact and requires new discovery and qualification. Attempt journals are private and redact credentials.

The runtime verifies the exact committed B2 and C1 blueprint hashes and their 600–950 word range
with a target of 750. Sessions carry the selected blueprint ID, version and hash. Persisted
configurations must match the verified snapshot before delivery or generation recovery.

Suitability supplies a classification, promising families, concepts, evidence sentence IDs and a
brief justification. Cite only relevant sentences. The upper boundaries are all distinct sentences
in the passage, 20 concepts per competency, 800 characters per concept and 1,200 characters per
justification. The backend derives paragraph references, legal family compatibility and reading
scope. Correct only the requested competency records when ordered to repair a response. Each
inference stage can use up to three attempts inclusive of the initial call, under the global request
and deadline limits. Allocation and final validation enforce the six-competency minimum.
