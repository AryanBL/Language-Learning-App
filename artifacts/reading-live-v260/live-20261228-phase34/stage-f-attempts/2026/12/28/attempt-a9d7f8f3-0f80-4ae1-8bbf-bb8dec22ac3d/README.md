# Reading attempt

## Attempt overview

Created 2026-12-28 19:55:55 +0330 (Asia/Tehran). Noted status: approved.

```
{
  "logging_schema_version": 1,
  "attempt_id": "a9d7f8f3-0f80-4ae1-8bbf-bb8dec22ac3d",
  "parent_attempt_id": null,
  "retry_number": 0,
  "timezone": "Asia/Tehran",
  "source_host": "AryanDesktop",
  "reading_skill_version": "2.6.0",
  "blueprint_version": "2.6.0",
  "cefr_level": "C1",
  "language": "en",
  "provider_and_model": {
    "provider": "injected"
  }
}
```

[Timeline](timeline.md) · [Attempt metadata](attempt.json)

## Generation configuration

### 2026-12-28 19:55:56 +0330 · configuration · allocation-resolved

[Event 2](events/000002-20261228-195556+0330-configuration-allocation-resolved.json)

```
{
  "module_id": "81a78b97-4c22-4994-bcab-9150154e580e",
  "blueprint": {
    "id": "C1",
    "version": "2.6.0",
    "competency_version": "1.0.0",
    "intended_use": "full module",
    "target_band": "C1",
    "passage_count": 1,
    "scoring_unit_count": 10,
    "require_independent_passages": true,
    "passage_specs": [
      {
        "difficulty_bands": {
          "R02": "A1",
          "R06": "A2",
          "R01": "B1",
          "R08": "B2",
          "R05": "B2",
          "R07": "C1",
          "R04": "C1",
          "R09": "C2",
          "R03": "C2"
        },
        "paragraphs": {
          "min": 7,
          "max": 9
        },
        "blocks": [
          "short:02,02",
          "ref:06",
          "choice:01",
          "endings:08,05",
          "features:07,04",
          "choice:09",
          "vocab:03"
        ],
        "band": "C1",
        "count": 1,
        "scoring_units_per_passage": 10,
        "words": {
          "min": 600,
          "max": 750,
          "target": 675
        },
        "genre_purposes": {
          "analytical_essay": "information_and_argument",
          "criticism": "information_and_argument",
          "formal_correspondence": "correspondence",
          "literary_sketch": "leisure"
        },
        "allowed_topics": [
          "public communication",
          "collective memory",
          "work and social change"
        ],
        "complexity": "Open with short everyday sentences and two prominent concrete facts. Develop increasingly nuanced claims, qualifications and perspectives so the text also supports the C1 and C2 question slots.",
        "allowed_competencies": [
          "R02",
          "R06",
          "R01",
          "R08",
          "R05",
          "R07",
          "R04",
          "R09",
          "R03"
        ],
        "family_max_units_per_passage": {
          "SHORT_ANSWER": 4,
          "REFERENCE_IDENTIFICATION": 4,
          "MULTIPLE_CHOICE": 4,
          "MATCHING_SENTENCE_ENDINGS": 4,
          "MATCHING_FEATURES": 4,
          "VOCABULARY_IN_CONTEXT": 4
        },
        "extractive_units_per_passage": {
          "min": 0,
          "max": 3
        },
        "extractive_max_words": {
          "SHORT_ANSWER": 4
        }
      }
    ],
    "module_competency_groups": [
      [
        "R04"
      ],
      [
        "R05"
      ],
      [
        "R07"
      ],
      [
        "R08"
      ],
      [
        "R09"
      ]
    ],
    "band_requirements": [],
    "min_distinct_families": 3,
    "max_multiple_choice_units": 3,
    "selected_units": {
      "min": 5,
      "max": 9
    },
    "extractive_units": {
      "min": 1,
      "max": 5
    },
    "evidence_minimum": {
      "anchored_spans_per_answer": 1,
      "separated_spans_for_R09": 2,
      "not_given_scope": "all_paragraphs"
    },
    "allow_surrounding_punctuation_normalization": false
  },
  "slots": [
    {
      "slot": "passage-a",
      "band": "C1",
      "genre": "analytical_essay",
      "topic": "public communication",
      "purpose": "information_and_argument",
      "words": {
        "min": 600,
        "max": 750,
        "target": 675
      },
      "questions": [
        {
          "slot": "q-a-1",
          "family": "SHORT_ANSWER",
          "competency": "R02",
          "difficulty": "A1",
          "max_words": 4
        },
        {
          "slot": "q-a-2",
          "family": "SHORT_ANSWER",
          "competency": "R02",
          "difficulty": "A1",
          "max_words": 4
        },
        {
          "slot": "q-a-3",
          "family": "REFERENCE_IDENTIFICATION",
          "competency": "R06",
          "difficulty": "A2"
        },
        {
          "slot": "q-a-4",
          "family": "MULTIPLE_CHOICE",
          "competency": "R01",
          "difficulty": "B1"
        },
        {
          "slot": "q-a-5",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "competency": "R08",
          "difficulty": "B2",
          "group": "g-d"
        },
        {
          "slot": "q-a-6",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "competency": "R05",
          "difficulty": "B2",
          "group": "g-d"
        },
        {
          "slot": "q-a-7",
          "family": "MATCHING_FEATURES",
          "competency": "R07",
          "difficulty": "C1",
          "group": "g-e"
        },
        {
          "slot": "q-a-8",
          "family": "MATCHING_FEATURES",
          "competency": "R04",
          "difficulty": "C1",
          "group": "g-e"
        },
        {
          "slot": "q-a-9",
          "family": "MULTIPLE_CHOICE",
          "competency": "R09",
          "difficulty": "C2"
        },
        {
          "slot": "q-a-10",
          "family": "VOCABULARY_IN_CONTEXT",
          "competency": "R03",
          "difficulty": "C2"
        }
      ],
      "word_budget": [
        67,
        83
      ],
      "groups": [
        {
          "ref": "g-d",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "questions": [
            "q-a-5",
            "q-a-6"
          ]
        },
        {
          "ref": "g-e",
          "family": "MATCHING_FEATURES",
          "questions": [
            "q-a-7",
            "q-a-8"
          ]
        }
      ],
      "paragraphs": {
        "min": 7,
        "max": 9
      },
      "complexity": "Open with short everyday sentences and two prominent concrete facts. Develop increasingly nuanced claims, qualifications and perspectives so the text also supports the C1 and C2 question slots."
    }
  ],
  "stage_configuration": {
    "provider": "injected"
  },
  "budgets": {
    "operations": 10,
    "http": 10,
    "recovery_attempts": 3,
    "deadline_at": "2026-12-28T16:40:56.322204+00:00"
  }
}
```

### 2026-12-28 19:55:57 +0330 · configuration · allocation-resolved

[Event 35](events/000035-20261228-195557+0330-configuration-allocation-resolved.json)

```
{
  "module_id": "93c57555-f93b-458b-a4be-ed6d7d3602a4",
  "blueprint": {
    "id": "C1",
    "version": "2.6.0",
    "competency_version": "1.0.0",
    "intended_use": "full module",
    "target_band": "C1",
    "passage_count": 1,
    "scoring_unit_count": 10,
    "require_independent_passages": true,
    "passage_specs": [
      {
        "difficulty_bands": {
          "R02": "A1",
          "R06": "A2",
          "R01": "B1",
          "R08": "B2",
          "R05": "B2",
          "R07": "C1",
          "R04": "C1",
          "R09": "C2",
          "R03": "C2"
        },
        "paragraphs": {
          "min": 7,
          "max": 9
        },
        "blocks": [
          "short:02,02",
          "ref:06",
          "choice:01",
          "endings:08,05",
          "features:07,04",
          "choice:09",
          "vocab:03"
        ],
        "band": "C1",
        "count": 1,
        "scoring_units_per_passage": 10,
        "words": {
          "min": 600,
          "max": 750,
          "target": 675
        },
        "genre_purposes": {
          "analytical_essay": "information_and_argument",
          "criticism": "information_and_argument",
          "formal_correspondence": "correspondence",
          "literary_sketch": "leisure"
        },
        "allowed_topics": [
          "public communication",
          "collective memory",
          "work and social change"
        ],
        "complexity": "Open with short everyday sentences and two prominent concrete facts. Develop increasingly nuanced claims, qualifications and perspectives so the text also supports the C1 and C2 question slots.",
        "allowed_competencies": [
          "R02",
          "R06",
          "R01",
          "R08",
          "R05",
          "R07",
          "R04",
          "R09",
          "R03"
        ],
        "family_max_units_per_passage": {
          "SHORT_ANSWER": 4,
          "REFERENCE_IDENTIFICATION": 4,
          "MULTIPLE_CHOICE": 4,
          "MATCHING_SENTENCE_ENDINGS": 4,
          "MATCHING_FEATURES": 4,
          "VOCABULARY_IN_CONTEXT": 4
        },
        "extractive_units_per_passage": {
          "min": 0,
          "max": 3
        },
        "extractive_max_words": {
          "SHORT_ANSWER": 4
        }
      }
    ],
    "module_competency_groups": [
      [
        "R04"
      ],
      [
        "R05"
      ],
      [
        "R07"
      ],
      [
        "R08"
      ],
      [
        "R09"
      ]
    ],
    "band_requirements": [],
    "min_distinct_families": 3,
    "max_multiple_choice_units": 3,
    "selected_units": {
      "min": 5,
      "max": 9
    },
    "extractive_units": {
      "min": 1,
      "max": 5
    },
    "evidence_minimum": {
      "anchored_spans_per_answer": 1,
      "separated_spans_for_R09": 2,
      "not_given_scope": "all_paragraphs"
    },
    "allow_surrounding_punctuation_normalization": false
  },
  "slots": [
    {
      "slot": "passage-a",
      "band": "C1",
      "genre": "analytical_essay",
      "topic": "public communication",
      "purpose": "information_and_argument",
      "words": {
        "min": 600,
        "max": 750,
        "target": 675
      },
      "questions": [
        {
          "slot": "q-a-1",
          "family": "SHORT_ANSWER",
          "competency": "R02",
          "difficulty": "A1",
          "max_words": 4
        },
        {
          "slot": "q-a-2",
          "family": "SHORT_ANSWER",
          "competency": "R02",
          "difficulty": "A1",
          "max_words": 4
        },
        {
          "slot": "q-a-3",
          "family": "REFERENCE_IDENTIFICATION",
          "competency": "R06",
          "difficulty": "A2"
        },
        {
          "slot": "q-a-4",
          "family": "MULTIPLE_CHOICE",
          "competency": "R01",
          "difficulty": "B1"
        },
        {
          "slot": "q-a-5",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "competency": "R08",
          "difficulty": "B2",
          "group": "g-d"
        },
        {
          "slot": "q-a-6",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "competency": "R05",
          "difficulty": "B2",
          "group": "g-d"
        },
        {
          "slot": "q-a-7",
          "family": "MATCHING_FEATURES",
          "competency": "R07",
          "difficulty": "C1",
          "group": "g-e"
        },
        {
          "slot": "q-a-8",
          "family": "MATCHING_FEATURES",
          "competency": "R04",
          "difficulty": "C1",
          "group": "g-e"
        },
        {
          "slot": "q-a-9",
          "family": "MULTIPLE_CHOICE",
          "competency": "R09",
          "difficulty": "C2"
        },
        {
          "slot": "q-a-10",
          "family": "VOCABULARY_IN_CONTEXT",
          "competency": "R03",
          "difficulty": "C2"
        }
      ],
      "word_budget": [
        67,
        83
      ],
      "groups": [
        {
          "ref": "g-d",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "questions": [
            "q-a-5",
            "q-a-6"
          ]
        },
        {
          "ref": "g-e",
          "family": "MATCHING_FEATURES",
          "questions": [
            "q-a-7",
            "q-a-8"
          ]
        }
      ],
      "paragraphs": {
        "min": 7,
        "max": 9
      },
      "complexity": "Open with short everyday sentences and two prominent concrete facts. Develop increasingly nuanced claims, qualifications and perspectives so the text also supports the C1 and C2 question slots."
    }
  ],
  "stage_configuration": {
    "provider": "injected"
  },
  "budgets": {
    "operations": 10,
    "http": 10,
    "recovery_attempts": 3,
    "deadline_at": "2026-12-28T16:40:56.322204+00:00"
  }
}
```

## Passage generation

### 2026-12-28 19:55:56 +0330 · passage · operation-started

[Event 4](events/000004-20261228-195556+0330-passage-operation-started.json)

```
{
  "module_id": "81a78b97-4c22-4994-bcab-9150154e580e",
  "operation": "generate",
  "request": {
    "_candidate_id": "81a78b97-4c22-4994-bcab-9150154e580e",
    "slots": [
      {
        "slot": "passage-a",
        "band": "C1",
        "genre": "analytical_essay",
        "topic": "public communication",
        "purpose": "information_and_argument",
        "words": {
          "min": 600,
          "max": 750,
          "target": 675
        },
        "questions": [
          {
            "slot": "q-a-1",
            "family": "SHORT_ANSWER",
            "competency": "R02",
            "difficulty": "A1",
            "max_words": 4
          },
          {
            "slot": "q-a-2",
            "family": "SHORT_ANSWER",
            "competency": "R02",
            "difficulty": "A1",
            "max_words": 4
          },
          {
            "slot": "q-a-3",
            "family": "REFERENCE_IDENTIFICATION",
            "competency": "R06",
            "difficulty": "A2"
          },
          {
            "slot": "q-a-4",
            "family": "MULTIPLE_CHOICE",
            "competency": "R01",
            "difficulty": "B1"
          },
          {
            "slot": "q-a-5",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "competency": "R08",
            "difficulty": "B2",
            "group": "g-d"
          },
          {
            "slot": "q-a-6",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "competency": "R05",
            "difficulty": "B2",
            "group": "g-d"
          },
          {
            "slot": "q-a-7",
            "family": "MATCHING_FEATURES",
            "competency": "R07",
            "difficulty": "C1",
            "group": "g-e"
          },
          {
            "slot": "q-a-8",
            "family": "MATCHING_FEATURES",
            "competency": "R04",
            "difficulty": "C1",
            "group": "g-e"
          },
          {
            "slot": "q-a-9",
            "family": "MULTIPLE_CHOICE",
            "competency": "R09",
            "difficulty": "C2"
          },
          {
            "slot": "q-a-10",
            "family": "VOCABULARY_IN_CONTEXT",
            "competency": "R03",
            "difficulty": "C2"
          }
        ],
        "word_budget": [
          67,
          83
        ],
        "groups": [
          {
            "ref": "g-d",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "questions": [
              "q-a-5",
              "q-a-6"
            ]
          },
          {
            "ref": "g-e",
            "family": "MATCHING_FEATURES",
            "questions": [
              "q-a-7",
              "q-a-8"
            ]
          }
        ],
        "paragraphs": {
          "min": 7,
          "max": 9
        },
        "complexity": "Open with short everyday sentences and two prominent concrete facts. Develop increasingly nuanced claims, qualifications and perspectives so the text also supports the C1 and C2 question slots."
      }
    ],
    "skill_version": "2.6.0",
    "previous_content": [],
    "passage_plan": {
      "level": "C1",
      "target_words": 675,
      "paragraphs": [
        {
          "ref": "a",
          "objective": "Frame the question and establish the writer's position",
          "advisory_words": 85
        },
        {
          "ref": "b",
          "objective": "Explain the background and competing interests",
          "advisory_words": 85
        },
        {
          "ref": "c",
          "objective": "Develop the first reason and its basis",
          "advisory_words": 85
        },
        {
          "ref": "d",
          "objective": "Show how a concrete example supports the reason",
          "advisory_words": 84
        },
        {
          "ref": "e",
          "objective": "Develop an alternative view fairly",
          "advisory_words": 84
        },
        {
          "ref": "f",
          "objective": "Qualify the claim in light of a limitation",
          "advisory_words": 84
        },
        {
          "ref": "g",
          "objective": "Compare the implications of the two views",
          "advisory_words": 84
        },
        {
          "ref": "h",
          "objective": "Draw a qualified conclusion from the preceding reasons",
          "advisory_words": 84
        }
      ],
      "required_opportunities": [
        {
          "slot": "q-a-1",
          "family": "SHORT_ANSWER",
          "competency": "R02",
          "difficulty": "A1",
          "max_words": 4,
          "reading_operation": "Locate or paraphrase information expressly stated in the passage.",
          "evidence_scope": "opening",
          "requirement": "Distinct, explicitly stated information with a clear subject and context. Provide a unique, contiguous extract within the slot's word limit."
        },
        {
          "slot": "q-a-2",
          "family": "SHORT_ANSWER",
          "competency": "R02",
          "difficulty": "A1",
          "max_words": 4,
          "reading_operation": "Locate or paraphrase information expressly stated in the passage.",
          "evidence_scope": "opening",
          "requirement": "Distinct, explicitly stated information with a clear subject and context. Provide a unique, contiguous extract within the slot's word limit."
        },
        {
          "slot": "q-a-3",
          "family": "REFERENCE_IDENTIFICATION",
          "competency": "R06",
          "difficulty": "A2",
          "reading_operation": "Resolve a referring expression or interpret a cohesive link.",
          "evidence_scope": "target_and_antecedent",
          "requirement": "A referring expression with one defensible grammatical or discourse antecedent. Include a prior antecedent of at most four words and three plausible alternative noun phrases that the text rules out."
        },
        {
          "slot": "q-a-4",
          "family": "MULTIPLE_CHOICE",
          "competency": "R01",
          "difficulty": "B1",
          "reading_operation": "Identify the main message or summarize the text as a whole.",
          "evidence_scope": "whole_passage",
          "requirement": "A coherent central message developed across the passage."
        },
        {
          "slot": "q-a-5",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "competency": "R08",
          "difficulty": "B2",
          "group": "g-d",
          "reading_operation": "Explain the relationship between a claim, reason, and evidence using the text.",
          "evidence_scope": "contextual",
          "requirement": "An identifiable claim and the reason or evidence the writer uses to support it. Develop relationships with distinct, defensible completions."
        },
        {
          "slot": "q-a-6",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "competency": "R05",
          "difficulty": "B2",
          "group": "g-d",
          "reading_operation": "Identify the function, order, or relationship of parts of the discourse.",
          "evidence_scope": "contextual",
          "requirement": "A discernible function, contrast, qualification or progression in the discourse. Develop relationships with distinct, defensible completions."
        },
        {
          "slot": "q-a-7",
          "family": "MATCHING_FEATURES",
          "competency": "R07",
          "difficulty": "C1",
          "group": "g-e",
          "reading_operation": "Identify the author's position or communicative intent from textual evidence.",
          "evidence_scope": "whole_passage_search",
          "requirement": "A discernible authorial attitude, stance, purpose or claim distinct from other views. Make the relevant people, viewpoints or categories distinguishable."
        },
        {
          "slot": "q-a-8",
          "family": "MATCHING_FEATURES",
          "competency": "R04",
          "difficulty": "C1",
          "group": "g-e",
          "reading_operation": "Derive a warranted implication from textual clues.",
          "evidence_scope": "contextual",
          "requirement": "Complementary textual clues that jointly warrant a conclusion left unstated. Make the relevant people, viewpoints or categories distinguishable."
        },
        {
          "slot": "q-a-9",
          "family": "MULTIPLE_CHOICE",
          "competency": "R09",
          "difficulty": "C2",
          "reading_operation": "Integrate information from separated parts of the same passage into a single supported interpretation.",
          "evidence_scope": "cross_paragraph",
          "requirement": "Complementary information in separate paragraphs that must be combined."
        },
        {
          "slot": "q-a-10",
          "family": "VOCABULARY_IN_CONTEXT",
          "competency": "R03",
          "difficulty": "C2",
          "reading_operation": "Use surrounding language to determine the intended sense of a word or phrase.",
          "evidence_scope": "contextual",
          "requirement": "A word or phrase whose intended sense is recoverable from surrounding language."
        }
      ]
    },
    "segment": "passage",
    "_http_reserve": 4
  }
}
```

### 2026-12-28 19:55:56 +0330 · passage · decoded-response

[Event 5](events/000005-20261228-195556+0330-passage-decoded-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "site-90190535",
      "paragraphs": [
        {
          "ref": "a",
          "text": "The anchors hold markers site-90190535-00, site-90190535-01, site-90190535-09. 2702369: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 4893013: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 8737011: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 7975002: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 9936967 1172733 9533172 9053129 8571749 4420287 6253744 8907214 7387879 3761291"
        },
        {
          "ref": "b",
          "text": "The anchors hold markers site-90190535-02. They are sunk. The ropes and the sails are dry, and the oars are ready. 4571412: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 6092647: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 9864099: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 4557582 2637660 5614499 5673816 5991786 2302344 3233252 6715793 3158254 7695931 6117207 5331229 5987186 6625815 4650335 9099052"
        },
        {
          "ref": "c",
          "text": "The anchors hold markers site-90190535-02. 790064: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 9575641: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 3406366: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 1338724: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 9848147 4167564 194971 3907926 6013164 477097 4580303 4713534 1526117 1153038 9645768 4593714"
        },
        {
          "ref": "d",
          "text": "The anchors hold markers site-90190535-03. 1863482: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 1992927: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 9356335: The sandbank shifts south after storms, closing a channel that once reached the estuary. 5328588: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 5510842 8524119 5972401 7218026 4437569 4119624 7462247 1707146"
        },
        {
          "ref": "e",
          "text": "The anchors hold markers site-90190535-04. 277010: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2419173: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 2261960: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 6234963: The sandbank shifts south after storms, closing a channel that once reached the estuary. 9333799 616664 7695741 2337490 5628252 616016 5609367 3396475"
        },
        {
          "ref": "f",
          "text": "The anchors hold markers site-90190535-05. 4421077: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 4890133: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 5704717: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 949574: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 8288256 6416691 9220912 17334 1538691 9753836 2631024 602307 7944879 7869331"
        },
        {
          "ref": "g",
          "text": "The anchors hold markers site-90190535-06. 1987107: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 581395: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 5803561: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 1477252: The sandbank shifts south after storms, closing a channel that once reached the estuary. 7042828 3669808 610418 118391 4418260 7196037 3322587 2504340 4864119 5989635"
        },
        {
          "ref": "h",
          "text": "The anchors hold markers site-90190535-07. 2760478: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2397115: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4241826: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 6614150: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 1120997 2267741 2423710 8520104 2650080 7345694 4700469"
        },
        {
          "ref": "i",
          "text": "The anchors hold markers site-90190535-08. 4712589: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 5126924: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 674037: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 9478913: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 9758985 8892176 2484495 9530835 9728881 1114077 6363509 626107 1649840 7453138 2512611 7358145 8274883"
        }
      ]
    }
  ]
}
```

### 2026-12-28 19:55:56 +0330 · passage · validated-response

[Event 6](events/000006-20261228-195556+0330-passage-validated-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "site-90190535",
      "paragraphs": [
        {
          "ref": "a",
          "text": "The anchors hold markers site-90190535-00, site-90190535-01, site-90190535-09. 2702369: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 4893013: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 8737011: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 7975002: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 9936967 1172733 9533172 9053129 8571749 4420287 6253744 8907214 7387879 3761291"
        },
        {
          "ref": "b",
          "text": "The anchors hold markers site-90190535-02. They are sunk. The ropes and the sails are dry, and the oars are ready. 4571412: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 6092647: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 9864099: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 4557582 2637660 5614499 5673816 5991786 2302344 3233252 6715793 3158254 7695931 6117207 5331229 5987186 6625815 4650335 9099052"
        },
        {
          "ref": "c",
          "text": "The anchors hold markers site-90190535-02. 790064: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 9575641: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 3406366: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 1338724: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 9848147 4167564 194971 3907926 6013164 477097 4580303 4713534 1526117 1153038 9645768 4593714"
        },
        {
          "ref": "d",
          "text": "The anchors hold markers site-90190535-03. 1863482: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 1992927: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 9356335: The sandbank shifts south after storms, closing a channel that once reached the estuary. 5328588: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 5510842 8524119 5972401 7218026 4437569 4119624 7462247 1707146"
        },
        {
          "ref": "e",
          "text": "The anchors hold markers site-90190535-04. 277010: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2419173: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 2261960: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 6234963: The sandbank shifts south after storms, closing a channel that once reached the estuary. 9333799 616664 7695741 2337490 5628252 616016 5609367 3396475"
        },
        {
          "ref": "f",
          "text": "The anchors hold markers site-90190535-05. 4421077: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 4890133: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 5704717: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 949574: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 8288256 6416691 9220912 17334 1538691 9753836 2631024 602307 7944879 7869331"
        },
        {
          "ref": "g",
          "text": "The anchors hold markers site-90190535-06. 1987107: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 581395: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 5803561: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 1477252: The sandbank shifts south after storms, closing a channel that once reached the estuary. 7042828 3669808 610418 118391 4418260 7196037 3322587 2504340 4864119 5989635"
        },
        {
          "ref": "h",
          "text": "The anchors hold markers site-90190535-07. 2760478: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2397115: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4241826: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 6614150: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 1120997 2267741 2423710 8520104 2650080 7345694 4700469"
        },
        {
          "ref": "i",
          "text": "The anchors hold markers site-90190535-08. 4712589: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 5126924: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 674037: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 9478913: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 9758985 8892176 2484495 9530835 9728881 1114077 6363509 626107 1649840 7453138 2512611 7358145 8274883"
        }
      ]
    }
  ]
}
```

### 2026-12-28 19:55:56 +0330 · passage · passage-validation

[Event 8](events/000008-20261228-195556+0330-passage-passage-validation.json)

```
{
  "paragraph_words": [
    75,
    75,
    75,
    75,
    75,
    75,
    75,
    75,
    75
  ],
  "passage_words": 675,
  "paragraph_count": 9,
  "requirements": {
    "words": {
      "min": 600,
      "max": 750,
      "target": 675
    },
    "paragraphs": {
      "min": 7,
      "max": 9
    }
  }
}
```

### 2026-12-28 19:55:56 +0330 · passage · passage-frozen

[Event 18](events/000018-20261228-195556+0330-passage-passage-frozen.json)

```
[
  {
    "slot": "passage-a",
    "title": "site-90190535",
    "paragraphs": [
      {
        "ref": "a",
        "text": "The anchors hold markers site-90190535-00, site-90190535-01, site-90190535-09. 2702369: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 4893013: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 8737011: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 7975002: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 9936967 1172733 9533172 9053129 8571749 4420287 6253744 8907214 7387879 3761291"
      },
      {
        "ref": "b",
        "text": "The anchors hold markers site-90190535-02. They are sunk. The ropes and the sails are dry, and the oars are ready. 4571412: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 6092647: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 9864099: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 4557582 2637660 5614499 5673816 5991786 2302344 3233252 6715793 3158254 7695931 6117207 5331229 5987186 6625815 4650335 9099052"
      },
      {
        "ref": "c",
        "text": "The anchors hold markers site-90190535-02. 790064: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 9575641: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 3406366: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 1338724: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 9848147 4167564 194971 3907926 6013164 477097 4580303 4713534 1526117 1153038 9645768 4593714"
      },
      {
        "ref": "d",
        "text": "The anchors hold markers site-90190535-03. 1863482: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 1992927: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 9356335: The sandbank shifts south after storms, closing a channel that once reached the estuary. 5328588: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 5510842 8524119 5972401 7218026 4437569 4119624 7462247 1707146"
      },
      {
        "ref": "e",
        "text": "The anchors hold markers site-90190535-04. 277010: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2419173: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 2261960: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 6234963: The sandbank shifts south after storms, closing a channel that once reached the estuary. 9333799 616664 7695741 2337490 5628252 616016 5609367 3396475"
      },
      {
        "ref": "f",
        "text": "The anchors hold markers site-90190535-05. 4421077: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 4890133: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 5704717: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 949574: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 8288256 6416691 9220912 17334 1538691 9753836 2631024 602307 7944879 7869331"
      },
      {
        "ref": "g",
        "text": "The anchors hold markers site-90190535-06. 1987107: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 581395: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 5803561: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 1477252: The sandbank shifts south after storms, closing a channel that once reached the estuary. 7042828 3669808 610418 118391 4418260 7196037 3322587 2504340 4864119 5989635"
      },
      {
        "ref": "h",
        "text": "The anchors hold markers site-90190535-07. 2760478: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2397115: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4241826: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 6614150: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 1120997 2267741 2423710 8520104 2650080 7345694 4700469"
      },
      {
        "ref": "i",
        "text": "The anchors hold markers site-90190535-08. 4712589: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 5126924: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 674037: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 9478913: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 9758985 8892176 2484495 9530835 9728881 1114077 6363509 626107 1649840 7453138 2512611 7358145 8274883"
      }
    ]
  }
]
```

## Question generation

### 2026-12-28 19:55:56 +0330 · question_feasibility · operation-started

[Event 9](events/000009-20261228-195556+0330-question_feasibility-operation-started.json)

