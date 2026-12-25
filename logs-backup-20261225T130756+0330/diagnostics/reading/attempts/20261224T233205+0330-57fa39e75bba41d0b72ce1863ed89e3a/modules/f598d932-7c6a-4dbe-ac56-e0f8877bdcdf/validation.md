# B2 candidate `f598d932-7c6a-4dbe-ac56-e0f8877bdcdf`

Module validation **rejected**.

Final rejection `schema_validation`.

- passage_draft: passed
- draft_schema: failed

## Passage draft attempts

- `passage-a` draft accepted
  - words `618` (required range `{'min': 600, 'max': 750}`)

## Passage verdicts

### `passage-a` — rejected

word_range: `600-750` · genre: `feature_article` · topic: `public services` · band: `B2`

Reasons:

- `module` · stage `draft_schema` · code `schema_validation` · observed `too_short` · path `questions.1.REFERENCE_IDENTIFICATION.options` — Conform to the supplied contract and blueprint.

- `module` · stage `draft_schema` · code `schema_validation` · observed `string_pattern_mismatch` · path `questions.7.<field>.answer` — Conform to the supplied contract and blueprint.

- `module` · stage `draft_schema` · code `schema_validation` · observed `string_pattern_mismatch` · path `questions.8.<field>.answer` — Conform to the supplied contract and blueprint.

- `module` · stage `draft_schema` · code `schema_validation` · observed `string_pattern_mismatch` · path `questions.9.<field>.answer` — Conform to the supplied contract and blueprint.

## passage attempt 4

Validation status **Draft schema passed**. Model `nvidia/nemotron-3.5-lightning:free` → `nvidia/nemotron-3.5-lightning:free`. Duration `17112 ms`.

Normalizations `unpack_passages`.

Usage `{"prompt_tokens": 948, "input_tokens": 948, "completion_tokens": 908, "output_tokens": 908, "total_tokens": 1856, "cached_input_tokens": 0, "uncached_input_tokens": 948, "reasoning_tokens": 0, "non_reasoning_output_tokens": 908, "cost": 0}`.

~~~
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "The Human Face of Public Service",
      "paragraphs": [
        {
          "ref": "a",
          "text": "A city bus driver announces the final stop over a crackling speaker. Passengers glance at their watches and shift their bags. A senior woman taps her cane against the pavement, waiting for the next route to the hospital. This everyday scene repeats across the metropolis, shaping the rhythm of commuter life."
        },
        {
          "ref": "b",
          "text": "The municipal water department recently posted a notice on its website: \"Effective 1st March, lead pipe replacements will begin in District 4.\" Residents received the notice via email and posted flyers on apartment bulletin boards. The date is concrete; the action is explicit, marking a scheduled intervention in the city's aging infrastructure."
        },
        {
          "ref": "c",
          "text": "Beyond the notices and the timetables, public services operate as a quiet infrastructure of trust. When a streetlight fails at dusk, a repair crew arrives within the hour, not because of a contract but because the community expects reliability. That expectation is earned through repeated, unremarkable acts of delivery."
        },
        {
          "ref": "d",
          "text": "In the last fiscal year, the city allocated 12.7 percent of its budget to emergency response, a figure that includes fire, medical and traffic units. The allocation reflects a priority on immediate safety, yet the same budget line also funds long‑term planning for park restoration and community centres. The balance between urgent response and sustained improvement is a constant negotiation among elected officials, department heads and taxpayers."
        },
        {
          "ref": "e",
          "text": "Citizen surveys conducted over the past three years show a gradual decline in satisfaction with waste collection. While 78 percent of respondents rated the service as adequate in 2021, the figure dropped to 63 percent in 2023. The drop coincides with staffing shortages and a rise in missed pickups, factors that the council has cited in budget reviews. Nonetheless, the majority of participants still viewed the service as essential, indicating that criticism is often tempered by recognition of broader needs."
        },
        {
          "ref": "f",
          "text": "A recent opinion piece in the local weekly argued that public services should be run like businesses, with performance metrics driving every decision. The author cited the success of a neighboring city that reduced water leakage by fifteen percent after adopting smart‑meter technology. However, critics counter that such models overlook the social contract inherent in services like housing assistance, where outcomes are not easily quantifiable. The debate highlights a split between efficiency‑driven reform and the preservation of equity‑focused delivery."
        },
        {
          "ref": "g",
          "text": "City council meetings this month featured two competing proposals for the new transit budget. One proposal earmarked funds for expanding bus lanes to reduce travel time, while the other advocated for increased subsidies for low‑income riders. Both sides cited ridership data, but they interpreted the numbers differently: the expansion camp pointed to growing peak‑hour congestion, while the subsidy camp highlighted rising fare evasion among vulnerable groups. The council will ultimately weigh the cost of infrastructure against the social cost of exclusion."
        },
        {
          "ref": "h",
          "text": "Among the most visible changes is the rollout of digital kiosks in municipal buildings. The kiosks allow residents to pay fines, book appointments and report potholes without queuing at a desk. Early usage data shows a 22 percent increase in self‑service transactions within the first month, suggesting that technology can alleviate some pressure on front‑line staff. Yet privacy advocates warn that the convenience comes with data‑collection risks that must be managed through transparent policy."
        },
        {
          "ref": "i",
          "text": "As the fiscal year draws to a close, the city faces a decision point: maintain current service levels with modest adjustments, or invest in transformative projects that redefine how residents interact with the state. The choice will shape not only the physical landscape—new bike paths, upgraded sewers, brighter streetlights—but also the implicit agreement between citizens and their government. Whatever path is chosen, the enduring reality is that public services remain the scaffolding of daily life, visible and invisible, relied upon and critiqued in equal measure."
        }
      ]
    }
  ]
}
~~~

