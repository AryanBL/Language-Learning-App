# B2 candidate `ea3df217-7bf7-48aa-a5c9-bcf6a2889e02`

Module validation **accepted**.

- passage_draft: passed
- length_repair_draft: passed
- questions_draft: passed
- generate_draft: passed
- reference_resolution: passed
- assembly: passed
- canonical_schema: passed
- educational_validation: passed
- review_draft: passed
- review_assembly: passed
- review: advisory
- duplicate_check: passed
- bank_acceptance: passed

## Passage draft attempts

- `passage-a` draft rejected
  - reason `passage_length`
  - words `382` (required range `{'min': 600, 'max': 750}`)
- `passage-a` draft rejected
  - reason `passage_length`
  - words `550` (required range `{'min': 600, 'max': 750}`)
- `passage-a` draft accepted
  - words `658` (required range `{'min': 600, 'max': 750}`)

## Passage verdicts

### `passage-a` — accepted

passage_id: `passage-1bcadfcb4c1a31b7fbc2b359085102e9` · title: `Regarding the Proposed Redevelopment of the Old Library Site: A Community Consultation Response` · word_count: `658` · word_range: `600-750` · genre: `formal_correspondence` · topic: `community decisions` · band: `B2`

No passage-specific rejection reason.

## passage attempt 2

Validation status **Draft schema passed**. Model `deepseek-v4.1-flash` → `deepseek-v4.1-flash`. Duration `8918 ms`.

Normalizations `unpack_passages`.

Usage `{"prompt_tokens": 1420, "input_tokens": 1420, "completion_tokens": 549, "output_tokens": 549, "total_tokens": 1969, "cached_input_tokens": 0, "uncached_input_tokens": 1420, "cache_write_tokens": 0, "reasoning_tokens": 0, "non_reasoning_output_tokens": 549, "cost": 0.000542}`.

~~~
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "Regarding the Proposed Redevelopment of the Old Library Site: A Community Consultation Response",
      "paragraphs": [
        {
          "ref": "a",
          "text": "The Parish Council has proposed a new community hub on the old library site. The meeting is on 14 March. The plan includes a café, a meeting room and a small office for the clerk. The old library closed in 2019."
        },
        {
          "ref": "b",
          "text": "The Council says the hub will bring people together. But some residents disagree. They think the building is too small for a café and a meeting room. The Council has not yet published the full floor plan."
        },
        {
          "ref": "c",
          "text": "The building on Mill Street has been empty for four years. It stands next to the primary school and faces the bus stop. Its roof needs repair; the Council's estimate is £48,500, which many residents consider high for a building of that size."
        },
        {
          "ref": "d",
          "text": "I support the idea of a community space, but I am concerned about the cost. The Council's budget assumes a grant of £30,000. However, that grant has not been confirmed. Without it, the project may not go ahead. This is a real risk, not a minor detail."
        },
        {
          "ref": "e",
          "text": "Some argue that the old library should be sold to a developer. They say the money could fund other services. That view has force, but it ignores the value of a shared public space. The site is the only public building in the village centre."
        },
        {
          "ref": "f",
          "text": "The consultation period ends on 28 February. Residents can send comments by email or by post. The Council will then review the plans. A final decision will be made in April. That gives only a short window for proper discussion."
        },
        {
          "ref": "g",
          "text": "I have read the draft plans carefully. The café is shown next to the children's reading area. If the café is busy, the noise may disturb readers. This is a design flaw, not a reason to reject the whole proposal."
        },
        {
          "ref": "h",
          "text": "One resident told me, 'The council always ignores us.' I understand that frustration. But this consultation is a chance to change the design. The Council has already moved the entrance away from the school gate. That shows they can listen."
        },
        {
          "ref": "i",
          "text": "In short, I ask the Council to publish the full budget and floor plan before the vote. I also ask for a longer consultation period. A good community hub is possible, but only with open information and real discussion. Please reply by 28 February if you share these concerns."
        }
      ]
    }
  ]
}
~~~

## passage attempt 2 rejected

Stage `passage_length_check`. Reason `passage_length`. Code `passage_length`. Entity `passage-a`.

- `passage-a` · stage `passage_length_check` · code `passage_length` — Keep the passage within the required word range and make word_count equal the exact prose total.

~~~
[
  {
    "stage": "passage_length_check",
    "code": "passage_length",
    "entity": "passage-a",
    "path": [],
    "observed": null,
    "category": "structural",
    "severity": null,
    "expected": "Keep the passage within the required word range and make word_count equal the exact prose total."
  }
]
~~~

