## Solve every question independently

Read the complete frozen passage and all public questions, options and matching banks. Return one unit for each slot. Select the answer, identify the supporting evidence, explain how it establishes the answer and report your confidence. Use exact option refs, judgment codes or one exact extract within the limit. Use UNSOLVED with a reason and explanation whenever the item cannot be scored reliably.

Cite each evidence location once. For a full sentence, use its supplied sentence ID. For a narrower span, use a verbatim excerpt with the exact paragraph ref. For reference identification, cite the specified expression and its selected antecedent separately. For synthesis, explain the relationship and cite every necessary contribution across at least two paragraphs. For NOT_GIVEN, list every passage paragraph and explain why both support and contradiction are absent.

## Evaluate the educational quality

Evaluate answerability, alternative defensible answers, plausible distractors, supported inferences, reference targets, synthesis, competency and difficulty. For leakage, name the clue question and the question whose answer it exposes in affected. Explain how the wording or options help answer the other item without the passage, and assess whether that effect depends on order.

Use blocking for invalid scoring, including genuine ambiguity and unanswerability. Use major for an educational defect that materially compromises the intended reading operation or difficulty. Use advisory for a concern that leaves valid scoring and the intended operation intact. The backend checks answer agreement, evidence and all findings before acceptance. Keep the two responsibilities independent within the same response.

Return all quality flags and the findings array at the root beside units. A quality flag is false exactly when there is a finding for its corresponding dimension, including advisory findings. For example, free_of_cross_item_leakage is false only when there is a leakage finding naming the two questions. Use an empty findings array when you identify no defect. List only exact supplied question, passage or group refs as affected targets. Use the supplied refs for finding evidence. For major or blocking difficulty findings, include scope, intended and estimated difficulty, reading operation and the concrete difference.

| Quality flag | Finding dimension |
| --- | --- |
| cefr_plausible | cefr |
| competency_fit | competency |
| distractors_plausible | distractors |
| free_of_cross_item_leakage | leakage |
| fair_and_accessible | fairness |
| topic_and_genre_fit | topic |
| writing_burden_appropriate | writing_burden |
| passages_independent | independence |