## questions attempt 1

Validation status **Failed · schema_validation**. Model `nvidia/nemotron-3.5-lightning:free` → `nvidia/nemotron-3.5-lightning:free`. Duration `53393 ms`.

Error `schema_validation`.

Failure stage `schema_validation`.

~~~
[
  [
    "questions",
    7,
    "<field>"
  ],
  [
    "questions",
    8,
    "<field>"
  ],
  [
    "questions",
    9,
    "<field>"
  ]
]
~~~

Normalizations `attach_groups_to_passage, unpack_groups, unpack_questions, unpack_passages`.

Usage `{"prompt_tokens": 7483, "input_tokens": 7483, "completion_tokens": 2947, "output_tokens": 2947, "total_tokens": 10430, "cached_input_tokens": 0, "uncached_input_tokens": 7483, "reasoning_tokens": 0, "non_reasoning_output_tokens": 2947, "cost": 0}`.

~~~
{
  "questions": [
    {
      "slot": "q-a-1",
      "prompt": "In paragraph a, what does the senior woman tap against the pavement?",
      "justification": "Tests R03: locate a concrete detail explicitly stated in the opening paragraph.",
      "family": "VOCABULARY_IN_CONTEXT",
      "options": [
        {
          "ref": "a",
          "text": "her cane"
        },
        {
          "ref": "b",
          "text": "the pavement"
        },
        {
          "ref": "c",
          "text": "the final stop"
        },
        {
          "ref": "d",
          "text": "the next route"
        }
      ],
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "A senior woman taps her cane against the pavement, waiting for the next route to the hospital."
          }
        ],
        "sentence_ids": [
          "a3"
        ]
      }
    },
    {
      "slot": "q-a-2",
      "prompt": "In paragraph b, which pronoun refers back to the municipal water department?",
      "justification": "Tests R06: identify a referring expression with a unique third‑person antecedent.",
      "family": "REFERENCE_IDENTIFICATION",
      "options": [
        {
          "ref": "a",
          "text": "it"
        },
        {
          "ref": "b",
          "text": "they"
        },
        {
          "ref": "c",
          "text": "the notice"
        },
        {
          "ref": "d",
          "text": "residents"
        }
      ],
      "answer": "a",
      "expression": {
        "paragraph": "g",
        "text": "they"
      },
      "referent": {
        "paragraph": "b",
        "text": "The municipal water department"
      },
      "additional_anchors": [
        {
          "paragraph": "b",
          "text": "The municipal water department recently posted a notice on its website: \"Effective 1st March, lead pipe replacements will begin in District 4.\""
        }
      ]
    },
    {
      "slot": "q-a-3",
      "prompt": "According to paragraph f, why do critics oppose running public services like businesses?",
      "justification": "Tests R07: identify the author's position from textual evidence.",
      "family": "MULTIPLE_CHOICE",
      "options": [
        {
          "ref": "a",
          "text": "business models lack performance metrics"
        },
        {
          "ref": "b",
          "text": "outcomes in services like housing assistance are not easily quantifiable"
        },
        {
          "ref": "c",
          "text": "businesses cannot reduce water leakage"
        },
        {
          "ref": "d",
          "text": "smart‑meter technology is unavailable"
        }
      ],
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "However, critics counter that such models overlook the social contract inherent in services like housing assistance, where outcomes are not easily quantifiable."
          }
        ],
        "sentence_ids": [
          "f3"
        ]
      }
    },
    {
      "slot": "q-a-4",
      "prompt": "Which claim in paragraph d is supported by an example in paragraph e?",
      "justification": "Paragraph d claims the budget funds both immediate safety and long‑term planning; paragraph e provides the example of declining satisfaction due to staffing shortages, supporting the claim that budget decisions have real‑world effects.",
      "family": "MULTIPLE_CHOICE",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "d",
            "text": "The allocation reflects a priority on immediate safety, yet the same budget line also funds long‑term planning for park restoration and community centres."
          },
          {
            "paragraph": "e",
            "text": "The drop coincides with staffing shortages and a rise in missed pickups, factors that the council has cited in budget reviews."
          }
        ],
        "sentence_ids": [
          "d2",
          "e3"
        ]
      },
      "options": [
        {
          "ref": "a",
          "text": "Budget allocations always prioritize immediate safety over long‑term planning."
        },
        {
          "ref": "b",
          "text": "The city budget funds both emergency response and long‑term community projects."
        },
        {
          "ref": "c",
          "text": "Staffing shortages cause a decline in satisfaction with waste collection."
        },
        {
          "ref": "d",
          "text": "Emergency response receives 12.7 percent of the budget."
        }
      ],
      "answer": "b"
    },
    {
      "slot": "q-a-5",
      "prompt": "From paragraph a, name one concrete fact about the bus scene.",
      "justification": "Tests R02: locate an explicit everyday fact from the opening paragraph.",
      "family": "SHORT_ANSWER",
      "answer": [
        "a senior woman taps her cane"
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
            "text": "A senior woman taps her cane against the pavement, waiting for the next route to the hospital."
          }
        ],
        "sentence_ids": [
          "a3"
        ]
      }
    },
    {
      "slot": "q-a-6",
      "prompt": "From paragraph b, name one concrete fact about the water department notice.",
      "justification": "Tests R02: locate an explicit everyday fact from paragraph b.",
      "family": "SHORT_ANSWER",
      "answer": [
        "Effective 1st March, lead pipe replacements will begin in District 4"
      ],
      "normalization": {
        "ignore_case": true,
        "surrounding_punctuation": ""
      },
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "b",
            "text": "The municipal water department recently posted a notice on its website: \"Effective 1st March, lead pipe replacements will begin in District 4.\""
          }
        ],
        "sentence_ids": [
          "b1"
        ]
      }
    },
    {
      "slot": "q-a-7",
      "prompt": "What is the overall purpose of the passage?",
      "justification": "Tests R01: identify the main message or summarize the text as a whole.",
      "family": "MULTIPLE_CHOICE",
      "options": [
        {
          "ref": "a",
          "text": "To argue that public services should be run like businesses"
        },
        {
          "ref": "b",
          "text": "To describe the range of public services and the debates surrounding them"
        },
        {
          "ref": "c",
          "text": "To list the budget allocations for emergency response and infrastructure"
        },
        {
          "ref": "d",
          "text": "To advocate for increased subsidies for low‑income riders"
        }
      ],
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "i",
            "text": "As the fiscal year draws to a close, the city faces a decision point: maintain current service levels with modest adjustments, or invest in transformative projects that redefine how residents interact with the state. The choice will shape not only the physical landscape—new bike paths, upgraded sewers, brighter streetlights—but also the implicit agreement between citizens and their government. Whatever path is chosen, the enduring reality is that public services remain the scaffolding of daily life, visible and invisible, relied upon and critiqued in equal measure."
          }
        ],
        "sentence_ids": [
          "i1",
          "i2",
          "i3"
        ]
      }
    },
    {
      "slot": "q-a-8",
      "prompt": "Choose the correct ending for the sentence: \"Public services operate as a quiet infrastructure of trust.\"",
      "justification": "Tests R04: derive a warranted implication from textual clues; check grammatical fit.",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-f",
      "options": [
        {
          "ref": "a",
          "text": "when a streetlight fails at dusk, a repair crew arrives within the hour"
        },
        {
          "ref": "b",
          "text": "because the community expects reliability"
        },
        {
          "ref": "c",
          "text": "that expectation is earned through repeated, unremarkable acts of delivery"
        },
        {
          "ref": "d",
          "text": "Beyond the notices and the timetables,"
        }
      ],
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "c",
            "text": "Beyond the notices and the timetables, public services operate as a quiet infrastructure of trust."
          },
          {
            "paragraph": "c",
            "text": "When a streetlight fails at dusk, a repair crew arrives within the hour, not because of a contract but because the community expects reliability."
          }
        ]
      }
    },
    {
      "slot": "q-a-9",
      "prompt": "Choose the correct ending for the sentence: \"That expectation is earned through repeated, unremarkable acts of delivery.\"",
      "justification": "Tests R08: explain the relationship between a claim, reason, and evidence using the text.",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-f",
      "options": [
        {
          "ref": "a",
          "text": "Beyond the notices and the timetables, public services operate as a quiet infrastructure of trust"
        },
        {
          "ref": "b",
          "text": "When a streetlight fails at dusk, a repair crew arrives within the hour"
        },
        {
          "ref": "c",
          "text": "City council meetings this month featured two competing proposals for the new transit budget"
        },
        {
          "ref": "d",
          "text": "As the fiscal year draws to a close, the city faces a decision point"
        }
      ],
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "c",
            "text": "That expectation is earned through repeated, unremarkable acts of delivery."
          },
          {
            "paragraph": "c",
            "text": "Beyond the notices and the timetables, public services operate as a quiet infrastructure of trust."
          }
        ]
      }
    },
    {
      "slot": "q-a-10",
      "prompt": "Choose the correct ending for the sentence: \"The council will ultimately weigh the cost of infrastructure against the social cost of exclusion.\"",
      "justification": "Tests R05: identify the function, order, or relationship of parts of the discourse.",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-f",
      "options": [
        {
          "ref": "a",
          "text": "City council meetings this month featured two competing proposals for the new transit budget"
        },
        {
          "ref": "b",
          "text": "One proposal earmarked funds for expanding bus lanes to reduce travel time, while the other advocated for increased subsidies for low‑income riders"
        },
        {
          "ref": "c",
          "text": "Beyond the notices and the timetables, public services operate as a quiet infrastructure of trust"
        },
        {
          "ref": "d",
          "text": "As the fiscal year draws to a close, the city faces a decision point"
        }
      ],
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "The council will ultimately weigh the cost of infrastructure against the social cost of exclusion."
          },
          {
            "paragraph": "g",
            "text": "City council meetings this month featured two competing proposals for the new transit budget."
          }
        ]
      }
    }
  ],
  "rationale": "All items are sourced exclusively from the supplied passage. Each question targets the assigned competency and difficulty band. VOCABULARY_IN_CONTEXT and REFERENCE_IDENTIFICATION items locate explicit details or pronouns. MULTIPLE_CHOICE items test R07, R09, R01 with distractors rooted in actual text details. SHORT_ANSWER items require one‑sentence extracts under four words. MATCHING_SENTENCE_ENDINGS items pair stems with supported endings from the same paragraph, avoiding keyword‑lookup solutions. No option reuses text across groups; all anchors are unique to their paragraph.",
  "passages": [
    {
      "slot": "passage-a",
      "groups": [
        {
          "ref": "g-f",
          "instructions": "Choose the correct ending for each sentence. Each stem has one supported ending drawn from the passage.",
          "headers": [],
          "reuse": false,
          "options": [
            {
              "ref": "a",
              "text": "Public services operate as a quiet infrastructure of trust when a streetlight fails at dusk, a repair crew arrives within the hour"
            },
            {
              "ref": "b",
              "text": "That expectation is earned through repeated, unremarkable acts of delivery Beyond the notices and the timetables, public services operate as a quiet infrastructure of trust"
            },
            {
              "ref": "c",
              "text": "City council meetings this month featured two competing proposals for the new transit budget The council will ultimately weigh the cost of infrastructure against the social cost of exclusion"
            },
            {
              "ref": "d",
              "text": "As the fiscal year draws to a close, the city faces a decision point maintain current service levels with modest adjustments, or invest in transformative projects that redefine how residents interact with the state"
            }
          ]
        }
      ]
    }
  ]
}
~~~

