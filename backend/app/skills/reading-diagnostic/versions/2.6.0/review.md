## Solve every question independently

Read the complete frozen passage and all public questions, options and matching banks. For each slot, read the stem literally and identify what a complete answer must supply, including the requested person, quantity, event, time or relationship. Solve from the passage before choosing an option. Test every available option against both the exact stem and the passage, including the strongest alternative. A true statement about the topic may answer a different question. Check that the selected answer is the only one defensible under a reasonable reading of the stem and that no distractor is equivalent or partly correct in a way that permits a second answer.

Return one unit per slot. If two answers work or the stem is materially ambiguous, return UNSOLVED and identify the conflicting readings or options, then report a blocking ambiguity finding. If no answer satisfies the exact stem, return UNSOLVED and explain what information is missing or why all options fail, then report a blocking answerability finding. Apply the same standard to short answers and shared banks, respecting equivalent extracts and the bank's reuse rules. Use exact option refs, judgment codes or one exact extract within the limit for solved items. For an extract, independently list any other contiguous, fully equivalent passage answers in equivalent_answers and cite their source spans. Differences in case, whitespace or equivalent punctuation are handled during comparison. Report distinct defensible meanings as ambiguity.

For every option in a choice item, judgment, or shared bank, return an option_evaluations row even if the unit is UNSOLVED. Use the exact option ref or judgment code. Report support (supported, contradicted, or not_mentioned), whether it is defensible as an answer to this stem, whether it is partially correct, whether it creates a genuine competing interpretation, and a concise explanation specific to this option. For a judgment, classify the support for the verdict itself, including whether the complete passage establishes the absence required for NOT_GIVEN. Part of an option may be true while the complete option fails the stem. An unmentioned detail and a contradicted statement are different findings. For each distractor, identify a realistic mistake such as a partial reading,
incorrect attribution, reversed causality, or an overbroad inference. Explain what makes it
attractive at the assigned difficulty and how the passage rules it out. A directly eliminable
nearby detail can work at A2. A C1 option should typically require closer attention to context,
scope or discourse. Report unrelated options and alternatives that remain defensible. Use separate
findings when an option weakens plausibility and also introduces ambiguity.

Explain what each citation establishes and how it supports the answer to this stem. Include why the closest alternative fails when there is one. Cite the smallest sufficient support, excluding sentences that only establish the topic. Use either the supplied sentence ID for a full sentence or a verbatim excerpt with its paragraph ref for a narrower span. For reference identification, cite the specified expression and its selected antecedent
separately. For each incorrect option of a solved item, provide distractor_check. Set ruled_out
from the passage and cite the decisive evidence_sentence_ids. For a NOT_GIVEN answer, the whole
passage absence evidence may stand in for sentence IDs. Assess plausible and
difficulty_appropriate for authored options, and grammatical and semantic for reference
alternatives. A reference alternative should be plausible in form and meaning while the specific
context rules it out. Use null for checks that do not apply. Read the entire passage for overall meaning, synthesis and author purpose. Cite only the evidence needed to answer the question. For synthesis, explain how the separate contributions establish the answer together. For NOT_GIVEN, list every passage paragraph and explain why both support and contradiction are absent.

For a solved R09 item, return synthesis with requires_combination, contributions (paragraph ref and what it establishes), and explanation. Try answering from each paragraph alone. If any one paragraph suffices, mark requires_combination false and identify that paragraph. When it is true, cite evidence from each necessary paragraph and explain how the answer depends on combining those contributions. Two citations that establish the same fact do not constitute synthesis. Use confidence and the explanation to report any uncertainty about the reading or support.

## Evaluate the educational quality

After solving, read the questions, choices and shared banks again without the passage. For each item, check whether another item's stem, options or associated bank gives the answer, rules out alternatives, or makes the intended reading unnecessary. Check both directions, including clues in later items. For leakage, name both question slots in affected and identify the exact clue and the answer it reveals. Use major or blocking when the clue compromises the reading operation or valid scoring.

For cross-question findings use the relationship field. Use answer_leakage for a disclosed clue and question_answer_dependency when answering one question requires solving another. Put the source slot first and then the affected slots. Use the dependency dimension for a semantic_dependency or a question_answer_dependency outside direct leakage. Shared passage evidence is legitimate. Classify it as shared_evidence only with advisory severity when worth noting.

Compare the operation actually needed to answer each item with the assigned competency and CEFR difficulty. Check whether a local lookup replaces an inference or synthesis, word matching replaces contextual interpretation, or the passage or task imposes demands outside the intended level. Evaluate the textual support, reference targets, plausibility of distractors, and fairness even when you can identify a likely intended answer.

Check whether a main-idea item identifies the central message, a detail item retrieves explicit information, an inference requires a conclusion licensed by the text, a reference item resolves the specified occurrence through grammatical or discourse relations, and an attitude item identifies the author's actual position. Use the supplied competency definitions for the other operations. For difficulty weigh linguistic and vocabulary demands, required inference, number of reasoning steps, evidence distribution and plausibility of alternatives. Retain the assigned difficulty in your finding and give a separate estimate. Dense wording alone is weak evidence of a harder reading operation.

Use blocking for invalid scoring, including genuine ambiguity and unanswerability. Use major for an educational defect that materially compromises the intended reading operation or difficulty. Use advisory for a concern that leaves valid scoring and the intended operation intact. The backend checks answer agreement, evidence and all findings before acceptance. Keep the two responsibilities independent within the same response.

Use the inference dimension when an apparent conclusion goes beyond what the passage licenses. Use the evidence dimension when the available support does not justify the selected answer or when a required passage relationship is missing. Do not rank confidence as proof of support.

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

For a response correction, use the structured defects to locate and correct the affected review
records. Keep the public questions and passage fixed and derive each corrected answer independently
from those inputs. Earlier reviewer output in a defect is diagnostic material.


A cited excerpt can include `sentence_id` and a longer exact `context` when its text repeats. Resolve reference expressions from the highlighted occurrence and the full passage. A reference can point forward when the syntax and discourse identify a unique later referent. Cite both resolved locations, and report ambiguity or an invalid relationship when the passage provides insufficient grammatical or semantic support.