```
{
  "module_id": "81a78b97-4c22-4994-bcab-9150154e580e",
  "operation": "generate",
  "request": {
    "_candidate_id": "81a78b97-4c22-4994-bcab-9150154e580e",
    "slots": [
      {
        "slot": "passage-a",
        "band": "C1",
        "genre": "analytical_essay",
        "topic": "public communication",
        "purpose": "information_and_argument",
        "words": {
          "min": 600,
          "max": 750,
          "target": 675
        },
        "questions": [
          {
            "slot": "q-a-1",
            "family": "SHORT_ANSWER",
            "competency": "R02",
            "difficulty": "A1",
            "max_words": 4
          },
          {
            "slot": "q-a-2",
            "family": "SHORT_ANSWER",
            "competency": "R02",
            "difficulty": "A1",
            "max_words": 4
          },
          {
            "slot": "q-a-3",
            "family": "REFERENCE_IDENTIFICATION",
            "competency": "R06",
            "difficulty": "A2"
          },
          {
            "slot": "q-a-4",
            "family": "MULTIPLE_CHOICE",
            "competency": "R01",
            "difficulty": "B1"
          },
          {
            "slot": "q-a-5",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "competency": "R08",
            "difficulty": "B2",
            "group": "g-d"
          },
          {
            "slot": "q-a-6",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "competency": "R05",
            "difficulty": "B2",
            "group": "g-d"
          },
          {
            "slot": "q-a-7",
            "family": "MATCHING_FEATURES",
            "competency": "R07",
            "difficulty": "C1",
            "group": "g-e"
          },
          {
            "slot": "q-a-8",
            "family": "MATCHING_FEATURES",
            "competency": "R04",
            "difficulty": "C1",
            "group": "g-e"
          },
          {
            "slot": "q-a-9",
            "family": "MULTIPLE_CHOICE",
            "competency": "R09",
            "difficulty": "C2"
          },
          {
            "slot": "q-a-10",
            "family": "VOCABULARY_IN_CONTEXT",
            "competency": "R03",
            "difficulty": "C2"
          }
        ],
        "word_budget": [
          67,
          83
        ],
        "groups": [
          {
            "ref": "g-d",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "questions": [
              "q-a-5",
              "q-a-6"
            ]
          },
          {
            "ref": "g-e",
            "family": "MATCHING_FEATURES",
            "questions": [
              "q-a-7",
              "q-a-8"
            ]
          }
        ],
        "paragraphs": {
          "min": 7,
          "max": 9
        },
        "complexity": "Open with short everyday sentences and two prominent concrete facts. Develop increasingly nuanced claims, qualifications and perspectives so the text also supports the C1 and C2 question slots."
      }
    ],
    "skill_version": "2.6.0",
    "previous_content": [],
    "frozen_passages": [
      {
        "slot": "passage-a",
        "title": "site-90190535",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The anchors hold markers site-90190535-00, site-90190535-01, site-90190535-09. 2702369: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 4893013: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 8737011: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 7975002: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 9936967 1172733 9533172 9053129 8571749 4420287 6253744 8907214 7387879 3761291"
          },
          {
            "ref": "b",
            "text": "The anchors hold markers site-90190535-02. They are sunk. The ropes and the sails are dry, and the oars are ready. 4571412: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 6092647: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 9864099: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 4557582 2637660 5614499 5673816 5991786 2302344 3233252 6715793 3158254 7695931 6117207 5331229 5987186 6625815 4650335 9099052"
          },
          {
            "ref": "c",
            "text": "The anchors hold markers site-90190535-02. 790064: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 9575641: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 3406366: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 1338724: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 9848147 4167564 194971 3907926 6013164 477097 4580303 4713534 1526117 1153038 9645768 4593714"
          },
          {
            "ref": "d",
            "text": "The anchors hold markers site-90190535-03. 1863482: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 1992927: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 9356335: The sandbank shifts south after storms, closing a channel that once reached the estuary. 5328588: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 5510842 8524119 5972401 7218026 4437569 4119624 7462247 1707146"
          },
          {
            "ref": "e",
            "text": "The anchors hold markers site-90190535-04. 277010: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2419173: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 2261960: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 6234963: The sandbank shifts south after storms, closing a channel that once reached the estuary. 9333799 616664 7695741 2337490 5628252 616016 5609367 3396475"
          },
          {
            "ref": "f",
            "text": "The anchors hold markers site-90190535-05. 4421077: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 4890133: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 5704717: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 949574: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 8288256 6416691 9220912 17334 1538691 9753836 2631024 602307 7944879 7869331"
          },
          {
            "ref": "g",
            "text": "The anchors hold markers site-90190535-06. 1987107: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 581395: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 5803561: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 1477252: The sandbank shifts south after storms, closing a channel that once reached the estuary. 7042828 3669808 610418 118391 4418260 7196037 3322587 2504340 4864119 5989635"
          },
          {
            "ref": "h",
            "text": "The anchors hold markers site-90190535-07. 2760478: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2397115: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4241826: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 6614150: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 1120997 2267741 2423710 8520104 2650080 7345694 4700469"
          },
          {
            "ref": "i",
            "text": "The anchors hold markers site-90190535-08. 4712589: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 5126924: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 674037: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 9478913: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 9758985 8892176 2484495 9530835 9728881 1114077 6363509 626107 1649840 7453138 2512611 7358145 8274883"
          }
        ]
      }
    ],
    "passage_version": "8658975c71aca3e285c1d282bc7832ccefb798da2f0453198987dc2de2d5dca0",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 78,
        "text": "The anchors hold markers site-90190535-00, site-90190535-01, site-90190535-09."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 79,
        "end": 171,
        "text": "2702369: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 172,
        "end": 266,
        "text": "4893013: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 267,
        "end": 367,
        "text": "8737011: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 368,
        "end": 462,
        "text": "7975002: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "a6",
        "paragraph": "a",
        "start": 463,
        "end": 542,
        "text": "9936967 1172733 9533172 9053129 8571749 4420287 6253744 8907214 7387879 3761291"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-90190535-02."
      },
      {
        "id": "b2",
        "paragraph": "b",
        "start": 43,
        "end": 57,
        "text": "They are sunk."
      },
      {
        "id": "b3",
        "paragraph": "b",
        "start": 58,
        "end": 114,
        "text": "The ropes and the sails are dry, and the oars are ready."
      },
      {
        "id": "b4",
        "paragraph": "b",
        "start": 115,
        "end": 215,
        "text": "4571412: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 216,
        "end": 316,
        "text": "6092647: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 317,
        "end": 417,
        "text": "9864099: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 418,
        "end": 545,
        "text": "4557582 2637660 5614499 5673816 5991786 2302344 3233252 6715793 3158254 7695931 6117207 5331229 5987186 6625815 4650335 9099052"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-90190535-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 43,
        "end": 142,
        "text": "790064: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 143,
        "end": 235,
        "text": "9575641: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 236,
        "end": 336,
        "text": "3406366: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 337,
        "end": 437,
        "text": "1338724: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 438,
        "end": 531,
        "text": "9848147 4167564 194971 3907926 6013164 477097 4580303 4713534 1526117 1153038 9645768 4593714"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-90190535-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 43,
        "end": 143,
        "text": "1863482: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 144,
        "end": 244,
        "text": "1992927: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 245,
        "end": 342,
        "text": "9356335: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 343,
        "end": 436,
        "text": "5328588: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "d6",
        "paragraph": "d",
        "start": 437,
        "end": 500,
        "text": "5510842 8524119 5972401 7218026 4437569 4119624 7462247 1707146"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-90190535-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 43,
        "end": 139,
        "text": "277010: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 140,
        "end": 238,
        "text": "2419173: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 239,
        "end": 339,
        "text": "2261960: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 340,
        "end": 437,
        "text": "6234963: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "e6",
        "paragraph": "e",
        "start": 438,
        "end": 499,
        "text": "9333799 616664 7695741 2337490 5628252 616016 5609367 3396475"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-90190535-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 43,
        "end": 141,
        "text": "4421077: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 142,
        "end": 235,
        "text": "4890133: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 236,
        "end": 336,
        "text": "5704717: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 337,
        "end": 430,
        "text": "949574: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "f6",
        "paragraph": "f",
        "start": 431,
        "end": 507,
        "text": "8288256 6416691 9220912 17334 1538691 9753836 2631024 602307 7944879 7869331"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-90190535-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 43,
        "end": 137,
        "text": "1987107: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 138,
        "end": 237,
        "text": "581395: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 238,
        "end": 330,
        "text": "5803561: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 331,
        "end": 428,
        "text": "1477252: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "start": 429,
        "end": 506,
        "text": "7042828 3669808 610418 118391 4418260 7196037 3322587 2504340 4864119 5989635"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-90190535-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 43,
        "end": 140,
        "text": "2760478: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 141,
        "end": 241,
        "text": "2397115: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 242,
        "end": 342,
        "text": "4241826: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 343,
        "end": 443,
        "text": "6614150: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "start": 444,
        "end": 499,
        "text": "1120997 2267741 2423710 8520104 2650080 7345694 4700469"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-90190535-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 43,
        "end": 135,
        "text": "4712589: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 136,
        "end": 229,
        "text": "5126924: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 230,
        "end": 329,
        "text": "674037: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 330,
        "end": 422,
        "text": "9478913: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "start": 423,
        "end": 525,
        "text": "9758985 8892176 2484495 9530835 9728881 1114077 6363509 626107 1649840 7453138 2512611 7358145 8274883"
      }
    ],
    "slot_requirements": [
      {
        "slot": "q-a-1",
        "family": "SHORT_ANSWER",
        "competency": "R02",
        "difficulty": "A1",
        "max_words": 4,
        "reading_operation": "Locate or paraphrase information expressly stated in the passage.",
        "evidence_scope": "opening",
        "requirement": "Distinct, explicitly stated information with a clear subject and context. Provide a unique, contiguous extract within the slot's word limit."
      },
      {
        "slot": "q-a-2",
        "family": "SHORT_ANSWER",
        "competency": "R02",
        "difficulty": "A1",
        "max_words": 4,
        "reading_operation": "Locate or paraphrase information expressly stated in the passage.",
        "evidence_scope": "opening",
        "requirement": "Distinct, explicitly stated information with a clear subject and context. Provide a unique, contiguous extract within the slot's word limit."
      },
      {
        "slot": "q-a-3",
        "family": "REFERENCE_IDENTIFICATION",
        "competency": "R06",
        "difficulty": "A2",
        "reading_operation": "Resolve a referring expression or interpret a cohesive link.",
        "evidence_scope": "target_and_antecedent",
        "requirement": "A referring expression with one defensible grammatical or discourse antecedent. Include a prior antecedent of at most four words and three plausible alternative noun phrases that the text rules out."
      },
      {
        "slot": "q-a-4",
        "family": "MULTIPLE_CHOICE",
        "competency": "R01",
        "difficulty": "B1",
        "reading_operation": "Identify the main message or summarize the text as a whole.",
        "evidence_scope": "whole_passage",
        "requirement": "A coherent central message developed across the passage."
      },
      {
        "slot": "q-a-5",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "competency": "R08",
        "difficulty": "B2",
        "group": "g-d",
        "reading_operation": "Explain the relationship between a claim, reason, and evidence using the text.",
        "evidence_scope": "contextual",
        "requirement": "An identifiable claim and the reason or evidence the writer uses to support it. Develop relationships with distinct, defensible completions."
      },
      {
        "slot": "q-a-6",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "competency": "R05",
        "difficulty": "B2",
        "group": "g-d",
        "reading_operation": "Identify the function, order, or relationship of parts of the discourse.",
        "evidence_scope": "contextual",
        "requirement": "A discernible function, contrast, qualification or progression in the discourse. Develop relationships with distinct, defensible completions."
      },
      {
        "slot": "q-a-7",
        "family": "MATCHING_FEATURES",
        "competency": "R07",
        "difficulty": "C1",
        "group": "g-e",
        "reading_operation": "Identify the author's position or communicative intent from textual evidence.",
        "evidence_scope": "whole_passage_search",
        "requirement": "A discernible authorial attitude, stance, purpose or claim distinct from other views. Make the relevant people, viewpoints or categories distinguishable."
      },
      {
        "slot": "q-a-8",
        "family": "MATCHING_FEATURES",
        "competency": "R04",
        "difficulty": "C1",
        "group": "g-e",
        "reading_operation": "Derive a warranted implication from textual clues.",
        "evidence_scope": "contextual",
        "requirement": "Complementary textual clues that jointly warrant a conclusion left unstated. Make the relevant people, viewpoints or categories distinguishable."
      },
      {
        "slot": "q-a-9",
        "family": "MULTIPLE_CHOICE",
        "competency": "R09",
        "difficulty": "C2",
        "reading_operation": "Integrate information from separated parts of the same passage into a single supported interpretation.",
        "evidence_scope": "cross_paragraph",
        "requirement": "Complementary information in separate paragraphs that must be combined."
      },
      {
        "slot": "q-a-10",
        "family": "VOCABULARY_IN_CONTEXT",
        "competency": "R03",
        "difficulty": "C2",
        "reading_operation": "Use surrounding language to determine the intended sense of a word or phrase.",
        "evidence_scope": "contextual",
        "requirement": "A word or phrase whose intended sense is recoverable from surrounding language."
      }
    ],
    "segment": "question_feasibility",
    "_http_reserve": 3
  }
}
```

### 2026-12-28 19:55:56 +0330 · question_feasibility · decoded-response

[Event 10](events/000010-20261228-195556+0330-question_feasibility-decoded-response.json)

```
{
  "passage_version": "8658975c71aca3e285c1d282bc7832ccefb798da2f0453198987dc2de2d5dca0",
  "slots": [
    {
      "slot": "q-a-1",
      "feasible": true,
      "evidence_sentence_ids": [
        "a1"
      ],
      "rationale": "Synthetic fixture has evidence for the assigned operation."
    },
    {
      "slot": "q-a-2",
      "feasible": true,
      "evidence_sentence_ids": [
        "a1"
      ],
      "rationale": "Synthetic fixture has evidence for the assigned operation."
    },
    {
      "slot": "q-a-3",
      "feasible": true,
      "evidence_sentence_ids": [
        "b1",
        "b2",
        "b3"
      ],
      "rationale": "Synthetic fixture has evidence for the assigned operation."
    },
    {
      "slot": "q-a-4",
      "feasible": true,
      "evidence_sentence_ids": [
        "d1",
        "f1"
      ],
      "rationale": "Synthetic fixture has evidence for the assigned operation."
    },
    {
      "slot": "q-a-5",
      "feasible": true,
      "evidence_sentence_ids": [
        "e1"
      ],
      "rationale": "Synthetic fixture has evidence for the assigned operation."
    },
    {
      "slot": "q-a-6",
      "feasible": true,
      "evidence_sentence_ids": [
        "f1"
      ],
      "rationale": "Synthetic fixture has evidence for the assigned operation."
    },
    {
      "slot": "q-a-7",
      "feasible": true,
      "evidence_sentence_ids": [
        "g1"
      ],
      "rationale": "Synthetic fixture has evidence for the assigned operation."
    },
    {
      "slot": "q-a-8",
      "feasible": true,
      "evidence_sentence_ids": [
        "h1"
      ],
      "rationale": "Synthetic fixture has evidence for the assigned operation."
    },
    {
      "slot": "q-a-9",
      "feasible": true,
      "evidence_sentence_ids": [
        "i1",
        "b1"
      ],
      "rationale": "Synthetic fixture has evidence for the assigned operation."
    },
    {
      "slot": "q-a-10",
      "feasible": true,
      "evidence_sentence_ids": [
        "a1"
      ],
      "rationale": "Synthetic fixture has evidence for the assigned operation."
    }
  ],
  "reference_candidates": [
    {
      "id": "ref-register",
      "slot": "q-a-3",
      "reference_type": "pronoun",
      "target": {
        "paragraph": "b",
        "text": "They",
        "sentence_id": "b2"
      },
      "antecedent": {
        "paragraph": "b",
        "text": "The anchors",
        "sentence_id": "b1"
      },
      "context_sentence_ids": [
        "b1",
        "b2",
        "b3"
      ],
      "grammatical_explanation": "The pronoun resumes the preceding subject.",
      "distractors": [
        "The ropes",
        "the sails",
        "the oars"
      ]
    }
  ],
  "coherence_issue": null
}
```

### 2026-12-28 19:55:56 +0330 · question_feasibility · validated-response

[Event 11](events/000011-20261228-195556+0330-question_feasibility-validated-response.json)

```
{
  "passage_version": "8658975c71aca3e285c1d282bc7832ccefb798da2f0453198987dc2de2d5dca0",
  "slots": [
    {
      "slot": "q-a-1",
      "feasible": true,
      "evidence_sentence_ids": [
        "a1"
      ],
      "rationale": "Synthetic fixture has evidence for the assigned operation.",
      "repair": null
    },
    {
      "slot": "q-a-2",
      "feasible": true,
      "evidence_sentence_ids": [
        "a1"
      ],
      "rationale": "Synthetic fixture has evidence for the assigned operation.",
      "repair": null
    },
    {
      "slot": "q-a-3",
      "feasible": true,
      "evidence_sentence_ids": [
        "b1",
        "b2",
        "b3"
      ],
      "rationale": "Synthetic fixture has evidence for the assigned operation.",
      "repair": null
    },
    {
      "slot": "q-a-4",
      "feasible": true,
      "evidence_sentence_ids": [
        "d1",
        "f1"
      ],
      "rationale": "Synthetic fixture has evidence for the assigned operation.",
      "repair": null
    },
    {
      "slot": "q-a-5",
      "feasible": true,
      "evidence_sentence_ids": [
        "e1"
      ],
      "rationale": "Synthetic fixture has evidence for the assigned operation.",
      "repair": null
    },
    {
      "slot": "q-a-6",
      "feasible": true,
      "evidence_sentence_ids": [
        "f1"
      ],
      "rationale": "Synthetic fixture has evidence for the assigned operation.",
      "repair": null
    },
    {
      "slot": "q-a-7",
      "feasible": true,
      "evidence_sentence_ids": [
        "g1"
      ],
      "rationale": "Synthetic fixture has evidence for the assigned operation.",
      "repair": null
    },
    {
      "slot": "q-a-8",
      "feasible": true,
      "evidence_sentence_ids": [
        "h1"
      ],
      "rationale": "Synthetic fixture has evidence for the assigned operation.",
      "repair": null
    },
    {
      "slot": "q-a-9",
      "feasible": true,
      "evidence_sentence_ids": [
        "i1",
        "b1"
      ],
      "rationale": "Synthetic fixture has evidence for the assigned operation.",
      "repair": null
    },
    {
      "slot": "q-a-10",
      "feasible": true,
      "evidence_sentence_ids": [
        "a1"
      ],
      "rationale": "Synthetic fixture has evidence for the assigned operation.",
      "repair": null
    }
  ],
  "reference_candidates": [
    {
      "id": "ref-register",
      "slot": "q-a-3",
      "reference_type": "pronoun",
      "target": {
        "paragraph": "b",
        "text": "They",
        "sentence_id": "b2"
      },
      "antecedent": {
        "paragraph": "b",
        "text": "The anchors",
        "sentence_id": "b1"
      },
      "context_sentence_ids": [
        "b1",
        "b2",
        "b3"
      ],
      "grammatical_explanation": "The pronoun resumes the preceding subject.",
      "distractors": [
        "The ropes",
        "the sails",
        "the oars"
      ]
    }
  ],
  "coherence_issue": null
}
```

### 2026-12-28 19:55:56 +0330 · reference_review · operation-started

[Event 13](events/000013-20261228-195556+0330-reference_review-operation-started.json)

```
{
  "module_id": "81a78b97-4c22-4994-bcab-9150154e580e",
  "operation": "generate",
  "request": {
    "_candidate_id": "81a78b97-4c22-4994-bcab-9150154e580e",
    "slots": [
      {
        "slot": "passage-a",
        "band": "C1",
        "genre": "analytical_essay",
        "topic": "public communication",
        "purpose": "information_and_argument",
        "words": {
          "min": 600,
          "max": 750,
          "target": 675
        },
        "questions": [
          {
            "slot": "q-a-1",
            "family": "SHORT_ANSWER",
            "competency": "R02",
            "difficulty": "A1",
            "max_words": 4
          },
          {
            "slot": "q-a-2",
            "family": "SHORT_ANSWER",
            "competency": "R02",
            "difficulty": "A1",
            "max_words": 4
          },
          {
            "slot": "q-a-3",
            "family": "REFERENCE_IDENTIFICATION",
            "competency": "R06",
            "difficulty": "A2"
          },
          {
            "slot": "q-a-4",
            "family": "MULTIPLE_CHOICE",
            "competency": "R01",
            "difficulty": "B1"
          },
          {
            "slot": "q-a-5",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "competency": "R08",
            "difficulty": "B2",
            "group": "g-d"
          },
          {
            "slot": "q-a-6",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "competency": "R05",
            "difficulty": "B2",
            "group": "g-d"
          },
          {
            "slot": "q-a-7",
            "family": "MATCHING_FEATURES",
            "competency": "R07",
            "difficulty": "C1",
            "group": "g-e"
          },
          {
            "slot": "q-a-8",
            "family": "MATCHING_FEATURES",
            "competency": "R04",
            "difficulty": "C1",
            "group": "g-e"
          },
          {
            "slot": "q-a-9",
            "family": "MULTIPLE_CHOICE",
            "competency": "R09",
            "difficulty": "C2"
          },
          {
            "slot": "q-a-10",
            "family": "VOCABULARY_IN_CONTEXT",
            "competency": "R03",
            "difficulty": "C2"
          }
        ],
        "word_budget": [
          67,
          83
        ],
        "groups": [
          {
            "ref": "g-d",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "questions": [
              "q-a-5",
              "q-a-6"
            ]
          },
          {
            "ref": "g-e",
            "family": "MATCHING_FEATURES",
            "questions": [
              "q-a-7",
              "q-a-8"
            ]
          }
        ],
        "paragraphs": {
          "min": 7,
          "max": 9
        },
        "complexity": "Open with short everyday sentences and two prominent concrete facts. Develop increasingly nuanced claims, qualifications and perspectives so the text also supports the C1 and C2 question slots."
      }
    ],
    "skill_version": "2.6.0",
    "previous_content": [],
    "frozen_passages": [
      {
        "slot": "passage-a",
        "title": "site-90190535",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The anchors hold markers site-90190535-00, site-90190535-01, site-90190535-09. 2702369: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 4893013: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 8737011: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 7975002: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 9936967 1172733 9533172 9053129 8571749 4420287 6253744 8907214 7387879 3761291"
          },
          {
            "ref": "b",
            "text": "The anchors hold markers site-90190535-02. They are sunk. The ropes and the sails are dry, and the oars are ready. 4571412: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 6092647: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 9864099: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 4557582 2637660 5614499 5673816 5991786 2302344 3233252 6715793 3158254 7695931 6117207 5331229 5987186 6625815 4650335 9099052"
          },
          {
            "ref": "c",
            "text": "The anchors hold markers site-90190535-02. 790064: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 9575641: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 3406366: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 1338724: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 9848147 4167564 194971 3907926 6013164 477097 4580303 4713534 1526117 1153038 9645768 4593714"
          },
          {
            "ref": "d",
            "text": "The anchors hold markers site-90190535-03. 1863482: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 1992927: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 9356335: The sandbank shifts south after storms, closing a channel that once reached the estuary. 5328588: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 5510842 8524119 5972401 7218026 4437569 4119624 7462247 1707146"
          },
          {
            "ref": "e",
            "text": "The anchors hold markers site-90190535-04. 277010: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2419173: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 2261960: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 6234963: The sandbank shifts south after storms, closing a channel that once reached the estuary. 9333799 616664 7695741 2337490 5628252 616016 5609367 3396475"
          },
          {
            "ref": "f",
            "text": "The anchors hold markers site-90190535-05. 4421077: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 4890133: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 5704717: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 949574: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 8288256 6416691 9220912 17334 1538691 9753836 2631024 602307 7944879 7869331"
          },
          {
            "ref": "g",
            "text": "The anchors hold markers site-90190535-06. 1987107: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 581395: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 5803561: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 1477252: The sandbank shifts south after storms, closing a channel that once reached the estuary. 7042828 3669808 610418 118391 4418260 7196037 3322587 2504340 4864119 5989635"
          },
          {
            "ref": "h",
            "text": "The anchors hold markers site-90190535-07. 2760478: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2397115: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4241826: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 6614150: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 1120997 2267741 2423710 8520104 2650080 7345694 4700469"
          },
          {
            "ref": "i",
            "text": "The anchors hold markers site-90190535-08. 4712589: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 5126924: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 674037: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 9478913: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 9758985 8892176 2484495 9530835 9728881 1114077 6363509 626107 1649840 7453138 2512611 7358145 8274883"
          }
        ]
      }
    ],
    "passage_version": "8658975c71aca3e285c1d282bc7832ccefb798da2f0453198987dc2de2d5dca0",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 78,
        "text": "The anchors hold markers site-90190535-00, site-90190535-01, site-90190535-09."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 79,
        "end": 171,
        "text": "2702369: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 172,
        "end": 266,
        "text": "4893013: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 267,
        "end": 367,
        "text": "8737011: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 368,
        "end": 462,
        "text": "7975002: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "a6",
        "paragraph": "a",
        "start": 463,
        "end": 542,
        "text": "9936967 1172733 9533172 9053129 8571749 4420287 6253744 8907214 7387879 3761291"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-90190535-02."
      },
      {
        "id": "b2",
        "paragraph": "b",
        "start": 43,
        "end": 57,
        "text": "They are sunk."
      },
      {
        "id": "b3",
        "paragraph": "b",
        "start": 58,
        "end": 114,
        "text": "The ropes and the sails are dry, and the oars are ready."
      },
      {
        "id": "b4",
        "paragraph": "b",
        "start": 115,
        "end": 215,
        "text": "4571412: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 216,
        "end": 316,
        "text": "6092647: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 317,
        "end": 417,
        "text": "9864099: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 418,
        "end": 545,
        "text": "4557582 2637660 5614499 5673816 5991786 2302344 3233252 6715793 3158254 7695931 6117207 5331229 5987186 6625815 4650335 9099052"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-90190535-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 43,
        "end": 142,
        "text": "790064: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 143,
        "end": 235,
        "text": "9575641: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 236,
        "end": 336,
        "text": "3406366: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 337,
        "end": 437,
        "text": "1338724: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 438,
        "end": 531,
        "text": "9848147 4167564 194971 3907926 6013164 477097 4580303 4713534 1526117 1153038 9645768 4593714"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-90190535-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 43,
        "end": 143,
        "text": "1863482: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 144,
        "end": 244,
        "text": "1992927: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 245,
        "end": 342,
        "text": "9356335: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 343,
        "end": 436,
        "text": "5328588: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "d6",
        "paragraph": "d",
        "start": 437,
        "end": 500,
        "text": "5510842 8524119 5972401 7218026 4437569 4119624 7462247 1707146"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-90190535-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 43,
        "end": 139,
        "text": "277010: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 140,
        "end": 238,
        "text": "2419173: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 239,
        "end": 339,
        "text": "2261960: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 340,
        "end": 437,
        "text": "6234963: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "e6",
        "paragraph": "e",
        "start": 438,
        "end": 499,
        "text": "9333799 616664 7695741 2337490 5628252 616016 5609367 3396475"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-90190535-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 43,
        "end": 141,
        "text": "4421077: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 142,
        "end": 235,
        "text": "4890133: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 236,
        "end": 336,
        "text": "5704717: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 337,
        "end": 430,
        "text": "949574: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "f6",
        "paragraph": "f",
        "start": 431,
        "end": 507,
        "text": "8288256 6416691 9220912 17334 1538691 9753836 2631024 602307 7944879 7869331"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-90190535-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 43,
        "end": 137,
        "text": "1987107: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 138,
        "end": 237,
        "text": "581395: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 238,
        "end": 330,
        "text": "5803561: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 331,
        "end": 428,
        "text": "1477252: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "start": 429,
        "end": 506,
        "text": "7042828 3669808 610418 118391 4418260 7196037 3322587 2504340 4864119 5989635"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-90190535-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 43,
        "end": 140,
        "text": "2760478: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 141,
        "end": 241,
        "text": "2397115: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 242,
        "end": 342,
        "text": "4241826: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 343,
        "end": 443,
        "text": "6614150: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "start": 444,
        "end": 499,
        "text": "1120997 2267741 2423710 8520104 2650080 7345694 4700469"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-90190535-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 43,
        "end": 135,
        "text": "4712589: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 136,
        "end": 229,
        "text": "5126924: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 230,
        "end": 329,
        "text": "674037: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 330,
        "end": 422,
        "text": "9478913: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "start": 423,
        "end": 525,
        "text": "9758985 8892176 2484495 9530835 9728881 1114077 6363509 626107 1649840 7453138 2512611 7358145 8274883"
      }
    ],
    "slot_requirements": [
      {
        "slot": "q-a-1",
        "family": "SHORT_ANSWER",
        "competency": "R02",
        "difficulty": "A1",
        "max_words": 4,
        "reading_operation": "Locate or paraphrase information expressly stated in the passage.",
        "evidence_scope": "opening",
        "requirement": "Distinct, explicitly stated information with a clear subject and context. Provide a unique, contiguous extract within the slot's word limit."
      },
      {
        "slot": "q-a-2",
        "family": "SHORT_ANSWER",
        "competency": "R02",
        "difficulty": "A1",
        "max_words": 4,
        "reading_operation": "Locate or paraphrase information expressly stated in the passage.",
        "evidence_scope": "opening",
        "requirement": "Distinct, explicitly stated information with a clear subject and context. Provide a unique, contiguous extract within the slot's word limit."
      },
      {
        "slot": "q-a-3",
        "family": "REFERENCE_IDENTIFICATION",
        "competency": "R06",
        "difficulty": "A2",
        "reading_operation": "Resolve a referring expression or interpret a cohesive link.",
        "evidence_scope": "target_and_antecedent",
        "requirement": "A referring expression with one defensible grammatical or discourse antecedent. Include a prior antecedent of at most four words and three plausible alternative noun phrases that the text rules out."
      },
      {
        "slot": "q-a-4",
        "family": "MULTIPLE_CHOICE",
        "competency": "R01",
        "difficulty": "B1",
        "reading_operation": "Identify the main message or summarize the text as a whole.",
        "evidence_scope": "whole_passage",
        "requirement": "A coherent central message developed across the passage."
      },
      {
        "slot": "q-a-5",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "competency": "R08",
        "difficulty": "B2",
        "group": "g-d",
        "reading_operation": "Explain the relationship between a claim, reason, and evidence using the text.",
        "evidence_scope": "contextual",
        "requirement": "An identifiable claim and the reason or evidence the writer uses to support it. Develop relationships with distinct, defensible completions."
      },
      {
        "slot": "q-a-6",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "competency": "R05",
        "difficulty": "B2",
        "group": "g-d",
        "reading_operation": "Identify the function, order, or relationship of parts of the discourse.",
        "evidence_scope": "contextual",
        "requirement": "A discernible function, contrast, qualification or progression in the discourse. Develop relationships with distinct, defensible completions."
      },
      {
        "slot": "q-a-7",
        "family": "MATCHING_FEATURES",
        "competency": "R07",
        "difficulty": "C1",
        "group": "g-e",
        "reading_operation": "Identify the author's position or communicative intent from textual evidence.",
        "evidence_scope": "whole_passage_search",
        "requirement": "A discernible authorial attitude, stance, purpose or claim distinct from other views. Make the relevant people, viewpoints or categories distinguishable."
      },
      {
        "slot": "q-a-8",
        "family": "MATCHING_FEATURES",
        "competency": "R04",
        "difficulty": "C1",
        "group": "g-e",
        "reading_operation": "Derive a warranted implication from textual clues.",
        "evidence_scope": "contextual",
        "requirement": "Complementary textual clues that jointly warrant a conclusion left unstated. Make the relevant people, viewpoints or categories distinguishable."
      },
      {
        "slot": "q-a-9",
        "family": "MULTIPLE_CHOICE",
        "competency": "R09",
        "difficulty": "C2",
        "reading_operation": "Integrate information from separated parts of the same passage into a single supported interpretation.",
        "evidence_scope": "cross_paragraph",
        "requirement": "Complementary information in separate paragraphs that must be combined."
      },
      {
        "slot": "q-a-10",
        "family": "VOCABULARY_IN_CONTEXT",
        "competency": "R03",
        "difficulty": "C2",
        "reading_operation": "Use surrounding language to determine the intended sense of a word or phrase.",
        "evidence_scope": "contextual",
        "requirement": "A word or phrase whose intended sense is recoverable from surrounding language."
      }
    ],
    "reference_candidates": [
      {
        "id": "ref-register",
        "slot": "q-a-3",
        "reference_type": "pronoun",
        "target": {
          "paragraph": "b",
          "text": "They",
          "sentence_id": "b2"
        },
        "context_sentence_ids": [
          "b1",
          "b2",
          "b3"
        ],
        "options": [
          "The anchors",
          "the oars",
          "The ropes",
          "the sails"
        ]
      }
    ],
    "segment": "reference_review",
    "_http_reserve": 2
  }
}
```

### 2026-12-28 19:55:56 +0330 · reference_review · decoded-response

[Event 14](events/000014-20261228-195556+0330-reference_review-decoded-response.json)

```
{
  "passage_version": "8658975c71aca3e285c1d282bc7832ccefb798da2f0453198987dc2de2d5dca0",
  "verdicts": [
    {
      "id": "ref-register",
      "verdict": "unique",
      "resolved_antecedent": {
        "paragraph": "b",
        "sentence_id": "b1",
        "text": "The anchors"
      },
      "explanation": "The pronoun resumes the preceding subject.",
      "distractors": [
        {
          "text": "the oars",
          "plausible": true,
          "ruled_out": true,
          "explanation": "The object is introduced after the pronoun's clause."
        },
        {
          "text": "The ropes",
          "plausible": true,
          "ruled_out": true,
          "explanation": "The object is introduced after the pronoun's clause."
        },
        {
          "text": "the sails",
          "plausible": true,
          "ruled_out": true,
          "explanation": "The object is introduced after the pronoun's clause."
        }
      ]
    }
  ]
}
```

### 2026-12-28 19:55:56 +0330 · reference_review · validated-response

[Event 15](events/000015-20261228-195556+0330-reference_review-validated-response.json)

```
{
  "passage_version": "8658975c71aca3e285c1d282bc7832ccefb798da2f0453198987dc2de2d5dca0",
  "verdicts": [
    {
      "id": "ref-register",
      "verdict": "unique",
      "resolved_antecedent": {
        "paragraph": "b",
        "text": "The anchors",
        "sentence_id": "b1"
      },
      "explanation": "The pronoun resumes the preceding subject.",
      "distractors": [
        {
          "text": "the oars",
          "plausible": true,
          "ruled_out": true,
          "explanation": "The object is introduced after the pronoun's clause."
        },
        {
          "text": "The ropes",
          "plausible": true,
          "ruled_out": true,
          "explanation": "The object is introduced after the pronoun's clause."
        },
        {
          "text": "the sails",
          "plausible": true,
          "ruled_out": true,
          "explanation": "The object is introduced after the pronoun's clause."
        }
      ]
    }
  ]
}
```

### 2026-12-28 19:55:56 +0330 · questions · preflight-verdict

[Event 17](events/000017-20261228-195556+0330-questions-preflight-verdict.json)