## questions attempt 1 rejected

Stage `draft_schema`. Reason `schema_validation`. Code `schema_validation`.

- `module` · stage `draft_schema` · code `schema_validation` · observed `extra_forbidden` · path `questions.7.<field>` — Conform to the supplied contract and blueprint.

- `module` · stage `draft_schema` · code `schema_validation` · observed `extra_forbidden` · path `questions.8.<field>` — Conform to the supplied contract and blueprint.

- `module` · stage `draft_schema` · code `schema_validation` · observed `extra_forbidden` · path `questions.9.<field>` — Conform to the supplied contract and blueprint.

~~~
[
  {
    "stage": "draft_schema",
    "code": "schema_validation",
    "entity": null,
    "path": [
      "questions",
      7,
      "<field>"
    ],
    "observed": "extra_forbidden",
    "category": "contract",
    "severity": null,
    "expected": "Conform to the supplied contract and blueprint."
  },
  {
    "stage": "draft_schema",
    "code": "schema_validation",
    "entity": null,
    "path": [
      "questions",
      8,
      "<field>"
    ],
    "observed": "extra_forbidden",
    "category": "contract",
    "severity": null,
    "expected": "Conform to the supplied contract and blueprint."
  },
  {
    "stage": "draft_schema",
    "code": "schema_validation",
    "entity": null,
    "path": [
      "questions",
      9,
      "<field>"
    ],
    "observed": "extra_forbidden",
    "category": "contract",
    "severity": null,
    "expected": "Conform to the supplied contract and blueprint."
  }
]
~~~

