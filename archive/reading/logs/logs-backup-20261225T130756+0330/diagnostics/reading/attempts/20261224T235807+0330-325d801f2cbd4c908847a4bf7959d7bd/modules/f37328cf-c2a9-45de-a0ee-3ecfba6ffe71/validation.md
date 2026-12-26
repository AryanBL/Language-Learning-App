# B2 candidate `f37328cf-c2a9-45de-a0ee-3ecfba6ffe71`

Module validation **rejected**.

Final rejection `schema_validation`.

- passage_draft: passed
- draft_schema: failed

## Passage draft attempts

- `passage-a` draft accepted
  - words `633` (required range `{'min': 600, 'max': 750}`)

## Passage verdicts

### `passage-a` — rejected

word_range: `600-750` · genre: `opinion_article` · topic: `technology in daily life` · band: `B2`

Reasons:

- `module` · stage `draft_schema` · code `schema_validation` · observed `extra_forbidden` · path `questions.9.REFERENCE_IDENTIFICATION` — Conform to the supplied contract and blueprint.

## passage attempt 2

Validation status **Draft schema passed**. Model `nvidia/nemotron-3.5-lightning:free` → `nvidia/nemotron-3.5-lightning:free`. Duration `19274 ms`.

Normalizations `unpack_passages`.

Usage `{"prompt_tokens": 994, "input_tokens": 994, "completion_tokens": 938, "output_tokens": 938, "total_tokens": 1932, "cached_input_tokens": 0, "uncached_input_tokens": 994, "reasoning_tokens": 0, "non_reasoning_output_tokens": 938, "cost": 0}`.

~~~
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "The Double-Edged Screen",
      "paragraphs": [
        {
          "ref": "a",
          "text": "Morning commuters swipe their transit cards at the station gate. The digital board above the platform flickers with real-time updates. Sarah checks her smartwatch and sees the weather forecast for the afternoon meeting. She taps the screen to confirm her route, her thumb landing on the familiar map app icon. These small interactions have become the backdrop to daily travel for millions of city dwellers."
        },
        {
          "ref": "b",
          "text": "In the café across the street, the barista calls out names from a tablet screen. The queue moves faster than it did five years ago, but the personal exchange has narrowed to a quick nod. Regulars no longer chat about the weekend; they glance at the glowing menu, selecting their usual order with a single tap. The convenience is undeniable, yet the ease of selection comes at the cost of spontaneous conversation."
        },
        {
          "ref": "c",
          "text": "Later that evening, Sarah opens her laptop to finish a report. The cursor blinks on a blank document, the cursor a steady metronome against the hum of the fan. She reflects on how the same device that delivers news and entertainment also demands her attention with notifications. Each ping pulls her from the flow of thought, fragmenting the time she intended to dedicate to writing. The technology that promises efficiency often reshapes the very rhythm of work."
        },
        {
          "ref": "d",
          "text": "At home, the thermostat adjusts itself based on the household’s movement patterns. Lights dim when the last person leaves a room, and the sound system pauses a playlist if no one is listening. These automated responses create a sense of seamless living, a home that anticipates needs without explicit instruction. The underlying sensors collect data silently, building a profile of habits that informs future adjustments. Comfort becomes intertwined with constant, invisible monitoring."
        },
        {
          "ref": "e",
          "text": "Critics argue that the proliferation of connected devices erodes privacy under the guise of convenience. They point to instances where smart speakers have recorded conversations unintended for storage. The data collected is often aggregated and sold to third parties, turning personal behavior into a commodity. While users enjoy hands-free operation, they may remain unaware of the extent to which their daily choices are tracked and categorized."
        },
        {
          "ref": "f",
          "text": "Proponents counter that the benefits outweigh the risks, emphasizing improved safety and accessibility. Emergency services can locate a distressed caller more precisely when a smartphone’s GPS is active. People with mobility challenges can operate lights, doors, and appliances through simple voice commands. The argument rests on the premise that technological augmentation enhances quality of life, provided appropriate safeguards are in place. Transparency about data use remains a central demand from this camp."
        },
        {
          "ref": "g",
          "text": "The debate intensifies when considering the environmental cost of constant upgrades. Electronic waste grows as devices become obsolete faster than repair cycles allow. Rare earth minerals extracted for batteries and processors carry a heavy ecological footprint. Yet manufacturers promote recycling programs and modular designs as solutions. The tension between innovation and sustainability complicates the narrative that technology is uniformly beneficial."
        },
        {
          "ref": "h",
          "text": "Social interactions shift as screens mediate communication. A family dinner may be punctuated by each member checking messages, the shared moment fragmented by alert tones. Online platforms enable connection across distances, but they also curate the self through curated posts and filtered images. The result is a paradox: more ways to reach someone, yet potentially shallower engagement with those physically present. The quality of attention becomes a casualty of the very tools designed to keep us linked."
        },
        {
          "ref": "i",
          "text": "Ultimately, the integration of technology into daily life asks each user to weigh personal values against systemic pressures. The choice to embrace or resist certain features is not always binary; it exists along a spectrum of habits and boundaries. Setting intentional limits, such as designated device-free hours, can restore a sense of agency. The ongoing negotiation between convenience, connection, and conscience defines the contemporary relationship with the digital tools that surround us."
        }
      ]
    }
  ]
}
~~~

