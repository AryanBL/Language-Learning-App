# Review a module independently

## Pass 1 — blind solve

Start a fresh reviewer request without access to the generation or refinement conversation. Use the complete passages and public scoring units, declared competencies, bands and selected blueprint. For every unit, return an independently derived answer and evidence, or explicitly mark it ambiguous or unanswerable. Report competing defensible answers and their evidence where present. For NOT_GIVEN, examine every paragraph for both support and contradiction and record the search. Do not repair content or infer a hidden key.

The backend records this result before comparing it with the generator's private key. It compares selected response identifiers or frozen accepted variants according to family rules. Agreement permits further checks. Disagreement, ambiguity or failure to answer using the passage alone requires rejection or refinement by the backend.

## Pass 2 — quality findings

Use the public projection for quality review, either after solving all units in the same response or in a separate request. Report structured, evidence-backed findings scoped to the module, passage or scoring unit. Include the affected stable IDs, the quality dimension and the reason. Check the following dimensions.

- CEFR plausibility of the passage and of the reading operation the item actually requires.
- Competency fit, wording clarity, plausible distinct distractors and extractive response burden.
- Dependence on outside knowledge, fairness, accessibility of the content, and passage coherence.
- Genre, topic and blueprint compliance, cross-item answer leakage, and independence of the two passages.

Return the review findings in the supplied contract. Reviewer agreement is one content-quality signal. Evidence of reliable measurement requires separate expert review and empirical evaluation.