## questions attempt 2

Validation status **Failed · schema_validation**. Model `nvidia/nemotron-3.5-lightning:free` → `nvidia/nemotron-3.5-lightning:free`. Duration `62505 ms`.

Error `schema_validation`.

Failure stage `schema_validation`.

~~~
[
  [
    "questions",
    1,
    "REFERENCE_IDENTIFICATION",
    "options"
  ],
  [
    "questions",
    7,
    "<field>",
    "answer"
  ],
  [
    "questions",
    8,
    "<field>",
    "answer"
  ],
  [
    "questions",
    9,
    "<field>",
    "answer"
  ]
]
~~~

Normalizations `attach_groups_to_passage, unpack_groups, unpack_questions, unpack_passages`.

Usage `{"prompt_tokens": 7631, "input_tokens": 7631, "completion_tokens": 2435, "output_tokens": 2435, "total_tokens": 10066, "cached_input_tokens": 0, "uncached_input_tokens": 7631, "reasoning_tokens": 0, "non_reasoning_output_tokens": 2435, "cost": 0}`.

~~~
{
  "questions": [
    {
      "slot": "q-a-1",
      "prompt": "In paragraph a, what does the phrase \"crackling speaker\" most directly suggest about the bus stop announcement?",
      "justification": "The phrase describes the audible quality of the speaker system.",
      "family": "VOCABULARY_IN_CONTEXT",
      "options": [
        {
          "ref": "a",
          "text": "The speaker system is functioning perfectly."
        },
        {
          "ref": "b",
          "text": "The speaker system produces distorted sound."
        },
        {
          "ref": "c",
          "text": "The speaker is turned off."
        },
        {
          "ref": "d",
          "text": "The speaker is playing music."
        }
      ],
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "A city bus driver announces the final stop over a crackling speaker."
          }
        ],
        "sentence_ids": [
          "a1"
        ]
      }
    },
    {
      "slot": "q-a-2",
      "prompt": "Identify the third-person pronoun used in paragraph g that has a clear and unique antecedent, and state the exact noun phrase it refers to.",
      "justification": "The pronoun they refers to city council meetings.",
      "family": "REFERENCE_IDENTIFICATION",
      "options": [],
      "answer": "they",
      "expression": {
        "paragraph": "g",
        "text": "they"
      },
      "referent": {
        "paragraph": "g",
        "text": "city council meetings"
      },
      "additional_anchors": []
    },
    {
      "slot": "q-a-3",
      "prompt": "Which option best identifies the author's communicative intent in paragraph f?",
      "justification": "The author aims to argue a particular viewpoint on public service reform.",
      "family": "MULTIPLE_CHOICE",
      "options": [
        {
          "ref": "a",
          "text": "To explain how businesses can improve public services."
        },
        {
          "ref": "b",
          "text": "To argue that public services should be run like businesses."
        },
        {
          "ref": "c",
          "text": "To describe the history of public service delivery."
        },
        {
          "ref": "d",
          "text": "To propose new performance metrics for city departments."
        }
      ],
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "A recent opinion piece in the local weekly argued that public services should be run like businesses, with performance metrics driving every decision."
          }
        ],
        "sentence_ids": [
          "f1"
        ]
      }
    },
    {
      "slot": "q-a-4",
      "prompt": "How does paragraph d contribute to the explanation of budget priorities introduced in paragraph c?",
      "justification": "Paragraph d provides specific budget figures and qualifies the priority between urgent response and long-term planning.",
      "family": "MULTIPLE_CHOICE",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "c",
            "text": "Beyond the notices and the timetables, public services operate as a quiet infrastructure of trust."
          },
          {
            "paragraph": "d",
            "text": "The allocation reflects a priority on immediate safety, yet the same budget line also funds long‑term planning for park restoration and community centres."
          }
        ],
        "sentence_ids": [
          "c1",
          "d2"
        ]
      },
      "answer": "a",
      "options": [
        {
          "ref": "a",
          "text": "It qualifies the priority on immediate safety with funding for long-term planning."
        },
        {
          "ref": "b",
          "text": "It argues that emergency response should receive the entire budget."
        },
        {
          "ref": "c",
          "text": "It dismisses the importance of community centres in budgeting."
        },
        {
          "ref": "d",
          "text": "It proves that park restoration is the main budget focus."
        }
      ]
    },
    {
      "slot": "q-a-5",
      "prompt": "According to paragraph b, what is the concrete date mentioned for the start of lead pipe replacements?",
      "justification": "The text specifies the effective date.",
      "family": "SHORT_ANSWER",
      "answer": [
        "1st March"
      ],
      "normalization": {
        "ignore_case": true,
        "surrounding_punctuation": ""
      },
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "b",
            "text": "Effective 1st March, lead pipe replacements will begin in District 4."
          }
        ],
        "sentence_ids": [
          "b1"
        ]
      }
    },
    {
      "slot": "q-a-6",
      "prompt": "In paragraph c, what is the specific reason given for repair crews arriving within an hour of a streetlight failure?",
      "justification": "The reason relates to community expectation of reliability.",
      "family": "SHORT_ANSWER",
      "answer": [
        "because the community expects reliability"
      ],
      "normalization": {
        "ignore_case": true,
        "surrounding_punctuation": ""
      },
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "c",
            "text": "When a streetlight fails at dusk, a repair crew arrives within the hour, not because of a contract but because the community expects reliability."
          }
        ],
        "sentence_ids": [
          "c2"
        ]
      }
    },
    {
      "slot": "q-a-7",
      "prompt": "What is the main message of the passage as a whole?",
      "justification": "The passage informs about the nature and challenges of public services.",
      "family": "MULTIPLE_CHOICE",
      "options": [
        {
          "ref": "a",
          "text": "Public services are efficient and require no reform."
        },
        {
          "ref": "b",
          "text": "Public services are a complex mix of necessity, trust, competing priorities, and evolving technology."
        },
        {
          "ref": "c",
          "text": "Public services should be entirely replaced by private businesses."
        },
        {
          "ref": "d",
          "text": "Public services are failing due to staffing shortages alone."
        }
      ],
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "i",
            "text": "Whatever path is chosen, the enduring reality is that public services remain the scaffolding of daily life, visible and invisible, relied upon and critiqued in equal measure."
          }
        ],
        "sentence_ids": [
          "i3"
        ]
      }
    },
    {
      "slot": "q-a-8",
      "prompt": "Choose the ending that best completes the sentence: \"Public services operate as a quiet infrastructure of trust, when a streetlight fails at dusk, a repair crew arrives within the hour\"",
      "justification": "The relationship is based on community expectation, not contract.",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-f",
      "answer": "because the community expects reliability",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "c",
            "text": "When a streetlight fails at dusk, a repair crew arrives within the hour, not because of a contract but because the community expects reliability."
          }
        ],
        "sentence_ids": [
          "c2"
        ]
      }
    },
    {
      "slot": "q-a-9",
      "prompt": "Choose the ending that best completes the sentence: \"The balance between urgent response and sustained improvement is a constant negotiation among elected officials\"",
      "justification": "The sentence describes the ongoing process of budget negotiation.",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-f",
      "answer": "among elected officials, department heads and taxpayers",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "d",
            "text": "The balance between urgent response and sustained improvement is a constant negotiation among elected officials, department heads and taxpayers."
          }
        ],
        "sentence_ids": [
          "d3"
        ]
      }
    },
    {
      "slot": "q-a-10",
      "prompt": "Choose the ending that best completes the sentence: \"Both sides cited ridership data, but they interpreted the numbers differently\"",
      "justification": "The sentence contrasts interpretations of the same data.",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-f",
      "answer": "the expansion camp pointed to growing peak‑hour congestion, while the subsidy camp highlighted rising fare evasion among vulnerable groups",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "Both sides cited ridership data, but they interpreted the numbers differently: the expansion camp pointed to growing peak‑hour congestion, while the subsidy camp highlighted rising fare evasion among vulnerable groups."
          }
        ],
        "sentence_ids": [
          "g3"
        ]
      }
    }
  ],
  "rationale": "Items align to B2 blueprint; vocabulary and reference items are A2/C1 as specified; short answers extract single facts; matching items test cohesive links and claim-support relationships using unique passage evidence.",
  "passages": [
    {
      "slot": "passage-a",
      "groups": [
        {
          "ref": "g-f",
          "instructions": "Choose the ending that best completes each sentence.",
          "headers": [],
          "reuse": false,
          "options": [
            {
              "ref": "a",
              "text": "because the community expects reliability"
            },
            {
              "ref": "b",
              "text": "among elected officials, department heads and taxpayers"
            },
            {
              "ref": "c",
              "text": "the expansion camp pointed to growing peak‑hour congestion, while the subsidy camp highlighted rising fare evasion among vulnerable groups"
            }
          ]
        }
      ]
    }
  ]
}
~~~

