# Author questions from the approved passage opportunities

Use the frozen sentence index and the question_blueprints provided by the backend. Write the assigned format around the tested concept and required reading operation. Keep the approved answer defensible in the final wording when supplied. For a deferred extract, formulate a precise question with one contiguous source answer of at most twelve words. Make the stem precise enough to determine the intended person, time, quantity, contrast or relationship. Use the backend's reading_scope and cite the decisive evidence separately. A question may require full-passage context and a focused citation.

For choice and matching questions, make exactly one keyed option express the supplied `question_blueprints.correct_answer` in context. For sentence completion and matching sentence endings, read the stem with the keyed completion inserted. The combined wording must preserve the approved meaning; make it read naturally when practical, but do not change or reject an approved answer solely because the grammatical join is awkward or imperfect. Use the stem to supply context without repeating it in the gap. A supplied completion answer is fixed wording: never change its tense, agreement or any other form. Copy extractive completions as contiguous passage wording within the slot's word limit. For short answers, make every keyed extract fully answer the exact stem. The stem must call for everything in the keyed extract: a reader should not be able to answer it correctly with a shorter part of the key. When the key is a list, ask for all of its items and say how many there are.

For True/False/Not Given and Yes/No/Not Given, copy the standalone declarative `judgment_proposition` from the question blueprint into the prompt. Use its `correct_answer` as the judgment key. Cite the supporting or contradicting passage text and make the justification agree with the key. For Not Given, document the full-passage absence check.

- “Does the passage claim that the library scheme was the only cause?” is an invalid judgment prompt.
- “The passage claims that the library scheme was the only cause.” is a valid judgment prompt.

Generate distractors only for the selected choice items. Derive a likely learner error from the
specific concept and reasoning operation and check it against the passage. For an explicit fact, a nearby detail with the wrong owner can be attractive and directly eliminable. For an advanced argument, a qualification applied too broadly can be attractive and require checking the writer's actual scope. Use only errors that fit the passage and intended difficulty. Keep options parallel where appropriate and check that each competing answer fails the exact stem. For matching, build a coherent shared option bank with plausible spare options and unique keys
when options cannot be reused. Respect the assigned response rules.

A wrong option must fail on something the passage states. An option that is partly right, or that a careful reader could defend as a second answer, is a defect however attractive it looks: replace it. For reference identification, do not offer a phrase the expression could also refer to, such as a neighbouring point in the preceding sentences.

For reference identification, use the supplied target occurrence and antecedent. Choose three
other exact passage phrases that fit grammatically and semantically but are ruled out by the context. Give the approved occurrence ID and include its antecedent once in the option set. The backend resolves the prompt and key. Copy the exact contiguous source words for extractive answers. Include supported exact variants and bare counts where applicable, with empty surrounding_punctuation. Keep extractive answers out of learner-visible prompts and options across the entire batch.

For R01 support the central meaning across the text. For R04 build the stem around a conclusion the learner has to infer. For R09 make each contributing paragraph necessary to the answer. For R07 distinguish the writer's position from views attributed to others. For Not Given search the entire passage for both support and contradiction. Cite stable sentence IDs for ordinary support and exact spans where a specific substring is necessary. An excerpt can include `sentence_id` and a longer exact `context` quotation to identify a repeated expression. The context must contain the selected occurrence.

Return the final wording, group data, private key, evidence and concise justification for each selected slot. Keep items answerable independently of the other prompts or options.

An extractive question may assess an explicit detail, a contextual meaning, or the role of an argument’s support. For contextual meaning, use a paraphrase that leads to the exact passage phrase. For argument, make the reader identify the relationship between the claim and its support before copying the phrase.

For a response correction, use the rejection code, field path, actual value and passage context
supplied in the packet. Correct the affected record and preserve the assigned slots, frozen passage
and unaffected authored records. Use only valid sentence IDs in the packet.