## length_repair attempt 3

Validation status **Draft schema passed**. Model `deepseek-v4.1-flash` → `deepseek-v4.1-flash`. Duration `8931 ms`.

Normalizations `unpack_passages`.

Usage `{"prompt_tokens": 2071, "input_tokens": 2071, "completion_tokens": 740, "output_tokens": 740, "total_tokens": 2811, "cached_input_tokens": 0, "uncached_input_tokens": 2071, "cache_write_tokens": 0, "reasoning_tokens": 0, "non_reasoning_output_tokens": 740, "cost": 0.000754}`.

~~~
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "Regarding the Proposed Redevelopment of the Old Library Site: A Community Consultation Response",
      "paragraphs": [
        {
          "ref": "a",
          "text": "The Parish Council has proposed a new community hub on the old library site. The meeting is on 14 March. The plan includes a café, a meeting room and a small office for the clerk. The old library closed in 2019. Few people dispute that the site has stood idle for too long, and most residents agree that something should be done with it. The question is what, and at what cost."
        },
        {
          "ref": "b",
          "text": "The Council says the hub will bring people together. But some residents disagree. They think the building is too small for a café and a meeting room. The Council has not yet published the full floor plan. Until that plan appears, neither the Council's optimism nor the residents' doubts can be properly tested."
        },
        {
          "ref": "c",
          "text": "The building on Mill Street has been empty for four years. It stands next to the primary school and faces the bus stop. Its roof needs repair; the Council's estimate is £48,500, which many residents consider high for a building of that size. That figure matters because it is the largest single cost in the draft budget. If the roof costs more, other parts of the plan must shrink."
        },
        {
          "ref": "d",
          "text": "I support the idea of a community space, but I am concerned about the cost. The Council's budget assumes a grant of £30,000. However, that grant has not been confirmed. Without it, the project may not go ahead. This is a real risk, not a minor detail. A hub that opens and then closes within a year would be worse than no hub at all."
        },
        {
          "ref": "e",
          "text": "Some argue that the old library should be sold to a developer. They say the money could fund other services. That view has force, but it ignores the value of a shared public space. The site is the only public building in the village centre. Selling it would solve a short-term problem while creating a long-term one."
        },
        {
          "ref": "f",
          "text": "The consultation period ends on 28 February. Residents can send comments by email or by post. The Council will then review the plans. A final decision will be made in April. That gives only a short window for proper discussion, and the Easter holidays fall inside it. A rushed timetable is not the same as an open one."
        },
        {
          "ref": "g",
          "text": "I have read the draft plans carefully. The café is shown next to the children's reading area. If the café is busy, the noise may disturb readers. This is a design flaw, not a reason to reject the whole proposal. Moving the café to the north wall would cost little and settle most of the objection."
        },
        {
          "ref": "h",
          "text": "One resident told me, 'The council always ignores us.' I understand that frustration. But this consultation is a chance to change the design. The Council has already moved the entrance away from the school gate. That shows they can listen. The resident's complaint describes the past; the new entrance suggests a different pattern may be starting."
        },
        {
          "ref": "i",
          "text": "In short, I ask the Council to publish the full budget and floor plan before the vote. I also ask for a longer consultation period. A good community hub is possible, but only with open information and real discussion. Please reply by 28 February if you share these concerns. If the grant is confirmed and the café is relocated, I would support the scheme."
        }
      ]
    }
  ]
}
~~~

## length_repair attempt 3 rejected

Stage `passage_length_check`. Reason `passage_length`. Code `passage_length`. Entity `passage-a`.

- `passage-a` · stage `passage_length_check` · code `passage_length` — Keep the passage within the required word range and make word_count equal the exact prose total.

~~~
[
  {
    "stage": "passage_length_check",
    "code": "passage_length",
    "entity": "passage-a",
    "path": [],
    "observed": null,
    "category": "structural",
    "severity": null,
    "expected": "Keep the passage within the required word range and make word_count equal the exact prose total."
  }
]
~~~

## length_repair attempt 4

Validation status **Draft schema passed**. Model `deepseek-v4.1-flash` → `deepseek-v4.1-flash`. Duration `6793 ms`.

Normalizations `unpack_passages`.

Usage `{"prompt_tokens": 2262, "input_tokens": 2262, "completion_tokens": 868, "output_tokens": 868, "total_tokens": 3130, "cached_input_tokens": 256, "uncached_input_tokens": 2006, "cache_write_tokens": 0, "reasoning_tokens": 0, "non_reasoning_output_tokens": 868, "cost": 0.000826}`.