```
{
  "passage_version": "8658975c71aca3e285c1d282bc7832ccefb798da2f0453198987dc2de2d5dca0",
  "slots": [
    {
      "slot": "q-a-1",
      "feasible": true,
      "evidence_sentence_ids": [
        "a1"
      ],
      "rationale": "Synthetic fixture has evidence for the assigned operation.",
      "repair": null
    },
    {
      "slot": "q-a-2",
      "feasible": true,
      "evidence_sentence_ids": [
        "a1"
      ],
      "rationale": "Synthetic fixture has evidence for the assigned operation.",
      "repair": null
    },
    {
      "slot": "q-a-3",
      "feasible": true,
      "evidence_sentence_ids": [
        "b1",
        "b2",
        "b3"
      ],
      "rationale": "Synthetic fixture has evidence for the assigned operation.",
      "repair": null
    },
    {
      "slot": "q-a-4",
      "feasible": true,
      "evidence_sentence_ids": [
        "d1",
        "f1"
      ],
      "rationale": "Synthetic fixture has evidence for the assigned operation.",
      "repair": null
    },
    {
      "slot": "q-a-5",
      "feasible": true,
      "evidence_sentence_ids": [
        "e1"
      ],
      "rationale": "Synthetic fixture has evidence for the assigned operation.",
      "repair": null
    },
    {
      "slot": "q-a-6",
      "feasible": true,
      "evidence_sentence_ids": [
        "f1"
      ],
      "rationale": "Synthetic fixture has evidence for the assigned operation.",
      "repair": null
    },
    {
      "slot": "q-a-7",
      "feasible": true,
      "evidence_sentence_ids": [
        "g1"
      ],
      "rationale": "Synthetic fixture has evidence for the assigned operation.",
      "repair": null
    },
    {
      "slot": "q-a-8",
      "feasible": true,
      "evidence_sentence_ids": [
        "h1"
      ],
      "rationale": "Synthetic fixture has evidence for the assigned operation.",
      "repair": null
    },
    {
      "slot": "q-a-9",
      "feasible": true,
      "evidence_sentence_ids": [
        "i1",
        "b1"
      ],
      "rationale": "Synthetic fixture has evidence for the assigned operation.",
      "repair": null
    },
    {
      "slot": "q-a-10",
      "feasible": true,
      "evidence_sentence_ids": [
        "a1"
      ],
      "rationale": "Synthetic fixture has evidence for the assigned operation.",
      "repair": null
    }
  ],
  "approved": [
    {
      "candidate": {
        "id": "ref-register",
        "slot": "q-a-3",
        "reference_type": "pronoun",
        "target": {
          "paragraph": "b",
          "text": "They",
          "sentence_id": "b2"
        },
        "antecedent": {
          "paragraph": "b",
          "text": "The anchors",
          "sentence_id": "b1"
        },
        "context_sentence_ids": [
          "b1",
          "b2",
          "b3"
        ],
        "grammatical_explanation": "The pronoun resumes the preceding subject.",
        "distractors": [
          "The ropes",
          "the sails",
          "the oars"
        ]
      },
      "review": {
        "id": "ref-register",
        "verdict": "unique",
        "resolved_antecedent": {
          "paragraph": "b",
          "text": "The anchors",
          "sentence_id": "b1"
        },
        "explanation": "The pronoun resumes the preceding subject.",
        "distractors": [
          {
            "text": "the oars",
            "plausible": true,
            "ruled_out": true,
            "explanation": "The object is introduced after the pronoun's clause."
          },
          {
            "text": "The ropes",
            "plausible": true,
            "ruled_out": true,
            "explanation": "The object is introduced after the pronoun's clause."
          },
          {
            "text": "the sails",
            "plausible": true,
            "ruled_out": true,
            "explanation": "The object is introduced after the pronoun's clause."
          }
        ]
      }
    }
  ],
  "rejected": {}
}
```

### 2026-12-28 19:55:56 +0330 · questions · operation-started

[Event 19](events/000019-20261228-195556+0330-questions-operation-started.json)

```
{
  "module_id": "81a78b97-4c22-4994-bcab-9150154e580e",
  "operation": "generate",
  "request": {
    "_candidate_id": "81a78b97-4c22-4994-bcab-9150154e580e",
    "slots": [
      {
        "slot": "passage-a",
        "band": "C1",
        "genre": "analytical_essay",
        "topic": "public communication",
        "purpose": "information_and_argument",
        "words": {
          "min": 600,
          "max": 750,
          "target": 675
        },
        "questions": [
          {
            "slot": "q-a-1",
            "family": "SHORT_ANSWER",
            "competency": "R02",
            "difficulty": "A1",
            "max_words": 4
          },
          {
            "slot": "q-a-2",
            "family": "SHORT_ANSWER",
            "competency": "R02",
            "difficulty": "A1",
            "max_words": 4
          },
          {
            "slot": "q-a-3",
            "family": "REFERENCE_IDENTIFICATION",
            "competency": "R06",
            "difficulty": "A2"
          },
          {
            "slot": "q-a-4",
            "family": "MULTIPLE_CHOICE",
            "competency": "R01",
            "difficulty": "B1"
          },
          {
            "slot": "q-a-5",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "competency": "R08",
            "difficulty": "B2",
            "group": "g-d"
          },
          {
            "slot": "q-a-6",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "competency": "R05",
            "difficulty": "B2",
            "group": "g-d"
          },
          {
            "slot": "q-a-7",
            "family": "MATCHING_FEATURES",
            "competency": "R07",
            "difficulty": "C1",
            "group": "g-e"
          },
          {
            "slot": "q-a-8",
            "family": "MATCHING_FEATURES",
            "competency": "R04",
            "difficulty": "C1",
            "group": "g-e"
          },
          {
            "slot": "q-a-9",
            "family": "MULTIPLE_CHOICE",
            "competency": "R09",
            "difficulty": "C2"
          },
          {
            "slot": "q-a-10",
            "family": "VOCABULARY_IN_CONTEXT",
            "competency": "R03",
            "difficulty": "C2"
          }
        ],
        "word_budget": [
          67,
          83
        ],
        "groups": [
          {
            "ref": "g-d",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "questions": [
              "q-a-5",
              "q-a-6"
            ]
          },
          {
            "ref": "g-e",
            "family": "MATCHING_FEATURES",
            "questions": [
              "q-a-7",
              "q-a-8"
            ]
          }
        ],
        "paragraphs": {
          "min": 7,
          "max": 9
        },
        "complexity": "Open with short everyday sentences and two prominent concrete facts. Develop increasingly nuanced claims, qualifications and perspectives so the text also supports the C1 and C2 question slots."
      }
    ],
    "skill_version": "2.6.0",
    "previous_content": [],
    "frozen_passages": [
      {
        "slot": "passage-a",
        "title": "site-90190535",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The anchors hold markers site-90190535-00, site-90190535-01, site-90190535-09. 2702369: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 4893013: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 8737011: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 7975002: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 9936967 1172733 9533172 9053129 8571749 4420287 6253744 8907214 7387879 3761291"
          },
          {
            "ref": "b",
            "text": "The anchors hold markers site-90190535-02. They are sunk. The ropes and the sails are dry, and the oars are ready. 4571412: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 6092647: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 9864099: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 4557582 2637660 5614499 5673816 5991786 2302344 3233252 6715793 3158254 7695931 6117207 5331229 5987186 6625815 4650335 9099052"
          },
          {
            "ref": "c",
            "text": "The anchors hold markers site-90190535-02. 790064: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 9575641: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 3406366: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 1338724: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 9848147 4167564 194971 3907926 6013164 477097 4580303 4713534 1526117 1153038 9645768 4593714"
          },
          {
            "ref": "d",
            "text": "The anchors hold markers site-90190535-03. 1863482: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 1992927: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 9356335: The sandbank shifts south after storms, closing a channel that once reached the estuary. 5328588: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 5510842 8524119 5972401 7218026 4437569 4119624 7462247 1707146"
          },
          {
            "ref": "e",
            "text": "The anchors hold markers site-90190535-04. 277010: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2419173: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 2261960: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 6234963: The sandbank shifts south after storms, closing a channel that once reached the estuary. 9333799 616664 7695741 2337490 5628252 616016 5609367 3396475"
          },
          {
            "ref": "f",
            "text": "The anchors hold markers site-90190535-05. 4421077: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 4890133: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 5704717: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 949574: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 8288256 6416691 9220912 17334 1538691 9753836 2631024 602307 7944879 7869331"
          },
          {
            "ref": "g",
            "text": "The anchors hold markers site-90190535-06. 1987107: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 581395: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 5803561: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 1477252: The sandbank shifts south after storms, closing a channel that once reached the estuary. 7042828 3669808 610418 118391 4418260 7196037 3322587 2504340 4864119 5989635"
          },
          {
            "ref": "h",
            "text": "The anchors hold markers site-90190535-07. 2760478: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2397115: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4241826: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 6614150: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 1120997 2267741 2423710 8520104 2650080 7345694 4700469"
          },
          {
            "ref": "i",
            "text": "The anchors hold markers site-90190535-08. 4712589: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 5126924: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 674037: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 9478913: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 9758985 8892176 2484495 9530835 9728881 1114077 6363509 626107 1649840 7453138 2512611 7358145 8274883"
          }
        ]
      }
    ],
    "passage_version": "8658975c71aca3e285c1d282bc7832ccefb798da2f0453198987dc2de2d5dca0",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 78,
        "text": "The anchors hold markers site-90190535-00, site-90190535-01, site-90190535-09."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 79,
        "end": 171,
        "text": "2702369: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 172,
        "end": 266,
        "text": "4893013: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 267,
        "end": 367,
        "text": "8737011: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 368,
        "end": 462,
        "text": "7975002: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "a6",
        "paragraph": "a",
        "start": 463,
        "end": 542,
        "text": "9936967 1172733 9533172 9053129 8571749 4420287 6253744 8907214 7387879 3761291"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-90190535-02."
      },
      {
        "id": "b2",
        "paragraph": "b",
        "start": 43,
        "end": 57,
        "text": "They are sunk."
      },
      {
        "id": "b3",
        "paragraph": "b",
        "start": 58,
        "end": 114,
        "text": "The ropes and the sails are dry, and the oars are ready."
      },
      {
        "id": "b4",
        "paragraph": "b",
        "start": 115,
        "end": 215,
        "text": "4571412: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 216,
        "end": 316,
        "text": "6092647: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 317,
        "end": 417,
        "text": "9864099: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 418,
        "end": 545,
        "text": "4557582 2637660 5614499 5673816 5991786 2302344 3233252 6715793 3158254 7695931 6117207 5331229 5987186 6625815 4650335 9099052"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-90190535-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 43,
        "end": 142,
        "text": "790064: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 143,
        "end": 235,
        "text": "9575641: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 236,
        "end": 336,
        "text": "3406366: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 337,
        "end": 437,
        "text": "1338724: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 438,
        "end": 531,
        "text": "9848147 4167564 194971 3907926 6013164 477097 4580303 4713534 1526117 1153038 9645768 4593714"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-90190535-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 43,
        "end": 143,
        "text": "1863482: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 144,
        "end": 244,
        "text": "1992927: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 245,
        "end": 342,
        "text": "9356335: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 343,
        "end": 436,
        "text": "5328588: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "d6",
        "paragraph": "d",
        "start": 437,
        "end": 500,
        "text": "5510842 8524119 5972401 7218026 4437569 4119624 7462247 1707146"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-90190535-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 43,
        "end": 139,
        "text": "277010: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 140,
        "end": 238,
        "text": "2419173: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 239,
        "end": 339,
        "text": "2261960: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 340,
        "end": 437,
        "text": "6234963: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "e6",
        "paragraph": "e",
        "start": 438,
        "end": 499,
        "text": "9333799 616664 7695741 2337490 5628252 616016 5609367 3396475"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-90190535-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 43,
        "end": 141,
        "text": "4421077: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 142,
        "end": 235,
        "text": "4890133: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 236,
        "end": 336,
        "text": "5704717: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 337,
        "end": 430,
        "text": "949574: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "f6",
        "paragraph": "f",
        "start": 431,
        "end": 507,
        "text": "8288256 6416691 9220912 17334 1538691 9753836 2631024 602307 7944879 7869331"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-90190535-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 43,
        "end": 137,
        "text": "1987107: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 138,
        "end": 237,
        "text": "581395: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 238,
        "end": 330,
        "text": "5803561: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 331,
        "end": 428,
        "text": "1477252: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "start": 429,
        "end": 506,
        "text": "7042828 3669808 610418 118391 4418260 7196037 3322587 2504340 4864119 5989635"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-90190535-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 43,
        "end": 140,
        "text": "2760478: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 141,
        "end": 241,
        "text": "2397115: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 242,
        "end": 342,
        "text": "4241826: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 343,
        "end": 443,
        "text": "6614150: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "start": 444,
        "end": 499,
        "text": "1120997 2267741 2423710 8520104 2650080 7345694 4700469"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-90190535-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 43,
        "end": 135,
        "text": "4712589: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 136,
        "end": 229,
        "text": "5126924: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 230,
        "end": 329,
        "text": "674037: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 330,
        "end": 422,
        "text": "9478913: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "start": 423,
        "end": 525,
        "text": "9758985 8892176 2484495 9530835 9728881 1114077 6363509 626107 1649840 7453138 2512611 7358145 8274883"
      }
    ],
    "slot_feasibility": [
      {
        "slot": "q-a-1",
        "feasible": true,
        "evidence_sentence_ids": [
          "a1"
        ],
        "rationale": "Synthetic fixture has evidence for the assigned operation.",
        "repair": null
      },
      {
        "slot": "q-a-2",
        "feasible": true,
        "evidence_sentence_ids": [
          "a1"
        ],
        "rationale": "Synthetic fixture has evidence for the assigned operation.",
        "repair": null
      },
      {
        "slot": "q-a-3",
        "feasible": true,
        "evidence_sentence_ids": [
          "b1",
          "b2",
          "b3"
        ],
        "rationale": "Synthetic fixture has evidence for the assigned operation.",
        "repair": null
      },
      {
        "slot": "q-a-4",
        "feasible": true,
        "evidence_sentence_ids": [
          "d1",
          "f1"
        ],
        "rationale": "Synthetic fixture has evidence for the assigned operation.",
        "repair": null
      },
      {
        "slot": "q-a-5",
        "feasible": true,
        "evidence_sentence_ids": [
          "e1"
        ],
        "rationale": "Synthetic fixture has evidence for the assigned operation.",
        "repair": null
      },
      {
        "slot": "q-a-6",
        "feasible": true,
        "evidence_sentence_ids": [
          "f1"
        ],
        "rationale": "Synthetic fixture has evidence for the assigned operation.",
        "repair": null
      },
      {
        "slot": "q-a-7",
        "feasible": true,
        "evidence_sentence_ids": [
          "g1"
        ],
        "rationale": "Synthetic fixture has evidence for the assigned operation.",
        "repair": null
      },
      {
        "slot": "q-a-8",
        "feasible": true,
        "evidence_sentence_ids": [
          "h1"
        ],
        "rationale": "Synthetic fixture has evidence for the assigned operation.",
        "repair": null
      },
      {
        "slot": "q-a-9",
        "feasible": true,
        "evidence_sentence_ids": [
          "i1",
          "b1"
        ],
        "rationale": "Synthetic fixture has evidence for the assigned operation.",
        "repair": null
      },
      {
        "slot": "q-a-10",
        "feasible": true,
        "evidence_sentence_ids": [
          "a1"
        ],
        "rationale": "Synthetic fixture has evidence for the assigned operation.",
        "repair": null
      }
    ],
    "approved_references": [
      {
        "id": "ref-register",
        "slot": "q-a-3",
        "reference_type": "pronoun",
        "target": {
          "paragraph": "b",
          "text": "They",
          "sentence_id": "b2"
        },
        "antecedent": {
          "paragraph": "b",
          "text": "The anchors",
          "sentence_id": "b1"
        },
        "context_sentence_ids": [
          "b1",
          "b2",
          "b3"
        ],
        "grammatical_explanation": "The pronoun resumes the preceding subject.",
        "distractors": [
          "The ropes",
          "the sails",
          "the oars"
        ]
      }
    ],
    "segment": "questions",
    "_http_reserve": 1
  }
}
```

### 2026-12-28 19:55:56 +0330 · questions · decoded-response

[Event 20](events/000020-20261228-195556+0330-questions-decoded-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "groups": [
        {
          "ref": "g-d",
          "instructions": "Complete the task.",
          "headers": "[redacted]",
          "reuse": false,
          "options": [
            {
              "ref": "a",
              "text": "Option a"
            },
            {
              "ref": "b",
              "text": "Option b"
            },
            {
              "ref": "c",
              "text": "Option c"
            },
            {
              "ref": "d",
              "text": "Option d"
            }
          ]
        },
        {
          "ref": "g-e",
          "instructions": "Complete the task.",
          "headers": "[redacted]",
          "reuse": true,
          "options": [
            {
              "ref": "a",
              "text": "Option a"
            },
            {
              "ref": "b",
              "text": "Option b"
            },
            {
              "ref": "c",
              "text": "Option c"
            },
            {
              "ref": "d",
              "text": "Option d"
            }
          ]
        }
      ]
    }
  ],
  "questions": [
    {
      "slot": "q-a-1",
      "prompt": "What site-90190535 detail appears at number 1?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-90190535-00"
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
            "text": "site-90190535-00"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-2",
      "prompt": "What site-90190535 detail appears at number 2?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-90190535-01"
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
            "text": "site-90190535-01"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-3",
      "prompt": "What site-90190535 detail appears at number 3?",
      "justification": "Fixture",
      "family": "REFERENCE_IDENTIFICATION",
      "options": [
        {
          "ref": "a",
          "text": "The anchors"
        },
        {
          "ref": "b",
          "text": "The ropes"
        },
        {
          "ref": "c",
          "text": "the sails"
        },
        {
          "ref": "d",
          "text": "the oars"
        }
      ],
      "answer": "a",
      "expression": {
        "paragraph": "b",
        "text": "They"
      },
      "referent": {
        "paragraph": "b",
        "text": "The anchors"
      },
      "additional_anchors": []
    },
    {
      "slot": "q-a-4",
      "prompt": "What site-90190535 detail appears at number 4?",
      "justification": "Fixture",
      "family": "MULTIPLE_CHOICE",
      "options": [
        {
          "ref": "a",
          "text": "Option a"
        },
        {
          "ref": "b",
          "text": "Option b"
        },
        {
          "ref": "c",
          "text": "Option c"
        },
        {
          "ref": "d",
          "text": "Option d"
        }
      ],
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "d",
            "text": "site-90190535-03"
          },
          {
            "paragraph": "f",
            "text": "The anchors hold markers site-90190535-05"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-5",
      "prompt": "What site-90190535 detail appears at number 5?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-d",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "e",
            "text": "site-90190535-04"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-6",
      "prompt": "What site-90190535 detail appears at number 6?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-d",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "site-90190535-05"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-7",
      "prompt": "What site-90190535 detail appears at number 7?",
      "justification": "Fixture",
      "family": "MATCHING_FEATURES",
      "group": "g-e",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-90190535-06"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-8",
      "prompt": "What site-90190535 detail appears at number 8?",
      "justification": "Fixture",
      "family": "MATCHING_FEATURES",
      "group": "g-e",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-90190535-07"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-9",
      "prompt": "What site-90190535 detail appears at number 9?",
      "justification": "Fixture",
      "family": "MULTIPLE_CHOICE",
      "options": [
        {
          "ref": "a",
          "text": "Option a"
        },
        {
          "ref": "b",
          "text": "Option b"
        },
        {
          "ref": "c",
          "text": "Option c"
        },
        {
          "ref": "d",
          "text": "Option d"
        }
      ],
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "i",
            "text": "site-90190535-08"
          },
          {
            "paragraph": "b",
            "text": "The anchors hold markers site-90190535-02"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-10",
      "prompt": "What site-90190535 detail appears at number 10?",
      "justification": "Fixture",
      "family": "VOCABULARY_IN_CONTEXT",
      "options": [
        {
          "ref": "a",
          "text": "Option a"
        },
        {
          "ref": "b",
          "text": "Option b"
        },
        {
          "ref": "c",
          "text": "Option c"
        },
        {
          "ref": "d",
          "text": "Option d"
        }
      ],
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-90190535-09"
          }
        ],
        "sentence_ids": []
      }
    }
  ],
  "rationale": "Offline fixture"
}
```

### 2026-12-28 19:55:56 +0330 · questions · validated-response

[Event 21](events/000021-20261228-195556+0330-questions-validated-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "groups": [
        {
          "ref": "g-d",
          "instructions": "Complete the task.",
          "headers": "[redacted]",
          "reuse": false,
          "options": [
            {
              "ref": "a",
              "text": "Option a"
            },
            {
              "ref": "b",
              "text": "Option b"
            },
            {
              "ref": "c",
              "text": "Option c"
            },
            {
              "ref": "d",
              "text": "Option d"
            }
          ]
        },
        {
          "ref": "g-e",
          "instructions": "Complete the task.",
          "headers": "[redacted]",
          "reuse": true,
          "options": [
            {
              "ref": "a",
              "text": "Option a"
            },
            {
              "ref": "b",
              "text": "Option b"
            },
            {
              "ref": "c",
              "text": "Option c"
            },
            {
              "ref": "d",
              "text": "Option d"
            }
          ]
        }
      ]
    }
  ],
  "questions": [
    {
      "slot": "q-a-1",
      "prompt": "What site-90190535 detail appears at number 1?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-90190535-00"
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
            "text": "site-90190535-00"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-2",
      "prompt": "What site-90190535 detail appears at number 2?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-90190535-01"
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
            "text": "site-90190535-01"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-3",
      "prompt": "What site-90190535 detail appears at number 3?",
      "justification": "Fixture",
      "family": "REFERENCE_IDENTIFICATION",
      "options": [
        {
          "ref": "a",
          "text": "The anchors"
        },
        {
          "ref": "b",
          "text": "The ropes"
        },
        {
          "ref": "c",
          "text": "the sails"
        },
        {
          "ref": "d",
          "text": "the oars"
        }
      ],
      "answer": "a",
      "expression": {
        "paragraph": "b",
        "text": "They"
      },
      "referent": {
        "paragraph": "b",
        "text": "The anchors"
      },
      "additional_anchors": []
    },
    {
      "slot": "q-a-4",
      "prompt": "What site-90190535 detail appears at number 4?",
      "justification": "Fixture",
      "family": "MULTIPLE_CHOICE",
      "options": [
        {
          "ref": "a",
          "text": "Option a"
        },
        {
          "ref": "b",
          "text": "Option b"
        },
        {
          "ref": "c",
          "text": "Option c"
        },
        {
          "ref": "d",
          "text": "Option d"
        }
      ],
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "d",
            "text": "site-90190535-03"
          },
          {
            "paragraph": "f",
            "text": "The anchors hold markers site-90190535-05"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-5",
      "prompt": "What site-90190535 detail appears at number 5?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-d",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "e",
            "text": "site-90190535-04"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-6",
      "prompt": "What site-90190535 detail appears at number 6?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-d",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "site-90190535-05"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-7",
      "prompt": "What site-90190535 detail appears at number 7?",
      "justification": "Fixture",
      "family": "MATCHING_FEATURES",
      "group": "g-e",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-90190535-06"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-8",
      "prompt": "What site-90190535 detail appears at number 8?",
      "justification": "Fixture",
      "family": "MATCHING_FEATURES",
      "group": "g-e",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-90190535-07"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-9",
      "prompt": "What site-90190535 detail appears at number 9?",
      "justification": "Fixture",
      "family": "MULTIPLE_CHOICE",
      "options": [
        {
          "ref": "a",
          "text": "Option a"
        },
        {
          "ref": "b",
          "text": "Option b"
        },
        {
          "ref": "c",
          "text": "Option c"
        },
        {
          "ref": "d",
          "text": "Option d"
        }
      ],
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "i",
            "text": "site-90190535-08"
          },
          {
            "paragraph": "b",
            "text": "The anchors hold markers site-90190535-02"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-10",
      "prompt": "What site-90190535 detail appears at number 10?",
      "justification": "Fixture",
      "family": "VOCABULARY_IN_CONTEXT",
      "options": [
        {
          "ref": "a",
          "text": "Option a"
        },
        {
          "ref": "b",
          "text": "Option b"
        },
        {
          "ref": "c",
          "text": "Option c"
        },
        {
          "ref": "d",
          "text": "Option d"
        }
      ],
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-90190535-09"
          }
        ],
        "sentence_ids": []
      }
    }
  ],
  "rationale": "Offline fixture"
}
```

### 2026-12-28 19:55:56 +0330 · questions · candidate-validated

[Event 23](events/000023-20261228-195556+0330-questions-candidate-validated.json)

```
{
  "questions": [
    {
      "difficulty": "A1",
      "id": "unit-3996f3bde7c359b58396609ac3557f1d",
      "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
      "target_band": "C1",
      "competency": "R02",
      "prompt": "What site-90190535 detail appears at number 1?",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 4
      }
    },
    {
      "difficulty": "A1",
      "id": "unit-e304a05db88b36674780eb11e0e1d2fd",
      "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
      "target_band": "C1",
      "competency": "R02",
      "prompt": "What site-90190535 detail appears at number 2?",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 4
      }
    },
    {
      "difficulty": "A2",
      "id": "unit-53d04ce3d0e982fb2cf301b442950c8f",
      "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
      "target_band": "C1",
      "competency": "R06",
      "prompt": "In paragraph B, what does “They” refer to?",
      "family": "REFERENCE_IDENTIFICATION",
      "response": {
        "options": [
          {
            "id": "option-11ee7248bf56d999167aa97ed7e7ab2e",
            "text": "The anchors"
          },
          {
            "id": "option-28c0537d1985732090858223d07f607f",
            "text": "The ropes"
          },
          {
            "id": "option-b3bd61daa723783d723f362193916426",
            "text": "the sails"
          },
          {
            "id": "option-bf20148c7030a551c070754053108646",
            "text": "the oars"
          }
        ],
        "expression": {
          "id": "expression-85214894f677c5849cd2527e8ae676aa",
          "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
          "paragraph_id": "para-5aa700cc0175e4640984656733fc9775",
          "start": 43,
          "end": 47,
          "text": "They"
        }
      }
    },
    {
      "difficulty": "B1",
      "id": "unit-9c34b13328c7c3db285c3c7dd92c1cdc",
      "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
      "target_band": "C1",
      "competency": "R01",
      "prompt": "What site-90190535 detail appears at number 4?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-5bc14dba55526b4d5712f67cdbd9c4aa",
            "text": "Option a"
          },
          {
            "id": "option-65f6bea26d72972ca9375f9be2faa188",
            "text": "Option c"
          },
          {
            "id": "option-7f3efac8be42a52dcabe522b524ed03d",
            "text": "Option b"
          },
          {
            "id": "option-a4c2b60c17eebbf285dd80c737a534c3",
            "text": "Option d"
          }
        ]
      }
    },
    {
      "difficulty": "B2",
      "task_id": "group-ed2469065d6688a60f4fd98680990d46",
      "id": "unit-d065574a73c1c7c87590793e5bec585c",
      "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
      "target_band": "C1",
      "competency": "R08",
      "prompt": "What site-90190535 detail appears at number 5?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-ed2469065d6688a60f4fd98680990d46"
      }
    },
    {
      "difficulty": "B2",
      "task_id": "group-ed2469065d6688a60f4fd98680990d46",
      "id": "unit-2b2a4da0fdeb4732e1eda7bd15bb65c4",
      "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
      "target_band": "C1",
      "competency": "R05",
      "prompt": "What site-90190535 detail appears at number 6?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-ed2469065d6688a60f4fd98680990d46"
      }
    },
    {
      "difficulty": "C1",
      "task_id": "group-f2b76d8a773b2d40b6b38922abd96481",
      "id": "unit-c3db5c7c4d99668a6581f07cf74866e8",
      "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
      "target_band": "C1",
      "competency": "R07",
      "prompt": "What site-90190535 detail appears at number 7?",
      "family": "MATCHING_FEATURES",
      "response": {
        "group_id": "group-f2b76d8a773b2d40b6b38922abd96481"
      }
    },
    {
      "difficulty": "C1",
      "task_id": "group-f2b76d8a773b2d40b6b38922abd96481",
      "id": "unit-dbd723969abaaf77674ce52a57d0a020",
      "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
      "target_band": "C1",
      "competency": "R04",
      "prompt": "What site-90190535 detail appears at number 8?",
      "family": "MATCHING_FEATURES",
      "response": {
        "group_id": "group-f2b76d8a773b2d40b6b38922abd96481"
      }
    },
    {
      "difficulty": "C2",
      "id": "unit-f5c61b11f4840373b6ce5a99ecfa33cb",
      "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
      "target_band": "C1",
      "competency": "R09",
      "prompt": "What site-90190535 detail appears at number 9?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-224a5638e016e448b6841d7f80a28833",
            "text": "Option b"
          },
          {
            "id": "option-32ddf04b1068014a387bae67c3f50245",
            "text": "Option a"
          },
          {
            "id": "option-be582fdb5162a04d0b397ca0f70be2f1",
            "text": "Option d"
          },
          {
            "id": "option-e3276428e8880ac494626adbc7551a0c",
            "text": "Option c"
          }
        ]
      }
    },
    {
      "difficulty": "C2",
      "id": "unit-7e09386a0a9577b629a80808617f7cfc",
      "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
      "target_band": "C1",
      "competency": "R03",
      "prompt": "What site-90190535 detail appears at number 10?",
      "family": "VOCABULARY_IN_CONTEXT",
      "response": {
        "options": [
          {
            "id": "option-324cfd4c3fd4651ffa66d9fc0ec2c333",
            "text": "Option a"
          },
          {
            "id": "option-9f5fedc1771a8c41447931ee1f13bf76",
            "text": "Option b"
          },
          {
            "id": "option-c121b805cb9201e197359fb5a9789c5b",
            "text": "Option d"
          },
          {
            "id": "option-d449fd109a344a1a1ff2c7acfbbc29ec",
            "text": "Option c"
          }
        ]
      }
    }
  ],
  "author_answers": [
    {
      "unit_id": "unit-3996f3bde7c359b58396609ac3557f1d",
      "answer": [
        "site-90190535-00"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-2f371b0c5d25e26283a07e1a60ea7a77",
            "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
            "paragraph_id": "para-e2b67734564407c12188b0ae8122a464",
            "start": 25,
            "end": 41,
            "text": "site-90190535-00"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": {
        "ignore_case": true,
        "surrounding_punctuation": ""
      }
    },
    {
      "unit_id": "unit-e304a05db88b36674780eb11e0e1d2fd",
      "answer": [
        "site-90190535-01"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-11f835961eabd74d3fa8c072fb82be14",
            "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
            "paragraph_id": "para-e2b67734564407c12188b0ae8122a464",
            "start": 43,
            "end": 59,
            "text": "site-90190535-01"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": {
        "ignore_case": true,
        "surrounding_punctuation": ""
      }
    },
    {
      "unit_id": "unit-53d04ce3d0e982fb2cf301b442950c8f",
      "answer": "option-11ee7248bf56d999167aa97ed7e7ab2e",
      "justification": "The pronoun resumes the preceding subject.",
      "evidence": {
        "anchors": [
          {
            "id": "expression-85214894f677c5849cd2527e8ae676aa",
            "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
            "paragraph_id": "para-5aa700cc0175e4640984656733fc9775",
            "start": 43,
            "end": 47,
            "text": "They"
          },
          {
            "id": "option-11ee7248bf56d999167aa97ed7e7ab2e",
            "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
            "paragraph_id": "para-5aa700cc0175e4640984656733fc9775",
            "start": 0,
            "end": 11,
            "text": "The anchors"
          },
          {
            "id": "span-5aca22ef7074c139f5837f6229ed5cf7",
            "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
            "paragraph_id": "para-5aa700cc0175e4640984656733fc9775",
            "start": 0,
            "end": 42,
            "text": "The anchors hold markers site-90190535-02."
          },
          {
            "id": "span-58bb9f9d6c2589c92e3f5c73003a7c0f",
            "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
            "paragraph_id": "para-5aa700cc0175e4640984656733fc9775",
            "start": 43,
            "end": 57,
            "text": "They are sunk."
          },
          {
            "id": "span-0aba7a4d01ddb7bf93bf6a7567175f84",
            "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
            "paragraph_id": "para-5aa700cc0175e4640984656733fc9775",
            "start": 58,
            "end": 114,
            "text": "The ropes and the sails are dry, and the oars are ready."
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-9c34b13328c7c3db285c3c7dd92c1cdc",
      "answer": "option-5bc14dba55526b4d5712f67cdbd9c4aa",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-52692af118e9a3b895464cae6b99f6c4",
            "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
            "paragraph_id": "para-e2d8f8828d7a993a9ef2cb96862d3010",
            "start": 25,
            "end": 41,
            "text": "site-90190535-03"
          },
          {
            "id": "span-eb2a0976d265a915a73771023afe7e70",
            "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
            "paragraph_id": "para-823192fc5f25c5bae3be8ced91dd1f04",
            "start": 0,
            "end": 41,
            "text": "The anchors hold markers site-90190535-05"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-d065574a73c1c7c87590793e5bec585c",
      "answer": "option-6ac4a0533af002e3fae0ab93f42884d9",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-dd8727c10d330fbdcc1dc02f3c1e4680",
            "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
            "paragraph_id": "para-d4a00fad9f83083ddd7c9fd61a1758a7",
            "start": 25,
            "end": 41,
            "text": "site-90190535-04"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-2b2a4da0fdeb4732e1eda7bd15bb65c4",
      "answer": "option-46e019da7a3e1d6b458c15b7f2bdebdf",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-76ce1461a66529ed749ddb32691d37a1",
            "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
            "paragraph_id": "para-823192fc5f25c5bae3be8ced91dd1f04",
            "start": 25,
            "end": 41,
            "text": "site-90190535-05"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-c3db5c7c4d99668a6581f07cf74866e8",
      "answer": "option-1f94ebe560bd7f697bbebf9a99846776",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-a4fd0233e55e5db9740b20bd9e96249f",
            "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
            "paragraph_id": "para-fe7b797d2e62c5a076a6021bdd4b8554",
            "start": 25,
            "end": 41,
            "text": "site-90190535-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-dbd723969abaaf77674ce52a57d0a020",
      "answer": "option-e8a4b20838fdf30ab01988e25292ee0e",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-048b11b39e83cb3f618c9142da41d072",
            "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
            "paragraph_id": "para-7d6cebb76fbd35fca6df787061451b79",
            "start": 25,
            "end": 41,
            "text": "site-90190535-07"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-f5c61b11f4840373b6ce5a99ecfa33cb",
      "answer": "option-32ddf04b1068014a387bae67c3f50245",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-6eeae7fae8551599aa306ca1683eac86",
            "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
            "paragraph_id": "para-84bdefd57282a466816a73ca6b68b7d8",
            "start": 25,
            "end": 41,
            "text": "site-90190535-08"
          },
          {
            "id": "span-6d120d3061e813646759920dec906bc9",
            "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
            "paragraph_id": "para-5aa700cc0175e4640984656733fc9775",
            "start": 0,
            "end": 41,
            "text": "The anchors hold markers site-90190535-02"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-7e09386a0a9577b629a80808617f7cfc",
      "answer": "option-324cfd4c3fd4651ffa66d9fc0ec2c333",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-5166bf4b4dbb37f70505ce19dad0fea9",
            "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
            "paragraph_id": "para-e2b67734564407c12188b0ae8122a464",
            "start": 61,
            "end": 77,
            "text": "site-90190535-09"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    }
  ],
  "passages": [
    {
      "id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
      "ordinal": 1,
      "target_band": "C1",
      "genre": "analytical_essay",
      "topic": "public communication",
      "reading_purpose": "information_and_argument",
      "title": "site-90190535",
      "word_count": 675,
      "paragraphs": [
        {
          "id": "para-e2b67734564407c12188b0ae8122a464",
          "text": "The anchors hold markers site-90190535-00, site-90190535-01, site-90190535-09. 2702369: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 4893013: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 8737011: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 7975002: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 9936967 1172733 9533172 9053129 8571749 4420287 6253744 8907214 7387879 3761291"
        },
        {
          "id": "para-5aa700cc0175e4640984656733fc9775",
          "text": "The anchors hold markers site-90190535-02. They are sunk. The ropes and the sails are dry, and the oars are ready. 4571412: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 6092647: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 9864099: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 4557582 2637660 5614499 5673816 5991786 2302344 3233252 6715793 3158254 7695931 6117207 5331229 5987186 6625815 4650335 9099052"
        },
        {
          "id": "para-330c48c4c3d688b7a9ddbce8443651a7",
          "text": "The anchors hold markers site-90190535-02. 790064: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 9575641: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 3406366: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 1338724: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 9848147 4167564 194971 3907926 6013164 477097 4580303 4713534 1526117 1153038 9645768 4593714"
        },
        {
          "id": "para-e2d8f8828d7a993a9ef2cb96862d3010",
          "text": "The anchors hold markers site-90190535-03. 1863482: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 1992927: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 9356335: The sandbank shifts south after storms, closing a channel that once reached the estuary. 5328588: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 5510842 8524119 5972401 7218026 4437569 4119624 7462247 1707146"
        },
        {
          "id": "para-d4a00fad9f83083ddd7c9fd61a1758a7",
          "text": "The anchors hold markers site-90190535-04. 277010: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2419173: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 2261960: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 6234963: The sandbank shifts south after storms, closing a channel that once reached the estuary. 9333799 616664 7695741 2337490 5628252 616016 5609367 3396475"
        },
        {
          "id": "para-823192fc5f25c5bae3be8ced91dd1f04",
          "text": "The anchors hold markers site-90190535-05. 4421077: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 4890133: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 5704717: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 949574: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 8288256 6416691 9220912 17334 1538691 9753836 2631024 602307 7944879 7869331"
        },
        {
          "id": "para-fe7b797d2e62c5a076a6021bdd4b8554",
          "text": "The anchors hold markers site-90190535-06. 1987107: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 581395: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 5803561: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 1477252: The sandbank shifts south after storms, closing a channel that once reached the estuary. 7042828 3669808 610418 118391 4418260 7196037 3322587 2504340 4864119 5989635"
        },
        {
          "id": "para-7d6cebb76fbd35fca6df787061451b79",
          "text": "The anchors hold markers site-90190535-07. 2760478: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2397115: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4241826: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 6614150: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 1120997 2267741 2423710 8520104 2650080 7345694 4700469"
        },
        {
          "id": "para-84bdefd57282a466816a73ca6b68b7d8",
          "text": "The anchors hold markers site-90190535-08. 4712589: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 5126924: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 674037: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 9478913: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 9758985 8892176 2484495 9530835 9728881 1114077 6363509 626107 1649840 7453138 2512611 7358145 8274883"
        }
      ]
    }
  ],
  "allocation_slots": {
    "q-a-1": {
      "question_id": "unit-3996f3bde7c359b58396609ac3557f1d",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-2": {
      "question_id": "unit-e304a05db88b36674780eb11e0e1d2fd",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-3": {
      "question_id": "unit-53d04ce3d0e982fb2cf301b442950c8f",
      "reading_operation": "Resolve a referring expression or interpret a cohesive link."
    },
    "q-a-4": {
      "question_id": "unit-9c34b13328c7c3db285c3c7dd92c1cdc",
      "reading_operation": "Identify the main message or summarize the text as a whole."
    },
    "q-a-5": {
      "question_id": "unit-d065574a73c1c7c87590793e5bec585c",
      "reading_operation": "Explain the relationship between a claim, reason, and evidence using the text."
    },
    "q-a-6": {
      "question_id": "unit-2b2a4da0fdeb4732e1eda7bd15bb65c4",
      "reading_operation": "Identify the function, order, or relationship of parts of the discourse."
    },
    "q-a-7": {
      "question_id": "unit-c3db5c7c4d99668a6581f07cf74866e8",
      "reading_operation": "Identify the author's position or communicative intent from textual evidence."
    },
    "q-a-8": {
      "question_id": "unit-dbd723969abaaf77674ce52a57d0a020",
      "reading_operation": "Derive a warranted implication from textual clues."
    },
    "q-a-9": {
      "question_id": "unit-f5c61b11f4840373b6ce5a99ecfa33cb",
      "reading_operation": "Integrate information from separated parts of the same passage into a single supported interpretation."
    },
    "q-a-10": {
      "question_id": "unit-7e09386a0a9577b629a80808617f7cfc",
      "reading_operation": "Use surrounding language to determine the intended sense of a word or phrase."
    }
  }
}
```