## questions attempt 2 rejected

Stage `draft_schema`. Reason `schema_validation`. Code `schema_validation`.

- `module` · stage `draft_schema` · code `schema_validation` · observed `too_short` · path `questions.1.REFERENCE_IDENTIFICATION.options` — Conform to the supplied contract and blueprint.

- `module` · stage `draft_schema` · code `schema_validation` · observed `string_pattern_mismatch` · path `questions.7.<field>.answer` — Conform to the supplied contract and blueprint.

- `module` · stage `draft_schema` · code `schema_validation` · observed `string_pattern_mismatch` · path `questions.8.<field>.answer` — Conform to the supplied contract and blueprint.

- `module` · stage `draft_schema` · code `schema_validation` · observed `string_pattern_mismatch` · path `questions.9.<field>.answer` — Conform to the supplied contract and blueprint.

~~~
[
  {
    "stage": "draft_schema",
    "code": "schema_validation",
    "entity": null,
    "path": [
      "questions",
      1,
      "REFERENCE_IDENTIFICATION",
      "options"
    ],
    "observed": "too_short",
    "category": "contract",
    "severity": null,
    "expected": "Conform to the supplied contract and blueprint."
  },
  {
    "stage": "draft_schema",
    "code": "schema_validation",
    "entity": null,
    "path": [
      "questions",
      7,
      "<field>",
      "answer"
    ],
    "observed": "string_pattern_mismatch",
    "category": "contract",
    "severity": null,
    "expected": "Conform to the supplied contract and blueprint."
  },
  {
    "stage": "draft_schema",
    "code": "schema_validation",
    "entity": null,
    "path": [
      "questions",
      8,
      "<field>",
      "answer"
    ],
    "observed": "string_pattern_mismatch",
    "category": "contract",
    "severity": null,
    "expected": "Conform to the supplied contract and blueprint."
  },
  {
    "stage": "draft_schema",
    "code": "schema_validation",
    "entity": null,
    "path": [
      "questions",
      9,
      "<field>",
      "answer"
    ],
    "observed": "string_pattern_mismatch",
    "category": "contract",
    "severity": null,
    "expected": "Conform to the supplied contract and blueprint."
  }
]
~~~