~~~
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "Regarding the Proposed Redevelopment of the Old Library Site: A Community Consultation Response",
      "paragraphs": [
        {
          "ref": "a",
          "text": "The Parish Council has proposed a new community hub on the old library site. The meeting is on 14 March. The plan includes a café, a meeting room and a small office for the clerk. The old library closed in 2019. Few people dispute that the site has stood idle for too long, and most residents agree that something should be done with it. The question is what, and at what cost, and whether the Council has been honest about the trade-offs involved."
        },
        {
          "ref": "b",
          "text": "The Council says the hub will bring people together. But some residents disagree. They think the building is too small for a café and a meeting room. The Council has not yet published the full floor plan. Until that plan appears, neither the Council's optimism nor the residents' doubts can be properly tested. Both sides are, in effect, asking the village to accept a promise rather than an argument."
        },
        {
          "ref": "c",
          "text": "The building on Mill Street has been empty for four years. It stands next to the primary school and faces the bus stop. Its roof needs repair; the Council's estimate is £48,500, which many residents consider high for a building of that size. That figure matters because it is the largest single cost in the draft budget. If the roof costs more, other parts of the plan must shrink. A contingency line does exist, but it is modest and already earmarked for electrical work."
        },
        {
          "ref": "d",
          "text": "I support the idea of a community space, but I am concerned about the cost. The Council's budget assumes a grant of £30,000. However, that grant has not been confirmed. Without it, the project may not go ahead. This is a real risk, not a minor detail. A hub that opens and then closes within a year would be worse than no hub at all. Supporters of the scheme rarely address this point directly."
        },
        {
          "ref": "e",
          "text": "Some argue that the old library should be sold to a developer. They say the money could fund other services. That view has force, but it ignores the value of a shared public space. The site is the only public building in the village centre. Selling it would solve a short-term problem while creating a long-term one. Once such a building is gone, no grant will bring it back."
        },
        {
          "ref": "f",
          "text": "The consultation period ends on 28 February. Residents can send comments by email or by post. The Council will then review the plans. A final decision will be made in April. That gives only a short window for proper discussion, and the Easter holidays fall inside it. A rushed timetable is not the same as an open one, even if every formal step is followed correctly."
        },
        {
          "ref": "g",
          "text": "I have read the draft plans carefully. The café is shown next to the children's reading area. If the café is busy, the noise may disturb readers. This is a design flaw, not a reason to reject the whole proposal. Moving the café to the north wall would cost little and settle most of the objection. The Council's architects may resist any change, but the fix is genuinely small."
        },
        {
          "ref": "h",
          "text": "One resident told me, 'The council always ignores us.' I understand that frustration. But this consultation is a chance to change the design. The Council has already moved the entrance away from the school gate. That shows they can listen. The resident's complaint describes the past; the new entrance suggests a different pattern may be starting. Whether that pattern holds depends on what happens after 28 February, not before it."
        },
        {
          "ref": "i",
          "text": "In short, I ask the Council to publish the full budget and floor plan before the vote. I also ask for a longer consultation period. A good community hub is possible, but only with open information and real discussion. Please reply by 28 February if you share these concerns. If the grant is confirmed and the café is relocated, I would support the scheme, though I would still want the roof costs reviewed independently."
        }
      ]
    }
  ]
}
~~~

## questions attempt 3

Validation status **Draft schema passed**. Model `deepseek-v4.1-flash` → `deepseek-v4.1-flash`. Duration `15013 ms`.

Normalizations `attach_groups_to_passage, unpack_groups, unpack_questions, unpack_passages`.

Usage `{"prompt_tokens": 8336, "input_tokens": 8336, "completion_tokens": 2109, "output_tokens": 2109, "total_tokens": 10445, "cached_input_tokens": 0, "uncached_input_tokens": 8336, "cache_write_tokens": 0, "reasoning_tokens": 0, "non_reasoning_output_tokens": 2109, "cost": 0.002516}`.