### 2026-12-28 19:55:57 +0330 · questions · candidate-validated

[Event 41](events/000041-20261228-195557+0330-questions-candidate-validated.json)

```
{
  "questions": [
    {
      "difficulty": "A1",
      "id": "unit-3996f3bde7c359b58396609ac3557f1d",
      "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
      "target_band": "C1",
      "competency": "R02",
      "prompt": "What site-90190535 detail appears at number 1?",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 4
      }
    },
    {
      "difficulty": "A1",
      "id": "unit-e304a05db88b36674780eb11e0e1d2fd",
      "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
      "target_band": "C1",
      "competency": "R02",
      "prompt": "What site-90190535 detail appears at number 2?",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 4
      }
    },
    {
      "difficulty": "A2",
      "id": "unit-53d04ce3d0e982fb2cf301b442950c8f",
      "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
      "target_band": "C1",
      "competency": "R06",
      "prompt": "In paragraph B, what does “They” refer to?",
      "family": "REFERENCE_IDENTIFICATION",
      "response": {
        "options": [
          {
            "id": "option-11ee7248bf56d999167aa97ed7e7ab2e",
            "text": "The anchors"
          },
          {
            "id": "option-28c0537d1985732090858223d07f607f",
            "text": "The ropes"
          },
          {
            "id": "option-b3bd61daa723783d723f362193916426",
            "text": "the sails"
          },
          {
            "id": "option-bf20148c7030a551c070754053108646",
            "text": "the oars"
          }
        ],
        "expression": {
          "id": "expression-85214894f677c5849cd2527e8ae676aa",
          "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
          "paragraph_id": "para-5aa700cc0175e4640984656733fc9775",
          "start": 43,
          "end": 47,
          "text": "They"
        }
      }
    },
    {
      "difficulty": "B1",
      "id": "unit-9c34b13328c7c3db285c3c7dd92c1cdc",
      "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
      "target_band": "C1",
      "competency": "R01",
      "prompt": "What site-90190535 detail appears at number 4?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-5bc14dba55526b4d5712f67cdbd9c4aa",
            "text": "Option a"
          },
          {
            "id": "option-65f6bea26d72972ca9375f9be2faa188",
            "text": "Option c"
          },
          {
            "id": "option-7f3efac8be42a52dcabe522b524ed03d",
            "text": "Option b"
          },
          {
            "id": "option-a4c2b60c17eebbf285dd80c737a534c3",
            "text": "Option d"
          }
        ]
      }
    },
    {
      "difficulty": "B2",
      "task_id": "group-ed2469065d6688a60f4fd98680990d46",
      "id": "unit-d065574a73c1c7c87590793e5bec585c",
      "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
      "target_band": "C1",
      "competency": "R08",
      "prompt": "What site-90190535 detail appears at number 5?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-ed2469065d6688a60f4fd98680990d46"
      }
    },
    {
      "difficulty": "B2",
      "task_id": "group-ed2469065d6688a60f4fd98680990d46",
      "id": "unit-2b2a4da0fdeb4732e1eda7bd15bb65c4",
      "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
      "target_band": "C1",
      "competency": "R05",
      "prompt": "What site-90190535 detail appears at number 6?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-ed2469065d6688a60f4fd98680990d46"
      }
    },
    {
      "difficulty": "C1",
      "task_id": "group-f2b76d8a773b2d40b6b38922abd96481",
      "id": "unit-c3db5c7c4d99668a6581f07cf74866e8",
      "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
      "target_band": "C1",
      "competency": "R07",
      "prompt": "What site-90190535 detail appears at number 7?",
      "family": "MATCHING_FEATURES",
      "response": {
        "group_id": "group-f2b76d8a773b2d40b6b38922abd96481"
      }
    },
    {
      "difficulty": "C1",
      "task_id": "group-f2b76d8a773b2d40b6b38922abd96481",
      "id": "unit-dbd723969abaaf77674ce52a57d0a020",
      "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
      "target_band": "C1",
      "competency": "R04",
      "prompt": "What site-90190535 detail appears at number 8?",
      "family": "MATCHING_FEATURES",
      "response": {
        "group_id": "group-f2b76d8a773b2d40b6b38922abd96481"
      }
    },
    {
      "difficulty": "C2",
      "id": "unit-f5c61b11f4840373b6ce5a99ecfa33cb",
      "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
      "target_band": "C1",
      "competency": "R09",
      "prompt": "What site-90190535 detail appears at number 9?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-224a5638e016e448b6841d7f80a28833",
            "text": "Option b"
          },
          {
            "id": "option-32ddf04b1068014a387bae67c3f50245",
            "text": "Option a"
          },
          {
            "id": "option-be582fdb5162a04d0b397ca0f70be2f1",
            "text": "Option d"
          },
          {
            "id": "option-e3276428e8880ac494626adbc7551a0c",
            "text": "Option c"
          }
        ]
      }
    },
    {
      "difficulty": "C2",
      "id": "unit-7e09386a0a9577b629a80808617f7cfc",
      "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
      "target_band": "C1",
      "competency": "R03",
      "prompt": "What site-90190535 detail appears at number 10?",
      "family": "VOCABULARY_IN_CONTEXT",
      "response": {
        "options": [
          {
            "id": "option-324cfd4c3fd4651ffa66d9fc0ec2c333",
            "text": "Option a"
          },
          {
            "id": "option-9f5fedc1771a8c41447931ee1f13bf76",
            "text": "Option b"
          },
          {
            "id": "option-c121b805cb9201e197359fb5a9789c5b",
            "text": "Option d"
          },
          {
            "id": "option-d449fd109a344a1a1ff2c7acfbbc29ec",
            "text": "Option c"
          }
        ]
      }
    }
  ],
  "author_answers": [
    {
      "unit_id": "unit-3996f3bde7c359b58396609ac3557f1d",
      "answer": [
        "site-90190535-00"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-6fd7d5f751f3f1ce9b3ef8e3d420bf46",
            "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
            "paragraph_id": "para-e2b67734564407c12188b0ae8122a464",
            "start": 0,
            "end": 78,
            "text": "The anchors hold markers site-90190535-00, site-90190535-01, site-90190535-09."
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": {
        "ignore_case": true,
        "surrounding_punctuation": ""
      }
    },
    {
      "unit_id": "unit-e304a05db88b36674780eb11e0e1d2fd",
      "answer": [
        "site-90190535-01"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-11f835961eabd74d3fa8c072fb82be14",
            "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
            "paragraph_id": "para-e2b67734564407c12188b0ae8122a464",
            "start": 43,
            "end": 59,
            "text": "site-90190535-01"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": {
        "ignore_case": true,
        "surrounding_punctuation": ""
      }
    },
    {
      "unit_id": "unit-53d04ce3d0e982fb2cf301b442950c8f",
      "answer": "option-11ee7248bf56d999167aa97ed7e7ab2e",
      "justification": "The pronoun resumes the preceding subject.",
      "evidence": {
        "anchors": [
          {
            "id": "expression-85214894f677c5849cd2527e8ae676aa",
            "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
            "paragraph_id": "para-5aa700cc0175e4640984656733fc9775",
            "start": 43,
            "end": 47,
            "text": "They"
          },
          {
            "id": "option-11ee7248bf56d999167aa97ed7e7ab2e",
            "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
            "paragraph_id": "para-5aa700cc0175e4640984656733fc9775",
            "start": 0,
            "end": 11,
            "text": "The anchors"
          },
          {
            "id": "span-5aca22ef7074c139f5837f6229ed5cf7",
            "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
            "paragraph_id": "para-5aa700cc0175e4640984656733fc9775",
            "start": 0,
            "end": 42,
            "text": "The anchors hold markers site-90190535-02."
          },
          {
            "id": "span-58bb9f9d6c2589c92e3f5c73003a7c0f",
            "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
            "paragraph_id": "para-5aa700cc0175e4640984656733fc9775",
            "start": 43,
            "end": 57,
            "text": "They are sunk."
          },
          {
            "id": "span-0aba7a4d01ddb7bf93bf6a7567175f84",
            "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
            "paragraph_id": "para-5aa700cc0175e4640984656733fc9775",
            "start": 58,
            "end": 114,
            "text": "The ropes and the sails are dry, and the oars are ready."
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-9c34b13328c7c3db285c3c7dd92c1cdc",
      "answer": "option-5bc14dba55526b4d5712f67cdbd9c4aa",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-52692af118e9a3b895464cae6b99f6c4",
            "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
            "paragraph_id": "para-e2d8f8828d7a993a9ef2cb96862d3010",
            "start": 25,
            "end": 41,
            "text": "site-90190535-03"
          },
          {
            "id": "span-eb2a0976d265a915a73771023afe7e70",
            "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
            "paragraph_id": "para-823192fc5f25c5bae3be8ced91dd1f04",
            "start": 0,
            "end": 41,
            "text": "The anchors hold markers site-90190535-05"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-d065574a73c1c7c87590793e5bec585c",
      "answer": "option-6ac4a0533af002e3fae0ab93f42884d9",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-dd8727c10d330fbdcc1dc02f3c1e4680",
            "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
            "paragraph_id": "para-d4a00fad9f83083ddd7c9fd61a1758a7",
            "start": 25,
            "end": 41,
            "text": "site-90190535-04"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-2b2a4da0fdeb4732e1eda7bd15bb65c4",
      "answer": "option-46e019da7a3e1d6b458c15b7f2bdebdf",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-76ce1461a66529ed749ddb32691d37a1",
            "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
            "paragraph_id": "para-823192fc5f25c5bae3be8ced91dd1f04",
            "start": 25,
            "end": 41,
            "text": "site-90190535-05"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-c3db5c7c4d99668a6581f07cf74866e8",
      "answer": "option-1f94ebe560bd7f697bbebf9a99846776",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-a4fd0233e55e5db9740b20bd9e96249f",
            "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
            "paragraph_id": "para-fe7b797d2e62c5a076a6021bdd4b8554",
            "start": 25,
            "end": 41,
            "text": "site-90190535-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-dbd723969abaaf77674ce52a57d0a020",
      "answer": "option-e8a4b20838fdf30ab01988e25292ee0e",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-048b11b39e83cb3f618c9142da41d072",
            "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
            "paragraph_id": "para-7d6cebb76fbd35fca6df787061451b79",
            "start": 25,
            "end": 41,
            "text": "site-90190535-07"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-f5c61b11f4840373b6ce5a99ecfa33cb",
      "answer": "option-32ddf04b1068014a387bae67c3f50245",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-6eeae7fae8551599aa306ca1683eac86",
            "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
            "paragraph_id": "para-84bdefd57282a466816a73ca6b68b7d8",
            "start": 25,
            "end": 41,
            "text": "site-90190535-08"
          },
          {
            "id": "span-6d120d3061e813646759920dec906bc9",
            "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
            "paragraph_id": "para-5aa700cc0175e4640984656733fc9775",
            "start": 0,
            "end": 41,
            "text": "The anchors hold markers site-90190535-02"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-7e09386a0a9577b629a80808617f7cfc",
      "answer": "option-324cfd4c3fd4651ffa66d9fc0ec2c333",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-5166bf4b4dbb37f70505ce19dad0fea9",
            "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
            "paragraph_id": "para-e2b67734564407c12188b0ae8122a464",
            "start": 61,
            "end": 77,
            "text": "site-90190535-09"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    }
  ],
  "passages": [
    {
      "id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
      "ordinal": 1,
      "target_band": "C1",
      "genre": "analytical_essay",
      "topic": "public communication",
      "reading_purpose": "information_and_argument",
      "title": "site-90190535",
      "word_count": 675,
      "paragraphs": [
        {
          "id": "para-e2b67734564407c12188b0ae8122a464",
          "text": "The anchors hold markers site-90190535-00, site-90190535-01, site-90190535-09. 2702369: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 4893013: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 8737011: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 7975002: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 9936967 1172733 9533172 9053129 8571749 4420287 6253744 8907214 7387879 3761291"
        },
        {
          "id": "para-5aa700cc0175e4640984656733fc9775",
          "text": "The anchors hold markers site-90190535-02. They are sunk. The ropes and the sails are dry, and the oars are ready. 4571412: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 6092647: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 9864099: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 4557582 2637660 5614499 5673816 5991786 2302344 3233252 6715793 3158254 7695931 6117207 5331229 5987186 6625815 4650335 9099052"
        },
        {
          "id": "para-330c48c4c3d688b7a9ddbce8443651a7",
          "text": "The anchors hold markers site-90190535-02. 790064: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 9575641: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 3406366: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 1338724: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 9848147 4167564 194971 3907926 6013164 477097 4580303 4713534 1526117 1153038 9645768 4593714"
        },
        {
          "id": "para-e2d8f8828d7a993a9ef2cb96862d3010",
          "text": "The anchors hold markers site-90190535-03. 1863482: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 1992927: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 9356335: The sandbank shifts south after storms, closing a channel that once reached the estuary. 5328588: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 5510842 8524119 5972401 7218026 4437569 4119624 7462247 1707146"
        },
        {
          "id": "para-d4a00fad9f83083ddd7c9fd61a1758a7",
          "text": "The anchors hold markers site-90190535-04. 277010: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2419173: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 2261960: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 6234963: The sandbank shifts south after storms, closing a channel that once reached the estuary. 9333799 616664 7695741 2337490 5628252 616016 5609367 3396475"
        },
        {
          "id": "para-823192fc5f25c5bae3be8ced91dd1f04",
          "text": "The anchors hold markers site-90190535-05. 4421077: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 4890133: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 5704717: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 949574: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 8288256 6416691 9220912 17334 1538691 9753836 2631024 602307 7944879 7869331"
        },
        {
          "id": "para-fe7b797d2e62c5a076a6021bdd4b8554",
          "text": "The anchors hold markers site-90190535-06. 1987107: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 581395: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 5803561: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 1477252: The sandbank shifts south after storms, closing a channel that once reached the estuary. 7042828 3669808 610418 118391 4418260 7196037 3322587 2504340 4864119 5989635"
        },
        {
          "id": "para-7d6cebb76fbd35fca6df787061451b79",
          "text": "The anchors hold markers site-90190535-07. 2760478: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2397115: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4241826: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 6614150: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 1120997 2267741 2423710 8520104 2650080 7345694 4700469"
        },
        {
          "id": "para-84bdefd57282a466816a73ca6b68b7d8",
          "text": "The anchors hold markers site-90190535-08. 4712589: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 5126924: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 674037: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 9478913: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 9758985 8892176 2484495 9530835 9728881 1114077 6363509 626107 1649840 7453138 2512611 7358145 8274883"
        }
      ]
    }
  ],
  "allocation_slots": {
    "q-a-1": {
      "question_id": "unit-3996f3bde7c359b58396609ac3557f1d",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-2": {
      "question_id": "unit-e304a05db88b36674780eb11e0e1d2fd",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-3": {
      "question_id": "unit-53d04ce3d0e982fb2cf301b442950c8f",
      "reading_operation": "Resolve a referring expression or interpret a cohesive link."
    },
    "q-a-4": {
      "question_id": "unit-9c34b13328c7c3db285c3c7dd92c1cdc",
      "reading_operation": "Identify the main message or summarize the text as a whole."
    },
    "q-a-5": {
      "question_id": "unit-d065574a73c1c7c87590793e5bec585c",
      "reading_operation": "Explain the relationship between a claim, reason, and evidence using the text."
    },
    "q-a-6": {
      "question_id": "unit-2b2a4da0fdeb4732e1eda7bd15bb65c4",
      "reading_operation": "Identify the function, order, or relationship of parts of the discourse."
    },
    "q-a-7": {
      "question_id": "unit-c3db5c7c4d99668a6581f07cf74866e8",
      "reading_operation": "Identify the author's position or communicative intent from textual evidence."
    },
    "q-a-8": {
      "question_id": "unit-dbd723969abaaf77674ce52a57d0a020",
      "reading_operation": "Derive a warranted implication from textual clues."
    },
    "q-a-9": {
      "question_id": "unit-f5c61b11f4840373b6ce5a99ecfa33cb",
      "reading_operation": "Integrate information from separated parts of the same passage into a single supported interpretation."
    },
    "q-a-10": {
      "question_id": "unit-7e09386a0a9577b629a80808617f7cfc",
      "reading_operation": "Use surrounding language to determine the intended sense of a word or phrase."
    }
  }
}
```

## Independent answers

### 2026-12-28 19:55:57 +0330 · review · independent-answers

[Event 29](events/000029-20261228-195557+0330-review-independent-answers.json)

```
[
  {
    "unit_id": "unit-3996f3bde7c359b58396609ac3557f1d",
    "answer": "site-90190535-00",
    "evidence": {
      "anchors": [
        {
          "id": "span-38313c1bf1f4a42a45903681a762e7ad",
          "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
          "paragraph_id": "para-e2b67734564407c12188b0ae8122a464",
          "start": 25,
          "end": 41,
          "text": "site-90190535-00"
        }
      ],
      "searched_paragraph_ids": [],
      "support_absent": null,
      "contradiction_absent": null
    },
    "explanation": "Synthetic fixture evidence supports this response.",
    "confidence": null,
    "unsolved_reason": null,
    "ambiguous": false,
    "unanswerable": false,
    "external_knowledge": false,
    "option_evaluations": [],
    "synthesis": null,
    "author_answer": [
      "site-90190535-00"
    ],
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-e304a05db88b36674780eb11e0e1d2fd",
    "answer": "site-90190535-01",
    "evidence": {
      "anchors": [
        {
          "id": "span-98c9c49f5b8beb5c8e68518b854c2199",
          "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
          "paragraph_id": "para-e2b67734564407c12188b0ae8122a464",
          "start": 43,
          "end": 59,
          "text": "site-90190535-01"
        }
      ],
      "searched_paragraph_ids": [],
      "support_absent": null,
      "contradiction_absent": null
    },
    "explanation": "Synthetic fixture evidence supports this response.",
    "confidence": null,
    "unsolved_reason": null,
    "ambiguous": false,
    "unanswerable": false,
    "external_knowledge": false,
    "option_evaluations": [],
    "synthesis": null,
    "author_answer": [
      "site-90190535-01"
    ],
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-53d04ce3d0e982fb2cf301b442950c8f",
    "answer": "option-11ee7248bf56d999167aa97ed7e7ab2e",
    "evidence": {
      "anchors": [
        {
          "id": "expression-85214894f677c5849cd2527e8ae676aa",
          "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
          "paragraph_id": "para-5aa700cc0175e4640984656733fc9775",
          "start": 43,
          "end": 47,
          "text": "They"
        },
        {
          "id": "option-11ee7248bf56d999167aa97ed7e7ab2e",
          "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
          "paragraph_id": "para-5aa700cc0175e4640984656733fc9775",
          "start": 0,
          "end": 11,
          "text": "The anchors"
        }
      ],
      "searched_paragraph_ids": [],
      "support_absent": null,
      "contradiction_absent": null
    },
    "explanation": "Synthetic fixture evidence supports this response.",
    "confidence": null,
    "unsolved_reason": null,
    "ambiguous": false,
    "unanswerable": false,
    "external_knowledge": false,
    "option_evaluations": [
      {
        "option": "option-11ee7248bf56d999167aa97ed7e7ab2e",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-28c0537d1985732090858223d07f607f",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-b3bd61daa723783d723f362193916426",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-bf20148c7030a551c070754053108646",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-11ee7248bf56d999167aa97ed7e7ab2e",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-9c34b13328c7c3db285c3c7dd92c1cdc",
    "answer": "option-5bc14dba55526b4d5712f67cdbd9c4aa",
    "evidence": {
      "anchors": [
        {
          "id": "span-0c8da0c707c63da19fdd1aa255ca1e3a",
          "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
          "paragraph_id": "para-e2d8f8828d7a993a9ef2cb96862d3010",
          "start": 25,
          "end": 41,
          "text": "site-90190535-03"
        },
        {
          "id": "span-2fd38bf392d5867262273bc0b51bc551",
          "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
          "paragraph_id": "para-823192fc5f25c5bae3be8ced91dd1f04",
          "start": 0,
          "end": 41,
          "text": "The anchors hold markers site-90190535-05"
        }
      ],
      "searched_paragraph_ids": [],
      "support_absent": null,
      "contradiction_absent": null
    },
    "explanation": "Synthetic fixture evidence supports this response.",
    "confidence": null,
    "unsolved_reason": null,
    "ambiguous": false,
    "unanswerable": false,
    "external_knowledge": false,
    "option_evaluations": [
      {
        "option": "option-5bc14dba55526b4d5712f67cdbd9c4aa",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-7f3efac8be42a52dcabe522b524ed03d",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-65f6bea26d72972ca9375f9be2faa188",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-a4c2b60c17eebbf285dd80c737a534c3",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-5bc14dba55526b4d5712f67cdbd9c4aa",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-d065574a73c1c7c87590793e5bec585c",
    "answer": "option-6ac4a0533af002e3fae0ab93f42884d9",
    "evidence": {
      "anchors": [
        {
          "id": "span-bdf70951d7234c261db651a940bea8bd",
          "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
          "paragraph_id": "para-d4a00fad9f83083ddd7c9fd61a1758a7",
          "start": 25,
          "end": 41,
          "text": "site-90190535-04"
        }
      ],
      "searched_paragraph_ids": [],
      "support_absent": null,
      "contradiction_absent": null
    },
    "explanation": "Synthetic fixture evidence supports this response.",
    "confidence": null,
    "unsolved_reason": null,
    "ambiguous": false,
    "unanswerable": false,
    "external_knowledge": false,
    "option_evaluations": [
      {
        "option": "option-6ac4a0533af002e3fae0ab93f42884d9",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-46e019da7a3e1d6b458c15b7f2bdebdf",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-05efc6753c98462262b153fd9ae2c1b1",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-7717b4bcbd465534f48585ee78a8ccf4",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-6ac4a0533af002e3fae0ab93f42884d9",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-2b2a4da0fdeb4732e1eda7bd15bb65c4",
    "answer": "option-46e019da7a3e1d6b458c15b7f2bdebdf",
    "evidence": {
      "anchors": [
        {
          "id": "span-da4800545d36af2e0c86e9da3383e987",
          "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
          "paragraph_id": "para-823192fc5f25c5bae3be8ced91dd1f04",
          "start": 25,
          "end": 41,
          "text": "site-90190535-05"
        }
      ],
      "searched_paragraph_ids": [],
      "support_absent": null,
      "contradiction_absent": null
    },
    "explanation": "Synthetic fixture evidence supports this response.",
    "confidence": null,
    "unsolved_reason": null,
    "ambiguous": false,
    "unanswerable": false,
    "external_knowledge": false,
    "option_evaluations": [
      {
        "option": "option-6ac4a0533af002e3fae0ab93f42884d9",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-46e019da7a3e1d6b458c15b7f2bdebdf",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-05efc6753c98462262b153fd9ae2c1b1",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-7717b4bcbd465534f48585ee78a8ccf4",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-46e019da7a3e1d6b458c15b7f2bdebdf",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-c3db5c7c4d99668a6581f07cf74866e8",
    "answer": "option-1f94ebe560bd7f697bbebf9a99846776",
    "evidence": {
      "anchors": [
        {
          "id": "span-e9eaafed0e02b0137f7419ddd3d0d2de",
          "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
          "paragraph_id": "para-fe7b797d2e62c5a076a6021bdd4b8554",
          "start": 25,
          "end": 41,
          "text": "site-90190535-06"
        }
      ],
      "searched_paragraph_ids": [],
      "support_absent": null,
      "contradiction_absent": null
    },
    "explanation": "Synthetic fixture evidence supports this response.",
    "confidence": null,
    "unsolved_reason": null,
    "ambiguous": false,
    "unanswerable": false,
    "external_knowledge": false,
    "option_evaluations": [
      {
        "option": "option-1c6a448a0527a5cbdf02a980e577b20d",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-ea8b036080fc116afcdabe5953f7e7e3",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-1f94ebe560bd7f697bbebf9a99846776",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-e8a4b20838fdf30ab01988e25292ee0e",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-1f94ebe560bd7f697bbebf9a99846776",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-dbd723969abaaf77674ce52a57d0a020",
    "answer": "option-e8a4b20838fdf30ab01988e25292ee0e",
    "evidence": {
      "anchors": [
        {
          "id": "span-11d6fad8359e2850426d84dee7682913",
          "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
          "paragraph_id": "para-7d6cebb76fbd35fca6df787061451b79",
          "start": 25,
          "end": 41,
          "text": "site-90190535-07"
        }
      ],
      "searched_paragraph_ids": [],
      "support_absent": null,
      "contradiction_absent": null
    },
    "explanation": "Synthetic fixture evidence supports this response.",
    "confidence": null,
    "unsolved_reason": null,
    "ambiguous": false,
    "unanswerable": false,
    "external_knowledge": false,
    "option_evaluations": [
      {
        "option": "option-1c6a448a0527a5cbdf02a980e577b20d",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-ea8b036080fc116afcdabe5953f7e7e3",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-1f94ebe560bd7f697bbebf9a99846776",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-e8a4b20838fdf30ab01988e25292ee0e",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-e8a4b20838fdf30ab01988e25292ee0e",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-f5c61b11f4840373b6ce5a99ecfa33cb",
    "answer": "option-32ddf04b1068014a387bae67c3f50245",
    "evidence": {
      "anchors": [
        {
          "id": "span-4a6f5bb1226eca139bc5194d4d7fd249",
          "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
          "paragraph_id": "para-84bdefd57282a466816a73ca6b68b7d8",
          "start": 25,
          "end": 41,
          "text": "site-90190535-08"
        },
        {
          "id": "span-76814fcabec903d9359d089bb676ebac",
          "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
          "paragraph_id": "para-5aa700cc0175e4640984656733fc9775",
          "start": 0,
          "end": 41,
          "text": "The anchors hold markers site-90190535-02"
        }
      ],
      "searched_paragraph_ids": [],
      "support_absent": null,
      "contradiction_absent": null
    },
    "explanation": "Synthetic fixture evidence supports this response.",
    "confidence": null,
    "unsolved_reason": null,
    "ambiguous": false,
    "unanswerable": false,
    "external_knowledge": false,
    "option_evaluations": [
      {
        "option": "option-32ddf04b1068014a387bae67c3f50245",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-224a5638e016e448b6841d7f80a28833",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-e3276428e8880ac494626adbc7551a0c",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-be582fdb5162a04d0b397ca0f70be2f1",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": {
      "requires_combination": true,
      "contributions": [
        {
          "paragraph": "para-84bdefd57282a466816a73ca6b68b7d8",
          "contribution": "Synthetic contribution from i."
        },
        {
          "paragraph": "para-5aa700cc0175e4640984656733fc9775",
          "contribution": "Synthetic contribution from b."
        }
      ],
      "explanation": "Synthetic fixture combines the specified contributions."
    },
    "author_answer": "option-32ddf04b1068014a387bae67c3f50245",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-7e09386a0a9577b629a80808617f7cfc",
    "answer": "option-324cfd4c3fd4651ffa66d9fc0ec2c333",
    "evidence": {
      "anchors": [
        {
          "id": "span-852061548e4c537b5ed0218f7fb6547b",
          "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
          "paragraph_id": "para-e2b67734564407c12188b0ae8122a464",
          "start": 61,
          "end": 77,
          "text": "site-90190535-09"
        }
      ],
      "searched_paragraph_ids": [],
      "support_absent": null,
      "contradiction_absent": null
    },
    "explanation": "Synthetic fixture evidence supports this response.",
    "confidence": null,
    "unsolved_reason": null,
    "ambiguous": false,
    "unanswerable": false,
    "external_knowledge": false,
    "option_evaluations": [
      {
        "option": "option-324cfd4c3fd4651ffa66d9fc0ec2c333",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-9f5fedc1771a8c41447931ee1f13bf76",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-d449fd109a344a1a1ff2c7acfbbc29ec",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-c121b805cb9201e197359fb5a9789c5b",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-324cfd4c3fd4651ffa66d9fc0ec2c333",
    "key_agreement": true,
    "evidence_validation": "passed"
  }
]
```

