# Reading v2.6.0 runtime contract

A bank module contains one B2 or C1 passage and eight to ten scoring units. A complete assessment pairs two independently authored modules for sixteen to twenty scoring units. The blueprint specifies passage bounds, difficulty ranges, a six-competency coverage minimum, at least two formats, up to six multiple-choice questions and up to four extracts of twelve words. The worker initially assigns passage metadata only.

1. Write, measure and validate the passage. Freeze text and index its sentences.
2. Classify each competency's suitability from the frozen passage to guide discovery. The backend
   retains valid records and marks missing or invalid ones unknown. Discovery may challenge every
   classification using passage evidence and can proceed independently across the full contract.
3. Discover a compact inventory from the complete passage. Independently review concepts,
   resolve defensible answers where possible, and assess whether alternatives are feasible. Extract wording may be deferred to authoring. Reference reviewers identify exact expressions and antecedents by sentence ID and explain their relationship. The backend resolves offsets and derives the key.
   The backend checks evidence, difficulty, family compatibility and group integrity.
4. Select complete task packages and independent questions against the blueprint. Aim for ten
   questions and use budgeted opportunity recovery on the frozen passage to reach that target.
   If fewer qualify, select the largest valid allocation of nine or eight. Author exactly the
   selected slots and their detailed distractors in one batch. Review new and changed opportunities
   before retrying allocation.
5. Assemble and deterministically validate the draft. For changed choice or matching wording, the
   answer comparison receives the full frozen passage, stem, actual keyed option, competing options,
   and approved opportunity answer. The private verdict is `equivalent`, `not_equivalent` or
   `ambiguous`. An equivalent verdict requires valid sentence citations and confirmation of
   grounding, compatibility and uniqueness. Its authority ends at accepting the wording.
6. Send the complete passage, final questions and response rules to the blind reviewer. Its key
   remains independent of the author and the comparison. A short-answer extract can be added
   when the blind solve independently confirms the existing variants and supplies the alternative's
   exact source location. The resulting keys must clear deterministic validation.
7. Compare bank passages and assessment pairs where required. Exact passage identity blocks
   admission. Five-word shingle similarity of 0.72 or higher triggers semantic comparison. A
   duplicate or dependent pair is ineligible. A comparison awaiting a usable verdict stays
   unresolved and can be retried within the original request and deadline budget.
8. Freeze approved keys and public content. Scope a repair to the affected slots and verify the
   result against the same approved opportunity or another independently approved opportunity.

All model-authored question and evidence refs are resolved by the backend. Excerpts resolve to the original paragraph offsets through exact matching, a unique case-insensitive match or explicit sentence and quotation context. Identical locations collapse to one citation. Conflicting span IDs, incorrect locations and unresolved occurrences are rejected. Reference relationships require independent preflight and blind agreement on the exact expression and referent even when the referent occurs later. Weighted scoring uses the difficulty counts of the delivered questions. Placement requires two correct responses in the target band and enough weighted points given the actual distribution below that band. The floor is A1. The versioned opportunity artifact ties selection and qualification to a specific frozen passage. A prose revision invalidates the opportunity artifact and requires new discovery and qualification. Attempt journals are private and redact credentials.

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