~~~
{
  "questions": [
    {
      "slot": "q-a-1",
      "prompt": "In paragraph b, what does the word \"They\" refer to?",
      "justification": "In paragraph b, \"They\" occurs once and refers back to \"some residents\", the concrete group named immediately before; no other plural referent is available in that paragraph.",
      "family": "REFERENCE_IDENTIFICATION",
      "options": [
        {
          "ref": "a",
          "text": "the Council"
        },
        {
          "ref": "b",
          "text": "some residents"
        },
        {
          "ref": "c",
          "text": "the full floor plan"
        },
        {
          "ref": "d",
          "text": "the village"
        }
      ],
      "answer": "b",
      "expression": {
        "paragraph": "b",
        "text": "They"
      },
      "referent": {
        "paragraph": "b",
        "text": "some residents"
      },
      "additional_anchors": []
    },
    {
      "slot": "q-a-2",
      "prompt": "What is the writer's main message in this letter?",
      "justification": "The close states the overall position: a good hub is possible only with open information and real discussion, and the body supports this by demanding budget and plan disclosure plus more time.",
      "family": "MULTIPLE_CHOICE",
      "options": [
        {
          "ref": "a",
          "text": "The hub should be rejected because the building is too small."
        },
        {
          "ref": "b",
          "text": "The Council should approve the hub quickly before costs rise."
        },
        {
          "ref": "c",
          "text": "The hub can work if the Council shares information and allows proper discussion."
        },
        {
          "ref": "d",
          "text": "The old library site should be sold to a developer to fund other services."
        }
      ],
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "i",
            "text": "A good community hub is possible, but only with open information and real discussion."
          }
        ],
        "sentence_ids": [
          "i3"
        ]
      }
    },
    {
      "slot": "q-a-3",
      "prompt": "What is the writer's attitude towards the Council's handling of the consultation?",
      "justification": "The letter repeatedly qualifies its support: the timetable is \"rushed\", the floor plan is unpublished, and the closing paragraph makes support conditional on the grant, café relocation and independent roof review, showing guarded approval that depends on Council transparency.",
      "family": "MULTIPLE_CHOICE",
      "options": [
        {
          "ref": "a",
          "text": "Hostile, believing the Council has acted in bad faith throughout."
        },
        {
          "ref": "b",
          "text": "Indifferent, treating the outcome as a matter for the Council alone."
        },
        {
          "ref": "c",
          "text": "Conditionally supportive, pressing the Council to be more transparent."
        },
        {
          "ref": "d",
          "text": "Wholly enthusiastic, confident the current plans will succeed as they stand."
        }
      ],
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "i",
            "text": "If the grant is confirmed and the café is relocated, I would support the scheme, though I would still want the roof costs reviewed independently."
          }
        ],
        "sentence_ids": [
          "i5"
        ]
      }
    },
    {
      "slot": "q-a-4",
      "prompt": "The writer's conditional support for the scheme rests on a financial assumption that is itself uncertain. How do paragraphs d and i together develop this point?",
      "justification": "Paragraph d identifies the unconfirmed £30,000 grant as a risk without which the project may not go ahead; paragraph i confines the writer's support to the case where that same grant is confirmed, so the letter's final position inherits the uncertainty flagged earlier.",
      "family": "MULTIPLE_CHOICE",
      "options": [
        {
          "ref": "a",
          "text": "The grant is confirmed in paragraph i, so the risk described in paragraph d is removed."
        },
        {
          "ref": "b",
          "text": "The risk of the unconfirmed grant in paragraph d is never revisited in paragraph i."
        },
        {
          "ref": "c",
          "text": "Paragraph i makes support depend on the very grant whose confirmation is uncertain in paragraph d."
        },
        {
          "ref": "d",
          "text": "Paragraph d rejects the grant, while paragraph i treats it as already secured."
        }
      ],
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "d",
            "text": "The Council's budget assumes a grant of £30,000. However, that grant has not been confirmed."
          },
          {
            "paragraph": "i",
            "text": "If the grant is confirmed and the café is relocated, I would support the scheme, though I would still want the roof costs reviewed independently."
          }
        ],
        "sentence_ids": [
          "d2",
          "d3",
          "i5"
        ]
      }
    },
    {
      "slot": "q-a-5",
      "prompt": "In paragraph c, what does \"earmarked\" mean in \"already earmarked for electrical work\"?",
      "justification": "In the context of a budget line, \"earmarked\" means the money has been set aside for a specific purpose, here electrical work.",
      "family": "VOCABULARY_IN_CONTEXT",
      "options": [
        {
          "ref": "a",
          "text": "set aside for a particular purpose"
        },
        {
          "ref": "b",
          "text": "mistakenly spent on the wrong items"
        },
        {
          "ref": "c",
          "text": "removed from the budget entirely"
        },
        {
          "ref": "d",
          "text": "borrowed from another project"
        }
      ],
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "c",
            "text": "A contingency line does exist, but it is modest and already earmarked for electrical work."
          }
        ],
        "sentence_ids": [
          "c6"
        ]
      }
    },
    {
      "slot": "q-a-6",
      "prompt": "The writer doubts the residents' complaint about the Council because",
      "justification": "Paragraph h notes the entrance has already been moved away from the school gate, evidence that the Council responds to concerns, which undercuts the claim that it always ignores residents.",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-d",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "The Council has already moved the entrance away from the school gate."
          }
        ],
        "sentence_ids": [
          "h4"
        ]
      }
    },
    {
      "slot": "q-a-7",
      "prompt": "The writer considers the café's position a genuine problem, yet",
      "justification": "The writer calls the placement a design flaw but insists it is not a reason to reject the whole proposal, since relocating the café would cost little.",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-d",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "This is a design flaw, not a reason to reject the whole proposal."
          }
        ],
        "sentence_ids": [
          "g4"
        ]
      }
    },
    {
      "slot": "q-a-8",
      "prompt": "The writer introduces the question of what the village should actually do with the site by",
      "justification": "Paragraph a first concedes broad agreement that something should be done and then, in its final sentence, opens the real problem by asking what, at what cost, and whether the Council has been honest, framing the terms of the dispute that later paragraphs develop.",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-d",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "The question is what, and at what cost, and whether the Council has been honest about the trade-offs involved."
          }
        ],
        "sentence_ids": [
          "a6"
        ]
      }
    },
    {
      "slot": "q-a-9",
      "prompt": "When did the old library close?",
      "justification": "Paragraph a states plainly that the old library closed in 2019, an explicit everyday fact in a short sentence.",
      "family": "SHORT_ANSWER",
      "answer": [
        "in 2019"
      ],
      "normalization": {
        "ignore_case": true,
        "surrounding_punctuation": ""
      },
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "The old library closed in 2019."
          }
        ],
        "sentence_ids": [
          "a4"
        ]
      }
    },
    {
      "slot": "q-a-10",
      "prompt": "What date is the Council meeting?",
      "justification": "Paragraph a gives the meeting date explicitly as 14 March.",
      "family": "SHORT_ANSWER",
      "answer": [
        "14 March"
      ],
      "normalization": {
        "ignore_case": true,
        "surrounding_punctuation": ""
      },
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "The meeting is on 14 March."
          }
        ],
        "sentence_ids": [
          "a2"
        ]
      }
    }
  ],
  "rationale": "The letter is a B2 community-consultation response: paragraph a opens with short, concrete facts (closure year, meeting date) to support the A1 short-answer items, while later paragraphs layer qualifications, rival positions and conditional support. q-a-1 tests a unique plural pronoun in paragraph b whose only antecedent is the named group of residents. q-a-2 asks for the letter's overall message, supported by the closing paragraph. q-a-3 taps the writer's guarded, conditional stance, and q-a-4 requires integrating the financial risk stated in paragraph d with the conditional commitment in paragraph i, so neither paragraph alone answers it. q-a-5 checks the contextual sense of a budget term. The g-d matching bank supplies one supported ending per stem: an evidential counter to the resident's complaint (q-a-6), a concession paired with the writer's refusal to reject the scheme (q-a-7), and the discourse move that frames the central question (q-a-8). All quotations are copied verbatim from single paragraphs.",
  "passages": [
    {
      "slot": "passage-a",
      "groups": [
        {
          "ref": "g-d",
          "instructions": "Match each sentence beginning with the ending that best completes it according to the letter. Use each ending once only.",
          "headers": [],
          "reuse": false,
          "options": [
            {
              "ref": "a",
              "text": "contrasting general agreement that the site needs a use with the unresolved question of what it should be and at what cost."
            },
            {
              "ref": "b",
              "text": "noting that the Council has already moved the entrance away from the school gate."
            },
            {
              "ref": "c",
              "text": "claiming that the roof repair will cost less than the published estimate."
            },
            {
              "ref": "d",
              "text": "arguing that moving the café to the north wall would cost little and settle most of the objection."
            }
          ]
        }
      ]
    }
  ]
}
~~~

## review attempt 1

Validation status **Draft schema passed**. Model `deepseek-v4.1-flash` → `deepseek-v4.1-flash`. Duration `10589 ms`.

Normalizations `unpack_units, repair_draft`.

Usage `{"prompt_tokens": 8012, "input_tokens": 8012, "completion_tokens": 1561, "output_tokens": 1561, "total_tokens": 9573, "cached_input_tokens": 0, "uncached_input_tokens": 8012, "cache_write_tokens": 0, "reasoning_tokens": 0, "non_reasoning_output_tokens": 1561, "cost": 0.002138}`.

## Advisory review

~~~
[
  "review_cefr",
  "review_cefr",
  "review_cefr",
  "review_clarity"
]
~~~