### 2026-12-28 19:55:57 +0330 · review · independent-answers

[Event 48](events/000048-20261228-195557+0330-review-independent-answers.json)

```
[
  {
    "unit_id": "unit-3996f3bde7c359b58396609ac3557f1d",
    "answer": "site-90190535-00",
    "evidence": {
      "anchors": [
        {
          "id": "span-d0b44bbc8e4ef373ffc68646cf89313f",
          "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
          "paragraph_id": "para-e2b67734564407c12188b0ae8122a464",
          "start": 0,
          "end": 78,
          "text": "The anchors hold markers site-90190535-00, site-90190535-01, site-90190535-09."
        }
      ],
      "searched_paragraph_ids": [],
      "support_absent": null,
      "contradiction_absent": null
    },
    "explanation": "Synthetic fixture evidence supports this response.",
    "confidence": null,
    "unsolved_reason": null,
    "ambiguous": false,
    "unanswerable": false,
    "external_knowledge": false,
    "option_evaluations": [],
    "synthesis": null,
    "author_answer": [
      "site-90190535-00"
    ],
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-e304a05db88b36674780eb11e0e1d2fd",
    "answer": "site-90190535-01",
    "evidence": {
      "anchors": [
        {
          "id": "span-3cdf4f6eb8732baba955be834eaeb038",
          "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
          "paragraph_id": "para-e2b67734564407c12188b0ae8122a464",
          "start": 43,
          "end": 59,
          "text": "site-90190535-01"
        }
      ],
      "searched_paragraph_ids": [],
      "support_absent": null,
      "contradiction_absent": null
    },
    "explanation": "Synthetic fixture evidence supports this response.",
    "confidence": null,
    "unsolved_reason": null,
    "ambiguous": false,
    "unanswerable": false,
    "external_knowledge": false,
    "option_evaluations": [],
    "synthesis": null,
    "author_answer": [
      "site-90190535-01"
    ],
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-53d04ce3d0e982fb2cf301b442950c8f",
    "answer": "option-11ee7248bf56d999167aa97ed7e7ab2e",
    "evidence": {
      "anchors": [
        {
          "id": "expression-85214894f677c5849cd2527e8ae676aa",
          "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
          "paragraph_id": "para-5aa700cc0175e4640984656733fc9775",
          "start": 43,
          "end": 47,
          "text": "They"
        },
        {
          "id": "option-11ee7248bf56d999167aa97ed7e7ab2e",
          "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
          "paragraph_id": "para-5aa700cc0175e4640984656733fc9775",
          "start": 0,
          "end": 11,
          "text": "The anchors"
        }
      ],
      "searched_paragraph_ids": [],
      "support_absent": null,
      "contradiction_absent": null
    },
    "explanation": "Synthetic fixture evidence supports this response.",
    "confidence": null,
    "unsolved_reason": null,
    "ambiguous": false,
    "unanswerable": false,
    "external_knowledge": false,
    "option_evaluations": [
      {
        "option": "option-11ee7248bf56d999167aa97ed7e7ab2e",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-28c0537d1985732090858223d07f607f",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-b3bd61daa723783d723f362193916426",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-bf20148c7030a551c070754053108646",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-11ee7248bf56d999167aa97ed7e7ab2e",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-9c34b13328c7c3db285c3c7dd92c1cdc",
    "answer": "option-5bc14dba55526b4d5712f67cdbd9c4aa",
    "evidence": {
      "anchors": [
        {
          "id": "span-dcfb988786039f116047b550f1a92c13",
          "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
          "paragraph_id": "para-e2d8f8828d7a993a9ef2cb96862d3010",
          "start": 25,
          "end": 41,
          "text": "site-90190535-03"
        },
        {
          "id": "span-14405975e1c7e3f85bd66eb9faa66fdd",
          "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
          "paragraph_id": "para-823192fc5f25c5bae3be8ced91dd1f04",
          "start": 0,
          "end": 41,
          "text": "The anchors hold markers site-90190535-05"
        }
      ],
      "searched_paragraph_ids": [],
      "support_absent": null,
      "contradiction_absent": null
    },
    "explanation": "Synthetic fixture evidence supports this response.",
    "confidence": null,
    "unsolved_reason": null,
    "ambiguous": false,
    "unanswerable": false,
    "external_knowledge": false,
    "option_evaluations": [
      {
        "option": "option-5bc14dba55526b4d5712f67cdbd9c4aa",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-7f3efac8be42a52dcabe522b524ed03d",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-65f6bea26d72972ca9375f9be2faa188",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-a4c2b60c17eebbf285dd80c737a534c3",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-5bc14dba55526b4d5712f67cdbd9c4aa",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-d065574a73c1c7c87590793e5bec585c",
    "answer": "option-6ac4a0533af002e3fae0ab93f42884d9",
    "evidence": {
      "anchors": [
        {
          "id": "span-71dc36685c6296796a773aa2c6248a4c",
          "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
          "paragraph_id": "para-d4a00fad9f83083ddd7c9fd61a1758a7",
          "start": 25,
          "end": 41,
          "text": "site-90190535-04"
        }
      ],
      "searched_paragraph_ids": [],
      "support_absent": null,
      "contradiction_absent": null
    },
    "explanation": "Synthetic fixture evidence supports this response.",
    "confidence": null,
    "unsolved_reason": null,
    "ambiguous": false,
    "unanswerable": false,
    "external_knowledge": false,
    "option_evaluations": [
      {
        "option": "option-6ac4a0533af002e3fae0ab93f42884d9",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-46e019da7a3e1d6b458c15b7f2bdebdf",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-05efc6753c98462262b153fd9ae2c1b1",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-7717b4bcbd465534f48585ee78a8ccf4",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-6ac4a0533af002e3fae0ab93f42884d9",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-2b2a4da0fdeb4732e1eda7bd15bb65c4",
    "answer": "option-46e019da7a3e1d6b458c15b7f2bdebdf",
    "evidence": {
      "anchors": [
        {
          "id": "span-5ffe845679e564777d9162c3e61120a1",
          "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
          "paragraph_id": "para-823192fc5f25c5bae3be8ced91dd1f04",
          "start": 25,
          "end": 41,
          "text": "site-90190535-05"
        }
      ],
      "searched_paragraph_ids": [],
      "support_absent": null,
      "contradiction_absent": null
    },
    "explanation": "Synthetic fixture evidence supports this response.",
    "confidence": null,
    "unsolved_reason": null,
    "ambiguous": false,
    "unanswerable": false,
    "external_knowledge": false,
    "option_evaluations": [
      {
        "option": "option-6ac4a0533af002e3fae0ab93f42884d9",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-46e019da7a3e1d6b458c15b7f2bdebdf",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-05efc6753c98462262b153fd9ae2c1b1",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-7717b4bcbd465534f48585ee78a8ccf4",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-46e019da7a3e1d6b458c15b7f2bdebdf",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-c3db5c7c4d99668a6581f07cf74866e8",
    "answer": "option-1f94ebe560bd7f697bbebf9a99846776",
    "evidence": {
      "anchors": [
        {
          "id": "span-5c6aaf519e8e36d432ad2c7c62c66b6b",
          "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
          "paragraph_id": "para-fe7b797d2e62c5a076a6021bdd4b8554",
          "start": 25,
          "end": 41,
          "text": "site-90190535-06"
        }
      ],
      "searched_paragraph_ids": [],
      "support_absent": null,
      "contradiction_absent": null
    },
    "explanation": "Synthetic fixture evidence supports this response.",
    "confidence": null,
    "unsolved_reason": null,
    "ambiguous": false,
    "unanswerable": false,
    "external_knowledge": false,
    "option_evaluations": [
      {
        "option": "option-1c6a448a0527a5cbdf02a980e577b20d",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-ea8b036080fc116afcdabe5953f7e7e3",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-1f94ebe560bd7f697bbebf9a99846776",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-e8a4b20838fdf30ab01988e25292ee0e",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-1f94ebe560bd7f697bbebf9a99846776",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-dbd723969abaaf77674ce52a57d0a020",
    "answer": "option-e8a4b20838fdf30ab01988e25292ee0e",
    "evidence": {
      "anchors": [
        {
          "id": "span-4e7eed19d875090dccab40b19c8cbde6",
          "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
          "paragraph_id": "para-7d6cebb76fbd35fca6df787061451b79",
          "start": 25,
          "end": 41,
          "text": "site-90190535-07"
        }
      ],
      "searched_paragraph_ids": [],
      "support_absent": null,
      "contradiction_absent": null
    },
    "explanation": "Synthetic fixture evidence supports this response.",
    "confidence": null,
    "unsolved_reason": null,
    "ambiguous": false,
    "unanswerable": false,
    "external_knowledge": false,
    "option_evaluations": [
      {
        "option": "option-1c6a448a0527a5cbdf02a980e577b20d",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-ea8b036080fc116afcdabe5953f7e7e3",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-1f94ebe560bd7f697bbebf9a99846776",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-e8a4b20838fdf30ab01988e25292ee0e",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-e8a4b20838fdf30ab01988e25292ee0e",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-f5c61b11f4840373b6ce5a99ecfa33cb",
    "answer": "option-32ddf04b1068014a387bae67c3f50245",
    "evidence": {
      "anchors": [
        {
          "id": "span-8acc80456c99dc4d35bcc22ee93666f0",
          "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
          "paragraph_id": "para-84bdefd57282a466816a73ca6b68b7d8",
          "start": 25,
          "end": 41,
          "text": "site-90190535-08"
        },
        {
          "id": "span-50aa79e822f94ca269dbc9f36b81b7c8",
          "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
          "paragraph_id": "para-5aa700cc0175e4640984656733fc9775",
          "start": 0,
          "end": 41,
          "text": "The anchors hold markers site-90190535-02"
        }
      ],
      "searched_paragraph_ids": [],
      "support_absent": null,
      "contradiction_absent": null
    },
    "explanation": "Synthetic fixture evidence supports this response.",
    "confidence": null,
    "unsolved_reason": null,
    "ambiguous": false,
    "unanswerable": false,
    "external_knowledge": false,
    "option_evaluations": [
      {
        "option": "option-32ddf04b1068014a387bae67c3f50245",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-224a5638e016e448b6841d7f80a28833",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-e3276428e8880ac494626adbc7551a0c",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-be582fdb5162a04d0b397ca0f70be2f1",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": {
      "requires_combination": true,
      "contributions": [
        {
          "paragraph": "para-84bdefd57282a466816a73ca6b68b7d8",
          "contribution": "Synthetic contribution from i."
        },
        {
          "paragraph": "para-5aa700cc0175e4640984656733fc9775",
          "contribution": "Synthetic contribution from b."
        }
      ],
      "explanation": "Synthetic fixture combines the specified contributions."
    },
    "author_answer": "option-32ddf04b1068014a387bae67c3f50245",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-7e09386a0a9577b629a80808617f7cfc",
    "answer": "option-324cfd4c3fd4651ffa66d9fc0ec2c333",
    "evidence": {
      "anchors": [
        {
          "id": "span-77019d8f09d911ed9e68193f9aacacd2",
          "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
          "paragraph_id": "para-e2b67734564407c12188b0ae8122a464",
          "start": 61,
          "end": 77,
          "text": "site-90190535-09"
        }
      ],
      "searched_paragraph_ids": [],
      "support_absent": null,
      "contradiction_absent": null
    },
    "explanation": "Synthetic fixture evidence supports this response.",
    "confidence": null,
    "unsolved_reason": null,
    "ambiguous": false,
    "unanswerable": false,
    "external_knowledge": false,
    "option_evaluations": [
      {
        "option": "option-324cfd4c3fd4651ffa66d9fc0ec2c333",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-9f5fedc1771a8c41447931ee1f13bf76",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-d449fd109a344a1a1ff2c7acfbbc29ec",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-c121b805cb9201e197359fb5a9789c5b",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-324cfd4c3fd4651ffa66d9fc0ec2c333",
    "key_agreement": true,
    "evidence_validation": "passed"
  }
]
```

## Reviews

### 2026-12-28 19:55:56 +0330 · review · operation-started

[Event 24](events/000024-20261228-195556+0330-review-operation-started.json)

```
{
  "module_id": "81a78b97-4c22-4994-bcab-9150154e580e",
  "operation": "review",
  "request": {
    "public": {
      "passages": [
        {
          "id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
          "slot": "passage-a",
          "band": "C1",
          "genre": "analytical_essay",
          "topic": "public communication",
          "purpose": "information_and_argument",
          "title": "site-90190535",
          "paragraphs": [
            {
              "id": "para-e2b67734564407c12188b0ae8122a464",
              "ref": "a",
              "text": "The anchors hold markers site-90190535-00, site-90190535-01, site-90190535-09. 2702369: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 4893013: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 8737011: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 7975002: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 9936967 1172733 9533172 9053129 8571749 4420287 6253744 8907214 7387879 3761291"
            },
            {
              "id": "para-5aa700cc0175e4640984656733fc9775",
              "ref": "b",
              "text": "The anchors hold markers site-90190535-02. They are sunk. The ropes and the sails are dry, and the oars are ready. 4571412: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 6092647: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 9864099: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 4557582 2637660 5614499 5673816 5991786 2302344 3233252 6715793 3158254 7695931 6117207 5331229 5987186 6625815 4650335 9099052"
            },
            {
              "id": "para-330c48c4c3d688b7a9ddbce8443651a7",
              "ref": "c",
              "text": "The anchors hold markers site-90190535-02. 790064: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 9575641: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 3406366: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 1338724: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 9848147 4167564 194971 3907926 6013164 477097 4580303 4713534 1526117 1153038 9645768 4593714"
            },
            {
              "id": "para-e2d8f8828d7a993a9ef2cb96862d3010",
              "ref": "d",
              "text": "The anchors hold markers site-90190535-03. 1863482: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 1992927: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 9356335: The sandbank shifts south after storms, closing a channel that once reached the estuary. 5328588: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 5510842 8524119 5972401 7218026 4437569 4119624 7462247 1707146"
            },
            {
              "id": "para-d4a00fad9f83083ddd7c9fd61a1758a7",
              "ref": "e",
              "text": "The anchors hold markers site-90190535-04. 277010: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2419173: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 2261960: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 6234963: The sandbank shifts south after storms, closing a channel that once reached the estuary. 9333799 616664 7695741 2337490 5628252 616016 5609367 3396475"
            },
            {
              "id": "para-823192fc5f25c5bae3be8ced91dd1f04",
              "ref": "f",
              "text": "The anchors hold markers site-90190535-05. 4421077: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 4890133: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 5704717: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 949574: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 8288256 6416691 9220912 17334 1538691 9753836 2631024 602307 7944879 7869331"
            },
            {
              "id": "para-fe7b797d2e62c5a076a6021bdd4b8554",
              "ref": "g",
              "text": "The anchors hold markers site-90190535-06. 1987107: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 581395: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 5803561: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 1477252: The sandbank shifts south after storms, closing a channel that once reached the estuary. 7042828 3669808 610418 118391 4418260 7196037 3322587 2504340 4864119 5989635"
            },
            {
              "id": "para-7d6cebb76fbd35fca6df787061451b79",
              "ref": "h",
              "text": "The anchors hold markers site-90190535-07. 2760478: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2397115: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4241826: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 6614150: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 1120997 2267741 2423710 8520104 2650080 7345694 4700469"
            },
            {
              "id": "para-84bdefd57282a466816a73ca6b68b7d8",
              "ref": "i",
              "text": "The anchors hold markers site-90190535-08. 4712589: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 5126924: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 674037: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 9478913: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 9758985 8892176 2484495 9530835 9728881 1114077 6363509 626107 1649840 7453138 2512611 7358145 8274883"
            }
          ],
          "groups": [
            {
              "ref": "g-d",
              "reuse": false,
              "options": [
                {
                  "ref": "c",
                  "text": "Option c"
                },
                {
                  "ref": "b",
                  "text": "Option b"
                },
                {
                  "ref": "a",
                  "text": "Option a"
                },
                {
                  "ref": "d",
                  "text": "Option d"
                }
              ],
              "instructions": "Complete the task.",
              "headers": "[redacted]"
            },
            {
              "ref": "g-e",
              "reuse": true,
              "options": [
                {
                  "ref": "a",
                  "text": "Option a"
                },
                {
                  "ref": "c",
                  "text": "Option c"
                },
                {
                  "ref": "d",
                  "text": "Option d"
                },
                {
                  "ref": "b",
                  "text": "Option b"
                }
              ],
              "instructions": "Complete the task.",
              "headers": "[redacted]"
            }
          ],
          "sentences": [
            {
              "ref": "a",
              "text": "[a1] The anchors hold markers site-90190535-00, site-90190535-01, site-90190535-09. [a2] 2702369: Buoys remain useful after sunset because reflective panels catch a flashlight beam. [a3] 4893013: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [a4] 8737011: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [a5] 7975002: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [a6] 9936967 1172733 9533172 9053129 8571749 4420287 6253744 8907214 7387879 3761291"
            },
            {
              "ref": "b",
              "text": "[b1] The anchors hold markers site-90190535-02. [b2] They are sunk. [b3] The ropes and the sails are dry, and the oars are ready. [b4] 4571412: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [b5] 6092647: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [b6] 9864099: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [b7] 4557582 2637660 5614499 5673816 5991786 2302344 3233252 6715793 3158254 7695931 6117207 5331229 5987186 6625815 4650335 9099052"
            },
            {
              "ref": "c",
              "text": "[c1] The anchors hold markers site-90190535-02. [c2] 790064: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. [c3] 9575641: Buoys remain useful after sunset because reflective panels catch a flashlight beam. [c4] 3406366: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. [c5] 1338724: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [c6] 9848147 4167564 194971 3907926 6013164 477097 4580303 4713534 1526117 1153038 9645768 4593714"
            },
            {
              "ref": "d",
              "text": "[d1] The anchors hold markers site-90190535-03. [d2] 1863482: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. [d3] 1992927: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. [d4] 9356335: The sandbank shifts south after storms, closing a channel that once reached the estuary. [d5] 5328588: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [d6] 5510842 8524119 5972401 7218026 4437569 4119624 7462247 1707146"
            },
            {
              "ref": "e",
              "text": "[e1] The anchors hold markers site-90190535-04. [e2] 277010: The sandbank shifts south after storms, closing a channel that once reached the estuary. [e3] 2419173: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. [e4] 2261960: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. [e5] 6234963: The sandbank shifts south after storms, closing a channel that once reached the estuary. [e6] 9333799 616664 7695741 2337490 5628252 616016 5609367 3396475"
            },
            {
              "ref": "f",
              "text": "[f1] The anchors hold markers site-90190535-05. [f2] 4421077: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. [f3] 4890133: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [f4] 5704717: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [f5] 949574: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [f6] 8288256 6416691 9220912 17334 1538691 9753836 2631024 602307 7944879 7869331"
            },
            {
              "ref": "g",
              "text": "[g1] The anchors hold markers site-90190535-06. [g2] 1987107: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [g3] 581395: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. [g4] 5803561: Buoys remain useful after sunset because reflective panels catch a flashlight beam. [g5] 1477252: The sandbank shifts south after storms, closing a channel that once reached the estuary. [g6] 7042828 3669808 610418 118391 4418260 7196037 3322587 2504340 4864119 5989635"
            },
            {
              "ref": "h",
              "text": "[h1] The anchors hold markers site-90190535-07. [h2] 2760478: The sandbank shifts south after storms, closing a channel that once reached the estuary. [h3] 2397115: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. [h4] 4241826: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. [h5] 6614150: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. [h6] 1120997 2267741 2423710 8520104 2650080 7345694 4700469"
            },
            {
              "ref": "i",
              "text": "[i1] The anchors hold markers site-90190535-08. [i2] 4712589: Buoys remain useful after sunset because reflective panels catch a flashlight beam. [i3] 5126924: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [i4] 674037: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. [i5] 9478913: Buoys remain useful after sunset because reflective panels catch a flashlight beam. [i6] 9758985 8892176 2484495 9530835 9728881 1114077 6363509 626107 1649840 7453138 2512611 7358145 8274883"
            }
          ],
          "sentence_ids": [
            "a1",
            "a2",
            "a3",
            "a4",
            "a5",
            "a6",
            "b1",
            "b2",
            "b3",
            "b4",
            "b5",
            "b6",
            "b7",
            "c1",
            "c2",
            "c3",
            "c4",
            "c5",
            "c6",
            "d1",
            "d2",
            "d3",
            "d4",
            "d5",
            "d6",
            "e1",
            "e2",
            "e3",
            "e4",
            "e5",
            "e6",
            "f1",
            "f2",
            "f3",
            "f4",
            "f5",
            "f6",
            "g1",
            "g2",
            "g3",
            "g4",
            "g5",
            "g6",
            "h1",
            "h2",
            "h3",
            "h4",
            "h5",
            "h6",
            "i1",
            "i2",
            "i3",
            "i4",
            "i5",
            "i6"
          ],
          "passage_version": "8658975c71aca3e285c1d282bc7832ccefb798da2f0453198987dc2de2d5dca0"
        }
      ],
      "questions": [
        {
          "id": "unit-3996f3bde7c359b58396609ac3557f1d",
          "slot": "q-a-1",
          "family": "SHORT_ANSWER",
          "prompt": "What site-90190535 detail appears at number 1?",
          "competency": "R02",
          "passage": "passage-a",
          "difficulty": "A1",
          "max_words": 4,
          "contextual_scope": "opening"
        },
        {
          "id": "unit-e304a05db88b36674780eb11e0e1d2fd",
          "slot": "q-a-2",
          "family": "SHORT_ANSWER",
          "prompt": "What site-90190535 detail appears at number 2?",
          "competency": "R02",
          "passage": "passage-a",
          "difficulty": "A1",
          "max_words": 4,
          "contextual_scope": "opening"
        },
        {
          "id": "unit-53d04ce3d0e982fb2cf301b442950c8f",
          "slot": "q-a-3",
          "family": "REFERENCE_IDENTIFICATION",
          "prompt": "In paragraph B, what does “They” refer to?",
          "competency": "R06",
          "passage": "passage-a",
          "difficulty": "A2",
          "options": [
            {
              "ref": "a",
              "text": "The anchors"
            },
            {
              "ref": "b",
              "text": "The ropes"
            },
            {
              "ref": "c",
              "text": "the sails"
            },
            {
              "ref": "d",
              "text": "the oars"
            }
          ],
          "expression": {
            "paragraph": "b",
            "text": "They"
          },
          "contextual_scope": "target_and_antecedent"
        },
        {
          "id": "unit-9c34b13328c7c3db285c3c7dd92c1cdc",
          "slot": "q-a-4",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-90190535 detail appears at number 4?",
          "competency": "R01",
          "passage": "passage-a",
          "difficulty": "B1",
          "options": [
            {
              "ref": "a",
              "text": "Option a"
            },
            {
              "ref": "c",
              "text": "Option c"
            },
            {
              "ref": "b",
              "text": "Option b"
            },
            {
              "ref": "d",
              "text": "Option d"
            }
          ],
          "contextual_scope": "whole_passage"
        },
        {
          "id": "unit-d065574a73c1c7c87590793e5bec585c",
          "slot": "q-a-5",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-90190535 detail appears at number 5?",
          "competency": "R08",
          "passage": "passage-a",
          "difficulty": "B2",
          "group": "g-d",
          "contextual_scope": "contextual"
        },
        {
          "id": "unit-2b2a4da0fdeb4732e1eda7bd15bb65c4",
          "slot": "q-a-6",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-90190535 detail appears at number 6?",
          "competency": "R05",
          "passage": "passage-a",
          "difficulty": "B2",
          "group": "g-d",
          "contextual_scope": "contextual"
        },
        {
          "id": "unit-c3db5c7c4d99668a6581f07cf74866e8",
          "slot": "q-a-7",
          "family": "MATCHING_FEATURES",
          "prompt": "What site-90190535 detail appears at number 7?",
          "competency": "R07",
          "passage": "passage-a",
          "difficulty": "C1",
          "group": "g-e",
          "contextual_scope": "whole_passage_search"
        },
        {
          "id": "unit-dbd723969abaaf77674ce52a57d0a020",
          "slot": "q-a-8",
          "family": "MATCHING_FEATURES",
          "prompt": "What site-90190535 detail appears at number 8?",
          "competency": "R04",
          "passage": "passage-a",
          "difficulty": "C1",
          "group": "g-e",
          "contextual_scope": "contextual"
        },
        {
          "id": "unit-f5c61b11f4840373b6ce5a99ecfa33cb",
          "slot": "q-a-9",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-90190535 detail appears at number 9?",
          "competency": "R09",
          "passage": "passage-a",
          "difficulty": "C2",
          "options": [
            {
              "ref": "b",
              "text": "Option b"
            },
            {
              "ref": "a",
              "text": "Option a"
            },
            {
              "ref": "d",
              "text": "Option d"
            },
            {
              "ref": "c",
              "text": "Option c"
            }
          ],
          "contextual_scope": "cross_paragraph"
        },
        {
          "id": "unit-7e09386a0a9577b629a80808617f7cfc",
          "slot": "q-a-10",
          "family": "VOCABULARY_IN_CONTEXT",
          "prompt": "What site-90190535 detail appears at number 10?",
          "competency": "R03",
          "passage": "passage-a",
          "difficulty": "C2",
          "options": [
            {
              "ref": "a",
              "text": "Option a"
            },
            {
              "ref": "b",
              "text": "Option b"
            },
            {
              "ref": "d",
              "text": "Option d"
            },
            {
              "ref": "c",
              "text": "Option c"
            }
          ],
          "contextual_scope": "contextual"
        }
      ]
    }
  }
}
```

### 2026-12-28 19:55:56 +0330 · review · decoded-response

[Event 25](events/000025-20261228-195556+0330-review-decoded-response.json)

```
{
  "units": [
    {
      "family": "SHORT_ANSWER",
      "question": "q-a-1",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "site-90190535-00",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-90190535-00"
          }
        ],
        "sentence_ids": []
      },
      "option_evaluations": []
    },
    {
      "family": "SHORT_ANSWER",
      "question": "q-a-2",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "site-90190535-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-90190535-01"
          }
        ],
        "sentence_ids": []
      },
      "option_evaluations": []
    },
    {
      "family": "REFERENCE_IDENTIFICATION",
      "question": "q-a-3",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "b",
            "text": "They"
          },
          {
            "paragraph": "b",
            "text": "The anchors"
          }
        ]
      },
      "option_evaluations": [
        {
          "option": "a",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "b",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ]
    },
    {
      "family": "MULTIPLE_CHOICE",
      "question": "q-a-4",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "d",
            "text": "site-90190535-03"
          },
          {
            "paragraph": "f",
            "text": "The anchors hold markers site-90190535-05"
          }
        ],
        "sentence_ids": []
      },
      "option_evaluations": [
        {
          "option": "a",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "b",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ]
    },
    {
      "family": "MATCHING_SENTENCE_ENDINGS",
      "question": "q-a-5",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "e",
            "text": "site-90190535-04"
          }
        ],
        "sentence_ids": []
      },
      "option_evaluations": [
        {
          "option": "a",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "b",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ]
    },
    {
      "family": "MATCHING_SENTENCE_ENDINGS",
      "question": "q-a-6",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "site-90190535-05"
          }
        ],
        "sentence_ids": []
      },
      "option_evaluations": [
        {
          "option": "a",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "b",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ]
    },
    {
      "family": "MATCHING_FEATURES",
      "question": "q-a-7",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-90190535-06"
          }
        ],
        "sentence_ids": []
      },
      "option_evaluations": [
        {
          "option": "a",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "b",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "c",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ]
    },
    {
      "family": "MATCHING_FEATURES",
      "question": "q-a-8",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-90190535-07"
          }
        ],
        "sentence_ids": []
      },
      "option_evaluations": [
        {
          "option": "a",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "b",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "d",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ]
    },
    {
      "family": "MULTIPLE_CHOICE",
      "question": "q-a-9",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "i",
            "text": "site-90190535-08"
          },
          {
            "paragraph": "b",
            "text": "The anchors hold markers site-90190535-02"
          }
        ],
        "sentence_ids": []
      },
      "option_evaluations": [
        {
          "option": "a",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "b",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ],
      "synthesis": {
        "requires_combination": true,
        "contributions": [
          {
            "paragraph": "i",
            "contribution": "Synthetic contribution from i."
          },
          {
            "paragraph": "b",
            "contribution": "Synthetic contribution from b."
          }
        ],
        "explanation": "Synthetic fixture combines the specified contributions."
      }
    },
    {
      "family": "VOCABULARY_IN_CONTEXT",
      "question": "q-a-10",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-90190535-09"
          }
        ],
        "sentence_ids": []
      },
      "option_evaluations": [
        {
          "option": "a",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "b",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ]
    }
  ],
  "quality": {
    "cefr_plausible": true,
    "competency_fit": true,
    "distractors_plausible": true,
    "free_of_cross_item_leakage": true,
    "fair_and_accessible": true,
    "topic_and_genre_fit": true,
    "writing_burden_appropriate": true,
    "passages_independent": true
  },
  "findings": [
    {
      "dimension": "evidence",
      "affected": [
        "q-a-1"
      ],
      "severity": "major",
      "reason": "The key needs a more precise citation."
    }
  ]
}
```