## questions attempt 1

Validation status **Failed · schema_validation**. Model `nvidia/nemotron-3.5-lightning:free` → `nvidia/nemotron-3.5-lightning:free`. Duration `32156 ms`.

Error `schema_validation`.

Failure stage `schema_validation`.

~~~
[
  [
    "questions",
    9,
    "REFERENCE_IDENTIFICATION"
  ]
]
~~~

Normalizations `attach_groups_to_passage, unpack_groups, unpack_questions, unpack_passages`.

Usage `{"prompt_tokens": 7761, "input_tokens": 7761, "completion_tokens": 2691, "output_tokens": 2691, "total_tokens": 10452, "cached_input_tokens": 0, "uncached_input_tokens": 7761, "reasoning_tokens": 0, "non_reasoning_output_tokens": 2691, "cost": 0}`.

~~~
{
  "questions": [
    {
      "slot": "q-a-1",
      "prompt": "What do morning commuters swipe at the station gate?",
      "justification": "Identifies an explicit everyday fact from the opening paragraph.",
      "family": "SHORT_ANSWER",
      "answer": [
        "transit cards"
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
            "text": "Morning commuters swipe their transit cards at the station gate."
          }
        ],
        "sentence_ids": [
          "a1"
        ]
      }
    },
    {
      "slot": "q-a-2",
      "prompt": "What does the digital board above the platform flicker with?",
      "justification": "Locates one explicit fact from the opening paragraph.",
      "family": "SHORT_ANSWER",
      "answer": [
        "real-time updates"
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
            "text": "The digital board above the platform flickers with real-time updates."
          }
        ],
        "sentence_ids": [
          "a2"
        ]
      }
    },
    {
      "slot": "q-a-3",
      "prompt": "What is the main message of the passage?",
      "justification": "Identifies the overall authorial position on technology in daily life.",
      "family": "MULTIPLE_CHOICE",
      "options": [
        {
          "ref": "a",
          "text": "Technology improves daily life without any negative consequences."
        },
        {
          "ref": "b",
          "text": "Technology offers convenience but raises concerns about privacy, environmental impact, and social interaction."
        },
        {
          "ref": "c",
          "text": "Technology should be resisted because it erodes personal agency."
        },
        {
          "ref": "d",
          "text": "Technology is solely responsible for improving safety and accessibility."
        }
      ],
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "e",
            "text": "Critics argue that the proliferation of connected devices erodes privacy under the guise of convenience."
          },
          {
            "paragraph": "g",
            "text": "The tension between innovation and sustainability complicates the narrative that technology is uniformly beneficial."
          }
        ],
        "sentence_ids": [
          "e1",
          "g1"
        ]
      }
    },
    {
      "slot": "q-a-4",
      "prompt": "Choose the ending that completes the sentence: The convenience of digital selection comes at the cost of spontaneous conversation, so _____.",
      "justification": "Tests integration of a claim and its qualification across the passage.",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-c",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "b",
            "text": "Regulars no longer chat about the weekend; they glance at the glowing menu, selecting their usual order with a single tap."
          },
          {
            "paragraph": "b",
            "text": "The convenience is undeniable, yet the ease of selection comes at the cost of spontaneous conversation."
          }
        ],
        "sentence_ids": [
          "b3",
          "b4"
        ]
      }
    },
    {
      "slot": "q-a-5",
      "prompt": "Choose the ending that completes the sentence: Technology that promises efficiency often reshapes the very rhythm of work, so _____.",
      "justification": "Tests relationship between claim and its consequence across paragraphs.",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-c",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "c",
            "text": "Each ping pulls her from the flow of thought, fragmenting the time she intended to dedicate to writing."
          },
          {
            "paragraph": "c",
            "text": "The technology that promises efficiency often reshapes the very rhythm of work."
          }
        ],
        "sentence_ids": [
          "c4",
          "c5"
        ]
      }
    },
    {
      "slot": "q-a-6",
      "prompt": "Choose the ending that completes the sentence: Social interactions shift as screens mediate communication, so _____.",
      "justification": "Tests identification of how a paragraph contributes to an explanation of mediated communication.",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-c",
      "answer": "e",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "A family dinner may be punctuated by each member checking messages, the shared moment fragmented by alert tones."
          },
          {
            "paragraph": "h",
            "text": "The result is a paradox: more ways to reach someone, yet potentially shallower engagement with those physically present."
          }
        ],
        "sentence_ids": [
          "h1",
          "h4"
        ]
      }
    },
    {
      "slot": "q-a-7",
      "prompt": "In paragraph e, the word 'aggregated' most nearly means _____.",
      "justification": "Identifies the contextual sense of a key vocabulary word.",
      "family": "VOCABULARY_IN_CONTEXT",
      "options": [
        {
          "ref": "a",
          "text": "collected and organized into a group"
        },
        {
          "ref": "b",
          "text": "hidden from public view"
        },
        {
          "ref": "c",
          "text": "measured and recorded precisely"
        },
        {
          "ref": "d",
          "text": "discarded as waste material"
        }
      ],
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "e",
            "text": "The data collected is often aggregated and sold to third parties, turning personal behavior into a commodity."
          }
        ],
        "sentence_ids": [
          "e3"
        ]
      }
    },
    {
      "slot": "q-a-8",
      "prompt": "Which statement best reflects the author's communicative intent in the final paragraph?",
      "justification": "Identifies the author's position from textual evidence.",
      "family": "MULTIPLE_CHOICE",
      "options": [
        {
          "ref": "a",
          "text": "The author argues that technology should be completely resisted."
        },
        {
          "ref": "b",
          "text": "The author claims that technological augmentation inevitably erodes privacy."
        },
        {
          "ref": "c",
          "text": "The author suggests that setting intentional limits can restore a sense of agency."
        },
        {
          "ref": "d",
          "text": "The author asserts that convenience always outweighs the risks of technology."
        }
      ],
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "i",
            "text": "Setting intentional limits, such as designated device-free hours, can restore a sense of agency."
          }
        ],
        "sentence_ids": [
          "i3"
        ]
      }
    },
    {
      "slot": "q-a-9",
      "prompt": "Which statement most precisely distinguishes the fine shade of meaning in the author's argument about technology's role?",
      "justification": "Tests integration of separated qualifications whose relationship changes interpretation.",
      "family": "MULTIPLE_CHOICE",
      "options": [
        {
          "ref": "a",
          "text": "Technology is uniformly beneficial if appropriate safeguards are in place."
        },
        {
          "ref": "b",
          "text": "The narrative that technology is uniformly beneficial is complicated by tension between innovation and sustainability."
        },
        {
          "ref": "c",
          "text": "Technological augmentation enhances quality of life regardless of data use transparency."
        },
        {
          "ref": "d",
          "text": "Proponents counter that the benefits outweigh the risks, emphasizing improved safety and accessibility."
        }
      ],
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "The argument rests on the premise that technological augmentation enhances quality of life, provided appropriate safeguards are in place."
          },
          {
            "paragraph": "g",
            "text": "The tension between innovation and sustainability complicates the narrative that technology is uniformly beneficial."
          }
        ],
        "sentence_ids": [
          "f5",
          "g5"
        ]
      }
    },
    {
      "slot": "q-a-10",
      "prompt": "Find the unique third-person pronoun and its antecedent in paragraph b.",
      "justification": "Identifies a referring expression and its clear antecedent.",
      "family": "REFERENCE_IDENTIFICATION",
      "options": [
        {
          "ref": "a",
          "text": "She"
        },
        {
          "ref": "b",
          "text": "it"
        },
        {
          "ref": "h",
          "text": "they"
        },
        {
          "ref": "i",
          "text": "it"
        }
      ],
      "answer": "b",
      "expression": {
        "paragraph": "b",
        "text": "it"
      },
      "referent": {
        "paragraph": "b",
        "text": "the barista"
      },
      "additional_anchors": [
        {
          "paragraph": "b",
          "text": "the queue"
        }
      ],
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "b",
            "text": "the barista calls out names from a tablet screen."
          }
        ],
        "sentence_ids": [
          "b1"
        ]
      }
    }
  ],
  "rationale": "Items cover the B2 blueprint range from explicit factual recall (A1–A2) to integrated synthesis of competing claims and nuanced stance (C1–C2). Short-answer items anchor in the opening paragraphs with verbatim evidence. Multiple-choice items test main idea, vocabulary in context, authorial intent, and integrative interpretation. Matching sentence-endings require connecting claims to their qualifications or consequences across paragraph boundaries. Reference identification isolates a unique third-person pronoun with a single antecedent occurrence. All questions are self-contained, use only the frozen passage, and avoid regional vocabulary or specialist knowledge.",
  "passages": [
    {
      "slot": "passage-a",
      "groups": [
        {
          "ref": "g-c",
          "instructions": "Match each stem to the ending that best completes it, based on the passage.",
          "headers": [],
          "reuse": false,
          "options": [
            {
              "ref": "a",
              "text": "people no longer need to speak face-to-face."
            },
            {
              "ref": "b",
              "text": "the quality of attention becomes a casualty of the very tools designed to keep us linked."
            },
            {
              "ref": "c",
              "text": "spontaneous conversation is diminished."
            },
            {
              "ref": "d",
              "text": "the very rhythm of work is reshaped."
            },
            {
              "ref": "e",
              "text": "more ways to reach someone, yet potentially shallower engagement with those physically present."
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

- `module` · stage `draft_schema` · code `schema_validation` · observed `extra_forbidden` · path `questions.9.REFERENCE_IDENTIFICATION` — Conform to the supplied contract and blueprint.

~~~
[
  {
    "stage": "draft_schema",
    "code": "schema_validation",
    "entity": null,
    "path": [
      "questions",
      9,
      "REFERENCE_IDENTIFICATION"
    ],
    "observed": "extra_forbidden",
    "category": "contract",
    "severity": null,
    "expected": "Conform to the supplied contract and blueprint."
  }
]
~~~

## questions attempt 2

Validation status **Failed · schema_validation**. Model `nvidia/nemotron-3.5-lightning:free` → `nvidia/nemotron-3.5-lightning:free`. Duration `33723 ms`.

Error `schema_validation`.

Failure stage `schema_validation`.

~~~
[
  [
    "questions",
    9,
    "REFERENCE_IDENTIFICATION"
  ]
]
~~~

Normalizations `attach_groups_to_passage, unpack_groups, unpack_questions, unpack_passages`.

Usage `{"prompt_tokens": 7772, "input_tokens": 7772, "completion_tokens": 2604, "output_tokens": 2604, "total_tokens": 10376, "cached_input_tokens": 0, "uncached_input_tokens": 7772, "reasoning_tokens": 0, "non_reasoning_output_tokens": 2604, "cost": 0}`.

~~~
{
  "questions": [
    {
      "slot": "q-a-1",
      "prompt": "What morning action do commuters perform at the station gate?",
      "justification": "Locates an explicit everyday fact from the opening paragraph.",
      "family": "SHORT_ANSWER",
      "answer": [
        "swipe their transit cards"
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
            "text": "Morning commuters swipe their transit cards at the station gate."
          }
        ],
        "sentence_ids": [
          "a1"
        ]
      }
    },
    {
      "slot": "q-a-2",
      "prompt": "What do commuters use to check the weather forecast?",
      "justification": "Locates a concrete detail through a nearby reference in the opening paragraph.",
      "family": "SHORT_ANSWER",
      "answer": [
        "smartwatch"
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
            "text": "Sarah checks her smartwatch and sees the weather forecast for the afternoon meeting."
          }
        ],
        "sentence_ids": [
          "a3"
        ]
      }
    },
    {
      "slot": "q-a-3",
      "prompt": "What is the main message of the passage?",
      "justification": "Identifies the overall theme of technology's role in daily life.",
      "family": "MULTIPLE_CHOICE",
      "options": [
        {
          "ref": "a",
          "text": "Technology makes daily tasks more efficient but reduces spontaneous human interaction."
        },
        {
          "ref": "b",
          "text": "Connected devices improve safety and accessibility for all users without any drawbacks."
        },
        {
          "ref": "c",
          "text": "The environmental cost of technology outweighs its benefits for daily life."
        },
        {
          "ref": "d",
          "text": "Technology has uniformly positive effects on how people communicate and work."
        }
      ],
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "b",
            "text": "The convenience is undeniable, yet the ease of selection comes at the cost of spontaneous conversation."
          },
          {
            "paragraph": "h",
            "text": "The quality of attention becomes a casualty of the very tools designed to keep us linked."
          }
        ],
        "sentence_ids": [
          "b4",
          "h5"
        ]
      }
    },
    {
      "slot": "q-a-4",
      "prompt": "Complete the sentence: As technology becomes more pervasive, people rely on it for convenience but ___.",
      "justification": "Provides a parallel grammatical ending supported by the passage's central tension.",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-c",
      "answer": "e6",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "e",
            "text": "While users enjoy hands-free operation, they may remain unaware of the extent to which their daily choices are tracked and categorized."
          },
          {
            "paragraph": "h",
            "text": "The quality of attention becomes a casualty of the very tools designed to keep us linked."
          }
        ],
        "sentence_ids": [
          "e4",
          "h5"
        ]
      }
    },
    {
      "slot": "q-a-5",
      "prompt": "Complete the sentence: Proponents emphasize technological benefits but acknowledge ___.",
      "justification": "Provides a parallel grammatical ending supported by the proponents' qualified claim.",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-c",
      "answer": "f5",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "Transparency about data use remains a central demand from this camp."
          }
        ],
        "sentence_ids": [
          "f5"
        ]
      }
    },
    {
      "slot": "q-a-6",
      "prompt": "Complete the sentence: The passage suggests that more connection methods result in ___ engagement.",
      "justification": "Provides a parallel grammatical ending supported by the passage's paradox about communication.",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-c",
      "answer": "h5",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "The quality of attention becomes a casualty of the very tools designed to keep us linked."
          }
        ],
        "sentence_ids": [
          "h5"
        ]
      }
    },
    {
      "slot": "q-a-7",
      "prompt": "In paragraph e, the word 'aggregated' most closely means ___.",
      "justification": "Identifies the contextual sense of a vocabulary item from the passage.",
      "family": "VOCABULARY_IN_CONTEXT",
      "options": [
        {
          "ref": "a",
          "text": "organized systematically"
        },
        {
          "ref": "b",
          "text": "sorted into categories"
        },
        {
          "ref": "c",
          "text": "collected and combined into a whole"
        },
        {
          "ref": "d",
          "text": "distributed evenly across sources"
        }
      ],
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "e",
            "text": "The data collected is often aggregated and sold to third parties, turning personal behavior into a commodity."
          }
        ],
        "sentence_ids": [
          "e3"
        ]
      }
    },
    {
      "slot": "q-a-8",
      "prompt": "Which statement best reflects the author's position on technology in daily life?",
      "justification": "Identifies the author's communicative intent from the passage's concluding perspective.",
      "family": "MULTIPLE_CHOICE",
      "options": [
        {
          "ref": "a",
          "text": "Technology should be resisted entirely due to its negative effects on privacy and environment."
        },
        {
          "ref": "b",
          "text": "Technology uniformly improves quality of life and poses no significant drawbacks."
        },
        {
          "ref": "c",
          "text": "Technology offers benefits but requires safeguards and individual negotiation of its use."
        },
        {
          "ref": "d",
          "text": "Technology's environmental cost makes it unsustainable regardless of its convenience."
        }
      ],
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "i",
            "text": "Ultimately, the integration of technology into daily life asks each user to weigh personal values against systemic pressures."
          },
          {
            "paragraph": "g",
            "text": "The tension between innovation and sustainability complicates the narrative that technology is uniformly beneficial."
          }
        ],
        "sentence_ids": [
          "i1",
          "g5"
        ]
      }
    },
    {
      "slot": "q-a-9",
      "prompt": "Which option integrates information from separated parts of the passage to form a supported interpretation?",
      "justification": "Distinguishes a fine shade of meaning by integrating qualifications from multiple paragraphs.",
      "family": "MULTIPLE_CHOICE",
      "options": [
        {
          "ref": "a",
          "text": "Technology improves safety but compromises privacy regardless of safeguards."
        },
        {
          "ref": "b",
          "text": "The convenience of technology comes at the cost of spontaneous human interaction and deeper engagement."
        },
        {
          "ref": "c",
          "text": "Environmental concerns about e-waste are the most significant drawback of technological progress."
        },
        {
          "ref": "d",
          "text": "People with mobility challenges benefit most from technological augmentation of daily tasks."
        }
      ],
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "b",
            "text": "The convenience is undeniable, yet the ease of selection comes at the cost of spontaneous conversation."
          },
          {
            "paragraph": "h",
            "text": "The quality of attention becomes a casualty of the very tools designed to keep us linked."
          }
        ],
        "sentence_ids": [
          "b4",
          "h5"
        ]
      }
    },
    {
      "slot": "q-a-10",
      "prompt": "Identify the pronoun with a clear antecedent in paragraph b.",
      "justification": "Resolves a referring expression from a unique third-person pronoun occurrence.",
      "family": "REFERENCE_IDENTIFICATION",
      "options": [
        {
          "ref": "a",
          "text": "She"
        },
        {
          "ref": "b",
          "text": "it"
        },
        {
          "ref": "b",
          "text": "they"
        },
        {
          "ref": "h",
          "text": "they"
        },
        {
          "ref": "i",
          "text": "it"
        }
      ],
      "answer": "b",
      "expression": {
        "paragraph": "b",
        "text": "it"
      },
      "referent": {
        "paragraph": "b",
        "text": "the queue"
      },
      "additional_anchors": [
        {
          "paragraph": "b",
          "text": "the personal exchange"
        }
      ],
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "b",
            "text": "the queue moves faster than it did five years ago, but the personal exchange has narrowed to a quick nod."
          }
        ],
        "sentence_ids": [
          "b2"
        ]
      }
    }
  ],
  "rationale": "The items span the B2 band difficulty range, from A1 extraction of explicit facts to C2 synthesis across separated paragraphs. SHORT_ANSWER items target distinct concrete facts from the opening paragraphs. MULTIPLE_CHOICE distractors misread actual details, attributions, or qualifications. MATCHING_SENTENCE_ENDINGS provide parallel grammatical endings grounded in the passage's central tensions. VOCABULARY_IN_CONTEXT quotes a word with four grammatical alternatives distinguishing contextual senses. REFERENCE_IDENTIFICATION uses a unique third-person pronoun with a clear single-occurrence antecedent. All evidence is verifiable within the supplied frozen passage.",
  "passages": [
    {
      "slot": "passage-a",
      "groups": [
        {
          "ref": "g-c",
          "instructions": "Complete each sentence stem with the option that best maintains the grammatical structure and logical relationship.",
          "headers": [],
          "reuse": false,
          "options": []
        }
      ]
    }
  ]
}
~~~

## questions attempt 2 rejected

Stage `draft_schema`. Reason `schema_validation`. Code `schema_validation`.

- `module` · stage `draft_schema` · code `schema_validation` · observed `extra_forbidden` · path `questions.9.REFERENCE_IDENTIFICATION` — Conform to the supplied contract and blueprint.

~~~
[
  {
    "stage": "draft_schema",
    "code": "schema_validation",
    "entity": null,
    "path": [
      "questions",
      9,
      "REFERENCE_IDENTIFICATION"
    ],
    "observed": "extra_forbidden",
    "category": "contract",
    "severity": null,
    "expected": "Conform to the supplied contract and blueprint."
  }
]
~~~