### 2026-12-28 19:55:57 +0330 · review · normalized-response

[Event 26](events/000026-20261228-195557+0330-review-normalized-response.json)

```
{
  "units": [
    {
      "family": "SHORT_ANSWER",
      "question": "q-a-1",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "site-90190535-00",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-90190535-00"
          }
        ],
        "sentence_ids": []
      },
      "option_evaluations": []
    },
    {
      "family": "SHORT_ANSWER",
      "question": "q-a-2",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "site-90190535-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-90190535-01"
          }
        ],
        "sentence_ids": []
      },
      "option_evaluations": []
    },
    {
      "family": "REFERENCE_IDENTIFICATION",
      "question": "q-a-3",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "b",
            "text": "They"
          },
          {
            "paragraph": "b",
            "text": "The anchors"
          }
        ]
      },
      "option_evaluations": [
        {
          "option": "a",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "b",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ]
    },
    {
      "family": "MULTIPLE_CHOICE",
      "question": "q-a-4",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "d",
            "text": "site-90190535-03"
          },
          {
            "paragraph": "f",
            "text": "The anchors hold markers site-90190535-05"
          }
        ],
        "sentence_ids": []
      },
      "option_evaluations": [
        {
          "option": "a",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "b",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ]
    },
    {
      "family": "MATCHING_SENTENCE_ENDINGS",
      "question": "q-a-5",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "e",
            "text": "site-90190535-04"
          }
        ],
        "sentence_ids": []
      },
      "option_evaluations": [
        {
          "option": "a",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "b",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ]
    },
    {
      "family": "MATCHING_SENTENCE_ENDINGS",
      "question": "q-a-6",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "site-90190535-05"
          }
        ],
        "sentence_ids": []
      },
      "option_evaluations": [
        {
          "option": "a",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "b",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ]
    },
    {
      "family": "MATCHING_FEATURES",
      "question": "q-a-7",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-90190535-06"
          }
        ],
        "sentence_ids": []
      },
      "option_evaluations": [
        {
          "option": "a",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "b",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "c",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ]
    },
    {
      "family": "MATCHING_FEATURES",
      "question": "q-a-8",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-90190535-07"
          }
        ],
        "sentence_ids": []
      },
      "option_evaluations": [
        {
          "option": "a",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "b",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "d",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ]
    },
    {
      "family": "MULTIPLE_CHOICE",
      "question": "q-a-9",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "i",
            "text": "site-90190535-08"
          },
          {
            "paragraph": "b",
            "text": "The anchors hold markers site-90190535-02"
          }
        ],
        "sentence_ids": []
      },
      "option_evaluations": [
        {
          "option": "a",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "b",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ],
      "synthesis": {
        "requires_combination": true,
        "contributions": [
          {
            "paragraph": "i",
            "contribution": "Synthetic contribution from i."
          },
          {
            "paragraph": "b",
            "contribution": "Synthetic contribution from b."
          }
        ],
        "explanation": "Synthetic fixture combines the specified contributions."
      }
    },
    {
      "family": "VOCABULARY_IN_CONTEXT",
      "question": "q-a-10",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-90190535-09"
          }
        ],
        "sentence_ids": []
      },
      "option_evaluations": [
        {
          "option": "a",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "b",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ]
    }
  ],
  "quality": {
    "cefr_plausible": true,
    "competency_fit": true,
    "distractors_plausible": true,
    "free_of_cross_item_leakage": true,
    "fair_and_accessible": true,
    "topic_and_genre_fit": true,
    "writing_burden_appropriate": true,
    "passages_independent": true
  },
  "findings": [
    {
      "dimension": "evidence",
      "affected": [
        "q-a-1"
      ],
      "severity": "major",
      "reason": "The key needs a more precise citation."
    }
  ]
}
```

### 2026-12-28 19:55:57 +0330 · review · validated-response

[Event 27](events/000027-20261228-195557+0330-review-validated-response.json)

```
{
  "quality": {
    "cefr_plausible": true,
    "competency_fit": true,
    "distractors_plausible": true,
    "free_of_cross_item_leakage": true,
    "fair_and_accessible": true,
    "topic_and_genre_fit": true,
    "writing_burden_appropriate": true,
    "passages_independent": true
  },
  "findings": [
    {
      "dimension": "evidence",
      "severity": "major",
      "affected": [
        "q-a-1"
      ],
      "reason": "The key needs a more precise citation.",
      "evidence": [],
      "scope": null,
      "intended_difficulty": null,
      "estimated_difficulty": null,
      "reading_operation": null,
      "relationship": null
    }
  ],
  "units": [
    {
      "explanation": "Synthetic fixture evidence supports this response.",
      "confidence": null,
      "option_evaluations": [],
      "synthesis": null,
      "family": "SHORT_ANSWER",
      "question": "q-a-1",
      "answer": "site-90190535-00",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-90190535-00"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "explanation": "Synthetic fixture evidence supports this response.",
      "confidence": null,
      "option_evaluations": [],
      "synthesis": null,
      "family": "SHORT_ANSWER",
      "question": "q-a-2",
      "answer": "site-90190535-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-90190535-01"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "explanation": "Synthetic fixture evidence supports this response.",
      "confidence": null,
      "option_evaluations": [
        {
          "option": "a",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "b",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ],
      "synthesis": null,
      "family": "REFERENCE_IDENTIFICATION",
      "question": "q-a-3",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "b",
            "text": "They"
          },
          {
            "paragraph": "b",
            "text": "The anchors"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "explanation": "Synthetic fixture evidence supports this response.",
      "confidence": null,
      "option_evaluations": [
        {
          "option": "a",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "b",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ],
      "synthesis": null,
      "family": "MULTIPLE_CHOICE",
      "question": "q-a-4",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "d",
            "text": "site-90190535-03"
          },
          {
            "paragraph": "f",
            "text": "The anchors hold markers site-90190535-05"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "explanation": "Synthetic fixture evidence supports this response.",
      "confidence": null,
      "option_evaluations": [
        {
          "option": "a",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "b",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ],
      "synthesis": null,
      "family": "MATCHING_SENTENCE_ENDINGS",
      "question": "q-a-5",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "e",
            "text": "site-90190535-04"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "explanation": "Synthetic fixture evidence supports this response.",
      "confidence": null,
      "option_evaluations": [
        {
          "option": "a",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "b",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ],
      "synthesis": null,
      "family": "MATCHING_SENTENCE_ENDINGS",
      "question": "q-a-6",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "site-90190535-05"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "explanation": "Synthetic fixture evidence supports this response.",
      "confidence": null,
      "option_evaluations": [
        {
          "option": "a",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "b",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "c",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ],
      "synthesis": null,
      "family": "MATCHING_FEATURES",
      "question": "q-a-7",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-90190535-06"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "explanation": "Synthetic fixture evidence supports this response.",
      "confidence": null,
      "option_evaluations": [
        {
          "option": "a",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "b",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "d",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ],
      "synthesis": null,
      "family": "MATCHING_FEATURES",
      "question": "q-a-8",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-90190535-07"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "explanation": "Synthetic fixture evidence supports this response.",
      "confidence": null,
      "option_evaluations": [
        {
          "option": "a",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "b",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ],
      "synthesis": {
        "requires_combination": true,
        "contributions": [
          {
            "paragraph": "i",
            "contribution": "Synthetic contribution from i."
          },
          {
            "paragraph": "b",
            "contribution": "Synthetic contribution from b."
          }
        ],
        "explanation": "Synthetic fixture combines the specified contributions."
      },
      "family": "MULTIPLE_CHOICE",
      "question": "q-a-9",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "i",
            "text": "site-90190535-08"
          },
          {
            "paragraph": "b",
            "text": "The anchors hold markers site-90190535-02"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "explanation": "Synthetic fixture evidence supports this response.",
      "confidence": null,
      "option_evaluations": [
        {
          "option": "a",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "b",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ],
      "synthesis": null,
      "family": "VOCABULARY_IN_CONTEXT",
      "question": "q-a-10",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-90190535-09"
          }
        ],
        "sentence_ids": []
      }
    }
  ]
}
```

### 2026-12-28 19:55:57 +0330 · review · canonical-review

[Event 30](events/000030-20261228-195557+0330-review-canonical-review.json)

```
{
  "contract_id": "reading-module-review",
  "contract_version": "2.6.0",
  "units": [
    {
      "unit_id": "unit-3996f3bde7c359b58396609ac3557f1d",
      "answer": "site-90190535-00",
      "evidence": {
        "anchors": [
          {
            "id": "span-38313c1bf1f4a42a45903681a762e7ad",
            "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
            "paragraph_id": "para-e2b67734564407c12188b0ae8122a464",
            "start": 25,
            "end": 41,
            "text": "site-90190535-00"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "explanation": "Synthetic fixture evidence supports this response.",
      "confidence": null,
      "unsolved_reason": null,
      "ambiguous": false,
      "unanswerable": false,
      "external_knowledge": false,
      "option_evaluations": [],
      "synthesis": null
    },
    {
      "unit_id": "unit-e304a05db88b36674780eb11e0e1d2fd",
      "answer": "site-90190535-01",
      "evidence": {
        "anchors": [
          {
            "id": "span-98c9c49f5b8beb5c8e68518b854c2199",
            "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
            "paragraph_id": "para-e2b67734564407c12188b0ae8122a464",
            "start": 43,
            "end": 59,
            "text": "site-90190535-01"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "explanation": "Synthetic fixture evidence supports this response.",
      "confidence": null,
      "unsolved_reason": null,
      "ambiguous": false,
      "unanswerable": false,
      "external_knowledge": false,
      "option_evaluations": [],
      "synthesis": null
    },
    {
      "unit_id": "unit-53d04ce3d0e982fb2cf301b442950c8f",
      "answer": "option-11ee7248bf56d999167aa97ed7e7ab2e",
      "evidence": {
        "anchors": [
          {
            "id": "expression-85214894f677c5849cd2527e8ae676aa",
            "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
            "paragraph_id": "para-5aa700cc0175e4640984656733fc9775",
            "start": 43,
            "end": 47,
            "text": "They"
          },
          {
            "id": "option-11ee7248bf56d999167aa97ed7e7ab2e",
            "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
            "paragraph_id": "para-5aa700cc0175e4640984656733fc9775",
            "start": 0,
            "end": 11,
            "text": "The anchors"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "explanation": "Synthetic fixture evidence supports this response.",
      "confidence": null,
      "unsolved_reason": null,
      "ambiguous": false,
      "unanswerable": false,
      "external_knowledge": false,
      "option_evaluations": [
        {
          "option": "option-11ee7248bf56d999167aa97ed7e7ab2e",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-28c0537d1985732090858223d07f607f",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-b3bd61daa723783d723f362193916426",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-bf20148c7030a551c070754053108646",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ],
      "synthesis": null
    },
    {
      "unit_id": "unit-9c34b13328c7c3db285c3c7dd92c1cdc",
      "answer": "option-5bc14dba55526b4d5712f67cdbd9c4aa",
      "evidence": {
        "anchors": [
          {
            "id": "span-0c8da0c707c63da19fdd1aa255ca1e3a",
            "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
            "paragraph_id": "para-e2d8f8828d7a993a9ef2cb96862d3010",
            "start": 25,
            "end": 41,
            "text": "site-90190535-03"
          },
          {
            "id": "span-2fd38bf392d5867262273bc0b51bc551",
            "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
            "paragraph_id": "para-823192fc5f25c5bae3be8ced91dd1f04",
            "start": 0,
            "end": 41,
            "text": "The anchors hold markers site-90190535-05"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "explanation": "Synthetic fixture evidence supports this response.",
      "confidence": null,
      "unsolved_reason": null,
      "ambiguous": false,
      "unanswerable": false,
      "external_knowledge": false,
      "option_evaluations": [
        {
          "option": "option-5bc14dba55526b4d5712f67cdbd9c4aa",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-7f3efac8be42a52dcabe522b524ed03d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-65f6bea26d72972ca9375f9be2faa188",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-a4c2b60c17eebbf285dd80c737a534c3",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ],
      "synthesis": null
    },
    {
      "unit_id": "unit-d065574a73c1c7c87590793e5bec585c",
      "answer": "option-6ac4a0533af002e3fae0ab93f42884d9",
      "evidence": {
        "anchors": [
          {
            "id": "span-bdf70951d7234c261db651a940bea8bd",
            "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
            "paragraph_id": "para-d4a00fad9f83083ddd7c9fd61a1758a7",
            "start": 25,
            "end": 41,
            "text": "site-90190535-04"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "explanation": "Synthetic fixture evidence supports this response.",
      "confidence": null,
      "unsolved_reason": null,
      "ambiguous": false,
      "unanswerable": false,
      "external_knowledge": false,
      "option_evaluations": [
        {
          "option": "option-6ac4a0533af002e3fae0ab93f42884d9",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-46e019da7a3e1d6b458c15b7f2bdebdf",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-05efc6753c98462262b153fd9ae2c1b1",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-7717b4bcbd465534f48585ee78a8ccf4",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ],
      "synthesis": null
    },
    {
      "unit_id": "unit-2b2a4da0fdeb4732e1eda7bd15bb65c4",
      "answer": "option-46e019da7a3e1d6b458c15b7f2bdebdf",
      "evidence": {
        "anchors": [
          {
            "id": "span-da4800545d36af2e0c86e9da3383e987",
            "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
            "paragraph_id": "para-823192fc5f25c5bae3be8ced91dd1f04",
            "start": 25,
            "end": 41,
            "text": "site-90190535-05"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "explanation": "Synthetic fixture evidence supports this response.",
      "confidence": null,
      "unsolved_reason": null,
      "ambiguous": false,
      "unanswerable": false,
      "external_knowledge": false,
      "option_evaluations": [
        {
          "option": "option-6ac4a0533af002e3fae0ab93f42884d9",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-46e019da7a3e1d6b458c15b7f2bdebdf",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-05efc6753c98462262b153fd9ae2c1b1",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-7717b4bcbd465534f48585ee78a8ccf4",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ],
      "synthesis": null
    },
    {
      "unit_id": "unit-c3db5c7c4d99668a6581f07cf74866e8",
      "answer": "option-1f94ebe560bd7f697bbebf9a99846776",
      "evidence": {
        "anchors": [
          {
            "id": "span-e9eaafed0e02b0137f7419ddd3d0d2de",
            "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
            "paragraph_id": "para-fe7b797d2e62c5a076a6021bdd4b8554",
            "start": 25,
            "end": 41,
            "text": "site-90190535-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "explanation": "Synthetic fixture evidence supports this response.",
      "confidence": null,
      "unsolved_reason": null,
      "ambiguous": false,
      "unanswerable": false,
      "external_knowledge": false,
      "option_evaluations": [
        {
          "option": "option-1c6a448a0527a5cbdf02a980e577b20d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-ea8b036080fc116afcdabe5953f7e7e3",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-1f94ebe560bd7f697bbebf9a99846776",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-e8a4b20838fdf30ab01988e25292ee0e",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ],
      "synthesis": null
    },
    {
      "unit_id": "unit-dbd723969abaaf77674ce52a57d0a020",
      "answer": "option-e8a4b20838fdf30ab01988e25292ee0e",
      "evidence": {
        "anchors": [
          {
            "id": "span-11d6fad8359e2850426d84dee7682913",
            "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
            "paragraph_id": "para-7d6cebb76fbd35fca6df787061451b79",
            "start": 25,
            "end": 41,
            "text": "site-90190535-07"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "explanation": "Synthetic fixture evidence supports this response.",
      "confidence": null,
      "unsolved_reason": null,
      "ambiguous": false,
      "unanswerable": false,
      "external_knowledge": false,
      "option_evaluations": [
        {
          "option": "option-1c6a448a0527a5cbdf02a980e577b20d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-ea8b036080fc116afcdabe5953f7e7e3",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-1f94ebe560bd7f697bbebf9a99846776",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-e8a4b20838fdf30ab01988e25292ee0e",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ],
      "synthesis": null
    },
    {
      "unit_id": "unit-f5c61b11f4840373b6ce5a99ecfa33cb",
      "answer": "option-32ddf04b1068014a387bae67c3f50245",
      "evidence": {
        "anchors": [
          {
            "id": "span-4a6f5bb1226eca139bc5194d4d7fd249",
            "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
            "paragraph_id": "para-84bdefd57282a466816a73ca6b68b7d8",
            "start": 25,
            "end": 41,
            "text": "site-90190535-08"
          },
          {
            "id": "span-76814fcabec903d9359d089bb676ebac",
            "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
            "paragraph_id": "para-5aa700cc0175e4640984656733fc9775",
            "start": 0,
            "end": 41,
            "text": "The anchors hold markers site-90190535-02"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "explanation": "Synthetic fixture evidence supports this response.",
      "confidence": null,
      "unsolved_reason": null,
      "ambiguous": false,
      "unanswerable": false,
      "external_knowledge": false,
      "option_evaluations": [
        {
          "option": "option-32ddf04b1068014a387bae67c3f50245",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-224a5638e016e448b6841d7f80a28833",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-e3276428e8880ac494626adbc7551a0c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-be582fdb5162a04d0b397ca0f70be2f1",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ],
      "synthesis": {
        "requires_combination": true,
        "contributions": [
          {
            "paragraph": "para-84bdefd57282a466816a73ca6b68b7d8",
            "contribution": "Synthetic contribution from i."
          },
          {
            "paragraph": "para-5aa700cc0175e4640984656733fc9775",
            "contribution": "Synthetic contribution from b."
          }
        ],
        "explanation": "Synthetic fixture combines the specified contributions."
      }
    },
    {
      "unit_id": "unit-7e09386a0a9577b629a80808617f7cfc",
      "answer": "option-324cfd4c3fd4651ffa66d9fc0ec2c333",
      "evidence": {
        "anchors": [
          {
            "id": "span-852061548e4c537b5ed0218f7fb6547b",
            "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
            "paragraph_id": "para-e2b67734564407c12188b0ae8122a464",
            "start": 61,
            "end": 77,
            "text": "site-90190535-09"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "explanation": "Synthetic fixture evidence supports this response.",
      "confidence": null,
      "unsolved_reason": null,
      "ambiguous": false,
      "unanswerable": false,
      "external_knowledge": false,
      "option_evaluations": [
        {
          "option": "option-324cfd4c3fd4651ffa66d9fc0ec2c333",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-9f5fedc1771a8c41447931ee1f13bf76",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-d449fd109a344a1a1ff2c7acfbbc29ec",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-c121b805cb9201e197359fb5a9789c5b",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ],
      "synthesis": null
    }
  ],
  "quality": {
    "cefr_plausible": true,
    "competency_fit": true,
    "distractors_plausible": true,
    "free_of_cross_item_leakage": true,
    "fair_and_accessible": true,
    "topic_and_genre_fit": true,
    "writing_burden_appropriate": true,
    "passages_independent": true
  },
  "findings": [
    {
      "dimension": "evidence",
      "affected_ids": [
        "unit-3996f3bde7c359b58396609ac3557f1d"
      ],
      "reason": "The key needs a more precise citation.",
      "severity": "major",
      "evidence_ids": [],
      "scope": null,
      "intended_difficulty": null,
      "estimated_difficulty": null,
      "reading_operation": null,
      "relationship": null
    }
  ],
  "evidence_provenance": [
    {
      "unit_id": "unit-3996f3bde7c359b58396609ac3557f1d",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-e304a05db88b36674780eb11e0e1d2fd",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-53d04ce3d0e982fb2cf301b442950c8f",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-9c34b13328c7c3db285c3c7dd92c1cdc",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-d065574a73c1c7c87590793e5bec585c",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-2b2a4da0fdeb4732e1eda7bd15bb65c4",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-c3db5c7c4d99668a6581f07cf74866e8",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-dbd723969abaaf77674ce52a57d0a020",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-f5c61b11f4840373b6ce5a99ecfa33cb",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-7e09386a0a9577b629a80808617f7cfc",
      "source": "reviewer_selected"
    }
  ]
}
```

### 2026-12-28 19:55:57 +0330 · review · question-dependencies

[Event 31](events/000031-20261228-195557+0330-review-question-dependencies.json)

```
{
  "validated_slots": [
    "q-a-1",
    "q-a-2",
    "q-a-3",
    "q-a-4",
    "q-a-5",
    "q-a-6",
    "q-a-7",
    "q-a-8",
    "q-a-9",
    "q-a-10"
  ],
  "relationships": [
    {
      "relationship": "shared_evidence",
      "slots": [
        "q-a-3",
        "q-a-9"
      ]
    },
    {
      "relationship": "shared_evidence",
      "slots": [
        "q-a-4",
        "q-a-6"
      ]
    }
  ]
}
```

### 2026-12-28 19:55:57 +0330 · review · operation-started

[Event 43](events/000043-20261228-195557+0330-review-operation-started.json)

```
{
  "module_id": "93c57555-f93b-458b-a4be-ed6d7d3602a4",
  "operation": "review",
  "request": {
    "public": {
      "passages": [
        {
          "id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
          "slot": "passage-a",
          "band": "C1",
          "genre": "analytical_essay",
          "topic": "public communication",
          "purpose": "information_and_argument",
          "title": "site-90190535",
          "paragraphs": [
            {
              "id": "para-e2b67734564407c12188b0ae8122a464",
              "ref": "a",
              "text": "The anchors hold markers site-90190535-00, site-90190535-01, site-90190535-09. 2702369: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 4893013: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 8737011: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 7975002: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 9936967 1172733 9533172 9053129 8571749 4420287 6253744 8907214 7387879 3761291"
            },
            {
              "id": "para-5aa700cc0175e4640984656733fc9775",
              "ref": "b",
              "text": "The anchors hold markers site-90190535-02. They are sunk. The ropes and the sails are dry, and the oars are ready. 4571412: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 6092647: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 9864099: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 4557582 2637660 5614499 5673816 5991786 2302344 3233252 6715793 3158254 7695931 6117207 5331229 5987186 6625815 4650335 9099052"
            },
            {
              "id": "para-330c48c4c3d688b7a9ddbce8443651a7",
              "ref": "c",
              "text": "The anchors hold markers site-90190535-02. 790064: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 9575641: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 3406366: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 1338724: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 9848147 4167564 194971 3907926 6013164 477097 4580303 4713534 1526117 1153038 9645768 4593714"
            },
            {
              "id": "para-e2d8f8828d7a993a9ef2cb96862d3010",
              "ref": "d",
              "text": "The anchors hold markers site-90190535-03. 1863482: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 1992927: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 9356335: The sandbank shifts south after storms, closing a channel that once reached the estuary. 5328588: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 5510842 8524119 5972401 7218026 4437569 4119624 7462247 1707146"
            },
            {
              "id": "para-d4a00fad9f83083ddd7c9fd61a1758a7",
              "ref": "e",
              "text": "The anchors hold markers site-90190535-04. 277010: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2419173: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 2261960: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 6234963: The sandbank shifts south after storms, closing a channel that once reached the estuary. 9333799 616664 7695741 2337490 5628252 616016 5609367 3396475"
            },
            {
              "id": "para-823192fc5f25c5bae3be8ced91dd1f04",
              "ref": "f",
              "text": "The anchors hold markers site-90190535-05. 4421077: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 4890133: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 5704717: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 949574: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 8288256 6416691 9220912 17334 1538691 9753836 2631024 602307 7944879 7869331"
            },
            {
              "id": "para-fe7b797d2e62c5a076a6021bdd4b8554",
              "ref": "g",
              "text": "The anchors hold markers site-90190535-06. 1987107: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 581395: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 5803561: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 1477252: The sandbank shifts south after storms, closing a channel that once reached the estuary. 7042828 3669808 610418 118391 4418260 7196037 3322587 2504340 4864119 5989635"
            },
            {
              "id": "para-7d6cebb76fbd35fca6df787061451b79",
              "ref": "h",
              "text": "The anchors hold markers site-90190535-07. 2760478: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2397115: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4241826: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 6614150: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 1120997 2267741 2423710 8520104 2650080 7345694 4700469"
            },
            {
              "id": "para-84bdefd57282a466816a73ca6b68b7d8",
              "ref": "i",
              "text": "The anchors hold markers site-90190535-08. 4712589: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 5126924: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 674037: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 9478913: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 9758985 8892176 2484495 9530835 9728881 1114077 6363509 626107 1649840 7453138 2512611 7358145 8274883"
            }
          ],
          "groups": [
            {
              "ref": "g-d",
              "reuse": false,
              "options": [
                {
                  "ref": "c",
                  "text": "Option c"
                },
                {
                  "ref": "b",
                  "text": "Option b"
                },
                {
                  "ref": "a",
                  "text": "Option a"
                },
                {
                  "ref": "d",
                  "text": "Option d"
                }
              ],
              "instructions": "Complete the task.",
              "headers": "[redacted]"
            },
            {
              "ref": "g-e",
              "reuse": true,
              "options": [
                {
                  "ref": "a",
                  "text": "Option a"
                },
                {
                  "ref": "c",
                  "text": "Option c"
                },
                {
                  "ref": "d",
                  "text": "Option d"
                },
                {
                  "ref": "b",
                  "text": "Option b"
                }
              ],
              "instructions": "Complete the task.",
              "headers": "[redacted]"
            }
          ],
          "sentences": [
            {
              "ref": "a",
              "text": "[a1] The anchors hold markers site-90190535-00, site-90190535-01, site-90190535-09. [a2] 2702369: Buoys remain useful after sunset because reflective panels catch a flashlight beam. [a3] 4893013: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [a4] 8737011: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [a5] 7975002: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [a6] 9936967 1172733 9533172 9053129 8571749 4420287 6253744 8907214 7387879 3761291"
            },
            {
              "ref": "b",
              "text": "[b1] The anchors hold markers site-90190535-02. [b2] They are sunk. [b3] The ropes and the sails are dry, and the oars are ready. [b4] 4571412: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [b5] 6092647: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [b6] 9864099: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [b7] 4557582 2637660 5614499 5673816 5991786 2302344 3233252 6715793 3158254 7695931 6117207 5331229 5987186 6625815 4650335 9099052"
            },
            {
              "ref": "c",
              "text": "[c1] The anchors hold markers site-90190535-02. [c2] 790064: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. [c3] 9575641: Buoys remain useful after sunset because reflective panels catch a flashlight beam. [c4] 3406366: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. [c5] 1338724: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [c6] 9848147 4167564 194971 3907926 6013164 477097 4580303 4713534 1526117 1153038 9645768 4593714"
            },
            {
              "ref": "d",
              "text": "[d1] The anchors hold markers site-90190535-03. [d2] 1863482: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. [d3] 1992927: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. [d4] 9356335: The sandbank shifts south after storms, closing a channel that once reached the estuary. [d5] 5328588: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [d6] 5510842 8524119 5972401 7218026 4437569 4119624 7462247 1707146"
            },
            {
              "ref": "e",
              "text": "[e1] The anchors hold markers site-90190535-04. [e2] 277010: The sandbank shifts south after storms, closing a channel that once reached the estuary. [e3] 2419173: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. [e4] 2261960: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. [e5] 6234963: The sandbank shifts south after storms, closing a channel that once reached the estuary. [e6] 9333799 616664 7695741 2337490 5628252 616016 5609367 3396475"
            },
            {
              "ref": "f",
              "text": "[f1] The anchors hold markers site-90190535-05. [f2] 4421077: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. [f3] 4890133: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [f4] 5704717: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [f5] 949574: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [f6] 8288256 6416691 9220912 17334 1538691 9753836 2631024 602307 7944879 7869331"
            },
            {
              "ref": "g",
              "text": "[g1] The anchors hold markers site-90190535-06. [g2] 1987107: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [g3] 581395: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. [g4] 5803561: Buoys remain useful after sunset because reflective panels catch a flashlight beam. [g5] 1477252: The sandbank shifts south after storms, closing a channel that once reached the estuary. [g6] 7042828 3669808 610418 118391 4418260 7196037 3322587 2504340 4864119 5989635"
            },
            {
              "ref": "h",
              "text": "[h1] The anchors hold markers site-90190535-07. [h2] 2760478: The sandbank shifts south after storms, closing a channel that once reached the estuary. [h3] 2397115: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. [h4] 4241826: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. [h5] 6614150: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. [h6] 1120997 2267741 2423710 8520104 2650080 7345694 4700469"
            },
            {
              "ref": "i",
              "text": "[i1] The anchors hold markers site-90190535-08. [i2] 4712589: Buoys remain useful after sunset because reflective panels catch a flashlight beam. [i3] 5126924: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [i4] 674037: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. [i5] 9478913: Buoys remain useful after sunset because reflective panels catch a flashlight beam. [i6] 9758985 8892176 2484495 9530835 9728881 1114077 6363509 626107 1649840 7453138 2512611 7358145 8274883"
            }
          ],
          "sentence_ids": [
            "a1",
            "a2",
            "a3",
            "a4",
            "a5",
            "a6",
            "b1",
            "b2",
            "b3",
            "b4",
            "b5",
            "b6",
            "b7",
            "c1",
            "c2",
            "c3",
            "c4",
            "c5",
            "c6",
            "d1",
            "d2",
            "d3",
            "d4",
            "d5",
            "d6",
            "e1",
            "e2",
            "e3",
            "e4",
            "e5",
            "e6",
            "f1",
            "f2",
            "f3",
            "f4",
            "f5",
            "f6",
            "g1",
            "g2",
            "g3",
            "g4",
            "g5",
            "g6",
            "h1",
            "h2",
            "h3",
            "h4",
            "h5",
            "h6",
            "i1",
            "i2",
            "i3",
            "i4",
            "i5",
            "i6"
          ],
          "passage_version": "8658975c71aca3e285c1d282bc7832ccefb798da2f0453198987dc2de2d5dca0"
        }
      ],
      "questions": [
        {
          "id": "unit-3996f3bde7c359b58396609ac3557f1d",
          "slot": "q-a-1",
          "family": "SHORT_ANSWER",
          "prompt": "What site-90190535 detail appears at number 1?",
          "competency": "R02",
          "passage": "passage-a",
          "difficulty": "A1",
          "max_words": 4,
          "contextual_scope": "opening"
        },
        {
          "id": "unit-e304a05db88b36674780eb11e0e1d2fd",
          "slot": "q-a-2",
          "family": "SHORT_ANSWER",
          "prompt": "What site-90190535 detail appears at number 2?",
          "competency": "R02",
          "passage": "passage-a",
          "difficulty": "A1",
          "max_words": 4,
          "contextual_scope": "opening"
        },
        {
          "id": "unit-53d04ce3d0e982fb2cf301b442950c8f",
          "slot": "q-a-3",
          "family": "REFERENCE_IDENTIFICATION",
          "prompt": "In paragraph B, what does “They” refer to?",
          "competency": "R06",
          "passage": "passage-a",
          "difficulty": "A2",
          "options": [
            {
              "ref": "a",
              "text": "The anchors"
            },
            {
              "ref": "b",
              "text": "The ropes"
            },
            {
              "ref": "c",
              "text": "the sails"
            },
            {
              "ref": "d",
              "text": "the oars"
            }
          ],
          "expression": {
            "paragraph": "b",
            "text": "They"
          },
          "contextual_scope": "target_and_antecedent"
        },
        {
          "id": "unit-9c34b13328c7c3db285c3c7dd92c1cdc",
          "slot": "q-a-4",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-90190535 detail appears at number 4?",
          "competency": "R01",
          "passage": "passage-a",
          "difficulty": "B1",
          "options": [
            {
              "ref": "a",
              "text": "Option a"
            },
            {
              "ref": "c",
              "text": "Option c"
            },
            {
              "ref": "b",
              "text": "Option b"
            },
            {
              "ref": "d",
              "text": "Option d"
            }
          ],
          "contextual_scope": "whole_passage"
        },
        {
          "id": "unit-d065574a73c1c7c87590793e5bec585c",
          "slot": "q-a-5",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-90190535 detail appears at number 5?",
          "competency": "R08",
          "passage": "passage-a",
          "difficulty": "B2",
          "group": "g-d",
          "contextual_scope": "contextual"
        },
        {
          "id": "unit-2b2a4da0fdeb4732e1eda7bd15bb65c4",
          "slot": "q-a-6",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-90190535 detail appears at number 6?",
          "competency": "R05",
          "passage": "passage-a",
          "difficulty": "B2",
          "group": "g-d",
          "contextual_scope": "contextual"
        },
        {
          "id": "unit-c3db5c7c4d99668a6581f07cf74866e8",
          "slot": "q-a-7",
          "family": "MATCHING_FEATURES",
          "prompt": "What site-90190535 detail appears at number 7?",
          "competency": "R07",
          "passage": "passage-a",
          "difficulty": "C1",
          "group": "g-e",
          "contextual_scope": "whole_passage_search"
        },
        {
          "id": "unit-dbd723969abaaf77674ce52a57d0a020",
          "slot": "q-a-8",
          "family": "MATCHING_FEATURES",
          "prompt": "What site-90190535 detail appears at number 8?",
          "competency": "R04",
          "passage": "passage-a",
          "difficulty": "C1",
          "group": "g-e",
          "contextual_scope": "contextual"
        },
        {
          "id": "unit-f5c61b11f4840373b6ce5a99ecfa33cb",
          "slot": "q-a-9",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-90190535 detail appears at number 9?",
          "competency": "R09",
          "passage": "passage-a",
          "difficulty": "C2",
          "options": [
            {
              "ref": "b",
              "text": "Option b"
            },
            {
              "ref": "a",
              "text": "Option a"
            },
            {
              "ref": "d",
              "text": "Option d"
            },
            {
              "ref": "c",
              "text": "Option c"
            }
          ],
          "contextual_scope": "cross_paragraph"
        },
        {
          "id": "unit-7e09386a0a9577b629a80808617f7cfc",
          "slot": "q-a-10",
          "family": "VOCABULARY_IN_CONTEXT",
          "prompt": "What site-90190535 detail appears at number 10?",
          "competency": "R03",
          "passage": "passage-a",
          "difficulty": "C2",
          "options": [
            {
              "ref": "a",
              "text": "Option a"
            },
            {
              "ref": "b",
              "text": "Option b"
            },
            {
              "ref": "d",
              "text": "Option d"
            },
            {
              "ref": "c",
              "text": "Option c"
            }
          ],
          "contextual_scope": "contextual"
        }
      ]
    }
  }
}
```

### 2026-12-28 19:55:57 +0330 · review · decoded-response

[Event 44](events/000044-20261228-195557+0330-review-decoded-response.json)

```
{
  "units": [
    {
      "family": "SHORT_ANSWER",
      "question": "q-a-1",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "site-90190535-00",
      "evidence": {
        "kind": "text",
        "anchors": [],
        "sentence_ids": [
          "a1"
        ]
      },
      "option_evaluations": []
    },
    {
      "family": "SHORT_ANSWER",
      "question": "q-a-2",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "site-90190535-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-90190535-01"
          }
        ],
        "sentence_ids": []
      },
      "option_evaluations": []
    },
    {
      "family": "REFERENCE_IDENTIFICATION",
      "question": "q-a-3",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "b",
            "text": "They"
          },
          {
            "paragraph": "b",
            "text": "The anchors"
          }
        ]
      },
      "option_evaluations": [
        {
          "option": "a",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "b",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ]
    },
    {
      "family": "MULTIPLE_CHOICE",
      "question": "q-a-4",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "d",
            "text": "site-90190535-03"
          },
          {
            "paragraph": "f",
            "text": "The anchors hold markers site-90190535-05"
          }
        ],
        "sentence_ids": []
      },
      "option_evaluations": [
        {
          "option": "a",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "b",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ]
    },
    {
      "family": "MATCHING_SENTENCE_ENDINGS",
      "question": "q-a-5",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "e",
            "text": "site-90190535-04"
          }
        ],
        "sentence_ids": []
      },
      "option_evaluations": [
        {
          "option": "a",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "b",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ]
    },
    {
      "family": "MATCHING_SENTENCE_ENDINGS",
      "question": "q-a-6",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "site-90190535-05"
          }
        ],
        "sentence_ids": []
      },
      "option_evaluations": [
        {
          "option": "a",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "b",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ]
    },
    {
      "family": "MATCHING_FEATURES",
      "question": "q-a-7",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-90190535-06"
          }
        ],
        "sentence_ids": []
      },
      "option_evaluations": [
        {
          "option": "a",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "b",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "c",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ]
    },
    {
      "family": "MATCHING_FEATURES",
      "question": "q-a-8",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-90190535-07"
          }
        ],
        "sentence_ids": []
      },
      "option_evaluations": [
        {
          "option": "a",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "b",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "d",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ]
    },
    {
      "family": "MULTIPLE_CHOICE",
      "question": "q-a-9",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "i",
            "text": "site-90190535-08"
          },
          {
            "paragraph": "b",
            "text": "The anchors hold markers site-90190535-02"
          }
        ],
        "sentence_ids": []
      },
      "option_evaluations": [
        {
          "option": "a",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "b",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ],
      "synthesis": {
        "requires_combination": true,
        "contributions": [
          {
            "paragraph": "i",
            "contribution": "Synthetic contribution from i."
          },
          {
            "paragraph": "b",
            "contribution": "Synthetic contribution from b."
          }
        ],
        "explanation": "Synthetic fixture combines the specified contributions."
      }
    },
    {
      "family": "VOCABULARY_IN_CONTEXT",
      "question": "q-a-10",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-90190535-09"
          }
        ],
        "sentence_ids": []
      },
      "option_evaluations": [
        {
          "option": "a",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "b",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ]
    }
  ],
  "quality": {
    "cefr_plausible": true,
    "competency_fit": true,
    "distractors_plausible": true,
    "free_of_cross_item_leakage": true,
    "fair_and_accessible": true,
    "topic_and_genre_fit": true,
    "writing_burden_appropriate": true,
    "passages_independent": true
  },
  "findings": []
}
```

### 2026-12-28 19:55:57 +0330 · review · normalized-response

[Event 45](events/000045-20261228-195557+0330-review-normalized-response.json)

```
{
  "units": [
    {
      "family": "SHORT_ANSWER",
      "question": "q-a-1",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "site-90190535-00",
      "evidence": {
        "kind": "text",
        "anchors": [],
        "sentence_ids": [
          "a1"
        ]
      },
      "option_evaluations": []
    },
    {
      "family": "SHORT_ANSWER",
      "question": "q-a-2",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "site-90190535-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-90190535-01"
          }
        ],
        "sentence_ids": []
      },
      "option_evaluations": []
    },
    {
      "family": "REFERENCE_IDENTIFICATION",
      "question": "q-a-3",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "b",
            "text": "They"
          },
          {
            "paragraph": "b",
            "text": "The anchors"
          }
        ]
      },
      "option_evaluations": [
        {
          "option": "a",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "b",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ]
    },
    {
      "family": "MULTIPLE_CHOICE",
      "question": "q-a-4",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "d",
            "text": "site-90190535-03"
          },
          {
            "paragraph": "f",
            "text": "The anchors hold markers site-90190535-05"
          }
        ],
        "sentence_ids": []
      },
      "option_evaluations": [
        {
          "option": "a",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "b",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ]
    },
    {
      "family": "MATCHING_SENTENCE_ENDINGS",
      "question": "q-a-5",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "e",
            "text": "site-90190535-04"
          }
        ],
        "sentence_ids": []
      },
      "option_evaluations": [
        {
          "option": "a",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "b",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ]
    },
    {
      "family": "MATCHING_SENTENCE_ENDINGS",
      "question": "q-a-6",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "site-90190535-05"
          }
        ],
        "sentence_ids": []
      },
      "option_evaluations": [
        {
          "option": "a",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "b",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ]
    },
    {
      "family": "MATCHING_FEATURES",
      "question": "q-a-7",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-90190535-06"
          }
        ],
        "sentence_ids": []
      },
      "option_evaluations": [
        {
          "option": "a",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "b",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "c",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ]
    },
    {
      "family": "MATCHING_FEATURES",
      "question": "q-a-8",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-90190535-07"
          }
        ],
        "sentence_ids": []
      },
      "option_evaluations": [
        {
          "option": "a",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "b",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "d",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ]
    },
    {
      "family": "MULTIPLE_CHOICE",
      "question": "q-a-9",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "i",
            "text": "site-90190535-08"
          },
          {
            "paragraph": "b",
            "text": "The anchors hold markers site-90190535-02"
          }
        ],
        "sentence_ids": []
      },
      "option_evaluations": [
        {
          "option": "a",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "b",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ],
      "synthesis": {
        "requires_combination": true,
        "contributions": [
          {
            "paragraph": "i",
            "contribution": "Synthetic contribution from i."
          },
          {
            "paragraph": "b",
            "contribution": "Synthetic contribution from b."
          }
        ],
        "explanation": "Synthetic fixture combines the specified contributions."
      }
    },
    {
      "family": "VOCABULARY_IN_CONTEXT",
      "question": "q-a-10",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-90190535-09"
          }
        ],
        "sentence_ids": []
      },
      "option_evaluations": [
        {
          "option": "a",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "b",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ]
    }
  ],
  "quality": {
    "cefr_plausible": true,
    "competency_fit": true,
    "distractors_plausible": true,
    "free_of_cross_item_leakage": true,
    "fair_and_accessible": true,
    "topic_and_genre_fit": true,
    "writing_burden_appropriate": true,
    "passages_independent": true
  },
  "findings": []
}
```

### 2026-12-28 19:55:57 +0330 · review · validated-response

[Event 46](events/000046-20261228-195557+0330-review-validated-response.json)

```
{
  "quality": {
    "cefr_plausible": true,
    "competency_fit": true,
    "distractors_plausible": true,
    "free_of_cross_item_leakage": true,
    "fair_and_accessible": true,
    "topic_and_genre_fit": true,
    "writing_burden_appropriate": true,
    "passages_independent": true
  },
  "findings": [],
  "units": [
    {
      "explanation": "Synthetic fixture evidence supports this response.",
      "confidence": null,
      "option_evaluations": [],
      "synthesis": null,
      "family": "SHORT_ANSWER",
      "question": "q-a-1",
      "answer": "site-90190535-00",
      "evidence": {
        "kind": "text",
        "anchors": [],
        "sentence_ids": [
          "a1"
        ]
      }
    },
    {
      "explanation": "Synthetic fixture evidence supports this response.",
      "confidence": null,
      "option_evaluations": [],
      "synthesis": null,
      "family": "SHORT_ANSWER",
      "question": "q-a-2",
      "answer": "site-90190535-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-90190535-01"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "explanation": "Synthetic fixture evidence supports this response.",
      "confidence": null,
      "option_evaluations": [
        {
          "option": "a",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "b",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ],
      "synthesis": null,
      "family": "REFERENCE_IDENTIFICATION",
      "question": "q-a-3",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "b",
            "text": "They"
          },
          {
            "paragraph": "b",
            "text": "The anchors"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "explanation": "Synthetic fixture evidence supports this response.",
      "confidence": null,
      "option_evaluations": [
        {
          "option": "a",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "b",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ],
      "synthesis": null,
      "family": "MULTIPLE_CHOICE",
      "question": "q-a-4",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "d",
            "text": "site-90190535-03"
          },
          {
            "paragraph": "f",
            "text": "The anchors hold markers site-90190535-05"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "explanation": "Synthetic fixture evidence supports this response.",
      "confidence": null,
      "option_evaluations": [
        {
          "option": "a",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "b",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ],
      "synthesis": null,
      "family": "MATCHING_SENTENCE_ENDINGS",
      "question": "q-a-5",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "e",
            "text": "site-90190535-04"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "explanation": "Synthetic fixture evidence supports this response.",
      "confidence": null,
      "option_evaluations": [
        {
          "option": "a",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "b",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ],
      "synthesis": null,
      "family": "MATCHING_SENTENCE_ENDINGS",
      "question": "q-a-6",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "site-90190535-05"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "explanation": "Synthetic fixture evidence supports this response.",
      "confidence": null,
      "option_evaluations": [
        {
          "option": "a",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "b",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "c",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ],
      "synthesis": null,
      "family": "MATCHING_FEATURES",
      "question": "q-a-7",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-90190535-06"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "explanation": "Synthetic fixture evidence supports this response.",
      "confidence": null,
      "option_evaluations": [
        {
          "option": "a",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "b",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "d",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ],
      "synthesis": null,
      "family": "MATCHING_FEATURES",
      "question": "q-a-8",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-90190535-07"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "explanation": "Synthetic fixture evidence supports this response.",
      "confidence": null,
      "option_evaluations": [
        {
          "option": "a",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "b",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ],
      "synthesis": {
        "requires_combination": true,
        "contributions": [
          {
            "paragraph": "i",
            "contribution": "Synthetic contribution from i."
          },
          {
            "paragraph": "b",
            "contribution": "Synthetic contribution from b."
          }
        ],
        "explanation": "Synthetic fixture combines the specified contributions."
      },
      "family": "MULTIPLE_CHOICE",
      "question": "q-a-9",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "i",
            "text": "site-90190535-08"
          },
          {
            "paragraph": "b",
            "text": "The anchors hold markers site-90190535-02"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "explanation": "Synthetic fixture evidence supports this response.",
      "confidence": null,
      "option_evaluations": [
        {
          "option": "a",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "b",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ],
      "synthesis": null,
      "family": "VOCABULARY_IN_CONTEXT",
      "question": "q-a-10",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-90190535-09"
          }
        ],
        "sentence_ids": []
      }
    }
  ]
}
```

### 2026-12-28 19:55:57 +0330 · review · canonical-review

[Event 49](events/000049-20261228-195557+0330-review-canonical-review.json)

```
{
  "contract_id": "reading-module-review",
  "contract_version": "2.6.0",
  "units": [
    {
      "unit_id": "unit-3996f3bde7c359b58396609ac3557f1d",
      "answer": "site-90190535-00",
      "evidence": {
        "anchors": [
          {
            "id": "span-d0b44bbc8e4ef373ffc68646cf89313f",
            "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
            "paragraph_id": "para-e2b67734564407c12188b0ae8122a464",
            "start": 0,
            "end": 78,
            "text": "The anchors hold markers site-90190535-00, site-90190535-01, site-90190535-09."
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "explanation": "Synthetic fixture evidence supports this response.",
      "confidence": null,
      "unsolved_reason": null,
      "ambiguous": false,
      "unanswerable": false,
      "external_knowledge": false,
      "option_evaluations": [],
      "synthesis": null
    },
    {
      "unit_id": "unit-e304a05db88b36674780eb11e0e1d2fd",
      "answer": "site-90190535-01",
      "evidence": {
        "anchors": [
          {
            "id": "span-3cdf4f6eb8732baba955be834eaeb038",
            "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
            "paragraph_id": "para-e2b67734564407c12188b0ae8122a464",
            "start": 43,
            "end": 59,
            "text": "site-90190535-01"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "explanation": "Synthetic fixture evidence supports this response.",
      "confidence": null,
      "unsolved_reason": null,
      "ambiguous": false,
      "unanswerable": false,
      "external_knowledge": false,
      "option_evaluations": [],
      "synthesis": null
    },
    {
      "unit_id": "unit-53d04ce3d0e982fb2cf301b442950c8f",
      "answer": "option-11ee7248bf56d999167aa97ed7e7ab2e",
      "evidence": {
        "anchors": [
          {
            "id": "expression-85214894f677c5849cd2527e8ae676aa",
            "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
            "paragraph_id": "para-5aa700cc0175e4640984656733fc9775",
            "start": 43,
            "end": 47,
            "text": "They"
          },
          {
            "id": "option-11ee7248bf56d999167aa97ed7e7ab2e",
            "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
            "paragraph_id": "para-5aa700cc0175e4640984656733fc9775",
            "start": 0,
            "end": 11,
            "text": "The anchors"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "explanation": "Synthetic fixture evidence supports this response.",
      "confidence": null,
      "unsolved_reason": null,
      "ambiguous": false,
      "unanswerable": false,
      "external_knowledge": false,
      "option_evaluations": [
        {
          "option": "option-11ee7248bf56d999167aa97ed7e7ab2e",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-28c0537d1985732090858223d07f607f",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-b3bd61daa723783d723f362193916426",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-bf20148c7030a551c070754053108646",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ],
      "synthesis": null
    },
    {
      "unit_id": "unit-9c34b13328c7c3db285c3c7dd92c1cdc",
      "answer": "option-5bc14dba55526b4d5712f67cdbd9c4aa",
      "evidence": {
        "anchors": [
          {
            "id": "span-dcfb988786039f116047b550f1a92c13",
            "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
            "paragraph_id": "para-e2d8f8828d7a993a9ef2cb96862d3010",
            "start": 25,
            "end": 41,
            "text": "site-90190535-03"
          },
          {
            "id": "span-14405975e1c7e3f85bd66eb9faa66fdd",
            "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
            "paragraph_id": "para-823192fc5f25c5bae3be8ced91dd1f04",
            "start": 0,
            "end": 41,
            "text": "The anchors hold markers site-90190535-05"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "explanation": "Synthetic fixture evidence supports this response.",
      "confidence": null,
      "unsolved_reason": null,
      "ambiguous": false,
      "unanswerable": false,
      "external_knowledge": false,
      "option_evaluations": [
        {
          "option": "option-5bc14dba55526b4d5712f67cdbd9c4aa",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-7f3efac8be42a52dcabe522b524ed03d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-65f6bea26d72972ca9375f9be2faa188",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-a4c2b60c17eebbf285dd80c737a534c3",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ],
      "synthesis": null
    },
    {
      "unit_id": "unit-d065574a73c1c7c87590793e5bec585c",
      "answer": "option-6ac4a0533af002e3fae0ab93f42884d9",
      "evidence": {
        "anchors": [
          {
            "id": "span-71dc36685c6296796a773aa2c6248a4c",
            "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
            "paragraph_id": "para-d4a00fad9f83083ddd7c9fd61a1758a7",
            "start": 25,
            "end": 41,
            "text": "site-90190535-04"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "explanation": "Synthetic fixture evidence supports this response.",
      "confidence": null,
      "unsolved_reason": null,
      "ambiguous": false,
      "unanswerable": false,
      "external_knowledge": false,
      "option_evaluations": [
        {
          "option": "option-6ac4a0533af002e3fae0ab93f42884d9",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-46e019da7a3e1d6b458c15b7f2bdebdf",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-05efc6753c98462262b153fd9ae2c1b1",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-7717b4bcbd465534f48585ee78a8ccf4",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ],
      "synthesis": null
    },
    {
      "unit_id": "unit-2b2a4da0fdeb4732e1eda7bd15bb65c4",
      "answer": "option-46e019da7a3e1d6b458c15b7f2bdebdf",
      "evidence": {
        "anchors": [
          {
            "id": "span-5ffe845679e564777d9162c3e61120a1",
            "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
            "paragraph_id": "para-823192fc5f25c5bae3be8ced91dd1f04",
            "start": 25,
            "end": 41,
            "text": "site-90190535-05"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "explanation": "Synthetic fixture evidence supports this response.",
      "confidence": null,
      "unsolved_reason": null,
      "ambiguous": false,
      "unanswerable": false,
      "external_knowledge": false,
      "option_evaluations": [
        {
          "option": "option-6ac4a0533af002e3fae0ab93f42884d9",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-46e019da7a3e1d6b458c15b7f2bdebdf",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-05efc6753c98462262b153fd9ae2c1b1",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-7717b4bcbd465534f48585ee78a8ccf4",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ],
      "synthesis": null
    },
    {
      "unit_id": "unit-c3db5c7c4d99668a6581f07cf74866e8",
      "answer": "option-1f94ebe560bd7f697bbebf9a99846776",
      "evidence": {
        "anchors": [
          {
            "id": "span-5c6aaf519e8e36d432ad2c7c62c66b6b",
            "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
            "paragraph_id": "para-fe7b797d2e62c5a076a6021bdd4b8554",
            "start": 25,
            "end": 41,
            "text": "site-90190535-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "explanation": "Synthetic fixture evidence supports this response.",
      "confidence": null,
      "unsolved_reason": null,
      "ambiguous": false,
      "unanswerable": false,
      "external_knowledge": false,
      "option_evaluations": [
        {
          "option": "option-1c6a448a0527a5cbdf02a980e577b20d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-ea8b036080fc116afcdabe5953f7e7e3",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-1f94ebe560bd7f697bbebf9a99846776",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-e8a4b20838fdf30ab01988e25292ee0e",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ],
      "synthesis": null
    },
    {
      "unit_id": "unit-dbd723969abaaf77674ce52a57d0a020",
      "answer": "option-e8a4b20838fdf30ab01988e25292ee0e",
      "evidence": {
        "anchors": [
          {
            "id": "span-4e7eed19d875090dccab40b19c8cbde6",
            "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
            "paragraph_id": "para-7d6cebb76fbd35fca6df787061451b79",
            "start": 25,
            "end": 41,
            "text": "site-90190535-07"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "explanation": "Synthetic fixture evidence supports this response.",
      "confidence": null,
      "unsolved_reason": null,
      "ambiguous": false,
      "unanswerable": false,
      "external_knowledge": false,
      "option_evaluations": [
        {
          "option": "option-1c6a448a0527a5cbdf02a980e577b20d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-ea8b036080fc116afcdabe5953f7e7e3",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-1f94ebe560bd7f697bbebf9a99846776",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-e8a4b20838fdf30ab01988e25292ee0e",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ],
      "synthesis": null
    },
    {
      "unit_id": "unit-f5c61b11f4840373b6ce5a99ecfa33cb",
      "answer": "option-32ddf04b1068014a387bae67c3f50245",
      "evidence": {
        "anchors": [
          {
            "id": "span-8acc80456c99dc4d35bcc22ee93666f0",
            "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
            "paragraph_id": "para-84bdefd57282a466816a73ca6b68b7d8",
            "start": 25,
            "end": 41,
            "text": "site-90190535-08"
          },
          {
            "id": "span-50aa79e822f94ca269dbc9f36b81b7c8",
            "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
            "paragraph_id": "para-5aa700cc0175e4640984656733fc9775",
            "start": 0,
            "end": 41,
            "text": "The anchors hold markers site-90190535-02"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "explanation": "Synthetic fixture evidence supports this response.",
      "confidence": null,
      "unsolved_reason": null,
      "ambiguous": false,
      "unanswerable": false,
      "external_knowledge": false,
      "option_evaluations": [
        {
          "option": "option-32ddf04b1068014a387bae67c3f50245",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-224a5638e016e448b6841d7f80a28833",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-e3276428e8880ac494626adbc7551a0c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-be582fdb5162a04d0b397ca0f70be2f1",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ],
      "synthesis": {
        "requires_combination": true,
        "contributions": [
          {
            "paragraph": "para-84bdefd57282a466816a73ca6b68b7d8",
            "contribution": "Synthetic contribution from i."
          },
          {
            "paragraph": "para-5aa700cc0175e4640984656733fc9775",
            "contribution": "Synthetic contribution from b."
          }
        ],
        "explanation": "Synthetic fixture combines the specified contributions."
      }
    },
    {
      "unit_id": "unit-7e09386a0a9577b629a80808617f7cfc",
      "answer": "option-324cfd4c3fd4651ffa66d9fc0ec2c333",
      "evidence": {
        "anchors": [
          {
            "id": "span-77019d8f09d911ed9e68193f9aacacd2",
            "passage_id": "passage-a41b4834ae1fb2ad4ed200e5f5c09cb3",
            "paragraph_id": "para-e2b67734564407c12188b0ae8122a464",
            "start": 61,
            "end": 77,
            "text": "site-90190535-09"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "explanation": "Synthetic fixture evidence supports this response.",
      "confidence": null,
      "unsolved_reason": null,
      "ambiguous": false,
      "unanswerable": false,
      "external_knowledge": false,
      "option_evaluations": [
        {
          "option": "option-324cfd4c3fd4651ffa66d9fc0ec2c333",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-9f5fedc1771a8c41447931ee1f13bf76",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-d449fd109a344a1a1ff2c7acfbbc29ec",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-c121b805cb9201e197359fb5a9789c5b",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ],
      "synthesis": null
    }
  ],
  "quality": {
    "cefr_plausible": true,
    "competency_fit": true,
    "distractors_plausible": true,
    "free_of_cross_item_leakage": true,
    "fair_and_accessible": true,
    "topic_and_genre_fit": true,
    "writing_burden_appropriate": true,
    "passages_independent": true
  },
  "findings": [],
  "evidence_provenance": [
    {
      "unit_id": "unit-3996f3bde7c359b58396609ac3557f1d",
      "source": "reviewer_resolved"
    },
    {
      "unit_id": "unit-e304a05db88b36674780eb11e0e1d2fd",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-53d04ce3d0e982fb2cf301b442950c8f",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-9c34b13328c7c3db285c3c7dd92c1cdc",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-d065574a73c1c7c87590793e5bec585c",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-2b2a4da0fdeb4732e1eda7bd15bb65c4",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-c3db5c7c4d99668a6581f07cf74866e8",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-dbd723969abaaf77674ce52a57d0a020",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-f5c61b11f4840373b6ce5a99ecfa33cb",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-7e09386a0a9577b629a80808617f7cfc",
      "source": "reviewer_selected"
    }
  ]
}
```

### 2026-12-28 19:55:57 +0330 · review · question-dependencies

[Event 50](events/000050-20261228-195557+0330-review-question-dependencies.json)

```
{
  "validated_slots": [
    "q-a-1",
    "q-a-2",
    "q-a-3",
    "q-a-4",
    "q-a-5",
    "q-a-6",
    "q-a-7",
    "q-a-8",
    "q-a-9",
    "q-a-10"
  ],
  "relationships": [
    {
      "relationship": "shared_evidence",
      "slots": [
        "q-a-1",
        "q-a-2"
      ]
    },
    {
      "relationship": "shared_evidence",
      "slots": [
        "q-a-1",
        "q-a-10"
      ]
    },
    {
      "relationship": "shared_evidence",
      "slots": [
        "q-a-3",
        "q-a-9"
      ]
    },
    {
      "relationship": "shared_evidence",
      "slots": [
        "q-a-4",
        "q-a-6"
      ]
    }
  ]
}
```

## Rejection reasons

### 2026-12-28 19:55:57 +0330 · review · validation-rejected

[Event 32](events/000032-20261228-195557+0330-review-validation-rejected.json)

```
{
  "defects": [
    {
      "stage": "review",
      "code": "review_evidence",
      "entity": "q-a-1",
      "path": [
        "questions",
        "q-a-1",
        "evidence"
      ],
      "observed": {
        "reason": "The key needs a more precise citation.",
        "affected_ids": [
          "unit-3996f3bde7c359b58396609ac3557f1d"
        ],
        "affected_slots": [
          "q-a-1"
        ],
        "evidence_identifiers": [],
        "relationship": null
      },
      "category": "educational",
      "severity": "major",
      "expected": "Supply exact frozen passages that justify the existing answer.",
      "required_correction": "Supply exact frozen passages that justify the existing answer.",
      "immutable_fields": [
        "passage",
        "paragraph_ids",
        "sentence_ids",
        "group_banks",
        "question_ids",
        "allocation",
        "unaffected_slots"
      ],
      "available_identifiers": [
        "a",
        "b",
        "c",
        "d",
        "e",
        "f",
        "g",
        "h",
        "i",
        "a1",
        "a2",
        "a3",
        "a4",
        "a5",
        "a6",
        "b1",
        "b2",
        "b3",
        "b4",
        "b5",
        "b6",
        "b7",
        "c1",
        "c2",
        "c3",
        "c4",
        "c5",
        "c6",
        "d1",
        "d2",
        "d3",
        "d4",
        "d5",
        "d6",
        "e1",
        "e2",
        "e3",
        "e4",
        "e5",
        "e6",
        "f1",
        "f2",
        "f3",
        "f4",
        "f5",
        "f6",
        "g1",
        "g2",
        "g3",
        "g4",
        "g5",
        "g6",
        "h1",
        "h2",
        "h3",
        "h4",
        "h5",
        "h6",
        "i1",
        "i2",
        "i3",
        "i4",
        "i5",
        "i6"
      ],
      "passage_context": {
        "passage": "passage-a",
        "question_prompt": "What site-90190535 detail appears at number 1?",
        "paragraphs": [],
        "sentence_ids": [],
        "full_passage_in_packet": true
      },
      "recoverability": "refine_question"
    }
  ],
  "retrying_stage": false,
  "recovery": "repair_component"
}
```

## Refinement

### 2026-12-28 19:55:57 +0330 · refine · before-refinement

[Event 36](events/000036-20261228-195557+0330-refine-before-refinement.json)

```
{
  "draft": {
    "passages": [
      {
        "slot": "passage-a",
        "title": "site-90190535",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The anchors hold markers site-90190535-00, site-90190535-01, site-90190535-09. 2702369: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 4893013: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 8737011: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 7975002: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 9936967 1172733 9533172 9053129 8571749 4420287 6253744 8907214 7387879 3761291"
          },
          {
            "ref": "b",
            "text": "The anchors hold markers site-90190535-02. They are sunk. The ropes and the sails are dry, and the oars are ready. 4571412: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 6092647: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 9864099: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 4557582 2637660 5614499 5673816 5991786 2302344 3233252 6715793 3158254 7695931 6117207 5331229 5987186 6625815 4650335 9099052"
          },
          {
            "ref": "c",
            "text": "The anchors hold markers site-90190535-02. 790064: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 9575641: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 3406366: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 1338724: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 9848147 4167564 194971 3907926 6013164 477097 4580303 4713534 1526117 1153038 9645768 4593714"
          },
          {
            "ref": "d",
            "text": "The anchors hold markers site-90190535-03. 1863482: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 1992927: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 9356335: The sandbank shifts south after storms, closing a channel that once reached the estuary. 5328588: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 5510842 8524119 5972401 7218026 4437569 4119624 7462247 1707146"
          },
          {
            "ref": "e",
            "text": "The anchors hold markers site-90190535-04. 277010: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2419173: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 2261960: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 6234963: The sandbank shifts south after storms, closing a channel that once reached the estuary. 9333799 616664 7695741 2337490 5628252 616016 5609367 3396475"
          },
          {
            "ref": "f",
            "text": "The anchors hold markers site-90190535-05. 4421077: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 4890133: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 5704717: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 949574: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 8288256 6416691 9220912 17334 1538691 9753836 2631024 602307 7944879 7869331"
          },
          {
            "ref": "g",
            "text": "The anchors hold markers site-90190535-06. 1987107: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 581395: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 5803561: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 1477252: The sandbank shifts south after storms, closing a channel that once reached the estuary. 7042828 3669808 610418 118391 4418260 7196037 3322587 2504340 4864119 5989635"
          },
          {
            "ref": "h",
            "text": "The anchors hold markers site-90190535-07. 2760478: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2397115: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4241826: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 6614150: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 1120997 2267741 2423710 8520104 2650080 7345694 4700469"
          },
          {
            "ref": "i",
            "text": "The anchors hold markers site-90190535-08. 4712589: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 5126924: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 674037: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 9478913: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 9758985 8892176 2484495 9530835 9728881 1114077 6363509 626107 1649840 7453138 2512611 7358145 8274883"
          }
        ],
        "groups": [
          {
            "ref": "g-d",
            "instructions": "Complete the task.",
            "headers": "[redacted]",
            "reuse": false,
            "options": [
              {
                "ref": "a",
                "text": "Option a"
              },
              {
                "ref": "b",
                "text": "Option b"
              },
              {
                "ref": "c",
                "text": "Option c"
              },
              {
                "ref": "d",
                "text": "Option d"
              }
            ]
          },
          {
            "ref": "g-e",
            "instructions": "Complete the task.",
            "headers": "[redacted]",
            "reuse": true,
            "options": [
              {
                "ref": "a",
                "text": "Option a"
              },
              {
                "ref": "b",
                "text": "Option b"
              },
              {
                "ref": "c",
                "text": "Option c"
              },
              {
                "ref": "d",
                "text": "Option d"
              }
            ]
          }
        ]
      }
    ],
    "questions": [
      {
        "slot": "q-a-1",
        "prompt": "What site-90190535 detail appears at number 1?",
        "justification": "Fixture",
        "family": "SHORT_ANSWER",
        "answer": [
          "site-90190535-00"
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
              "text": "site-90190535-00"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-2",
        "prompt": "What site-90190535 detail appears at number 2?",
        "justification": "Fixture",
        "family": "SHORT_ANSWER",
        "answer": [
          "site-90190535-01"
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
              "text": "site-90190535-01"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-3",
        "prompt": "What site-90190535 detail appears at number 3?",
        "justification": "Fixture",
        "family": "REFERENCE_IDENTIFICATION",
        "options": [
          {
            "ref": "a",
            "text": "The anchors"
          },
          {
            "ref": "b",
            "text": "The ropes"
          },
          {
            "ref": "c",
            "text": "the sails"
          },
          {
            "ref": "d",
            "text": "the oars"
          }
        ],
        "answer": "a",
        "expression": {
          "paragraph": "b",
          "text": "They"
        },
        "referent": {
          "paragraph": "b",
          "text": "The anchors"
        },
        "additional_anchors": []
      },
      {
        "slot": "q-a-4",
        "prompt": "What site-90190535 detail appears at number 4?",
        "justification": "Fixture",
        "family": "MULTIPLE_CHOICE",
        "options": [
          {
            "ref": "a",
            "text": "Option a"
          },
          {
            "ref": "b",
            "text": "Option b"
          },
          {
            "ref": "c",
            "text": "Option c"
          },
          {
            "ref": "d",
            "text": "Option d"
          }
        ],
        "answer": "a",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "d",
              "text": "site-90190535-03"
            },
            {
              "paragraph": "f",
              "text": "The anchors hold markers site-90190535-05"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-5",
        "prompt": "What site-90190535 detail appears at number 5?",
        "justification": "Fixture",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "group": "g-d",
        "answer": "a",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "e",
              "text": "site-90190535-04"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-6",
        "prompt": "What site-90190535 detail appears at number 6?",
        "justification": "Fixture",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "group": "g-d",
        "answer": "b",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "f",
              "text": "site-90190535-05"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-7",
        "prompt": "What site-90190535 detail appears at number 7?",
        "justification": "Fixture",
        "family": "MATCHING_FEATURES",
        "group": "g-e",
        "answer": "c",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "g",
              "text": "site-90190535-06"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-8",
        "prompt": "What site-90190535 detail appears at number 8?",
        "justification": "Fixture",
        "family": "MATCHING_FEATURES",
        "group": "g-e",
        "answer": "d",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "h",
              "text": "site-90190535-07"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-9",
        "prompt": "What site-90190535 detail appears at number 9?",
        "justification": "Fixture",
        "family": "MULTIPLE_CHOICE",
        "options": [
          {
            "ref": "a",
            "text": "Option a"
          },
          {
            "ref": "b",
            "text": "Option b"
          },
          {
            "ref": "c",
            "text": "Option c"
          },
          {
            "ref": "d",
            "text": "Option d"
          }
        ],
        "answer": "a",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "i",
              "text": "site-90190535-08"
            },
            {
              "paragraph": "b",
              "text": "The anchors hold markers site-90190535-02"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-10",
        "prompt": "What site-90190535 detail appears at number 10?",
        "justification": "Fixture",
        "family": "VOCABULARY_IN_CONTEXT",
        "options": [
          {
            "ref": "a",
            "text": "Option a"
          },
          {
            "ref": "b",
            "text": "Option b"
          },
          {
            "ref": "c",
            "text": "Option c"
          },
          {
            "ref": "d",
            "text": "Option d"
          }
        ],
        "answer": "a",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "a",
              "text": "site-90190535-09"
            }
          ],
          "sentence_ids": []
        }
      }
    ],
    "rationale": "Offline fixture"
  },
  "scope": [
    "q-a-1"
  ],
  "defects": [
    {
      "stage": "review",
      "code": "review_evidence",
      "entity": "q-a-1",
      "path": [
        "questions",
        "q-a-1",
        "evidence"
      ],
      "observed": {
        "reason": "The key needs a more precise citation.",
        "affected_ids": [
          "unit-3996f3bde7c359b58396609ac3557f1d"
        ],
        "affected_slots": [
          "q-a-1"
        ],
        "evidence_identifiers": [],
        "relationship": null
      },
      "category": "educational",
      "severity": "major",
      "expected": "Supply exact frozen passages that justify the existing answer.",
      "required_correction": "Supply exact frozen passages that justify the existing answer.",
      "immutable_fields": [
        "passage",
        "paragraph_ids",
        "sentence_ids",
        "group_banks",
        "question_ids",
        "allocation",
        "unaffected_slots",
        "passage_version",
        "competency",
        "difficulty",
        "unaffected_keys",
        "unaffected_evidence"
      ],
      "available_identifiers": [
        "a",
        "b",
        "c",
        "d",
        "e",
        "f",
        "g",
        "h",
        "i",
        "a1",
        "a2",
        "a3",
        "a4",
        "a5",
        "a6",
        "b1",
        "b2",
        "b3",
        "b4",
        "b5",
        "b6",
        "b7",
        "c1",
        "c2",
        "c3",
        "c4",
        "c5",
        "c6",
        "d1",
        "d2",
        "d3",
        "d4",
        "d5",
        "d6",
        "e1",
        "e2",
        "e3",
        "e4",
        "e5",
        "e6",
        "f1",
        "f2",
        "f3",
        "f4",
        "f5",
        "f6",
        "g1",
        "g2",
        "g3",
        "g4",
        "g5",
        "g6",
        "h1",
        "h2",
        "h3",
        "h4",
        "h5",
        "h6",
        "i1",
        "i2",
        "i3",
        "i4",
        "i5",
        "i6"
      ],
      "passage_context": {
        "passage": "passage-a",
        "question_prompt": "What site-90190535 detail appears at number 1?",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The anchors hold markers site-90190535-00, site-90190535-01, site-90190535-09. 2702369: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 4893013: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 8737011: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 7975002: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 9936967 1172733 9533172 9053129 8571749 4420287 6253744 8907214 7387879 3761291"
          }
        ],
        "sentence_ids": [
          "a1",
          "a2",
          "a3",
          "a4",
          "a5",
          "a6"
        ],
        "full_passage_in_packet": true
      },
      "recoverability": "refine_question",
      "question_id": "unit-3996f3bde7c359b58396609ac3557f1d",
      "slot_id": "q-a-1",
      "family": "SHORT_ANSWER",
      "competency": "R02",
      "difficulty": "A1",
      "defective_field": [
        "evidence"
      ],
      "reviewer_explanation": "The key needs a more precise citation.",
      "supporting_evidence": {
        "author": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "a",
              "text": "site-90190535-00"
            }
          ],
          "sentence_ids": []
        },
        "independent": []
      },
      "repair_action": "correct_evidence",
      "editable_fields": [
        [
          "evidence"
        ]
      ],
      "repair_scope": [
        "q-a-1"
      ]
    }
  ],
  "frozen_passage_fingerprint": "ba7dd2ac6a4a70eb8a26e2adf055beb0e4f0cc0bff6470ae915817fb02f3d134"
}
```

### 2026-12-28 19:55:57 +0330 · refine · operation-started

[Event 37](events/000037-20261228-195557+0330-refine-operation-started.json)

```
{
  "module_id": "93c57555-f93b-458b-a4be-ed6d7d3602a4",
  "operation": "refine",
  "request": {
    "_candidate_id": "93c57555-f93b-458b-a4be-ed6d7d3602a4",
    "slots": [
      {
        "slot": "passage-a",
        "band": "C1",
        "genre": "analytical_essay",
        "topic": "public communication",
        "purpose": "information_and_argument",
        "words": {
          "min": 600,
          "max": 750,
          "target": 675
        },
        "questions": [
          {
            "slot": "q-a-1",
            "family": "SHORT_ANSWER",
            "competency": "R02",
            "difficulty": "A1",
            "max_words": 4
          }
        ],
        "word_budget": [
          67,
          83
        ],
        "groups": [],
        "paragraphs": {
          "min": 7,
          "max": 9
        },
        "complexity": "Open with short everyday sentences and two prominent concrete facts. Develop increasingly nuanced claims, qualifications and perspectives so the text also supports the C1 and C2 question slots."
      }
    ],
    "skill_version": "2.6.0",
    "previous_content": [],
    "defects": [
      {
        "stage": "review",
        "code": "review_evidence",
        "entity": "q-a-1",
        "path": [
          "questions",
          "q-a-1",
          "evidence"
        ],
        "observed": {
          "reason": "The key needs a more precise citation.",
          "affected_ids": [
            "unit-3996f3bde7c359b58396609ac3557f1d"
          ],
          "affected_slots": [
            "q-a-1"
          ],
          "evidence_identifiers": [],
          "relationship": null
        },
        "category": "educational",
        "severity": "major",
        "expected": "Supply exact frozen passages that justify the existing answer.",
        "required_correction": "Supply exact frozen passages that justify the existing answer.",
        "immutable_fields": [
          "passage",
          "paragraph_ids",
          "sentence_ids",
          "group_banks",
          "question_ids",
          "allocation",
          "unaffected_slots",
          "passage_version",
          "competency",
          "difficulty",
          "unaffected_keys",
          "unaffected_evidence"
        ],
        "available_identifiers": [
          "a",
          "b",
          "c",
          "d",
          "e",
          "f",
          "g",
          "h",
          "i",
          "a1",
          "a2",
          "a3",
          "a4",
          "a5",
          "a6",
          "b1",
          "b2",
          "b3",
          "b4",
          "b5",
          "b6",
          "b7",
          "c1",
          "c2",
          "c3",
          "c4",
          "c5",
          "c6",
          "d1",
          "d2",
          "d3",
          "d4",
          "d5",
          "d6",
          "e1",
          "e2",
          "e3",
          "e4",
          "e5",
          "e6",
          "f1",
          "f2",
          "f3",
          "f4",
          "f5",
          "f6",
          "g1",
          "g2",
          "g3",
          "g4",
          "g5",
          "g6",
          "h1",
          "h2",
          "h3",
          "h4",
          "h5",
          "h6",
          "i1",
          "i2",
          "i3",
          "i4",
          "i5",
          "i6"
        ],
        "passage_context": {
          "passage": "passage-a",
          "question_prompt": "What site-90190535 detail appears at number 1?",
          "paragraphs": [
            {
              "ref": "a",
              "text": "The anchors hold markers site-90190535-00, site-90190535-01, site-90190535-09. 2702369: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 4893013: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 8737011: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 7975002: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 9936967 1172733 9533172 9053129 8571749 4420287 6253744 8907214 7387879 3761291"
            }
          ],
          "sentence_ids": [
            "a1",
            "a2",
            "a3",
            "a4",
            "a5",
            "a6"
          ],
          "full_passage_in_packet": true
        },
        "recoverability": "refine_question",
        "question_id": "unit-3996f3bde7c359b58396609ac3557f1d",
        "slot_id": "q-a-1",
        "family": "SHORT_ANSWER",
        "competency": "R02",
        "difficulty": "A1",
        "defective_field": [
          "evidence"
        ],
        "reviewer_explanation": "The key needs a more precise citation.",
        "supporting_evidence": {
          "author": {
            "kind": "text",
            "anchors": [
              {
                "paragraph": "a",
                "text": "site-90190535-00"
              }
            ],
            "sentence_ids": []
          },
          "independent": []
        },
        "repair_action": "correct_evidence",
        "editable_fields": [
          [
            "evidence"
          ]
        ],
        "repair_scope": [
          "q-a-1"
        ]
      }
    ],
    "previous_draft": {
      "passages": [
        {
          "slot": "passage-a",
          "title": "site-90190535",
          "paragraphs": [
            {
              "ref": "a",
              "text": "The anchors hold markers site-90190535-00, site-90190535-01, site-90190535-09. 2702369: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 4893013: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 8737011: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 7975002: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 9936967 1172733 9533172 9053129 8571749 4420287 6253744 8907214 7387879 3761291"
            },
            {
              "ref": "b",
              "text": "The anchors hold markers site-90190535-02. They are sunk. The ropes and the sails are dry, and the oars are ready. 4571412: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 6092647: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 9864099: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 4557582 2637660 5614499 5673816 5991786 2302344 3233252 6715793 3158254 7695931 6117207 5331229 5987186 6625815 4650335 9099052"
            },
            {
              "ref": "c",
              "text": "The anchors hold markers site-90190535-02. 790064: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 9575641: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 3406366: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 1338724: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 9848147 4167564 194971 3907926 6013164 477097 4580303 4713534 1526117 1153038 9645768 4593714"
            },
            {
              "ref": "d",
              "text": "The anchors hold markers site-90190535-03. 1863482: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 1992927: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 9356335: The sandbank shifts south after storms, closing a channel that once reached the estuary. 5328588: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 5510842 8524119 5972401 7218026 4437569 4119624 7462247 1707146"
            },
            {
              "ref": "e",
              "text": "The anchors hold markers site-90190535-04. 277010: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2419173: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 2261960: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 6234963: The sandbank shifts south after storms, closing a channel that once reached the estuary. 9333799 616664 7695741 2337490 5628252 616016 5609367 3396475"
            },
            {
              "ref": "f",
              "text": "The anchors hold markers site-90190535-05. 4421077: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 4890133: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 5704717: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 949574: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 8288256 6416691 9220912 17334 1538691 9753836 2631024 602307 7944879 7869331"
            },
            {
              "ref": "g",
              "text": "The anchors hold markers site-90190535-06. 1987107: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 581395: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 5803561: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 1477252: The sandbank shifts south after storms, closing a channel that once reached the estuary. 7042828 3669808 610418 118391 4418260 7196037 3322587 2504340 4864119 5989635"
            },
            {
              "ref": "h",
              "text": "The anchors hold markers site-90190535-07. 2760478: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2397115: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4241826: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 6614150: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 1120997 2267741 2423710 8520104 2650080 7345694 4700469"
            },
            {
              "ref": "i",
              "text": "The anchors hold markers site-90190535-08. 4712589: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 5126924: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 674037: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 9478913: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 9758985 8892176 2484495 9530835 9728881 1114077 6363509 626107 1649840 7453138 2512611 7358145 8274883"
            }
          ],
          "groups": []
        }
      ],
      "questions": [
        {
          "slot": "q-a-1",
          "prompt": "What site-90190535 detail appears at number 1?",
          "justification": "Fixture",
          "family": "SHORT_ANSWER",
          "answer": [
            "site-90190535-00"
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
                "text": "site-90190535-00"
              }
            ],
            "sentence_ids": []
          }
        }
      ]
    },
    "repair_scope": [
      "q-a-1"
    ],
    "question_dependencies": [],
    "slot_feasibility": [
      {
        "slot": "q-a-1",
        "feasible": true,
        "evidence_sentence_ids": [
          "a1"
        ],
        "rationale": "Synthetic fixture has evidence for the assigned operation.",
        "repair": null
      }
    ],
    "approved_references": [],
    "sentences": [
      {
        "ref": "a",
        "text": "[a1] The anchors hold markers site-90190535-00, site-90190535-01, site-90190535-09. [a2] 2702369: Buoys remain useful after sunset because reflective panels catch a flashlight beam. [a3] 4893013: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [a4] 8737011: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [a5] 7975002: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [a6] 9936967 1172733 9533172 9053129 8571749 4420287 6253744 8907214 7387879 3761291"
      },
      {
        "ref": "b",
        "text": "[b1] The anchors hold markers site-90190535-02. [b2] They are sunk. [b3] The ropes and the sails are dry, and the oars are ready. [b4] 4571412: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [b5] 6092647: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [b6] 9864099: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [b7] 4557582 2637660 5614499 5673816 5991786 2302344 3233252 6715793 3158254 7695931 6117207 5331229 5987186 6625815 4650335 9099052"
      },
      {
        "ref": "c",
        "text": "[c1] The anchors hold markers site-90190535-02. [c2] 790064: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. [c3] 9575641: Buoys remain useful after sunset because reflective panels catch a flashlight beam. [c4] 3406366: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. [c5] 1338724: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [c6] 9848147 4167564 194971 3907926 6013164 477097 4580303 4713534 1526117 1153038 9645768 4593714"
      },
      {
        "ref": "d",
        "text": "[d1] The anchors hold markers site-90190535-03. [d2] 1863482: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. [d3] 1992927: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. [d4] 9356335: The sandbank shifts south after storms, closing a channel that once reached the estuary. [d5] 5328588: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [d6] 5510842 8524119 5972401 7218026 4437569 4119624 7462247 1707146"
      },
      {
        "ref": "e",
        "text": "[e1] The anchors hold markers site-90190535-04. [e2] 277010: The sandbank shifts south after storms, closing a channel that once reached the estuary. [e3] 2419173: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. [e4] 2261960: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. [e5] 6234963: The sandbank shifts south after storms, closing a channel that once reached the estuary. [e6] 9333799 616664 7695741 2337490 5628252 616016 5609367 3396475"
      },
      {
        "ref": "f",
        "text": "[f1] The anchors hold markers site-90190535-05. [f2] 4421077: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. [f3] 4890133: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [f4] 5704717: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [f5] 949574: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [f6] 8288256 6416691 9220912 17334 1538691 9753836 2631024 602307 7944879 7869331"
      },
      {
        "ref": "g",
        "text": "[g1] The anchors hold markers site-90190535-06. [g2] 1987107: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [g3] 581395: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. [g4] 5803561: Buoys remain useful after sunset because reflective panels catch a flashlight beam. [g5] 1477252: The sandbank shifts south after storms, closing a channel that once reached the estuary. [g6] 7042828 3669808 610418 118391 4418260 7196037 3322587 2504340 4864119 5989635"
      },
      {
        "ref": "h",
        "text": "[h1] The anchors hold markers site-90190535-07. [h2] 2760478: The sandbank shifts south after storms, closing a channel that once reached the estuary. [h3] 2397115: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. [h4] 4241826: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. [h5] 6614150: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. [h6] 1120997 2267741 2423710 8520104 2650080 7345694 4700469"
      },
      {
        "ref": "i",
        "text": "[i1] The anchors hold markers site-90190535-08. [i2] 4712589: Buoys remain useful after sunset because reflective panels catch a flashlight beam. [i3] 5126924: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [i4] 674037: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. [i5] 9478913: Buoys remain useful after sunset because reflective panels catch a flashlight beam. [i6] 9758985 8892176 2484495 9530835 9728881 1114077 6363509 626107 1649840 7453138 2512611 7358145 8274883"
      }
    ],
    "passage_version": "8658975c71aca3e285c1d282bc7832ccefb798da2f0453198987dc2de2d5dca0",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 78,
        "text": "The anchors hold markers site-90190535-00, site-90190535-01, site-90190535-09."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 79,
        "end": 171,
        "text": "2702369: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 172,
        "end": 266,
        "text": "4893013: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 267,
        "end": 367,
        "text": "8737011: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 368,
        "end": 462,
        "text": "7975002: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "a6",
        "paragraph": "a",
        "start": 463,
        "end": 542,
        "text": "9936967 1172733 9533172 9053129 8571749 4420287 6253744 8907214 7387879 3761291"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-90190535-02."
      },
      {
        "id": "b2",
        "paragraph": "b",
        "start": 43,
        "end": 57,
        "text": "They are sunk."
      },
      {
        "id": "b3",
        "paragraph": "b",
        "start": 58,
        "end": 114,
        "text": "The ropes and the sails are dry, and the oars are ready."
      },
      {
        "id": "b4",
        "paragraph": "b",
        "start": 115,
        "end": 215,
        "text": "4571412: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 216,
        "end": 316,
        "text": "6092647: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 317,
        "end": 417,
        "text": "9864099: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 418,
        "end": 545,
        "text": "4557582 2637660 5614499 5673816 5991786 2302344 3233252 6715793 3158254 7695931 6117207 5331229 5987186 6625815 4650335 9099052"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-90190535-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 43,
        "end": 142,
        "text": "790064: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 143,
        "end": 235,
        "text": "9575641: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 236,
        "end": 336,
        "text": "3406366: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 337,
        "end": 437,
        "text": "1338724: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 438,
        "end": 531,
        "text": "9848147 4167564 194971 3907926 6013164 477097 4580303 4713534 1526117 1153038 9645768 4593714"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-90190535-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 43,
        "end": 143,
        "text": "1863482: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 144,
        "end": 244,
        "text": "1992927: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 245,
        "end": 342,
        "text": "9356335: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 343,
        "end": 436,
        "text": "5328588: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "d6",
        "paragraph": "d",
        "start": 437,
        "end": 500,
        "text": "5510842 8524119 5972401 7218026 4437569 4119624 7462247 1707146"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-90190535-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 43,
        "end": 139,
        "text": "277010: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 140,
        "end": 238,
        "text": "2419173: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 239,
        "end": 339,
        "text": "2261960: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 340,
        "end": 437,
        "text": "6234963: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "e6",
        "paragraph": "e",
        "start": 438,
        "end": 499,
        "text": "9333799 616664 7695741 2337490 5628252 616016 5609367 3396475"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-90190535-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 43,
        "end": 141,
        "text": "4421077: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 142,
        "end": 235,
        "text": "4890133: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 236,
        "end": 336,
        "text": "5704717: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 337,
        "end": 430,
        "text": "949574: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "f6",
        "paragraph": "f",
        "start": 431,
        "end": 507,
        "text": "8288256 6416691 9220912 17334 1538691 9753836 2631024 602307 7944879 7869331"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-90190535-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 43,
        "end": 137,
        "text": "1987107: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 138,
        "end": 237,
        "text": "581395: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 238,
        "end": 330,
        "text": "5803561: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 331,
        "end": 428,
        "text": "1477252: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "start": 429,
        "end": 506,
        "text": "7042828 3669808 610418 118391 4418260 7196037 3322587 2504340 4864119 5989635"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-90190535-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 43,
        "end": 140,
        "text": "2760478: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 141,
        "end": 241,
        "text": "2397115: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 242,
        "end": 342,
        "text": "4241826: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 343,
        "end": 443,
        "text": "6614150: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "start": 444,
        "end": 499,
        "text": "1120997 2267741 2423710 8520104 2650080 7345694 4700469"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-90190535-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 43,
        "end": 135,
        "text": "4712589: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 136,
        "end": 229,
        "text": "5126924: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 230,
        "end": 329,
        "text": "674037: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 330,
        "end": 422,
        "text": "9478913: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "start": 423,
        "end": 525,
        "text": "9758985 8892176 2484495 9530835 9728881 1114077 6363509 626107 1649840 7453138 2512611 7358145 8274883"
      }
    ],
    "fixed_visible_text": [
      "What site-90190535 detail appears at number 2?",
      "What site-90190535 detail appears at number 3?",
      "What site-90190535 detail appears at number 4?",
      "What site-90190535 detail appears at number 5?",
      "What site-90190535 detail appears at number 6?",
      "What site-90190535 detail appears at number 7?",
      "What site-90190535 detail appears at number 8?",
      "What site-90190535 detail appears at number 9?",
      "What site-90190535 detail appears at number 10?",
      "The anchors",
      "The ropes",
      "the sails",
      "the oars",
      "Option a",
      "Option b",
      "Option c",
      "Option d",
      "Complete the task."
    ]
  }
}
```

### 2026-12-28 19:55:57 +0330 · refine · decoded-response

[Event 38](events/000038-20261228-195557+0330-refine-decoded-response.json)

```
{
  "questions": {
    "q-a-1": {
      "slot": "q-a-1",
      "prompt": "What site-90190535 detail appears at number 1?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-90190535-00"
      ],
      "normalization": {
        "ignore_case": true,
        "surrounding_punctuation": ""
      },
      "evidence": {
        "kind": "text",
        "anchors": [],
        "sentence_ids": [
          "a1"
        ]
      }
    }
  }
}
```

### 2026-12-28 19:55:57 +0330 · refine · validated-response

[Event 39](events/000039-20261228-195557+0330-refine-validated-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "site-90190535",
      "paragraphs": [
        {
          "ref": "a",
          "text": "The anchors hold markers site-90190535-00, site-90190535-01, site-90190535-09. 2702369: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 4893013: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 8737011: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 7975002: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 9936967 1172733 9533172 9053129 8571749 4420287 6253744 8907214 7387879 3761291"
        },
        {
          "ref": "b",
          "text": "The anchors hold markers site-90190535-02. They are sunk. The ropes and the sails are dry, and the oars are ready. 4571412: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 6092647: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 9864099: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 4557582 2637660 5614499 5673816 5991786 2302344 3233252 6715793 3158254 7695931 6117207 5331229 5987186 6625815 4650335 9099052"
        },
        {
          "ref": "c",
          "text": "The anchors hold markers site-90190535-02. 790064: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 9575641: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 3406366: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 1338724: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 9848147 4167564 194971 3907926 6013164 477097 4580303 4713534 1526117 1153038 9645768 4593714"
        },
        {
          "ref": "d",
          "text": "The anchors hold markers site-90190535-03. 1863482: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 1992927: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 9356335: The sandbank shifts south after storms, closing a channel that once reached the estuary. 5328588: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 5510842 8524119 5972401 7218026 4437569 4119624 7462247 1707146"
        },
        {
          "ref": "e",
          "text": "The anchors hold markers site-90190535-04. 277010: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2419173: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 2261960: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 6234963: The sandbank shifts south after storms, closing a channel that once reached the estuary. 9333799 616664 7695741 2337490 5628252 616016 5609367 3396475"
        },
        {
          "ref": "f",
          "text": "The anchors hold markers site-90190535-05. 4421077: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 4890133: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 5704717: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 949574: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 8288256 6416691 9220912 17334 1538691 9753836 2631024 602307 7944879 7869331"
        },
        {
          "ref": "g",
          "text": "The anchors hold markers site-90190535-06. 1987107: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 581395: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 5803561: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 1477252: The sandbank shifts south after storms, closing a channel that once reached the estuary. 7042828 3669808 610418 118391 4418260 7196037 3322587 2504340 4864119 5989635"
        },
        {
          "ref": "h",
          "text": "The anchors hold markers site-90190535-07. 2760478: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2397115: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4241826: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 6614150: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 1120997 2267741 2423710 8520104 2650080 7345694 4700469"
        },
        {
          "ref": "i",
          "text": "The anchors hold markers site-90190535-08. 4712589: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 5126924: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 674037: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 9478913: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 9758985 8892176 2484495 9530835 9728881 1114077 6363509 626107 1649840 7453138 2512611 7358145 8274883"
        }
      ],
      "groups": [
        {
          "ref": "g-d",
          "instructions": "Complete the task.",
          "headers": "[redacted]",
          "reuse": false,
          "options": [
            {
              "ref": "a",
              "text": "Option a"
            },
            {
              "ref": "b",
              "text": "Option b"
            },
            {
              "ref": "c",
              "text": "Option c"
            },
            {
              "ref": "d",
              "text": "Option d"
            }
          ]
        },
        {
          "ref": "g-e",
          "instructions": "Complete the task.",
          "headers": "[redacted]",
          "reuse": true,
          "options": [
            {
              "ref": "a",
              "text": "Option a"
            },
            {
              "ref": "b",
              "text": "Option b"
            },
            {
              "ref": "c",
              "text": "Option c"
            },
            {
              "ref": "d",
              "text": "Option d"
            }
          ]
        }
      ]
    }
  ],
  "questions": [
    {
      "slot": "q-a-1",
      "prompt": "What site-90190535 detail appears at number 1?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-90190535-00"
      ],
      "normalization": {
        "ignore_case": true,
        "surrounding_punctuation": ""
      },
      "evidence": {
        "kind": "text",
        "anchors": [],
        "sentence_ids": [
          "a1"
        ]
      }
    },
    {
      "slot": "q-a-2",
      "prompt": "What site-90190535 detail appears at number 2?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-90190535-01"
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
            "text": "site-90190535-01"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-3",
      "prompt": "What site-90190535 detail appears at number 3?",
      "justification": "Fixture",
      "family": "REFERENCE_IDENTIFICATION",
      "options": [
        {
          "ref": "a",
          "text": "The anchors"
        },
        {
          "ref": "b",
          "text": "The ropes"
        },
        {
          "ref": "c",
          "text": "the sails"
        },
        {
          "ref": "d",
          "text": "the oars"
        }
      ],
      "answer": "a",
      "expression": {
        "paragraph": "b",
        "text": "They"
      },
      "referent": {
        "paragraph": "b",
        "text": "The anchors"
      },
      "additional_anchors": []
    },
    {
      "slot": "q-a-4",
      "prompt": "What site-90190535 detail appears at number 4?",
      "justification": "Fixture",
      "family": "MULTIPLE_CHOICE",
      "options": [
        {
          "ref": "a",
          "text": "Option a"
        },
        {
          "ref": "b",
          "text": "Option b"
        },
        {
          "ref": "c",
          "text": "Option c"
        },
        {
          "ref": "d",
          "text": "Option d"
        }
      ],
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "d",
            "text": "site-90190535-03"
          },
          {
            "paragraph": "f",
            "text": "The anchors hold markers site-90190535-05"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-5",
      "prompt": "What site-90190535 detail appears at number 5?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-d",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "e",
            "text": "site-90190535-04"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-6",
      "prompt": "What site-90190535 detail appears at number 6?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-d",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "site-90190535-05"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-7",
      "prompt": "What site-90190535 detail appears at number 7?",
      "justification": "Fixture",
      "family": "MATCHING_FEATURES",
      "group": "g-e",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-90190535-06"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-8",
      "prompt": "What site-90190535 detail appears at number 8?",
      "justification": "Fixture",
      "family": "MATCHING_FEATURES",
      "group": "g-e",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-90190535-07"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-9",
      "prompt": "What site-90190535 detail appears at number 9?",
      "justification": "Fixture",
      "family": "MULTIPLE_CHOICE",
      "options": [
        {
          "ref": "a",
          "text": "Option a"
        },
        {
          "ref": "b",
          "text": "Option b"
        },
        {
          "ref": "c",
          "text": "Option c"
        },
        {
          "ref": "d",
          "text": "Option d"
        }
      ],
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "i",
            "text": "site-90190535-08"
          },
          {
            "paragraph": "b",
            "text": "The anchors hold markers site-90190535-02"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-10",
      "prompt": "What site-90190535 detail appears at number 10?",
      "justification": "Fixture",
      "family": "VOCABULARY_IN_CONTEXT",
      "options": [
        {
          "ref": "a",
          "text": "Option a"
        },
        {
          "ref": "b",
          "text": "Option b"
        },
        {
          "ref": "c",
          "text": "Option c"
        },
        {
          "ref": "d",
          "text": "Option d"
        }
      ],
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-90190535-09"
          }
        ],
        "sentence_ids": []
      }
    }
  ],
  "rationale": "Offline fixture"
}
```

### 2026-12-28 19:55:57 +0330 · refine · refinement-validated

[Event 42](events/000042-20261228-195557+0330-refine-refinement-validated.json)

```
{
  "scope": [
    "q-a-1"
  ],
  "changes": [
    {
      "slot": "q-a-1",
      "before": {
        "slot": "q-a-1",
        "prompt": "What site-90190535 detail appears at number 1?",
        "justification": "Fixture",
        "family": "SHORT_ANSWER",
        "answer": [
          "site-90190535-00"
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
              "text": "site-90190535-00"
            }
          ],
          "sentence_ids": []
        }
      },
      "after": {
        "slot": "q-a-1",
        "prompt": "What site-90190535 detail appears at number 1?",
        "justification": "Fixture",
        "family": "SHORT_ANSWER",
        "answer": [
          "site-90190535-00"
        ],
        "normalization": {
          "ignore_case": true,
          "surrounding_punctuation": ""
        },
        "evidence": {
          "kind": "text",
          "anchors": [],
          "sentence_ids": [
            "a1"
          ]
        }
      }
    }
  ],
  "unchanged_slots": [
    "q-a-10",
    "q-a-2",
    "q-a-3",
    "q-a-4",
    "q-a-5",
    "q-a-6",
    "q-a-7",
    "q-a-8",
    "q-a-9"
  ],
  "frozen_passage_fingerprint": "babb2f0f8e80c17b19720395c1a9014ea9f18977ce41c469a9228a8d83792b3d",
  "requires_fresh_review": true
}
```

### 2026-12-28 19:55:57 +0330 · refine · fresh-review-decision

[Event 51](events/000051-20261228-195557+0330-refine-fresh-review-decision.json)

```
{
  "original_defects_resolved": true,
  "remaining_original_defects": [],
  "new_blocking_defects": []
}
```

## Final result

```
{
  "status": "approved",
  "completed": "2026-12-28 19:55:58 +0330",
  "last_completed_stage": "approval",
  "final_rejection_reason": "Not available",
  "retry_number": 0,
  "recovery_count": 0,
  "inference_operations_started": 7,
  "reason": null,
  "chain_operations": 7,
  "elapsed_ms": 2158,
  "usage": {
    "operations": 7,
    "requests_attempted": 0,
    "responses_received": 0,
    "validation_failures": 0,
    "total_tokens": {
      "sum": 70,
      "observations": 7
    }
  },
  "stages": {
    "refine_draft": "passed",
    "reference_resolution": "passed",
    "assembly": "passed",
    "canonical_schema": "passed",
    "educational_validation": "passed",
    "refinement": "validated",
    "review_draft": "passed",
    "review_assembly": "passed",
    "review": "passed",
    "duplicate_check": "passed",
    "bank_acceptance": "passed"
  },
  "reported_cost": "Not available"
}
```
