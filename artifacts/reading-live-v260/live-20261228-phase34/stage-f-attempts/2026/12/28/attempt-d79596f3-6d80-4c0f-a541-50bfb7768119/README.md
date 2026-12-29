# Reading attempt

## Attempt overview

Created 2026-12-28 19:56:01 +0330 (Asia/Tehran). Noted status: approved.

```
{
  "logging_schema_version": 1,
  "attempt_id": "d79596f3-6d80-4c0f-a541-50bfb7768119",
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

### 2026-12-28 19:56:02 +0330 · configuration · allocation-resolved

[Event 2](events/000002-20261228-195602+0330-configuration-allocation-resolved.json)

```
{
  "module_id": "bbb76c32-f8e4-49b6-933e-03634902ed6a",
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
    "deadline_at": "2026-12-28T16:41:02.283981+00:00"
  }
}
```

### 2026-12-28 19:56:03 +0330 · configuration · allocation-resolved

[Event 35](events/000035-20261228-195603+0330-configuration-allocation-resolved.json)

```
{
  "module_id": "0a906245-ecb2-407f-a705-12f045cd0675",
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
    "deadline_at": "2026-12-28T16:41:02.283981+00:00"
  }
}
```

## Passage generation

### 2026-12-28 19:56:02 +0330 · passage · operation-started

[Event 4](events/000004-20261228-195602+0330-passage-operation-started.json)

```
{
  "module_id": "bbb76c32-f8e4-49b6-933e-03634902ed6a",
  "operation": "generate",
  "request": {
    "_candidate_id": "bbb76c32-f8e4-49b6-933e-03634902ed6a",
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

### 2026-12-28 19:56:02 +0330 · passage · decoded-response

[Event 5](events/000005-20261228-195602+0330-passage-decoded-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "site-37715495",
      "paragraphs": [
        {
          "ref": "a",
          "text": "The anchors hold markers site-37715495-00, site-37715495-01, site-37715495-09. 742356: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 3908949: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 5390372: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 466812: The sandbank shifts south after storms, closing a channel that once reached the estuary. 7507401 3732158 4439975 3541017 9318729 7319463"
        },
        {
          "ref": "b",
          "text": "The anchors hold markers site-37715495-02. They are sunk. The ropes and the sails are dry, and the oars are ready. 7974587: The sandbank shifts south after storms, closing a channel that once reached the estuary. 5715188: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 9243817: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 924916 1772224 1661333 8483150 1162387 383785 3921410 3951371 9134311 8390317 7480097 3536652"
        },
        {
          "ref": "c",
          "text": "The anchors hold markers site-37715495-02. 7124888: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 7404028: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 161914: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 7458186: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 385183 4638162 179787 4566391 1215070 4172 1183949 1856224 1855199 733629 654361 9111996 8994465"
        },
        {
          "ref": "d",
          "text": "The anchors hold markers site-37715495-03. 3709771: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 4773714: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 1412033: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3934172: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 6949170 9895057 4114776 8818814 8217163 7488560 3924583 6439667 6293613 9666809 8359023"
        },
        {
          "ref": "e",
          "text": "The anchors hold markers site-37715495-04. 6072292: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 2814556: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 6549149: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 5684378: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 6102179 9733349 17203 1082486 3902940 4838364 9197738"
        },
        {
          "ref": "f",
          "text": "The anchors hold markers site-37715495-05. 1068170: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 2822866: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 3989079: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 8830310: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 8358823 84575 6449679 5008209 4151768 8765014 44218 9447198 1885455 9037772 6178764 1910274"
        },
        {
          "ref": "g",
          "text": "The anchors hold markers site-37715495-06. 5090864: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 5917323: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 7761625: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1399960: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 1614766 2024350 3825783 5216288 3375406 7479566"
        },
        {
          "ref": "h",
          "text": "The anchors hold markers site-37715495-07. 3340847: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 7498370: The sandbank shifts south after storms, closing a channel that once reached the estuary. 1097527: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 9525318: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 2477560 6528209 9795737 950886 1295553 9601439 1914593 5162758 10616 69644 5066532"
        },
        {
          "ref": "i",
          "text": "The anchors hold markers site-37715495-08. 586792: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 6505032: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 2339531: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 9689371: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 2681971 7563465 3985761 6611012 2171033 6333581 8401926"
        }
      ]
    }
  ]
}
```

### 2026-12-28 19:56:02 +0330 · passage · validated-response

[Event 6](events/000006-20261228-195602+0330-passage-validated-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "site-37715495",
      "paragraphs": [
        {
          "ref": "a",
          "text": "The anchors hold markers site-37715495-00, site-37715495-01, site-37715495-09. 742356: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 3908949: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 5390372: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 466812: The sandbank shifts south after storms, closing a channel that once reached the estuary. 7507401 3732158 4439975 3541017 9318729 7319463"
        },
        {
          "ref": "b",
          "text": "The anchors hold markers site-37715495-02. They are sunk. The ropes and the sails are dry, and the oars are ready. 7974587: The sandbank shifts south after storms, closing a channel that once reached the estuary. 5715188: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 9243817: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 924916 1772224 1661333 8483150 1162387 383785 3921410 3951371 9134311 8390317 7480097 3536652"
        },
        {
          "ref": "c",
          "text": "The anchors hold markers site-37715495-02. 7124888: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 7404028: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 161914: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 7458186: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 385183 4638162 179787 4566391 1215070 4172 1183949 1856224 1855199 733629 654361 9111996 8994465"
        },
        {
          "ref": "d",
          "text": "The anchors hold markers site-37715495-03. 3709771: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 4773714: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 1412033: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3934172: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 6949170 9895057 4114776 8818814 8217163 7488560 3924583 6439667 6293613 9666809 8359023"
        },
        {
          "ref": "e",
          "text": "The anchors hold markers site-37715495-04. 6072292: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 2814556: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 6549149: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 5684378: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 6102179 9733349 17203 1082486 3902940 4838364 9197738"
        },
        {
          "ref": "f",
          "text": "The anchors hold markers site-37715495-05. 1068170: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 2822866: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 3989079: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 8830310: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 8358823 84575 6449679 5008209 4151768 8765014 44218 9447198 1885455 9037772 6178764 1910274"
        },
        {
          "ref": "g",
          "text": "The anchors hold markers site-37715495-06. 5090864: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 5917323: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 7761625: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1399960: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 1614766 2024350 3825783 5216288 3375406 7479566"
        },
        {
          "ref": "h",
          "text": "The anchors hold markers site-37715495-07. 3340847: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 7498370: The sandbank shifts south after storms, closing a channel that once reached the estuary. 1097527: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 9525318: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 2477560 6528209 9795737 950886 1295553 9601439 1914593 5162758 10616 69644 5066532"
        },
        {
          "ref": "i",
          "text": "The anchors hold markers site-37715495-08. 586792: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 6505032: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 2339531: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 9689371: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 2681971 7563465 3985761 6611012 2171033 6333581 8401926"
        }
      ]
    }
  ]
}
```

### 2026-12-28 19:56:02 +0330 · passage · passage-validation

[Event 8](events/000008-20261228-195602+0330-passage-passage-validation.json)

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

### 2026-12-28 19:56:02 +0330 · passage · passage-frozen

[Event 18](events/000018-20261228-195602+0330-passage-passage-frozen.json)

```
[
  {
    "slot": "passage-a",
    "title": "site-37715495",
    "paragraphs": [
      {
        "ref": "a",
        "text": "The anchors hold markers site-37715495-00, site-37715495-01, site-37715495-09. 742356: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 3908949: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 5390372: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 466812: The sandbank shifts south after storms, closing a channel that once reached the estuary. 7507401 3732158 4439975 3541017 9318729 7319463"
      },
      {
        "ref": "b",
        "text": "The anchors hold markers site-37715495-02. They are sunk. The ropes and the sails are dry, and the oars are ready. 7974587: The sandbank shifts south after storms, closing a channel that once reached the estuary. 5715188: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 9243817: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 924916 1772224 1661333 8483150 1162387 383785 3921410 3951371 9134311 8390317 7480097 3536652"
      },
      {
        "ref": "c",
        "text": "The anchors hold markers site-37715495-02. 7124888: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 7404028: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 161914: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 7458186: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 385183 4638162 179787 4566391 1215070 4172 1183949 1856224 1855199 733629 654361 9111996 8994465"
      },
      {
        "ref": "d",
        "text": "The anchors hold markers site-37715495-03. 3709771: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 4773714: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 1412033: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3934172: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 6949170 9895057 4114776 8818814 8217163 7488560 3924583 6439667 6293613 9666809 8359023"
      },
      {
        "ref": "e",
        "text": "The anchors hold markers site-37715495-04. 6072292: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 2814556: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 6549149: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 5684378: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 6102179 9733349 17203 1082486 3902940 4838364 9197738"
      },
      {
        "ref": "f",
        "text": "The anchors hold markers site-37715495-05. 1068170: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 2822866: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 3989079: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 8830310: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 8358823 84575 6449679 5008209 4151768 8765014 44218 9447198 1885455 9037772 6178764 1910274"
      },
      {
        "ref": "g",
        "text": "The anchors hold markers site-37715495-06. 5090864: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 5917323: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 7761625: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1399960: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 1614766 2024350 3825783 5216288 3375406 7479566"
      },
      {
        "ref": "h",
        "text": "The anchors hold markers site-37715495-07. 3340847: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 7498370: The sandbank shifts south after storms, closing a channel that once reached the estuary. 1097527: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 9525318: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 2477560 6528209 9795737 950886 1295553 9601439 1914593 5162758 10616 69644 5066532"
      },
      {
        "ref": "i",
        "text": "The anchors hold markers site-37715495-08. 586792: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 6505032: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 2339531: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 9689371: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 2681971 7563465 3985761 6611012 2171033 6333581 8401926"
      }
    ]
  }
]
```

## Question generation

### 2026-12-28 19:56:02 +0330 · question_feasibility · operation-started

[Event 9](events/000009-20261228-195602+0330-question_feasibility-operation-started.json)

```
{
  "module_id": "bbb76c32-f8e4-49b6-933e-03634902ed6a",
  "operation": "generate",
  "request": {
    "_candidate_id": "bbb76c32-f8e4-49b6-933e-03634902ed6a",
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
        "title": "site-37715495",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The anchors hold markers site-37715495-00, site-37715495-01, site-37715495-09. 742356: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 3908949: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 5390372: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 466812: The sandbank shifts south after storms, closing a channel that once reached the estuary. 7507401 3732158 4439975 3541017 9318729 7319463"
          },
          {
            "ref": "b",
            "text": "The anchors hold markers site-37715495-02. They are sunk. The ropes and the sails are dry, and the oars are ready. 7974587: The sandbank shifts south after storms, closing a channel that once reached the estuary. 5715188: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 9243817: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 924916 1772224 1661333 8483150 1162387 383785 3921410 3951371 9134311 8390317 7480097 3536652"
          },
          {
            "ref": "c",
            "text": "The anchors hold markers site-37715495-02. 7124888: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 7404028: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 161914: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 7458186: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 385183 4638162 179787 4566391 1215070 4172 1183949 1856224 1855199 733629 654361 9111996 8994465"
          },
          {
            "ref": "d",
            "text": "The anchors hold markers site-37715495-03. 3709771: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 4773714: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 1412033: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3934172: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 6949170 9895057 4114776 8818814 8217163 7488560 3924583 6439667 6293613 9666809 8359023"
          },
          {
            "ref": "e",
            "text": "The anchors hold markers site-37715495-04. 6072292: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 2814556: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 6549149: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 5684378: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 6102179 9733349 17203 1082486 3902940 4838364 9197738"
          },
          {
            "ref": "f",
            "text": "The anchors hold markers site-37715495-05. 1068170: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 2822866: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 3989079: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 8830310: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 8358823 84575 6449679 5008209 4151768 8765014 44218 9447198 1885455 9037772 6178764 1910274"
          },
          {
            "ref": "g",
            "text": "The anchors hold markers site-37715495-06. 5090864: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 5917323: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 7761625: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1399960: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 1614766 2024350 3825783 5216288 3375406 7479566"
          },
          {
            "ref": "h",
            "text": "The anchors hold markers site-37715495-07. 3340847: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 7498370: The sandbank shifts south after storms, closing a channel that once reached the estuary. 1097527: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 9525318: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 2477560 6528209 9795737 950886 1295553 9601439 1914593 5162758 10616 69644 5066532"
          },
          {
            "ref": "i",
            "text": "The anchors hold markers site-37715495-08. 586792: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 6505032: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 2339531: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 9689371: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 2681971 7563465 3985761 6611012 2171033 6333581 8401926"
          }
        ]
      }
    ],
    "passage_version": "d1ff65684ef0a5f3ca6059f70d4eed00cae14fc405eeac84f08ba59aff9115e4",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 78,
        "text": "The anchors hold markers site-37715495-00, site-37715495-01, site-37715495-09."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 79,
        "end": 178,
        "text": "742356: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 179,
        "end": 272,
        "text": "3908949: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 273,
        "end": 367,
        "text": "5390372: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 368,
        "end": 464,
        "text": "466812: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "a6",
        "paragraph": "a",
        "start": 465,
        "end": 512,
        "text": "7507401 3732158 4439975 3541017 9318729 7319463"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-37715495-02."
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
        "end": 212,
        "text": "7974587: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 213,
        "end": 313,
        "text": "5715188: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 314,
        "end": 407,
        "text": "9243817: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 408,
        "end": 501,
        "text": "924916 1772224 1661333 8483150 1162387 383785 3921410 3951371 9134311 8390317 7480097 3536652"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-37715495-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 43,
        "end": 141,
        "text": "7124888: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 142,
        "end": 234,
        "text": "7404028: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 235,
        "end": 326,
        "text": "161914: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 327,
        "end": 420,
        "text": "7458186: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 421,
        "end": 517,
        "text": "385183 4638162 179787 4566391 1215070 4172 1183949 1856224 1855199 733629 654361 9111996 8994465"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-37715495-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 43,
        "end": 135,
        "text": "3709771: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 136,
        "end": 229,
        "text": "4773714: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 230,
        "end": 323,
        "text": "1412033: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 324,
        "end": 422,
        "text": "3934172: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons."
      },
      {
        "id": "d6",
        "paragraph": "d",
        "start": 423,
        "end": 510,
        "text": "6949170 9895057 4114776 8818814 8217163 7488560 3924583 6439667 6293613 9666809 8359023"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-37715495-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 43,
        "end": 143,
        "text": "6072292: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 144,
        "end": 244,
        "text": "2814556: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 245,
        "end": 345,
        "text": "6549149: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 346,
        "end": 439,
        "text": "5684378: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "e6",
        "paragraph": "e",
        "start": 440,
        "end": 493,
        "text": "6102179 9733349 17203 1082486 3902940 4838364 9197738"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-37715495-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 43,
        "end": 135,
        "text": "1068170: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 136,
        "end": 236,
        "text": "2822866: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 237,
        "end": 331,
        "text": "3989079: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 332,
        "end": 432,
        "text": "8830310: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "f6",
        "paragraph": "f",
        "start": 433,
        "end": 524,
        "text": "8358823 84575 6449679 5008209 4151768 8765014 44218 9447198 1885455 9037772 6178764 1910274"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-37715495-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 43,
        "end": 141,
        "text": "5090864: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 142,
        "end": 242,
        "text": "5917323: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 243,
        "end": 341,
        "text": "7761625: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 342,
        "end": 442,
        "text": "1399960: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "start": 443,
        "end": 490,
        "text": "1614766 2024350 3825783 5216288 3375406 7479566"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-37715495-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 43,
        "end": 136,
        "text": "3340847: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 137,
        "end": 234,
        "text": "7498370: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 235,
        "end": 335,
        "text": "1097527: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 336,
        "end": 434,
        "text": "9525318: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "start": 435,
        "end": 517,
        "text": "2477560 6528209 9795737 950886 1295553 9601439 1914593 5162758 10616 69644 5066532"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-37715495-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 43,
        "end": 136,
        "text": "586792: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 137,
        "end": 231,
        "text": "6505032: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 232,
        "end": 325,
        "text": "2339531: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 326,
        "end": 424,
        "text": "9689371: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "start": 425,
        "end": 480,
        "text": "2681971 7563465 3985761 6611012 2171033 6333581 8401926"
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

### 2026-12-28 19:56:02 +0330 · question_feasibility · decoded-response

[Event 10](events/000010-20261228-195602+0330-question_feasibility-decoded-response.json)

```
{
  "passage_version": "d1ff65684ef0a5f3ca6059f70d4eed00cae14fc405eeac84f08ba59aff9115e4",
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

### 2026-12-28 19:56:02 +0330 · question_feasibility · validated-response

[Event 11](events/000011-20261228-195602+0330-question_feasibility-validated-response.json)

```
{
  "passage_version": "d1ff65684ef0a5f3ca6059f70d4eed00cae14fc405eeac84f08ba59aff9115e4",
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

### 2026-12-28 19:56:02 +0330 · reference_review · operation-started

[Event 13](events/000013-20261228-195602+0330-reference_review-operation-started.json)

```
{
  "module_id": "bbb76c32-f8e4-49b6-933e-03634902ed6a",
  "operation": "generate",
  "request": {
    "_candidate_id": "bbb76c32-f8e4-49b6-933e-03634902ed6a",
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
        "title": "site-37715495",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The anchors hold markers site-37715495-00, site-37715495-01, site-37715495-09. 742356: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 3908949: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 5390372: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 466812: The sandbank shifts south after storms, closing a channel that once reached the estuary. 7507401 3732158 4439975 3541017 9318729 7319463"
          },
          {
            "ref": "b",
            "text": "The anchors hold markers site-37715495-02. They are sunk. The ropes and the sails are dry, and the oars are ready. 7974587: The sandbank shifts south after storms, closing a channel that once reached the estuary. 5715188: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 9243817: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 924916 1772224 1661333 8483150 1162387 383785 3921410 3951371 9134311 8390317 7480097 3536652"
          },
          {
            "ref": "c",
            "text": "The anchors hold markers site-37715495-02. 7124888: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 7404028: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 161914: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 7458186: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 385183 4638162 179787 4566391 1215070 4172 1183949 1856224 1855199 733629 654361 9111996 8994465"
          },
          {
            "ref": "d",
            "text": "The anchors hold markers site-37715495-03. 3709771: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 4773714: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 1412033: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3934172: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 6949170 9895057 4114776 8818814 8217163 7488560 3924583 6439667 6293613 9666809 8359023"
          },
          {
            "ref": "e",
            "text": "The anchors hold markers site-37715495-04. 6072292: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 2814556: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 6549149: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 5684378: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 6102179 9733349 17203 1082486 3902940 4838364 9197738"
          },
          {
            "ref": "f",
            "text": "The anchors hold markers site-37715495-05. 1068170: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 2822866: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 3989079: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 8830310: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 8358823 84575 6449679 5008209 4151768 8765014 44218 9447198 1885455 9037772 6178764 1910274"
          },
          {
            "ref": "g",
            "text": "The anchors hold markers site-37715495-06. 5090864: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 5917323: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 7761625: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1399960: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 1614766 2024350 3825783 5216288 3375406 7479566"
          },
          {
            "ref": "h",
            "text": "The anchors hold markers site-37715495-07. 3340847: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 7498370: The sandbank shifts south after storms, closing a channel that once reached the estuary. 1097527: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 9525318: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 2477560 6528209 9795737 950886 1295553 9601439 1914593 5162758 10616 69644 5066532"
          },
          {
            "ref": "i",
            "text": "The anchors hold markers site-37715495-08. 586792: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 6505032: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 2339531: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 9689371: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 2681971 7563465 3985761 6611012 2171033 6333581 8401926"
          }
        ]
      }
    ],
    "passage_version": "d1ff65684ef0a5f3ca6059f70d4eed00cae14fc405eeac84f08ba59aff9115e4",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 78,
        "text": "The anchors hold markers site-37715495-00, site-37715495-01, site-37715495-09."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 79,
        "end": 178,
        "text": "742356: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 179,
        "end": 272,
        "text": "3908949: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 273,
        "end": 367,
        "text": "5390372: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 368,
        "end": 464,
        "text": "466812: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "a6",
        "paragraph": "a",
        "start": 465,
        "end": 512,
        "text": "7507401 3732158 4439975 3541017 9318729 7319463"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-37715495-02."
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
        "end": 212,
        "text": "7974587: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 213,
        "end": 313,
        "text": "5715188: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 314,
        "end": 407,
        "text": "9243817: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 408,
        "end": 501,
        "text": "924916 1772224 1661333 8483150 1162387 383785 3921410 3951371 9134311 8390317 7480097 3536652"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-37715495-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 43,
        "end": 141,
        "text": "7124888: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 142,
        "end": 234,
        "text": "7404028: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 235,
        "end": 326,
        "text": "161914: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 327,
        "end": 420,
        "text": "7458186: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 421,
        "end": 517,
        "text": "385183 4638162 179787 4566391 1215070 4172 1183949 1856224 1855199 733629 654361 9111996 8994465"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-37715495-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 43,
        "end": 135,
        "text": "3709771: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 136,
        "end": 229,
        "text": "4773714: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 230,
        "end": 323,
        "text": "1412033: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 324,
        "end": 422,
        "text": "3934172: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons."
      },
      {
        "id": "d6",
        "paragraph": "d",
        "start": 423,
        "end": 510,
        "text": "6949170 9895057 4114776 8818814 8217163 7488560 3924583 6439667 6293613 9666809 8359023"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-37715495-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 43,
        "end": 143,
        "text": "6072292: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 144,
        "end": 244,
        "text": "2814556: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 245,
        "end": 345,
        "text": "6549149: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 346,
        "end": 439,
        "text": "5684378: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "e6",
        "paragraph": "e",
        "start": 440,
        "end": 493,
        "text": "6102179 9733349 17203 1082486 3902940 4838364 9197738"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-37715495-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 43,
        "end": 135,
        "text": "1068170: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 136,
        "end": 236,
        "text": "2822866: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 237,
        "end": 331,
        "text": "3989079: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 332,
        "end": 432,
        "text": "8830310: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "f6",
        "paragraph": "f",
        "start": 433,
        "end": 524,
        "text": "8358823 84575 6449679 5008209 4151768 8765014 44218 9447198 1885455 9037772 6178764 1910274"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-37715495-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 43,
        "end": 141,
        "text": "5090864: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 142,
        "end": 242,
        "text": "5917323: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 243,
        "end": 341,
        "text": "7761625: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 342,
        "end": 442,
        "text": "1399960: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "start": 443,
        "end": 490,
        "text": "1614766 2024350 3825783 5216288 3375406 7479566"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-37715495-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 43,
        "end": 136,
        "text": "3340847: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 137,
        "end": 234,
        "text": "7498370: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 235,
        "end": 335,
        "text": "1097527: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 336,
        "end": 434,
        "text": "9525318: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "start": 435,
        "end": 517,
        "text": "2477560 6528209 9795737 950886 1295553 9601439 1914593 5162758 10616 69644 5066532"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-37715495-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 43,
        "end": 136,
        "text": "586792: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 137,
        "end": 231,
        "text": "6505032: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 232,
        "end": 325,
        "text": "2339531: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 326,
        "end": 424,
        "text": "9689371: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "start": 425,
        "end": 480,
        "text": "2681971 7563465 3985761 6611012 2171033 6333581 8401926"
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

### 2026-12-28 19:56:02 +0330 · reference_review · decoded-response

[Event 14](events/000014-20261228-195602+0330-reference_review-decoded-response.json)

```
{
  "passage_version": "d1ff65684ef0a5f3ca6059f70d4eed00cae14fc405eeac84f08ba59aff9115e4",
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

### 2026-12-28 19:56:02 +0330 · reference_review · validated-response

[Event 15](events/000015-20261228-195602+0330-reference_review-validated-response.json)

```
{
  "passage_version": "d1ff65684ef0a5f3ca6059f70d4eed00cae14fc405eeac84f08ba59aff9115e4",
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

### 2026-12-28 19:56:02 +0330 · questions · preflight-verdict

[Event 17](events/000017-20261228-195602+0330-questions-preflight-verdict.json)

```
{
  "passage_version": "d1ff65684ef0a5f3ca6059f70d4eed00cae14fc405eeac84f08ba59aff9115e4",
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

### 2026-12-28 19:56:02 +0330 · questions · operation-started

[Event 19](events/000019-20261228-195602+0330-questions-operation-started.json)

```
{
  "module_id": "bbb76c32-f8e4-49b6-933e-03634902ed6a",
  "operation": "generate",
  "request": {
    "_candidate_id": "bbb76c32-f8e4-49b6-933e-03634902ed6a",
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
        "title": "site-37715495",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The anchors hold markers site-37715495-00, site-37715495-01, site-37715495-09. 742356: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 3908949: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 5390372: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 466812: The sandbank shifts south after storms, closing a channel that once reached the estuary. 7507401 3732158 4439975 3541017 9318729 7319463"
          },
          {
            "ref": "b",
            "text": "The anchors hold markers site-37715495-02. They are sunk. The ropes and the sails are dry, and the oars are ready. 7974587: The sandbank shifts south after storms, closing a channel that once reached the estuary. 5715188: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 9243817: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 924916 1772224 1661333 8483150 1162387 383785 3921410 3951371 9134311 8390317 7480097 3536652"
          },
          {
            "ref": "c",
            "text": "The anchors hold markers site-37715495-02. 7124888: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 7404028: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 161914: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 7458186: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 385183 4638162 179787 4566391 1215070 4172 1183949 1856224 1855199 733629 654361 9111996 8994465"
          },
          {
            "ref": "d",
            "text": "The anchors hold markers site-37715495-03. 3709771: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 4773714: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 1412033: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3934172: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 6949170 9895057 4114776 8818814 8217163 7488560 3924583 6439667 6293613 9666809 8359023"
          },
          {
            "ref": "e",
            "text": "The anchors hold markers site-37715495-04. 6072292: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 2814556: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 6549149: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 5684378: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 6102179 9733349 17203 1082486 3902940 4838364 9197738"
          },
          {
            "ref": "f",
            "text": "The anchors hold markers site-37715495-05. 1068170: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 2822866: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 3989079: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 8830310: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 8358823 84575 6449679 5008209 4151768 8765014 44218 9447198 1885455 9037772 6178764 1910274"
          },
          {
            "ref": "g",
            "text": "The anchors hold markers site-37715495-06. 5090864: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 5917323: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 7761625: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1399960: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 1614766 2024350 3825783 5216288 3375406 7479566"
          },
          {
            "ref": "h",
            "text": "The anchors hold markers site-37715495-07. 3340847: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 7498370: The sandbank shifts south after storms, closing a channel that once reached the estuary. 1097527: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 9525318: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 2477560 6528209 9795737 950886 1295553 9601439 1914593 5162758 10616 69644 5066532"
          },
          {
            "ref": "i",
            "text": "The anchors hold markers site-37715495-08. 586792: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 6505032: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 2339531: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 9689371: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 2681971 7563465 3985761 6611012 2171033 6333581 8401926"
          }
        ]
      }
    ],
    "passage_version": "d1ff65684ef0a5f3ca6059f70d4eed00cae14fc405eeac84f08ba59aff9115e4",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 78,
        "text": "The anchors hold markers site-37715495-00, site-37715495-01, site-37715495-09."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 79,
        "end": 178,
        "text": "742356: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 179,
        "end": 272,
        "text": "3908949: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 273,
        "end": 367,
        "text": "5390372: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 368,
        "end": 464,
        "text": "466812: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "a6",
        "paragraph": "a",
        "start": 465,
        "end": 512,
        "text": "7507401 3732158 4439975 3541017 9318729 7319463"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-37715495-02."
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
        "end": 212,
        "text": "7974587: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 213,
        "end": 313,
        "text": "5715188: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 314,
        "end": 407,
        "text": "9243817: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 408,
        "end": 501,
        "text": "924916 1772224 1661333 8483150 1162387 383785 3921410 3951371 9134311 8390317 7480097 3536652"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-37715495-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 43,
        "end": 141,
        "text": "7124888: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 142,
        "end": 234,
        "text": "7404028: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 235,
        "end": 326,
        "text": "161914: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 327,
        "end": 420,
        "text": "7458186: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 421,
        "end": 517,
        "text": "385183 4638162 179787 4566391 1215070 4172 1183949 1856224 1855199 733629 654361 9111996 8994465"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-37715495-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 43,
        "end": 135,
        "text": "3709771: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 136,
        "end": 229,
        "text": "4773714: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 230,
        "end": 323,
        "text": "1412033: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 324,
        "end": 422,
        "text": "3934172: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons."
      },
      {
        "id": "d6",
        "paragraph": "d",
        "start": 423,
        "end": 510,
        "text": "6949170 9895057 4114776 8818814 8217163 7488560 3924583 6439667 6293613 9666809 8359023"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-37715495-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 43,
        "end": 143,
        "text": "6072292: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 144,
        "end": 244,
        "text": "2814556: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 245,
        "end": 345,
        "text": "6549149: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 346,
        "end": 439,
        "text": "5684378: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "e6",
        "paragraph": "e",
        "start": 440,
        "end": 493,
        "text": "6102179 9733349 17203 1082486 3902940 4838364 9197738"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-37715495-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 43,
        "end": 135,
        "text": "1068170: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 136,
        "end": 236,
        "text": "2822866: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 237,
        "end": 331,
        "text": "3989079: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 332,
        "end": 432,
        "text": "8830310: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "f6",
        "paragraph": "f",
        "start": 433,
        "end": 524,
        "text": "8358823 84575 6449679 5008209 4151768 8765014 44218 9447198 1885455 9037772 6178764 1910274"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-37715495-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 43,
        "end": 141,
        "text": "5090864: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 142,
        "end": 242,
        "text": "5917323: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 243,
        "end": 341,
        "text": "7761625: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 342,
        "end": 442,
        "text": "1399960: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "start": 443,
        "end": 490,
        "text": "1614766 2024350 3825783 5216288 3375406 7479566"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-37715495-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 43,
        "end": 136,
        "text": "3340847: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 137,
        "end": 234,
        "text": "7498370: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 235,
        "end": 335,
        "text": "1097527: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 336,
        "end": 434,
        "text": "9525318: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "start": 435,
        "end": 517,
        "text": "2477560 6528209 9795737 950886 1295553 9601439 1914593 5162758 10616 69644 5066532"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-37715495-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 43,
        "end": 136,
        "text": "586792: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 137,
        "end": 231,
        "text": "6505032: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 232,
        "end": 325,
        "text": "2339531: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 326,
        "end": 424,
        "text": "9689371: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "start": 425,
        "end": 480,
        "text": "2681971 7563465 3985761 6611012 2171033 6333581 8401926"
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

### 2026-12-28 19:56:02 +0330 · questions · decoded-response

[Event 20](events/000020-20261228-195602+0330-questions-decoded-response.json)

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
      "prompt": "What site-37715495 detail appears at number 1?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-37715495-00"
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
            "text": "site-37715495-00"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-2",
      "prompt": "What site-37715495 detail appears at number 2?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-37715495-01"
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
            "text": "site-37715495-01"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-3",
      "prompt": "What site-37715495 detail appears at number 3?",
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
      "prompt": "What site-37715495 detail appears at number 4?",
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
            "text": "site-37715495-03"
          },
          {
            "paragraph": "f",
            "text": "The anchors hold markers site-37715495-05"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-5",
      "prompt": "What site-37715495 detail appears at number 5?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-d",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "e",
            "text": "site-37715495-04"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-6",
      "prompt": "What site-37715495 detail appears at number 6?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-d",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "site-37715495-05"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-7",
      "prompt": "What site-37715495 detail appears at number 7?",
      "justification": "Fixture",
      "family": "MATCHING_FEATURES",
      "group": "g-e",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-37715495-06"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-8",
      "prompt": "What site-37715495 detail appears at number 8?",
      "justification": "Fixture",
      "family": "MATCHING_FEATURES",
      "group": "g-e",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-37715495-07"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-9",
      "prompt": "What site-37715495 detail appears at number 9?",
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
            "text": "site-37715495-08"
          },
          {
            "paragraph": "b",
            "text": "The anchors hold markers site-37715495-02"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-10",
      "prompt": "What site-37715495 detail appears at number 10?",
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
            "text": "site-37715495-09"
          }
        ],
        "sentence_ids": []
      }
    }
  ],
  "rationale": "Offline fixture"
}
```

### 2026-12-28 19:56:02 +0330 · questions · validated-response

[Event 21](events/000021-20261228-195602+0330-questions-validated-response.json)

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
      "prompt": "What site-37715495 detail appears at number 1?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-37715495-00"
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
            "text": "site-37715495-00"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-2",
      "prompt": "What site-37715495 detail appears at number 2?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-37715495-01"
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
            "text": "site-37715495-01"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-3",
      "prompt": "What site-37715495 detail appears at number 3?",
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
      "prompt": "What site-37715495 detail appears at number 4?",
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
            "text": "site-37715495-03"
          },
          {
            "paragraph": "f",
            "text": "The anchors hold markers site-37715495-05"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-5",
      "prompt": "What site-37715495 detail appears at number 5?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-d",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "e",
            "text": "site-37715495-04"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-6",
      "prompt": "What site-37715495 detail appears at number 6?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-d",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "site-37715495-05"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-7",
      "prompt": "What site-37715495 detail appears at number 7?",
      "justification": "Fixture",
      "family": "MATCHING_FEATURES",
      "group": "g-e",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-37715495-06"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-8",
      "prompt": "What site-37715495 detail appears at number 8?",
      "justification": "Fixture",
      "family": "MATCHING_FEATURES",
      "group": "g-e",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-37715495-07"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-9",
      "prompt": "What site-37715495 detail appears at number 9?",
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
            "text": "site-37715495-08"
          },
          {
            "paragraph": "b",
            "text": "The anchors hold markers site-37715495-02"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-10",
      "prompt": "What site-37715495 detail appears at number 10?",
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
            "text": "site-37715495-09"
          }
        ],
        "sentence_ids": []
      }
    }
  ],
  "rationale": "Offline fixture"
}
```

### 2026-12-28 19:56:02 +0330 · questions · candidate-validated

[Event 23](events/000023-20261228-195602+0330-questions-candidate-validated.json)

```
{
  "questions": [
    {
      "difficulty": "A1",
      "id": "unit-d3746149bf237d9f56026d4d5bc36d2a",
      "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
      "target_band": "C1",
      "competency": "R02",
      "prompt": "What site-37715495 detail appears at number 1?",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 4
      }
    },
    {
      "difficulty": "A1",
      "id": "unit-c90025f7207b6bcd517bbc620ff65927",
      "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
      "target_band": "C1",
      "competency": "R02",
      "prompt": "What site-37715495 detail appears at number 2?",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 4
      }
    },
    {
      "difficulty": "A2",
      "id": "unit-c8bbd81eecd1049b48e85a7621071376",
      "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
      "target_band": "C1",
      "competency": "R06",
      "prompt": "In paragraph B, what does “They” refer to?",
      "family": "REFERENCE_IDENTIFICATION",
      "response": {
        "options": [
          {
            "id": "option-263f3dac6b6e5567630e1a384483c4f0",
            "text": "The ropes"
          },
          {
            "id": "option-a35466248d90f8a0bd40923607b62c35",
            "text": "the oars"
          },
          {
            "id": "option-a8515e79ddea1e6630e056404a4532ec",
            "text": "the sails"
          },
          {
            "id": "option-b06e8af8e0077bef3563e9c488b78853",
            "text": "The anchors"
          }
        ],
        "expression": {
          "id": "expression-d2e1cbdbe7fa22675511096a454f02e7",
          "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
          "paragraph_id": "para-ccc78cd037dcc469b895894739b2eaec",
          "start": 43,
          "end": 47,
          "text": "They"
        }
      }
    },
    {
      "difficulty": "B1",
      "id": "unit-e81c7f25c625aa424440668507d4b35a",
      "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
      "target_band": "C1",
      "competency": "R01",
      "prompt": "What site-37715495 detail appears at number 4?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-11fff45369900c05f8c708195a33d8c4",
            "text": "Option d"
          },
          {
            "id": "option-920c55116278893b36069f7590a8eda4",
            "text": "Option a"
          },
          {
            "id": "option-ce3f7516f4bbe200da8bb06a113e8039",
            "text": "Option b"
          },
          {
            "id": "option-fef7933b0eaf7fa5fe731dc311d5585e",
            "text": "Option c"
          }
        ]
      }
    },
    {
      "difficulty": "B2",
      "task_id": "group-963f4a898af472a31d0373ba71d9fd1a",
      "id": "unit-8be27d230ce931e7fe0520c8ab9c82be",
      "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
      "target_band": "C1",
      "competency": "R08",
      "prompt": "What site-37715495 detail appears at number 5?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-963f4a898af472a31d0373ba71d9fd1a"
      }
    },
    {
      "difficulty": "B2",
      "task_id": "group-963f4a898af472a31d0373ba71d9fd1a",
      "id": "unit-1c898abd93defd784dc1d2911b977a80",
      "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
      "target_band": "C1",
      "competency": "R05",
      "prompt": "What site-37715495 detail appears at number 6?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-963f4a898af472a31d0373ba71d9fd1a"
      }
    },
    {
      "difficulty": "C1",
      "task_id": "group-da319fb5e5aa12ee492bd0e3ad4fc05b",
      "id": "unit-c00fd2133f07e3934b344a9f771a1949",
      "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
      "target_band": "C1",
      "competency": "R07",
      "prompt": "What site-37715495 detail appears at number 7?",
      "family": "MATCHING_FEATURES",
      "response": {
        "group_id": "group-da319fb5e5aa12ee492bd0e3ad4fc05b"
      }
    },
    {
      "difficulty": "C1",
      "task_id": "group-da319fb5e5aa12ee492bd0e3ad4fc05b",
      "id": "unit-b91935edec5e5a2c265f933878625a20",
      "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
      "target_band": "C1",
      "competency": "R04",
      "prompt": "What site-37715495 detail appears at number 8?",
      "family": "MATCHING_FEATURES",
      "response": {
        "group_id": "group-da319fb5e5aa12ee492bd0e3ad4fc05b"
      }
    },
    {
      "difficulty": "C2",
      "id": "unit-20b2b36cd3a6dd4c712f71d4ba806728",
      "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
      "target_band": "C1",
      "competency": "R09",
      "prompt": "What site-37715495 detail appears at number 9?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-3a2e5b2b8e0f06271d5c170e8def0505",
            "text": "Option a"
          },
          {
            "id": "option-5b6a9053eda87442e2156c6ef6242c73",
            "text": "Option c"
          },
          {
            "id": "option-83fdcdc6aeeef2a49e5320babe886085",
            "text": "Option b"
          },
          {
            "id": "option-efccb9c6d624e64b24ed7eac646966f9",
            "text": "Option d"
          }
        ]
      }
    },
    {
      "difficulty": "C2",
      "id": "unit-20926c52d6d5edd9c9bbc9b671dc2934",
      "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
      "target_band": "C1",
      "competency": "R03",
      "prompt": "What site-37715495 detail appears at number 10?",
      "family": "VOCABULARY_IN_CONTEXT",
      "response": {
        "options": [
          {
            "id": "option-40b58f86c07b5708c16c4111743182c2",
            "text": "Option b"
          },
          {
            "id": "option-9cd4bfa4c29bce6767c17d54d49b7fa0",
            "text": "Option c"
          },
          {
            "id": "option-b2d9c3b1cc51e36f131153cce44e8725",
            "text": "Option a"
          },
          {
            "id": "option-b9518400261b965a2906f8830a71c8e6",
            "text": "Option d"
          }
        ]
      }
    }
  ],
  "author_answers": [
    {
      "unit_id": "unit-d3746149bf237d9f56026d4d5bc36d2a",
      "answer": [
        "site-37715495-00"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-dbd79873b21049cd1a8acd5195ebc8b7",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-ecaa79bf823d207aaf99af9b4d197fd8",
            "start": 25,
            "end": 41,
            "text": "site-37715495-00"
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
      "unit_id": "unit-c90025f7207b6bcd517bbc620ff65927",
      "answer": [
        "site-37715495-01"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-230de789db3e43292abbf981aa63ce92",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-ecaa79bf823d207aaf99af9b4d197fd8",
            "start": 43,
            "end": 59,
            "text": "site-37715495-01"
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
      "unit_id": "unit-c8bbd81eecd1049b48e85a7621071376",
      "answer": "option-b06e8af8e0077bef3563e9c488b78853",
      "justification": "The pronoun resumes the preceding subject.",
      "evidence": {
        "anchors": [
          {
            "id": "expression-d2e1cbdbe7fa22675511096a454f02e7",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-ccc78cd037dcc469b895894739b2eaec",
            "start": 43,
            "end": 47,
            "text": "They"
          },
          {
            "id": "option-b06e8af8e0077bef3563e9c488b78853",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-ccc78cd037dcc469b895894739b2eaec",
            "start": 0,
            "end": 11,
            "text": "The anchors"
          },
          {
            "id": "span-b46968193576b5d1eb80b40bb0930c52",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-ccc78cd037dcc469b895894739b2eaec",
            "start": 0,
            "end": 42,
            "text": "The anchors hold markers site-37715495-02."
          },
          {
            "id": "span-d54f27e8a4fa8914cfed117c4bfa730e",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-ccc78cd037dcc469b895894739b2eaec",
            "start": 43,
            "end": 57,
            "text": "They are sunk."
          },
          {
            "id": "span-bf65451936b59f6e4679ebe4ae74d656",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-ccc78cd037dcc469b895894739b2eaec",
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
      "unit_id": "unit-e81c7f25c625aa424440668507d4b35a",
      "answer": "option-920c55116278893b36069f7590a8eda4",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-dc9bf256d35c6845c146b1384d119c35",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-0dbb3e20e2e6091d0618ac6866c58094",
            "start": 25,
            "end": 41,
            "text": "site-37715495-03"
          },
          {
            "id": "span-05c20d5e1e0284c7168ec9290d72011b",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-85acb7e7e9acf4a0248edec514c62098",
            "start": 0,
            "end": 41,
            "text": "The anchors hold markers site-37715495-05"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-8be27d230ce931e7fe0520c8ab9c82be",
      "answer": "option-e4c9157f485957442ecb0adfb086266d",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-900ab8718b96fdaf14467f1578171782",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-6f602e3f6241d8beb46b820c5ac012d6",
            "start": 25,
            "end": 41,
            "text": "site-37715495-04"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-1c898abd93defd784dc1d2911b977a80",
      "answer": "option-0f6e3edad320f0de74644f441adaff18",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-1c21eadf071ed682d7f989543bcdf38b",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-85acb7e7e9acf4a0248edec514c62098",
            "start": 25,
            "end": 41,
            "text": "site-37715495-05"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-c00fd2133f07e3934b344a9f771a1949",
      "answer": "option-5101fc307bdf7e93ec2163e19163b3a2",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-a2a1565e05b58ac16c680adbfbaa2226",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-dd3b0fc56e87a38ae88c5a85293bd635",
            "start": 25,
            "end": 41,
            "text": "site-37715495-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-b91935edec5e5a2c265f933878625a20",
      "answer": "option-84d1fa8a1efc67f56b04541a516bd8eb",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-2c34f10d08c1c265f3bbbd2e6249afea",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-93e19177f03a53f10a0c01c50cc0c1f4",
            "start": 25,
            "end": 41,
            "text": "site-37715495-07"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-20b2b36cd3a6dd4c712f71d4ba806728",
      "answer": "option-3a2e5b2b8e0f06271d5c170e8def0505",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-2203e4e71a8aa9b981a457be847ff831",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-4bb0957f33f66bad25564438c17a24a0",
            "start": 25,
            "end": 41,
            "text": "site-37715495-08"
          },
          {
            "id": "span-ed85ea1e5342f57dbc3000a640410423",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-ccc78cd037dcc469b895894739b2eaec",
            "start": 0,
            "end": 41,
            "text": "The anchors hold markers site-37715495-02"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-20926c52d6d5edd9c9bbc9b671dc2934",
      "answer": "option-b2d9c3b1cc51e36f131153cce44e8725",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-9df06a54fb086b24d0fcb364c6615b08",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-ecaa79bf823d207aaf99af9b4d197fd8",
            "start": 61,
            "end": 77,
            "text": "site-37715495-09"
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
      "id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
      "ordinal": 1,
      "target_band": "C1",
      "genre": "analytical_essay",
      "topic": "public communication",
      "reading_purpose": "information_and_argument",
      "title": "site-37715495",
      "word_count": 675,
      "paragraphs": [
        {
          "id": "para-ecaa79bf823d207aaf99af9b4d197fd8",
          "text": "The anchors hold markers site-37715495-00, site-37715495-01, site-37715495-09. 742356: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 3908949: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 5390372: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 466812: The sandbank shifts south after storms, closing a channel that once reached the estuary. 7507401 3732158 4439975 3541017 9318729 7319463"
        },
        {
          "id": "para-ccc78cd037dcc469b895894739b2eaec",
          "text": "The anchors hold markers site-37715495-02. They are sunk. The ropes and the sails are dry, and the oars are ready. 7974587: The sandbank shifts south after storms, closing a channel that once reached the estuary. 5715188: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 9243817: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 924916 1772224 1661333 8483150 1162387 383785 3921410 3951371 9134311 8390317 7480097 3536652"
        },
        {
          "id": "para-25ddee68e206f8175e826e6692fe6b96",
          "text": "The anchors hold markers site-37715495-02. 7124888: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 7404028: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 161914: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 7458186: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 385183 4638162 179787 4566391 1215070 4172 1183949 1856224 1855199 733629 654361 9111996 8994465"
        },
        {
          "id": "para-0dbb3e20e2e6091d0618ac6866c58094",
          "text": "The anchors hold markers site-37715495-03. 3709771: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 4773714: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 1412033: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3934172: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 6949170 9895057 4114776 8818814 8217163 7488560 3924583 6439667 6293613 9666809 8359023"
        },
        {
          "id": "para-6f602e3f6241d8beb46b820c5ac012d6",
          "text": "The anchors hold markers site-37715495-04. 6072292: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 2814556: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 6549149: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 5684378: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 6102179 9733349 17203 1082486 3902940 4838364 9197738"
        },
        {
          "id": "para-85acb7e7e9acf4a0248edec514c62098",
          "text": "The anchors hold markers site-37715495-05. 1068170: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 2822866: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 3989079: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 8830310: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 8358823 84575 6449679 5008209 4151768 8765014 44218 9447198 1885455 9037772 6178764 1910274"
        },
        {
          "id": "para-dd3b0fc56e87a38ae88c5a85293bd635",
          "text": "The anchors hold markers site-37715495-06. 5090864: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 5917323: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 7761625: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1399960: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 1614766 2024350 3825783 5216288 3375406 7479566"
        },
        {
          "id": "para-93e19177f03a53f10a0c01c50cc0c1f4",
          "text": "The anchors hold markers site-37715495-07. 3340847: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 7498370: The sandbank shifts south after storms, closing a channel that once reached the estuary. 1097527: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 9525318: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 2477560 6528209 9795737 950886 1295553 9601439 1914593 5162758 10616 69644 5066532"
        },
        {
          "id": "para-4bb0957f33f66bad25564438c17a24a0",
          "text": "The anchors hold markers site-37715495-08. 586792: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 6505032: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 2339531: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 9689371: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 2681971 7563465 3985761 6611012 2171033 6333581 8401926"
        }
      ]
    }
  ],
  "allocation_slots": {
    "q-a-1": {
      "question_id": "unit-d3746149bf237d9f56026d4d5bc36d2a",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-2": {
      "question_id": "unit-c90025f7207b6bcd517bbc620ff65927",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-3": {
      "question_id": "unit-c8bbd81eecd1049b48e85a7621071376",
      "reading_operation": "Resolve a referring expression or interpret a cohesive link."
    },
    "q-a-4": {
      "question_id": "unit-e81c7f25c625aa424440668507d4b35a",
      "reading_operation": "Identify the main message or summarize the text as a whole."
    },
    "q-a-5": {
      "question_id": "unit-8be27d230ce931e7fe0520c8ab9c82be",
      "reading_operation": "Explain the relationship between a claim, reason, and evidence using the text."
    },
    "q-a-6": {
      "question_id": "unit-1c898abd93defd784dc1d2911b977a80",
      "reading_operation": "Identify the function, order, or relationship of parts of the discourse."
    },
    "q-a-7": {
      "question_id": "unit-c00fd2133f07e3934b344a9f771a1949",
      "reading_operation": "Identify the author's position or communicative intent from textual evidence."
    },
    "q-a-8": {
      "question_id": "unit-b91935edec5e5a2c265f933878625a20",
      "reading_operation": "Derive a warranted implication from textual clues."
    },
    "q-a-9": {
      "question_id": "unit-20b2b36cd3a6dd4c712f71d4ba806728",
      "reading_operation": "Integrate information from separated parts of the same passage into a single supported interpretation."
    },
    "q-a-10": {
      "question_id": "unit-20926c52d6d5edd9c9bbc9b671dc2934",
      "reading_operation": "Use surrounding language to determine the intended sense of a word or phrase."
    }
  }
}
```

### 2026-12-28 19:56:03 +0330 · questions · candidate-validated

[Event 41](events/000041-20261228-195603+0330-questions-candidate-validated.json)

```
{
  "questions": [
    {
      "difficulty": "A1",
      "id": "unit-d3746149bf237d9f56026d4d5bc36d2a",
      "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
      "target_band": "C1",
      "competency": "R02",
      "prompt": "What site-37715495 detail appears at number 1?",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 4
      }
    },
    {
      "difficulty": "A1",
      "id": "unit-c90025f7207b6bcd517bbc620ff65927",
      "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
      "target_band": "C1",
      "competency": "R02",
      "prompt": "What site-37715495 detail appears at number 2?",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 4
      }
    },
    {
      "difficulty": "A2",
      "id": "unit-c8bbd81eecd1049b48e85a7621071376",
      "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
      "target_band": "C1",
      "competency": "R06",
      "prompt": "In paragraph B, what does “They” refer to?",
      "family": "REFERENCE_IDENTIFICATION",
      "response": {
        "options": [
          {
            "id": "option-263f3dac6b6e5567630e1a384483c4f0",
            "text": "The ropes"
          },
          {
            "id": "option-a35466248d90f8a0bd40923607b62c35",
            "text": "the oars"
          },
          {
            "id": "option-a8515e79ddea1e6630e056404a4532ec",
            "text": "the sails"
          },
          {
            "id": "option-b06e8af8e0077bef3563e9c488b78853",
            "text": "The anchors"
          }
        ],
        "expression": {
          "id": "expression-d2e1cbdbe7fa22675511096a454f02e7",
          "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
          "paragraph_id": "para-ccc78cd037dcc469b895894739b2eaec",
          "start": 43,
          "end": 47,
          "text": "They"
        }
      }
    },
    {
      "difficulty": "B1",
      "id": "unit-e81c7f25c625aa424440668507d4b35a",
      "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
      "target_band": "C1",
      "competency": "R01",
      "prompt": "What site-37715495 detail appears at number 4?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-11fff45369900c05f8c708195a33d8c4",
            "text": "Option d"
          },
          {
            "id": "option-920c55116278893b36069f7590a8eda4",
            "text": "Option a"
          },
          {
            "id": "option-ce3f7516f4bbe200da8bb06a113e8039",
            "text": "Option b"
          },
          {
            "id": "option-fef7933b0eaf7fa5fe731dc311d5585e",
            "text": "Option c"
          }
        ]
      }
    },
    {
      "difficulty": "B2",
      "task_id": "group-963f4a898af472a31d0373ba71d9fd1a",
      "id": "unit-8be27d230ce931e7fe0520c8ab9c82be",
      "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
      "target_band": "C1",
      "competency": "R08",
      "prompt": "What site-37715495 detail appears at number 5?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-963f4a898af472a31d0373ba71d9fd1a"
      }
    },
    {
      "difficulty": "B2",
      "task_id": "group-963f4a898af472a31d0373ba71d9fd1a",
      "id": "unit-1c898abd93defd784dc1d2911b977a80",
      "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
      "target_band": "C1",
      "competency": "R05",
      "prompt": "What site-37715495 detail appears at number 6?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-963f4a898af472a31d0373ba71d9fd1a"
      }
    },
    {
      "difficulty": "C1",
      "task_id": "group-da319fb5e5aa12ee492bd0e3ad4fc05b",
      "id": "unit-c00fd2133f07e3934b344a9f771a1949",
      "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
      "target_band": "C1",
      "competency": "R07",
      "prompt": "What site-37715495 detail appears at number 7?",
      "family": "MATCHING_FEATURES",
      "response": {
        "group_id": "group-da319fb5e5aa12ee492bd0e3ad4fc05b"
      }
    },
    {
      "difficulty": "C1",
      "task_id": "group-da319fb5e5aa12ee492bd0e3ad4fc05b",
      "id": "unit-b91935edec5e5a2c265f933878625a20",
      "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
      "target_band": "C1",
      "competency": "R04",
      "prompt": "What site-37715495 detail appears at number 8?",
      "family": "MATCHING_FEATURES",
      "response": {
        "group_id": "group-da319fb5e5aa12ee492bd0e3ad4fc05b"
      }
    },
    {
      "difficulty": "C2",
      "id": "unit-20b2b36cd3a6dd4c712f71d4ba806728",
      "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
      "target_band": "C1",
      "competency": "R09",
      "prompt": "What site-37715495 detail appears at number 9? Apply reading criterion 1.",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-3a2e5b2b8e0f06271d5c170e8def0505",
            "text": "Option a"
          },
          {
            "id": "option-5b6a9053eda87442e2156c6ef6242c73",
            "text": "Option c"
          },
          {
            "id": "option-83fdcdc6aeeef2a49e5320babe886085",
            "text": "Option b"
          },
          {
            "id": "option-efccb9c6d624e64b24ed7eac646966f9",
            "text": "Option d"
          }
        ]
      }
    },
    {
      "difficulty": "C2",
      "id": "unit-20926c52d6d5edd9c9bbc9b671dc2934",
      "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
      "target_band": "C1",
      "competency": "R03",
      "prompt": "What site-37715495 detail appears at number 10?",
      "family": "VOCABULARY_IN_CONTEXT",
      "response": {
        "options": [
          {
            "id": "option-40b58f86c07b5708c16c4111743182c2",
            "text": "Option b"
          },
          {
            "id": "option-9cd4bfa4c29bce6767c17d54d49b7fa0",
            "text": "Option c"
          },
          {
            "id": "option-b2d9c3b1cc51e36f131153cce44e8725",
            "text": "Option a"
          },
          {
            "id": "option-b9518400261b965a2906f8830a71c8e6",
            "text": "Option d"
          }
        ]
      }
    }
  ],
  "author_answers": [
    {
      "unit_id": "unit-d3746149bf237d9f56026d4d5bc36d2a",
      "answer": [
        "site-37715495-00"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-dbd79873b21049cd1a8acd5195ebc8b7",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-ecaa79bf823d207aaf99af9b4d197fd8",
            "start": 25,
            "end": 41,
            "text": "site-37715495-00"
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
      "unit_id": "unit-c90025f7207b6bcd517bbc620ff65927",
      "answer": [
        "site-37715495-01"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-230de789db3e43292abbf981aa63ce92",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-ecaa79bf823d207aaf99af9b4d197fd8",
            "start": 43,
            "end": 59,
            "text": "site-37715495-01"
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
      "unit_id": "unit-c8bbd81eecd1049b48e85a7621071376",
      "answer": "option-b06e8af8e0077bef3563e9c488b78853",
      "justification": "The pronoun resumes the preceding subject.",
      "evidence": {
        "anchors": [
          {
            "id": "expression-d2e1cbdbe7fa22675511096a454f02e7",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-ccc78cd037dcc469b895894739b2eaec",
            "start": 43,
            "end": 47,
            "text": "They"
          },
          {
            "id": "option-b06e8af8e0077bef3563e9c488b78853",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-ccc78cd037dcc469b895894739b2eaec",
            "start": 0,
            "end": 11,
            "text": "The anchors"
          },
          {
            "id": "span-b46968193576b5d1eb80b40bb0930c52",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-ccc78cd037dcc469b895894739b2eaec",
            "start": 0,
            "end": 42,
            "text": "The anchors hold markers site-37715495-02."
          },
          {
            "id": "span-d54f27e8a4fa8914cfed117c4bfa730e",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-ccc78cd037dcc469b895894739b2eaec",
            "start": 43,
            "end": 57,
            "text": "They are sunk."
          },
          {
            "id": "span-bf65451936b59f6e4679ebe4ae74d656",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-ccc78cd037dcc469b895894739b2eaec",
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
      "unit_id": "unit-e81c7f25c625aa424440668507d4b35a",
      "answer": "option-920c55116278893b36069f7590a8eda4",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-dc9bf256d35c6845c146b1384d119c35",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-0dbb3e20e2e6091d0618ac6866c58094",
            "start": 25,
            "end": 41,
            "text": "site-37715495-03"
          },
          {
            "id": "span-05c20d5e1e0284c7168ec9290d72011b",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-85acb7e7e9acf4a0248edec514c62098",
            "start": 0,
            "end": 41,
            "text": "The anchors hold markers site-37715495-05"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-8be27d230ce931e7fe0520c8ab9c82be",
      "answer": "option-e4c9157f485957442ecb0adfb086266d",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-900ab8718b96fdaf14467f1578171782",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-6f602e3f6241d8beb46b820c5ac012d6",
            "start": 25,
            "end": 41,
            "text": "site-37715495-04"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-1c898abd93defd784dc1d2911b977a80",
      "answer": "option-0f6e3edad320f0de74644f441adaff18",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-1c21eadf071ed682d7f989543bcdf38b",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-85acb7e7e9acf4a0248edec514c62098",
            "start": 25,
            "end": 41,
            "text": "site-37715495-05"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-c00fd2133f07e3934b344a9f771a1949",
      "answer": "option-5101fc307bdf7e93ec2163e19163b3a2",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-a2a1565e05b58ac16c680adbfbaa2226",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-dd3b0fc56e87a38ae88c5a85293bd635",
            "start": 25,
            "end": 41,
            "text": "site-37715495-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-b91935edec5e5a2c265f933878625a20",
      "answer": "option-84d1fa8a1efc67f56b04541a516bd8eb",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-2c34f10d08c1c265f3bbbd2e6249afea",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-93e19177f03a53f10a0c01c50cc0c1f4",
            "start": 25,
            "end": 41,
            "text": "site-37715495-07"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-20b2b36cd3a6dd4c712f71d4ba806728",
      "answer": "option-3a2e5b2b8e0f06271d5c170e8def0505",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-2203e4e71a8aa9b981a457be847ff831",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-4bb0957f33f66bad25564438c17a24a0",
            "start": 25,
            "end": 41,
            "text": "site-37715495-08"
          },
          {
            "id": "span-ed85ea1e5342f57dbc3000a640410423",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-ccc78cd037dcc469b895894739b2eaec",
            "start": 0,
            "end": 41,
            "text": "The anchors hold markers site-37715495-02"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-20926c52d6d5edd9c9bbc9b671dc2934",
      "answer": "option-b2d9c3b1cc51e36f131153cce44e8725",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-9df06a54fb086b24d0fcb364c6615b08",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-ecaa79bf823d207aaf99af9b4d197fd8",
            "start": 61,
            "end": 77,
            "text": "site-37715495-09"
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
      "id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
      "ordinal": 1,
      "target_band": "C1",
      "genre": "analytical_essay",
      "topic": "public communication",
      "reading_purpose": "information_and_argument",
      "title": "site-37715495",
      "word_count": 675,
      "paragraphs": [
        {
          "id": "para-ecaa79bf823d207aaf99af9b4d197fd8",
          "text": "The anchors hold markers site-37715495-00, site-37715495-01, site-37715495-09. 742356: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 3908949: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 5390372: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 466812: The sandbank shifts south after storms, closing a channel that once reached the estuary. 7507401 3732158 4439975 3541017 9318729 7319463"
        },
        {
          "id": "para-ccc78cd037dcc469b895894739b2eaec",
          "text": "The anchors hold markers site-37715495-02. They are sunk. The ropes and the sails are dry, and the oars are ready. 7974587: The sandbank shifts south after storms, closing a channel that once reached the estuary. 5715188: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 9243817: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 924916 1772224 1661333 8483150 1162387 383785 3921410 3951371 9134311 8390317 7480097 3536652"
        },
        {
          "id": "para-25ddee68e206f8175e826e6692fe6b96",
          "text": "The anchors hold markers site-37715495-02. 7124888: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 7404028: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 161914: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 7458186: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 385183 4638162 179787 4566391 1215070 4172 1183949 1856224 1855199 733629 654361 9111996 8994465"
        },
        {
          "id": "para-0dbb3e20e2e6091d0618ac6866c58094",
          "text": "The anchors hold markers site-37715495-03. 3709771: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 4773714: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 1412033: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3934172: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 6949170 9895057 4114776 8818814 8217163 7488560 3924583 6439667 6293613 9666809 8359023"
        },
        {
          "id": "para-6f602e3f6241d8beb46b820c5ac012d6",
          "text": "The anchors hold markers site-37715495-04. 6072292: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 2814556: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 6549149: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 5684378: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 6102179 9733349 17203 1082486 3902940 4838364 9197738"
        },
        {
          "id": "para-85acb7e7e9acf4a0248edec514c62098",
          "text": "The anchors hold markers site-37715495-05. 1068170: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 2822866: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 3989079: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 8830310: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 8358823 84575 6449679 5008209 4151768 8765014 44218 9447198 1885455 9037772 6178764 1910274"
        },
        {
          "id": "para-dd3b0fc56e87a38ae88c5a85293bd635",
          "text": "The anchors hold markers site-37715495-06. 5090864: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 5917323: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 7761625: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1399960: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 1614766 2024350 3825783 5216288 3375406 7479566"
        },
        {
          "id": "para-93e19177f03a53f10a0c01c50cc0c1f4",
          "text": "The anchors hold markers site-37715495-07. 3340847: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 7498370: The sandbank shifts south after storms, closing a channel that once reached the estuary. 1097527: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 9525318: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 2477560 6528209 9795737 950886 1295553 9601439 1914593 5162758 10616 69644 5066532"
        },
        {
          "id": "para-4bb0957f33f66bad25564438c17a24a0",
          "text": "The anchors hold markers site-37715495-08. 586792: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 6505032: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 2339531: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 9689371: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 2681971 7563465 3985761 6611012 2171033 6333581 8401926"
        }
      ]
    }
  ],
  "allocation_slots": {
    "q-a-1": {
      "question_id": "unit-d3746149bf237d9f56026d4d5bc36d2a",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-2": {
      "question_id": "unit-c90025f7207b6bcd517bbc620ff65927",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-3": {
      "question_id": "unit-c8bbd81eecd1049b48e85a7621071376",
      "reading_operation": "Resolve a referring expression or interpret a cohesive link."
    },
    "q-a-4": {
      "question_id": "unit-e81c7f25c625aa424440668507d4b35a",
      "reading_operation": "Identify the main message or summarize the text as a whole."
    },
    "q-a-5": {
      "question_id": "unit-8be27d230ce931e7fe0520c8ab9c82be",
      "reading_operation": "Explain the relationship between a claim, reason, and evidence using the text."
    },
    "q-a-6": {
      "question_id": "unit-1c898abd93defd784dc1d2911b977a80",
      "reading_operation": "Identify the function, order, or relationship of parts of the discourse."
    },
    "q-a-7": {
      "question_id": "unit-c00fd2133f07e3934b344a9f771a1949",
      "reading_operation": "Identify the author's position or communicative intent from textual evidence."
    },
    "q-a-8": {
      "question_id": "unit-b91935edec5e5a2c265f933878625a20",
      "reading_operation": "Derive a warranted implication from textual clues."
    },
    "q-a-9": {
      "question_id": "unit-20b2b36cd3a6dd4c712f71d4ba806728",
      "reading_operation": "Integrate information from separated parts of the same passage into a single supported interpretation."
    },
    "q-a-10": {
      "question_id": "unit-20926c52d6d5edd9c9bbc9b671dc2934",
      "reading_operation": "Use surrounding language to determine the intended sense of a word or phrase."
    }
  }
}
```

## Independent answers

### 2026-12-28 19:56:03 +0330 · review · independent-answers

[Event 29](events/000029-20261228-195603+0330-review-independent-answers.json)

```
[
  {
    "unit_id": "unit-d3746149bf237d9f56026d4d5bc36d2a",
    "answer": "site-37715495-00",
    "evidence": {
      "anchors": [
        {
          "id": "span-0106720323eb67b0fcf239f7485e7c62",
          "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
          "paragraph_id": "para-ecaa79bf823d207aaf99af9b4d197fd8",
          "start": 25,
          "end": 41,
          "text": "site-37715495-00"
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
      "site-37715495-00"
    ],
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-c90025f7207b6bcd517bbc620ff65927",
    "answer": "site-37715495-01",
    "evidence": {
      "anchors": [
        {
          "id": "span-1a01d95658db533ee02defe179715bf7",
          "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
          "paragraph_id": "para-ecaa79bf823d207aaf99af9b4d197fd8",
          "start": 43,
          "end": 59,
          "text": "site-37715495-01"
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
      "site-37715495-01"
    ],
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-c8bbd81eecd1049b48e85a7621071376",
    "answer": "option-b06e8af8e0077bef3563e9c488b78853",
    "evidence": {
      "anchors": [
        {
          "id": "expression-d2e1cbdbe7fa22675511096a454f02e7",
          "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
          "paragraph_id": "para-ccc78cd037dcc469b895894739b2eaec",
          "start": 43,
          "end": 47,
          "text": "They"
        },
        {
          "id": "option-b06e8af8e0077bef3563e9c488b78853",
          "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
          "paragraph_id": "para-ccc78cd037dcc469b895894739b2eaec",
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
        "option": "option-b06e8af8e0077bef3563e9c488b78853",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-263f3dac6b6e5567630e1a384483c4f0",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-a8515e79ddea1e6630e056404a4532ec",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-a35466248d90f8a0bd40923607b62c35",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-b06e8af8e0077bef3563e9c488b78853",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-e81c7f25c625aa424440668507d4b35a",
    "answer": "option-920c55116278893b36069f7590a8eda4",
    "evidence": {
      "anchors": [
        {
          "id": "span-2c13735ab7d738280ed1d25ec9e01475",
          "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
          "paragraph_id": "para-0dbb3e20e2e6091d0618ac6866c58094",
          "start": 25,
          "end": 41,
          "text": "site-37715495-03"
        },
        {
          "id": "span-44d7f4bd06e98173f76889d9511b0ed5",
          "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
          "paragraph_id": "para-85acb7e7e9acf4a0248edec514c62098",
          "start": 0,
          "end": 41,
          "text": "The anchors hold markers site-37715495-05"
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
        "option": "option-920c55116278893b36069f7590a8eda4",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-ce3f7516f4bbe200da8bb06a113e8039",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-fef7933b0eaf7fa5fe731dc311d5585e",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-11fff45369900c05f8c708195a33d8c4",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-920c55116278893b36069f7590a8eda4",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-8be27d230ce931e7fe0520c8ab9c82be",
    "answer": "option-e4c9157f485957442ecb0adfb086266d",
    "evidence": {
      "anchors": [
        {
          "id": "span-a2b1f487015754e187a4d9005271f89f",
          "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
          "paragraph_id": "para-6f602e3f6241d8beb46b820c5ac012d6",
          "start": 25,
          "end": 41,
          "text": "site-37715495-04"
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
        "option": "option-e4c9157f485957442ecb0adfb086266d",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-0f6e3edad320f0de74644f441adaff18",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-514cacdf4cd2561c54c0cbbf23c49531",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-646ac56955838da9d28ac1cbe2e49d98",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-e4c9157f485957442ecb0adfb086266d",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-1c898abd93defd784dc1d2911b977a80",
    "answer": "option-0f6e3edad320f0de74644f441adaff18",
    "evidence": {
      "anchors": [
        {
          "id": "span-2ceddeeb49307c396d0f4234d0c8f8f2",
          "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
          "paragraph_id": "para-85acb7e7e9acf4a0248edec514c62098",
          "start": 25,
          "end": 41,
          "text": "site-37715495-05"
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
        "option": "option-e4c9157f485957442ecb0adfb086266d",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-0f6e3edad320f0de74644f441adaff18",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-514cacdf4cd2561c54c0cbbf23c49531",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-646ac56955838da9d28ac1cbe2e49d98",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-0f6e3edad320f0de74644f441adaff18",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-c00fd2133f07e3934b344a9f771a1949",
    "answer": "option-5101fc307bdf7e93ec2163e19163b3a2",
    "evidence": {
      "anchors": [
        {
          "id": "span-f1586cec79bd825c6623850629231a6c",
          "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
          "paragraph_id": "para-dd3b0fc56e87a38ae88c5a85293bd635",
          "start": 25,
          "end": 41,
          "text": "site-37715495-06"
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
        "option": "option-9cf39181f43a15a7127184442cb076d7",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-1ab69c456674ef49cfca4793daf0519d",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-5101fc307bdf7e93ec2163e19163b3a2",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-84d1fa8a1efc67f56b04541a516bd8eb",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-5101fc307bdf7e93ec2163e19163b3a2",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-b91935edec5e5a2c265f933878625a20",
    "answer": "option-84d1fa8a1efc67f56b04541a516bd8eb",
    "evidence": {
      "anchors": [
        {
          "id": "span-4e1ee2e958df4c23f1803179bfba2171",
          "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
          "paragraph_id": "para-93e19177f03a53f10a0c01c50cc0c1f4",
          "start": 25,
          "end": 41,
          "text": "site-37715495-07"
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
        "option": "option-9cf39181f43a15a7127184442cb076d7",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-1ab69c456674ef49cfca4793daf0519d",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-5101fc307bdf7e93ec2163e19163b3a2",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-84d1fa8a1efc67f56b04541a516bd8eb",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-84d1fa8a1efc67f56b04541a516bd8eb",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-20b2b36cd3a6dd4c712f71d4ba806728",
    "answer": "option-3a2e5b2b8e0f06271d5c170e8def0505",
    "evidence": {
      "anchors": [
        {
          "id": "span-cbde5355feb52e571ce429465ac9f1ee",
          "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
          "paragraph_id": "para-4bb0957f33f66bad25564438c17a24a0",
          "start": 25,
          "end": 41,
          "text": "site-37715495-08"
        },
        {
          "id": "span-e2438e7b57aad51b634b62948a73fb61",
          "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
          "paragraph_id": "para-ccc78cd037dcc469b895894739b2eaec",
          "start": 0,
          "end": 41,
          "text": "The anchors hold markers site-37715495-02"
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
        "option": "option-3a2e5b2b8e0f06271d5c170e8def0505",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-83fdcdc6aeeef2a49e5320babe886085",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-5b6a9053eda87442e2156c6ef6242c73",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-efccb9c6d624e64b24ed7eac646966f9",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": {
      "requires_combination": false,
      "contributions": [
        {
          "paragraph": "para-4bb0957f33f66bad25564438c17a24a0",
          "contribution": "Synthetic contribution from i."
        },
        {
          "paragraph": "para-ccc78cd037dcc469b895894739b2eaec",
          "contribution": "Synthetic contribution from b."
        }
      ],
      "explanation": "One paragraph can answer this alone."
    },
    "author_answer": "option-3a2e5b2b8e0f06271d5c170e8def0505",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-20926c52d6d5edd9c9bbc9b671dc2934",
    "answer": "option-b2d9c3b1cc51e36f131153cce44e8725",
    "evidence": {
      "anchors": [
        {
          "id": "span-e55b7eeb7f594ac3145e64ff9e1f3c1f",
          "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
          "paragraph_id": "para-ecaa79bf823d207aaf99af9b4d197fd8",
          "start": 61,
          "end": 77,
          "text": "site-37715495-09"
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
        "option": "option-b2d9c3b1cc51e36f131153cce44e8725",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-40b58f86c07b5708c16c4111743182c2",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-9cd4bfa4c29bce6767c17d54d49b7fa0",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-b9518400261b965a2906f8830a71c8e6",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-b2d9c3b1cc51e36f131153cce44e8725",
    "key_agreement": true,
    "evidence_validation": "passed"
  }
]
```

### 2026-12-28 19:56:03 +0330 · review · independent-answers

[Event 48](events/000048-20261228-195603+0330-review-independent-answers.json)

```
[
  {
    "unit_id": "unit-d3746149bf237d9f56026d4d5bc36d2a",
    "answer": "site-37715495-00",
    "evidence": {
      "anchors": [
        {
          "id": "span-34daab6e3aae1460a7615799a91095ea",
          "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
          "paragraph_id": "para-ecaa79bf823d207aaf99af9b4d197fd8",
          "start": 25,
          "end": 41,
          "text": "site-37715495-00"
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
      "site-37715495-00"
    ],
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-c90025f7207b6bcd517bbc620ff65927",
    "answer": "site-37715495-01",
    "evidence": {
      "anchors": [
        {
          "id": "span-9dcd12b2012a9f67b3a1b393e0919030",
          "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
          "paragraph_id": "para-ecaa79bf823d207aaf99af9b4d197fd8",
          "start": 43,
          "end": 59,
          "text": "site-37715495-01"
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
      "site-37715495-01"
    ],
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-c8bbd81eecd1049b48e85a7621071376",
    "answer": "option-b06e8af8e0077bef3563e9c488b78853",
    "evidence": {
      "anchors": [
        {
          "id": "expression-d2e1cbdbe7fa22675511096a454f02e7",
          "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
          "paragraph_id": "para-ccc78cd037dcc469b895894739b2eaec",
          "start": 43,
          "end": 47,
          "text": "They"
        },
        {
          "id": "option-b06e8af8e0077bef3563e9c488b78853",
          "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
          "paragraph_id": "para-ccc78cd037dcc469b895894739b2eaec",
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
        "option": "option-b06e8af8e0077bef3563e9c488b78853",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-263f3dac6b6e5567630e1a384483c4f0",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-a8515e79ddea1e6630e056404a4532ec",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-a35466248d90f8a0bd40923607b62c35",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-b06e8af8e0077bef3563e9c488b78853",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-e81c7f25c625aa424440668507d4b35a",
    "answer": "option-920c55116278893b36069f7590a8eda4",
    "evidence": {
      "anchors": [
        {
          "id": "span-1ab39f456d7535681f86869d993fe2f0",
          "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
          "paragraph_id": "para-0dbb3e20e2e6091d0618ac6866c58094",
          "start": 25,
          "end": 41,
          "text": "site-37715495-03"
        },
        {
          "id": "span-570fffa3bd30b3a0b3b8d2af20cb8a86",
          "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
          "paragraph_id": "para-85acb7e7e9acf4a0248edec514c62098",
          "start": 0,
          "end": 41,
          "text": "The anchors hold markers site-37715495-05"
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
        "option": "option-920c55116278893b36069f7590a8eda4",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-ce3f7516f4bbe200da8bb06a113e8039",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-fef7933b0eaf7fa5fe731dc311d5585e",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-11fff45369900c05f8c708195a33d8c4",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-920c55116278893b36069f7590a8eda4",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-8be27d230ce931e7fe0520c8ab9c82be",
    "answer": "option-e4c9157f485957442ecb0adfb086266d",
    "evidence": {
      "anchors": [
        {
          "id": "span-c90d0d11828f20c25501adb2da3e1460",
          "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
          "paragraph_id": "para-6f602e3f6241d8beb46b820c5ac012d6",
          "start": 25,
          "end": 41,
          "text": "site-37715495-04"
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
        "option": "option-e4c9157f485957442ecb0adfb086266d",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-0f6e3edad320f0de74644f441adaff18",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-514cacdf4cd2561c54c0cbbf23c49531",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-646ac56955838da9d28ac1cbe2e49d98",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-e4c9157f485957442ecb0adfb086266d",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-1c898abd93defd784dc1d2911b977a80",
    "answer": "option-0f6e3edad320f0de74644f441adaff18",
    "evidence": {
      "anchors": [
        {
          "id": "span-91d44ee04a7c6f88dc04eaad9ecb9667",
          "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
          "paragraph_id": "para-85acb7e7e9acf4a0248edec514c62098",
          "start": 25,
          "end": 41,
          "text": "site-37715495-05"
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
        "option": "option-e4c9157f485957442ecb0adfb086266d",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-0f6e3edad320f0de74644f441adaff18",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-514cacdf4cd2561c54c0cbbf23c49531",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-646ac56955838da9d28ac1cbe2e49d98",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-0f6e3edad320f0de74644f441adaff18",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-c00fd2133f07e3934b344a9f771a1949",
    "answer": "option-5101fc307bdf7e93ec2163e19163b3a2",
    "evidence": {
      "anchors": [
        {
          "id": "span-c284461ee28d458c74a4a14c337dfbe8",
          "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
          "paragraph_id": "para-dd3b0fc56e87a38ae88c5a85293bd635",
          "start": 25,
          "end": 41,
          "text": "site-37715495-06"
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
        "option": "option-9cf39181f43a15a7127184442cb076d7",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-1ab69c456674ef49cfca4793daf0519d",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-5101fc307bdf7e93ec2163e19163b3a2",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-84d1fa8a1efc67f56b04541a516bd8eb",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-5101fc307bdf7e93ec2163e19163b3a2",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-b91935edec5e5a2c265f933878625a20",
    "answer": "option-84d1fa8a1efc67f56b04541a516bd8eb",
    "evidence": {
      "anchors": [
        {
          "id": "span-454124d1c517aa8163b8ee25d56919e0",
          "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
          "paragraph_id": "para-93e19177f03a53f10a0c01c50cc0c1f4",
          "start": 25,
          "end": 41,
          "text": "site-37715495-07"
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
        "option": "option-9cf39181f43a15a7127184442cb076d7",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-1ab69c456674ef49cfca4793daf0519d",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-5101fc307bdf7e93ec2163e19163b3a2",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-84d1fa8a1efc67f56b04541a516bd8eb",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-84d1fa8a1efc67f56b04541a516bd8eb",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-20b2b36cd3a6dd4c712f71d4ba806728",
    "answer": "option-3a2e5b2b8e0f06271d5c170e8def0505",
    "evidence": {
      "anchors": [
        {
          "id": "span-fc276f781ae1cd5129bb04bd734935b3",
          "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
          "paragraph_id": "para-4bb0957f33f66bad25564438c17a24a0",
          "start": 25,
          "end": 41,
          "text": "site-37715495-08"
        },
        {
          "id": "span-02cb136d96395df3b33f2fb7e0d1694c",
          "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
          "paragraph_id": "para-ccc78cd037dcc469b895894739b2eaec",
          "start": 0,
          "end": 41,
          "text": "The anchors hold markers site-37715495-02"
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
        "option": "option-3a2e5b2b8e0f06271d5c170e8def0505",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-83fdcdc6aeeef2a49e5320babe886085",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-5b6a9053eda87442e2156c6ef6242c73",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-efccb9c6d624e64b24ed7eac646966f9",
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
          "paragraph": "para-4bb0957f33f66bad25564438c17a24a0",
          "contribution": "Synthetic contribution from i."
        },
        {
          "paragraph": "para-ccc78cd037dcc469b895894739b2eaec",
          "contribution": "Synthetic contribution from b."
        }
      ],
      "explanation": "Synthetic fixture combines the specified contributions."
    },
    "author_answer": "option-3a2e5b2b8e0f06271d5c170e8def0505",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-20926c52d6d5edd9c9bbc9b671dc2934",
    "answer": "option-b2d9c3b1cc51e36f131153cce44e8725",
    "evidence": {
      "anchors": [
        {
          "id": "span-20c97fe0c9c8468359625e1efae2b1ff",
          "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
          "paragraph_id": "para-ecaa79bf823d207aaf99af9b4d197fd8",
          "start": 61,
          "end": 77,
          "text": "site-37715495-09"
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
        "option": "option-b2d9c3b1cc51e36f131153cce44e8725",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-40b58f86c07b5708c16c4111743182c2",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-9cd4bfa4c29bce6767c17d54d49b7fa0",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-b9518400261b965a2906f8830a71c8e6",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-b2d9c3b1cc51e36f131153cce44e8725",
    "key_agreement": true,
    "evidence_validation": "passed"
  }
]
```

## Reviews

### 2026-12-28 19:56:02 +0330 · review · operation-started

[Event 24](events/000024-20261228-195602+0330-review-operation-started.json)

```
{
  "module_id": "bbb76c32-f8e4-49b6-933e-03634902ed6a",
  "operation": "review",
  "request": {
    "public": {
      "passages": [
        {
          "id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
          "slot": "passage-a",
          "band": "C1",
          "genre": "analytical_essay",
          "topic": "public communication",
          "purpose": "information_and_argument",
          "title": "site-37715495",
          "paragraphs": [
            {
              "id": "para-ecaa79bf823d207aaf99af9b4d197fd8",
              "ref": "a",
              "text": "The anchors hold markers site-37715495-00, site-37715495-01, site-37715495-09. 742356: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 3908949: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 5390372: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 466812: The sandbank shifts south after storms, closing a channel that once reached the estuary. 7507401 3732158 4439975 3541017 9318729 7319463"
            },
            {
              "id": "para-ccc78cd037dcc469b895894739b2eaec",
              "ref": "b",
              "text": "The anchors hold markers site-37715495-02. They are sunk. The ropes and the sails are dry, and the oars are ready. 7974587: The sandbank shifts south after storms, closing a channel that once reached the estuary. 5715188: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 9243817: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 924916 1772224 1661333 8483150 1162387 383785 3921410 3951371 9134311 8390317 7480097 3536652"
            },
            {
              "id": "para-25ddee68e206f8175e826e6692fe6b96",
              "ref": "c",
              "text": "The anchors hold markers site-37715495-02. 7124888: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 7404028: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 161914: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 7458186: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 385183 4638162 179787 4566391 1215070 4172 1183949 1856224 1855199 733629 654361 9111996 8994465"
            },
            {
              "id": "para-0dbb3e20e2e6091d0618ac6866c58094",
              "ref": "d",
              "text": "The anchors hold markers site-37715495-03. 3709771: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 4773714: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 1412033: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3934172: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 6949170 9895057 4114776 8818814 8217163 7488560 3924583 6439667 6293613 9666809 8359023"
            },
            {
              "id": "para-6f602e3f6241d8beb46b820c5ac012d6",
              "ref": "e",
              "text": "The anchors hold markers site-37715495-04. 6072292: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 2814556: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 6549149: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 5684378: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 6102179 9733349 17203 1082486 3902940 4838364 9197738"
            },
            {
              "id": "para-85acb7e7e9acf4a0248edec514c62098",
              "ref": "f",
              "text": "The anchors hold markers site-37715495-05. 1068170: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 2822866: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 3989079: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 8830310: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 8358823 84575 6449679 5008209 4151768 8765014 44218 9447198 1885455 9037772 6178764 1910274"
            },
            {
              "id": "para-dd3b0fc56e87a38ae88c5a85293bd635",
              "ref": "g",
              "text": "The anchors hold markers site-37715495-06. 5090864: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 5917323: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 7761625: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1399960: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 1614766 2024350 3825783 5216288 3375406 7479566"
            },
            {
              "id": "para-93e19177f03a53f10a0c01c50cc0c1f4",
              "ref": "h",
              "text": "The anchors hold markers site-37715495-07. 3340847: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 7498370: The sandbank shifts south after storms, closing a channel that once reached the estuary. 1097527: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 9525318: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 2477560 6528209 9795737 950886 1295553 9601439 1914593 5162758 10616 69644 5066532"
            },
            {
              "id": "para-4bb0957f33f66bad25564438c17a24a0",
              "ref": "i",
              "text": "The anchors hold markers site-37715495-08. 586792: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 6505032: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 2339531: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 9689371: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 2681971 7563465 3985761 6611012 2171033 6333581 8401926"
            }
          ],
          "groups": [
            {
              "ref": "g-d",
              "reuse": false,
              "options": [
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
                },
                {
                  "ref": "a",
                  "text": "Option a"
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
                },
                {
                  "ref": "a",
                  "text": "Option a"
                }
              ],
              "instructions": "Complete the task.",
              "headers": "[redacted]"
            }
          ],
          "sentences": [
            {
              "ref": "a",
              "text": "[a1] The anchors hold markers site-37715495-00, site-37715495-01, site-37715495-09. [a2] 742356: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. [a3] 3908949: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [a4] 5390372: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [a5] 466812: The sandbank shifts south after storms, closing a channel that once reached the estuary. [a6] 7507401 3732158 4439975 3541017 9318729 7319463"
            },
            {
              "ref": "b",
              "text": "[b1] The anchors hold markers site-37715495-02. [b2] They are sunk. [b3] The ropes and the sails are dry, and the oars are ready. [b4] 7974587: The sandbank shifts south after storms, closing a channel that once reached the estuary. [b5] 5715188: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [b6] 9243817: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [b7] 924916 1772224 1661333 8483150 1162387 383785 3921410 3951371 9134311 8390317 7480097 3536652"
            },
            {
              "ref": "c",
              "text": "[c1] The anchors hold markers site-37715495-02. [c2] 7124888: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. [c3] 7404028: Buoys remain useful after sunset because reflective panels catch a flashlight beam. [c4] 161914: Buoys remain useful after sunset because reflective panels catch a flashlight beam. [c5] 7458186: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [c6] 385183 4638162 179787 4566391 1215070 4172 1183949 1856224 1855199 733629 654361 9111996 8994465"
            },
            {
              "ref": "d",
              "text": "[d1] The anchors hold markers site-37715495-03. [d2] 3709771: Buoys remain useful after sunset because reflective panels catch a flashlight beam. [d3] 4773714: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [d4] 1412033: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [d5] 3934172: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. [d6] 6949170 9895057 4114776 8818814 8217163 7488560 3924583 6439667 6293613 9666809 8359023"
            },
            {
              "ref": "e",
              "text": "[e1] The anchors hold markers site-37715495-04. [e2] 6072292: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. [e3] 2814556: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. [e4] 6549149: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. [e5] 5684378: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [e6] 6102179 9733349 17203 1082486 3902940 4838364 9197738"
            },
            {
              "ref": "f",
              "text": "[f1] The anchors hold markers site-37715495-05. [f2] 1068170: Buoys remain useful after sunset because reflective panels catch a flashlight beam. [f3] 2822866: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [f4] 3989079: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [f5] 8830310: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. [f6] 8358823 84575 6449679 5008209 4151768 8765014 44218 9447198 1885455 9037772 6178764 1910274"
            },
            {
              "ref": "g",
              "text": "[g1] The anchors hold markers site-37715495-06. [g2] 5090864: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. [g3] 5917323: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. [g4] 7761625: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. [g5] 1399960: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. [g6] 1614766 2024350 3825783 5216288 3375406 7479566"
            },
            {
              "ref": "h",
              "text": "[h1] The anchors hold markers site-37715495-07. [h2] 3340847: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [h3] 7498370: The sandbank shifts south after storms, closing a channel that once reached the estuary. [h4] 1097527: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [h5] 9525318: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. [h6] 2477560 6528209 9795737 950886 1295553 9601439 1914593 5162758 10616 69644 5066532"
            },
            {
              "ref": "i",
              "text": "[i1] The anchors hold markers site-37715495-08. [i2] 586792: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [i3] 6505032: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [i4] 2339531: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [i5] 9689371: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. [i6] 2681971 7563465 3985761 6611012 2171033 6333581 8401926"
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
          "passage_version": "d1ff65684ef0a5f3ca6059f70d4eed00cae14fc405eeac84f08ba59aff9115e4"
        }
      ],
      "questions": [
        {
          "id": "unit-d3746149bf237d9f56026d4d5bc36d2a",
          "slot": "q-a-1",
          "family": "SHORT_ANSWER",
          "prompt": "What site-37715495 detail appears at number 1?",
          "competency": "R02",
          "passage": "passage-a",
          "difficulty": "A1",
          "max_words": 4,
          "contextual_scope": "opening"
        },
        {
          "id": "unit-c90025f7207b6bcd517bbc620ff65927",
          "slot": "q-a-2",
          "family": "SHORT_ANSWER",
          "prompt": "What site-37715495 detail appears at number 2?",
          "competency": "R02",
          "passage": "passage-a",
          "difficulty": "A1",
          "max_words": 4,
          "contextual_scope": "opening"
        },
        {
          "id": "unit-c8bbd81eecd1049b48e85a7621071376",
          "slot": "q-a-3",
          "family": "REFERENCE_IDENTIFICATION",
          "prompt": "In paragraph B, what does “They” refer to?",
          "competency": "R06",
          "passage": "passage-a",
          "difficulty": "A2",
          "options": [
            {
              "ref": "b",
              "text": "The ropes"
            },
            {
              "ref": "d",
              "text": "the oars"
            },
            {
              "ref": "c",
              "text": "the sails"
            },
            {
              "ref": "a",
              "text": "The anchors"
            }
          ],
          "expression": {
            "paragraph": "b",
            "text": "They"
          },
          "contextual_scope": "target_and_antecedent"
        },
        {
          "id": "unit-e81c7f25c625aa424440668507d4b35a",
          "slot": "q-a-4",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-37715495 detail appears at number 4?",
          "competency": "R01",
          "passage": "passage-a",
          "difficulty": "B1",
          "options": [
            {
              "ref": "d",
              "text": "Option d"
            },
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
            }
          ],
          "contextual_scope": "whole_passage"
        },
        {
          "id": "unit-8be27d230ce931e7fe0520c8ab9c82be",
          "slot": "q-a-5",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-37715495 detail appears at number 5?",
          "competency": "R08",
          "passage": "passage-a",
          "difficulty": "B2",
          "group": "g-d",
          "contextual_scope": "contextual"
        },
        {
          "id": "unit-1c898abd93defd784dc1d2911b977a80",
          "slot": "q-a-6",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-37715495 detail appears at number 6?",
          "competency": "R05",
          "passage": "passage-a",
          "difficulty": "B2",
          "group": "g-d",
          "contextual_scope": "contextual"
        },
        {
          "id": "unit-c00fd2133f07e3934b344a9f771a1949",
          "slot": "q-a-7",
          "family": "MATCHING_FEATURES",
          "prompt": "What site-37715495 detail appears at number 7?",
          "competency": "R07",
          "passage": "passage-a",
          "difficulty": "C1",
          "group": "g-e",
          "contextual_scope": "whole_passage_search"
        },
        {
          "id": "unit-b91935edec5e5a2c265f933878625a20",
          "slot": "q-a-8",
          "family": "MATCHING_FEATURES",
          "prompt": "What site-37715495 detail appears at number 8?",
          "competency": "R04",
          "passage": "passage-a",
          "difficulty": "C1",
          "group": "g-e",
          "contextual_scope": "contextual"
        },
        {
          "id": "unit-20b2b36cd3a6dd4c712f71d4ba806728",
          "slot": "q-a-9",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-37715495 detail appears at number 9?",
          "competency": "R09",
          "passage": "passage-a",
          "difficulty": "C2",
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
          "contextual_scope": "cross_paragraph"
        },
        {
          "id": "unit-20926c52d6d5edd9c9bbc9b671dc2934",
          "slot": "q-a-10",
          "family": "VOCABULARY_IN_CONTEXT",
          "prompt": "What site-37715495 detail appears at number 10?",
          "competency": "R03",
          "passage": "passage-a",
          "difficulty": "C2",
          "options": [
            {
              "ref": "b",
              "text": "Option b"
            },
            {
              "ref": "c",
              "text": "Option c"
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
          "contextual_scope": "contextual"
        }
      ]
    }
  }
}
```

### 2026-12-28 19:56:02 +0330 · review · decoded-response

[Event 25](events/000025-20261228-195602+0330-review-decoded-response.json)

```
{
  "units": [
    {
      "family": "SHORT_ANSWER",
      "question": "q-a-1",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "site-37715495-00",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-37715495-00"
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
      "answer": "site-37715495-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-37715495-01"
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
            "text": "site-37715495-03"
          },
          {
            "paragraph": "f",
            "text": "The anchors hold markers site-37715495-05"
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
            "text": "site-37715495-04"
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
            "text": "site-37715495-05"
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
            "text": "site-37715495-06"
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
            "text": "site-37715495-07"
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
            "text": "site-37715495-08"
          },
          {
            "paragraph": "b",
            "text": "The anchors hold markers site-37715495-02"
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
        "requires_combination": false,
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
        "explanation": "One paragraph can answer this alone."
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
            "text": "site-37715495-09"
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

### 2026-12-28 19:56:02 +0330 · review · normalized-response

[Event 26](events/000026-20261228-195602+0330-review-normalized-response.json)

```
{
  "units": [
    {
      "family": "SHORT_ANSWER",
      "question": "q-a-1",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "site-37715495-00",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-37715495-00"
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
      "answer": "site-37715495-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-37715495-01"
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
            "text": "site-37715495-03"
          },
          {
            "paragraph": "f",
            "text": "The anchors hold markers site-37715495-05"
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
            "text": "site-37715495-04"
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
            "text": "site-37715495-05"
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
            "text": "site-37715495-06"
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
            "text": "site-37715495-07"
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
            "text": "site-37715495-08"
          },
          {
            "paragraph": "b",
            "text": "The anchors hold markers site-37715495-02"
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
        "requires_combination": false,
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
        "explanation": "One paragraph can answer this alone."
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
            "text": "site-37715495-09"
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

### 2026-12-28 19:56:02 +0330 · review · validated-response

[Event 27](events/000027-20261228-195602+0330-review-validated-response.json)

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
      "answer": "site-37715495-00",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-37715495-00"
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
      "answer": "site-37715495-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-37715495-01"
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
            "text": "site-37715495-03"
          },
          {
            "paragraph": "f",
            "text": "The anchors hold markers site-37715495-05"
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
            "text": "site-37715495-04"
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
            "text": "site-37715495-05"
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
            "text": "site-37715495-06"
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
            "text": "site-37715495-07"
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
        "requires_combination": false,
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
        "explanation": "One paragraph can answer this alone."
      },
      "family": "MULTIPLE_CHOICE",
      "question": "q-a-9",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "i",
            "text": "site-37715495-08"
          },
          {
            "paragraph": "b",
            "text": "The anchors hold markers site-37715495-02"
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
            "text": "site-37715495-09"
          }
        ],
        "sentence_ids": []
      }
    }
  ]
}
```

### 2026-12-28 19:56:03 +0330 · review · canonical-review

[Event 30](events/000030-20261228-195603+0330-review-canonical-review.json)

```
{
  "contract_id": "reading-module-review",
  "contract_version": "2.6.0",
  "units": [
    {
      "unit_id": "unit-d3746149bf237d9f56026d4d5bc36d2a",
      "answer": "site-37715495-00",
      "evidence": {
        "anchors": [
          {
            "id": "span-0106720323eb67b0fcf239f7485e7c62",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-ecaa79bf823d207aaf99af9b4d197fd8",
            "start": 25,
            "end": 41,
            "text": "site-37715495-00"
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
      "unit_id": "unit-c90025f7207b6bcd517bbc620ff65927",
      "answer": "site-37715495-01",
      "evidence": {
        "anchors": [
          {
            "id": "span-1a01d95658db533ee02defe179715bf7",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-ecaa79bf823d207aaf99af9b4d197fd8",
            "start": 43,
            "end": 59,
            "text": "site-37715495-01"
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
      "unit_id": "unit-c8bbd81eecd1049b48e85a7621071376",
      "answer": "option-b06e8af8e0077bef3563e9c488b78853",
      "evidence": {
        "anchors": [
          {
            "id": "expression-d2e1cbdbe7fa22675511096a454f02e7",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-ccc78cd037dcc469b895894739b2eaec",
            "start": 43,
            "end": 47,
            "text": "They"
          },
          {
            "id": "option-b06e8af8e0077bef3563e9c488b78853",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-ccc78cd037dcc469b895894739b2eaec",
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
          "option": "option-b06e8af8e0077bef3563e9c488b78853",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-263f3dac6b6e5567630e1a384483c4f0",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-a8515e79ddea1e6630e056404a4532ec",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-a35466248d90f8a0bd40923607b62c35",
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
      "unit_id": "unit-e81c7f25c625aa424440668507d4b35a",
      "answer": "option-920c55116278893b36069f7590a8eda4",
      "evidence": {
        "anchors": [
          {
            "id": "span-2c13735ab7d738280ed1d25ec9e01475",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-0dbb3e20e2e6091d0618ac6866c58094",
            "start": 25,
            "end": 41,
            "text": "site-37715495-03"
          },
          {
            "id": "span-44d7f4bd06e98173f76889d9511b0ed5",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-85acb7e7e9acf4a0248edec514c62098",
            "start": 0,
            "end": 41,
            "text": "The anchors hold markers site-37715495-05"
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
          "option": "option-920c55116278893b36069f7590a8eda4",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-ce3f7516f4bbe200da8bb06a113e8039",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-fef7933b0eaf7fa5fe731dc311d5585e",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-11fff45369900c05f8c708195a33d8c4",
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
      "unit_id": "unit-8be27d230ce931e7fe0520c8ab9c82be",
      "answer": "option-e4c9157f485957442ecb0adfb086266d",
      "evidence": {
        "anchors": [
          {
            "id": "span-a2b1f487015754e187a4d9005271f89f",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-6f602e3f6241d8beb46b820c5ac012d6",
            "start": 25,
            "end": 41,
            "text": "site-37715495-04"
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
          "option": "option-e4c9157f485957442ecb0adfb086266d",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-0f6e3edad320f0de74644f441adaff18",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-514cacdf4cd2561c54c0cbbf23c49531",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-646ac56955838da9d28ac1cbe2e49d98",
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
      "unit_id": "unit-1c898abd93defd784dc1d2911b977a80",
      "answer": "option-0f6e3edad320f0de74644f441adaff18",
      "evidence": {
        "anchors": [
          {
            "id": "span-2ceddeeb49307c396d0f4234d0c8f8f2",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-85acb7e7e9acf4a0248edec514c62098",
            "start": 25,
            "end": 41,
            "text": "site-37715495-05"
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
          "option": "option-e4c9157f485957442ecb0adfb086266d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-0f6e3edad320f0de74644f441adaff18",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-514cacdf4cd2561c54c0cbbf23c49531",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-646ac56955838da9d28ac1cbe2e49d98",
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
      "unit_id": "unit-c00fd2133f07e3934b344a9f771a1949",
      "answer": "option-5101fc307bdf7e93ec2163e19163b3a2",
      "evidence": {
        "anchors": [
          {
            "id": "span-f1586cec79bd825c6623850629231a6c",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-dd3b0fc56e87a38ae88c5a85293bd635",
            "start": 25,
            "end": 41,
            "text": "site-37715495-06"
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
          "option": "option-9cf39181f43a15a7127184442cb076d7",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-1ab69c456674ef49cfca4793daf0519d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-5101fc307bdf7e93ec2163e19163b3a2",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-84d1fa8a1efc67f56b04541a516bd8eb",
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
      "unit_id": "unit-b91935edec5e5a2c265f933878625a20",
      "answer": "option-84d1fa8a1efc67f56b04541a516bd8eb",
      "evidence": {
        "anchors": [
          {
            "id": "span-4e1ee2e958df4c23f1803179bfba2171",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-93e19177f03a53f10a0c01c50cc0c1f4",
            "start": 25,
            "end": 41,
            "text": "site-37715495-07"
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
          "option": "option-9cf39181f43a15a7127184442cb076d7",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-1ab69c456674ef49cfca4793daf0519d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-5101fc307bdf7e93ec2163e19163b3a2",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-84d1fa8a1efc67f56b04541a516bd8eb",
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
      "unit_id": "unit-20b2b36cd3a6dd4c712f71d4ba806728",
      "answer": "option-3a2e5b2b8e0f06271d5c170e8def0505",
      "evidence": {
        "anchors": [
          {
            "id": "span-cbde5355feb52e571ce429465ac9f1ee",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-4bb0957f33f66bad25564438c17a24a0",
            "start": 25,
            "end": 41,
            "text": "site-37715495-08"
          },
          {
            "id": "span-e2438e7b57aad51b634b62948a73fb61",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-ccc78cd037dcc469b895894739b2eaec",
            "start": 0,
            "end": 41,
            "text": "The anchors hold markers site-37715495-02"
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
          "option": "option-3a2e5b2b8e0f06271d5c170e8def0505",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-83fdcdc6aeeef2a49e5320babe886085",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-5b6a9053eda87442e2156c6ef6242c73",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-efccb9c6d624e64b24ed7eac646966f9",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d."
        }
      ],
      "synthesis": {
        "requires_combination": false,
        "contributions": [
          {
            "paragraph": "para-4bb0957f33f66bad25564438c17a24a0",
            "contribution": "Synthetic contribution from i."
          },
          {
            "paragraph": "para-ccc78cd037dcc469b895894739b2eaec",
            "contribution": "Synthetic contribution from b."
          }
        ],
        "explanation": "One paragraph can answer this alone."
      }
    },
    {
      "unit_id": "unit-20926c52d6d5edd9c9bbc9b671dc2934",
      "answer": "option-b2d9c3b1cc51e36f131153cce44e8725",
      "evidence": {
        "anchors": [
          {
            "id": "span-e55b7eeb7f594ac3145e64ff9e1f3c1f",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-ecaa79bf823d207aaf99af9b4d197fd8",
            "start": 61,
            "end": 77,
            "text": "site-37715495-09"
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
          "option": "option-b2d9c3b1cc51e36f131153cce44e8725",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-40b58f86c07b5708c16c4111743182c2",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-9cd4bfa4c29bce6767c17d54d49b7fa0",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-b9518400261b965a2906f8830a71c8e6",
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
      "unit_id": "unit-d3746149bf237d9f56026d4d5bc36d2a",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-c90025f7207b6bcd517bbc620ff65927",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-c8bbd81eecd1049b48e85a7621071376",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-e81c7f25c625aa424440668507d4b35a",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-8be27d230ce931e7fe0520c8ab9c82be",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-1c898abd93defd784dc1d2911b977a80",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-c00fd2133f07e3934b344a9f771a1949",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-b91935edec5e5a2c265f933878625a20",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-20b2b36cd3a6dd4c712f71d4ba806728",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-20926c52d6d5edd9c9bbc9b671dc2934",
      "source": "reviewer_selected"
    }
  ]
}
```

### 2026-12-28 19:56:03 +0330 · review · question-dependencies

[Event 31](events/000031-20261228-195603+0330-review-question-dependencies.json)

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

### 2026-12-28 19:56:03 +0330 · review · operation-started

[Event 43](events/000043-20261228-195603+0330-review-operation-started.json)

```
{
  "module_id": "0a906245-ecb2-407f-a705-12f045cd0675",
  "operation": "review",
  "request": {
    "public": {
      "passages": [
        {
          "id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
          "slot": "passage-a",
          "band": "C1",
          "genre": "analytical_essay",
          "topic": "public communication",
          "purpose": "information_and_argument",
          "title": "site-37715495",
          "paragraphs": [
            {
              "id": "para-ecaa79bf823d207aaf99af9b4d197fd8",
              "ref": "a",
              "text": "The anchors hold markers site-37715495-00, site-37715495-01, site-37715495-09. 742356: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 3908949: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 5390372: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 466812: The sandbank shifts south after storms, closing a channel that once reached the estuary. 7507401 3732158 4439975 3541017 9318729 7319463"
            },
            {
              "id": "para-ccc78cd037dcc469b895894739b2eaec",
              "ref": "b",
              "text": "The anchors hold markers site-37715495-02. They are sunk. The ropes and the sails are dry, and the oars are ready. 7974587: The sandbank shifts south after storms, closing a channel that once reached the estuary. 5715188: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 9243817: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 924916 1772224 1661333 8483150 1162387 383785 3921410 3951371 9134311 8390317 7480097 3536652"
            },
            {
              "id": "para-25ddee68e206f8175e826e6692fe6b96",
              "ref": "c",
              "text": "The anchors hold markers site-37715495-02. 7124888: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 7404028: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 161914: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 7458186: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 385183 4638162 179787 4566391 1215070 4172 1183949 1856224 1855199 733629 654361 9111996 8994465"
            },
            {
              "id": "para-0dbb3e20e2e6091d0618ac6866c58094",
              "ref": "d",
              "text": "The anchors hold markers site-37715495-03. 3709771: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 4773714: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 1412033: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3934172: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 6949170 9895057 4114776 8818814 8217163 7488560 3924583 6439667 6293613 9666809 8359023"
            },
            {
              "id": "para-6f602e3f6241d8beb46b820c5ac012d6",
              "ref": "e",
              "text": "The anchors hold markers site-37715495-04. 6072292: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 2814556: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 6549149: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 5684378: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 6102179 9733349 17203 1082486 3902940 4838364 9197738"
            },
            {
              "id": "para-85acb7e7e9acf4a0248edec514c62098",
              "ref": "f",
              "text": "The anchors hold markers site-37715495-05. 1068170: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 2822866: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 3989079: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 8830310: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 8358823 84575 6449679 5008209 4151768 8765014 44218 9447198 1885455 9037772 6178764 1910274"
            },
            {
              "id": "para-dd3b0fc56e87a38ae88c5a85293bd635",
              "ref": "g",
              "text": "The anchors hold markers site-37715495-06. 5090864: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 5917323: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 7761625: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1399960: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 1614766 2024350 3825783 5216288 3375406 7479566"
            },
            {
              "id": "para-93e19177f03a53f10a0c01c50cc0c1f4",
              "ref": "h",
              "text": "The anchors hold markers site-37715495-07. 3340847: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 7498370: The sandbank shifts south after storms, closing a channel that once reached the estuary. 1097527: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 9525318: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 2477560 6528209 9795737 950886 1295553 9601439 1914593 5162758 10616 69644 5066532"
            },
            {
              "id": "para-4bb0957f33f66bad25564438c17a24a0",
              "ref": "i",
              "text": "The anchors hold markers site-37715495-08. 586792: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 6505032: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 2339531: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 9689371: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 2681971 7563465 3985761 6611012 2171033 6333581 8401926"
            }
          ],
          "groups": [
            {
              "ref": "g-d",
              "reuse": false,
              "options": [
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
                },
                {
                  "ref": "a",
                  "text": "Option a"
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
                },
                {
                  "ref": "a",
                  "text": "Option a"
                }
              ],
              "instructions": "Complete the task.",
              "headers": "[redacted]"
            }
          ],
          "sentences": [
            {
              "ref": "a",
              "text": "[a1] The anchors hold markers site-37715495-00, site-37715495-01, site-37715495-09. [a2] 742356: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. [a3] 3908949: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [a4] 5390372: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [a5] 466812: The sandbank shifts south after storms, closing a channel that once reached the estuary. [a6] 7507401 3732158 4439975 3541017 9318729 7319463"
            },
            {
              "ref": "b",
              "text": "[b1] The anchors hold markers site-37715495-02. [b2] They are sunk. [b3] The ropes and the sails are dry, and the oars are ready. [b4] 7974587: The sandbank shifts south after storms, closing a channel that once reached the estuary. [b5] 5715188: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [b6] 9243817: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [b7] 924916 1772224 1661333 8483150 1162387 383785 3921410 3951371 9134311 8390317 7480097 3536652"
            },
            {
              "ref": "c",
              "text": "[c1] The anchors hold markers site-37715495-02. [c2] 7124888: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. [c3] 7404028: Buoys remain useful after sunset because reflective panels catch a flashlight beam. [c4] 161914: Buoys remain useful after sunset because reflective panels catch a flashlight beam. [c5] 7458186: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [c6] 385183 4638162 179787 4566391 1215070 4172 1183949 1856224 1855199 733629 654361 9111996 8994465"
            },
            {
              "ref": "d",
              "text": "[d1] The anchors hold markers site-37715495-03. [d2] 3709771: Buoys remain useful after sunset because reflective panels catch a flashlight beam. [d3] 4773714: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [d4] 1412033: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [d5] 3934172: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. [d6] 6949170 9895057 4114776 8818814 8217163 7488560 3924583 6439667 6293613 9666809 8359023"
            },
            {
              "ref": "e",
              "text": "[e1] The anchors hold markers site-37715495-04. [e2] 6072292: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. [e3] 2814556: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. [e4] 6549149: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. [e5] 5684378: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [e6] 6102179 9733349 17203 1082486 3902940 4838364 9197738"
            },
            {
              "ref": "f",
              "text": "[f1] The anchors hold markers site-37715495-05. [f2] 1068170: Buoys remain useful after sunset because reflective panels catch a flashlight beam. [f3] 2822866: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [f4] 3989079: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [f5] 8830310: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. [f6] 8358823 84575 6449679 5008209 4151768 8765014 44218 9447198 1885455 9037772 6178764 1910274"
            },
            {
              "ref": "g",
              "text": "[g1] The anchors hold markers site-37715495-06. [g2] 5090864: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. [g3] 5917323: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. [g4] 7761625: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. [g5] 1399960: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. [g6] 1614766 2024350 3825783 5216288 3375406 7479566"
            },
            {
              "ref": "h",
              "text": "[h1] The anchors hold markers site-37715495-07. [h2] 3340847: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [h3] 7498370: The sandbank shifts south after storms, closing a channel that once reached the estuary. [h4] 1097527: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [h5] 9525318: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. [h6] 2477560 6528209 9795737 950886 1295553 9601439 1914593 5162758 10616 69644 5066532"
            },
            {
              "ref": "i",
              "text": "[i1] The anchors hold markers site-37715495-08. [i2] 586792: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [i3] 6505032: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [i4] 2339531: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [i5] 9689371: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. [i6] 2681971 7563465 3985761 6611012 2171033 6333581 8401926"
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
          "passage_version": "d1ff65684ef0a5f3ca6059f70d4eed00cae14fc405eeac84f08ba59aff9115e4"
        }
      ],
      "questions": [
        {
          "id": "unit-d3746149bf237d9f56026d4d5bc36d2a",
          "slot": "q-a-1",
          "family": "SHORT_ANSWER",
          "prompt": "What site-37715495 detail appears at number 1?",
          "competency": "R02",
          "passage": "passage-a",
          "difficulty": "A1",
          "max_words": 4,
          "contextual_scope": "opening"
        },
        {
          "id": "unit-c90025f7207b6bcd517bbc620ff65927",
          "slot": "q-a-2",
          "family": "SHORT_ANSWER",
          "prompt": "What site-37715495 detail appears at number 2?",
          "competency": "R02",
          "passage": "passage-a",
          "difficulty": "A1",
          "max_words": 4,
          "contextual_scope": "opening"
        },
        {
          "id": "unit-c8bbd81eecd1049b48e85a7621071376",
          "slot": "q-a-3",
          "family": "REFERENCE_IDENTIFICATION",
          "prompt": "In paragraph B, what does “They” refer to?",
          "competency": "R06",
          "passage": "passage-a",
          "difficulty": "A2",
          "options": [
            {
              "ref": "b",
              "text": "The ropes"
            },
            {
              "ref": "d",
              "text": "the oars"
            },
            {
              "ref": "c",
              "text": "the sails"
            },
            {
              "ref": "a",
              "text": "The anchors"
            }
          ],
          "expression": {
            "paragraph": "b",
            "text": "They"
          },
          "contextual_scope": "target_and_antecedent"
        },
        {
          "id": "unit-e81c7f25c625aa424440668507d4b35a",
          "slot": "q-a-4",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-37715495 detail appears at number 4?",
          "competency": "R01",
          "passage": "passage-a",
          "difficulty": "B1",
          "options": [
            {
              "ref": "d",
              "text": "Option d"
            },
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
            }
          ],
          "contextual_scope": "whole_passage"
        },
        {
          "id": "unit-8be27d230ce931e7fe0520c8ab9c82be",
          "slot": "q-a-5",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-37715495 detail appears at number 5?",
          "competency": "R08",
          "passage": "passage-a",
          "difficulty": "B2",
          "group": "g-d",
          "contextual_scope": "contextual"
        },
        {
          "id": "unit-1c898abd93defd784dc1d2911b977a80",
          "slot": "q-a-6",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-37715495 detail appears at number 6?",
          "competency": "R05",
          "passage": "passage-a",
          "difficulty": "B2",
          "group": "g-d",
          "contextual_scope": "contextual"
        },
        {
          "id": "unit-c00fd2133f07e3934b344a9f771a1949",
          "slot": "q-a-7",
          "family": "MATCHING_FEATURES",
          "prompt": "What site-37715495 detail appears at number 7?",
          "competency": "R07",
          "passage": "passage-a",
          "difficulty": "C1",
          "group": "g-e",
          "contextual_scope": "whole_passage_search"
        },
        {
          "id": "unit-b91935edec5e5a2c265f933878625a20",
          "slot": "q-a-8",
          "family": "MATCHING_FEATURES",
          "prompt": "What site-37715495 detail appears at number 8?",
          "competency": "R04",
          "passage": "passage-a",
          "difficulty": "C1",
          "group": "g-e",
          "contextual_scope": "contextual"
        },
        {
          "id": "unit-20b2b36cd3a6dd4c712f71d4ba806728",
          "slot": "q-a-9",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-37715495 detail appears at number 9? Apply reading criterion 1.",
          "competency": "R09",
          "passage": "passage-a",
          "difficulty": "C2",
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
          "contextual_scope": "cross_paragraph"
        },
        {
          "id": "unit-20926c52d6d5edd9c9bbc9b671dc2934",
          "slot": "q-a-10",
          "family": "VOCABULARY_IN_CONTEXT",
          "prompt": "What site-37715495 detail appears at number 10?",
          "competency": "R03",
          "passage": "passage-a",
          "difficulty": "C2",
          "options": [
            {
              "ref": "b",
              "text": "Option b"
            },
            {
              "ref": "c",
              "text": "Option c"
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
          "contextual_scope": "contextual"
        }
      ]
    }
  }
}
```

### 2026-12-28 19:56:03 +0330 · review · decoded-response

[Event 44](events/000044-20261228-195603+0330-review-decoded-response.json)

```
{
  "units": [
    {
      "family": "SHORT_ANSWER",
      "question": "q-a-1",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "site-37715495-00",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-37715495-00"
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
      "answer": "site-37715495-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-37715495-01"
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
            "text": "site-37715495-03"
          },
          {
            "paragraph": "f",
            "text": "The anchors hold markers site-37715495-05"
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
            "text": "site-37715495-04"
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
            "text": "site-37715495-05"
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
            "text": "site-37715495-06"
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
            "text": "site-37715495-07"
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
            "text": "site-37715495-08"
          },
          {
            "paragraph": "b",
            "text": "The anchors hold markers site-37715495-02"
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
            "text": "site-37715495-09"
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

### 2026-12-28 19:56:03 +0330 · review · normalized-response

[Event 45](events/000045-20261228-195603+0330-review-normalized-response.json)

```
{
  "units": [
    {
      "family": "SHORT_ANSWER",
      "question": "q-a-1",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "site-37715495-00",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-37715495-00"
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
      "answer": "site-37715495-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-37715495-01"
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
            "text": "site-37715495-03"
          },
          {
            "paragraph": "f",
            "text": "The anchors hold markers site-37715495-05"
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
            "text": "site-37715495-04"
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
            "text": "site-37715495-05"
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
            "text": "site-37715495-06"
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
            "text": "site-37715495-07"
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
            "text": "site-37715495-08"
          },
          {
            "paragraph": "b",
            "text": "The anchors hold markers site-37715495-02"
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
            "text": "site-37715495-09"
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

### 2026-12-28 19:56:03 +0330 · review · validated-response

[Event 46](events/000046-20261228-195603+0330-review-validated-response.json)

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
      "answer": "site-37715495-00",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-37715495-00"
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
      "answer": "site-37715495-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-37715495-01"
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
            "text": "site-37715495-03"
          },
          {
            "paragraph": "f",
            "text": "The anchors hold markers site-37715495-05"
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
            "text": "site-37715495-04"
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
            "text": "site-37715495-05"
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
            "text": "site-37715495-06"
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
            "text": "site-37715495-07"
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
            "text": "site-37715495-08"
          },
          {
            "paragraph": "b",
            "text": "The anchors hold markers site-37715495-02"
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
            "text": "site-37715495-09"
          }
        ],
        "sentence_ids": []
      }
    }
  ]
}
```

### 2026-12-28 19:56:03 +0330 · review · canonical-review

[Event 49](events/000049-20261228-195603+0330-review-canonical-review.json)

```
{
  "contract_id": "reading-module-review",
  "contract_version": "2.6.0",
  "units": [
    {
      "unit_id": "unit-d3746149bf237d9f56026d4d5bc36d2a",
      "answer": "site-37715495-00",
      "evidence": {
        "anchors": [
          {
            "id": "span-34daab6e3aae1460a7615799a91095ea",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-ecaa79bf823d207aaf99af9b4d197fd8",
            "start": 25,
            "end": 41,
            "text": "site-37715495-00"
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
      "unit_id": "unit-c90025f7207b6bcd517bbc620ff65927",
      "answer": "site-37715495-01",
      "evidence": {
        "anchors": [
          {
            "id": "span-9dcd12b2012a9f67b3a1b393e0919030",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-ecaa79bf823d207aaf99af9b4d197fd8",
            "start": 43,
            "end": 59,
            "text": "site-37715495-01"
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
      "unit_id": "unit-c8bbd81eecd1049b48e85a7621071376",
      "answer": "option-b06e8af8e0077bef3563e9c488b78853",
      "evidence": {
        "anchors": [
          {
            "id": "expression-d2e1cbdbe7fa22675511096a454f02e7",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-ccc78cd037dcc469b895894739b2eaec",
            "start": 43,
            "end": 47,
            "text": "They"
          },
          {
            "id": "option-b06e8af8e0077bef3563e9c488b78853",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-ccc78cd037dcc469b895894739b2eaec",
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
          "option": "option-b06e8af8e0077bef3563e9c488b78853",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-263f3dac6b6e5567630e1a384483c4f0",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-a8515e79ddea1e6630e056404a4532ec",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-a35466248d90f8a0bd40923607b62c35",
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
      "unit_id": "unit-e81c7f25c625aa424440668507d4b35a",
      "answer": "option-920c55116278893b36069f7590a8eda4",
      "evidence": {
        "anchors": [
          {
            "id": "span-1ab39f456d7535681f86869d993fe2f0",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-0dbb3e20e2e6091d0618ac6866c58094",
            "start": 25,
            "end": 41,
            "text": "site-37715495-03"
          },
          {
            "id": "span-570fffa3bd30b3a0b3b8d2af20cb8a86",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-85acb7e7e9acf4a0248edec514c62098",
            "start": 0,
            "end": 41,
            "text": "The anchors hold markers site-37715495-05"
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
          "option": "option-920c55116278893b36069f7590a8eda4",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-ce3f7516f4bbe200da8bb06a113e8039",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-fef7933b0eaf7fa5fe731dc311d5585e",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-11fff45369900c05f8c708195a33d8c4",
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
      "unit_id": "unit-8be27d230ce931e7fe0520c8ab9c82be",
      "answer": "option-e4c9157f485957442ecb0adfb086266d",
      "evidence": {
        "anchors": [
          {
            "id": "span-c90d0d11828f20c25501adb2da3e1460",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-6f602e3f6241d8beb46b820c5ac012d6",
            "start": 25,
            "end": 41,
            "text": "site-37715495-04"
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
          "option": "option-e4c9157f485957442ecb0adfb086266d",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-0f6e3edad320f0de74644f441adaff18",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-514cacdf4cd2561c54c0cbbf23c49531",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-646ac56955838da9d28ac1cbe2e49d98",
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
      "unit_id": "unit-1c898abd93defd784dc1d2911b977a80",
      "answer": "option-0f6e3edad320f0de74644f441adaff18",
      "evidence": {
        "anchors": [
          {
            "id": "span-91d44ee04a7c6f88dc04eaad9ecb9667",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-85acb7e7e9acf4a0248edec514c62098",
            "start": 25,
            "end": 41,
            "text": "site-37715495-05"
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
          "option": "option-e4c9157f485957442ecb0adfb086266d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-0f6e3edad320f0de74644f441adaff18",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-514cacdf4cd2561c54c0cbbf23c49531",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-646ac56955838da9d28ac1cbe2e49d98",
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
      "unit_id": "unit-c00fd2133f07e3934b344a9f771a1949",
      "answer": "option-5101fc307bdf7e93ec2163e19163b3a2",
      "evidence": {
        "anchors": [
          {
            "id": "span-c284461ee28d458c74a4a14c337dfbe8",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-dd3b0fc56e87a38ae88c5a85293bd635",
            "start": 25,
            "end": 41,
            "text": "site-37715495-06"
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
          "option": "option-9cf39181f43a15a7127184442cb076d7",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-1ab69c456674ef49cfca4793daf0519d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-5101fc307bdf7e93ec2163e19163b3a2",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-84d1fa8a1efc67f56b04541a516bd8eb",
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
      "unit_id": "unit-b91935edec5e5a2c265f933878625a20",
      "answer": "option-84d1fa8a1efc67f56b04541a516bd8eb",
      "evidence": {
        "anchors": [
          {
            "id": "span-454124d1c517aa8163b8ee25d56919e0",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-93e19177f03a53f10a0c01c50cc0c1f4",
            "start": 25,
            "end": 41,
            "text": "site-37715495-07"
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
          "option": "option-9cf39181f43a15a7127184442cb076d7",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-1ab69c456674ef49cfca4793daf0519d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-5101fc307bdf7e93ec2163e19163b3a2",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-84d1fa8a1efc67f56b04541a516bd8eb",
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
      "unit_id": "unit-20b2b36cd3a6dd4c712f71d4ba806728",
      "answer": "option-3a2e5b2b8e0f06271d5c170e8def0505",
      "evidence": {
        "anchors": [
          {
            "id": "span-fc276f781ae1cd5129bb04bd734935b3",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-4bb0957f33f66bad25564438c17a24a0",
            "start": 25,
            "end": 41,
            "text": "site-37715495-08"
          },
          {
            "id": "span-02cb136d96395df3b33f2fb7e0d1694c",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-ccc78cd037dcc469b895894739b2eaec",
            "start": 0,
            "end": 41,
            "text": "The anchors hold markers site-37715495-02"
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
          "option": "option-3a2e5b2b8e0f06271d5c170e8def0505",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-83fdcdc6aeeef2a49e5320babe886085",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-5b6a9053eda87442e2156c6ef6242c73",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-efccb9c6d624e64b24ed7eac646966f9",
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
            "paragraph": "para-4bb0957f33f66bad25564438c17a24a0",
            "contribution": "Synthetic contribution from i."
          },
          {
            "paragraph": "para-ccc78cd037dcc469b895894739b2eaec",
            "contribution": "Synthetic contribution from b."
          }
        ],
        "explanation": "Synthetic fixture combines the specified contributions."
      }
    },
    {
      "unit_id": "unit-20926c52d6d5edd9c9bbc9b671dc2934",
      "answer": "option-b2d9c3b1cc51e36f131153cce44e8725",
      "evidence": {
        "anchors": [
          {
            "id": "span-20c97fe0c9c8468359625e1efae2b1ff",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-ecaa79bf823d207aaf99af9b4d197fd8",
            "start": 61,
            "end": 77,
            "text": "site-37715495-09"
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
          "option": "option-b2d9c3b1cc51e36f131153cce44e8725",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-40b58f86c07b5708c16c4111743182c2",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-9cd4bfa4c29bce6767c17d54d49b7fa0",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-b9518400261b965a2906f8830a71c8e6",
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
      "unit_id": "unit-d3746149bf237d9f56026d4d5bc36d2a",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-c90025f7207b6bcd517bbc620ff65927",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-c8bbd81eecd1049b48e85a7621071376",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-e81c7f25c625aa424440668507d4b35a",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-8be27d230ce931e7fe0520c8ab9c82be",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-1c898abd93defd784dc1d2911b977a80",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-c00fd2133f07e3934b344a9f771a1949",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-b91935edec5e5a2c265f933878625a20",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-20b2b36cd3a6dd4c712f71d4ba806728",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-20926c52d6d5edd9c9bbc9b671dc2934",
      "source": "reviewer_selected"
    }
  ]
}
```

### 2026-12-28 19:56:03 +0330 · review · question-dependencies

[Event 50](events/000050-20261228-195603+0330-review-question-dependencies.json)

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

## Rejection reasons

### 2026-12-28 19:56:03 +0330 · review · validation-rejected

[Event 32](events/000032-20261228-195603+0330-review-validation-rejected.json)

```
{
  "defects": [
    {
      "stage": "review",
      "code": "review_synthesis",
      "entity": "q-a-9",
      "path": [
        "questions",
        "q-a-9",
        "evidence"
      ],
      "observed": {
        "explanation": "One paragraph can answer this alone.",
        "evidence_identifiers": [
          "para-4bb0957f33f66bad25564438c17a24a0",
          "para-ccc78cd037dcc469b895894739b2eaec"
        ],
        "anchors": [
          {
            "id": "span-cbde5355feb52e571ce429465ac9f1ee",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-4bb0957f33f66bad25564438c17a24a0",
            "paragraph_ref": "i",
            "sentence_ids": [
              "i1"
            ],
            "start": 25,
            "end": 41,
            "offset_unit": "paragraph_character",
            "text": "site-37715495-08"
          },
          {
            "id": "span-e2438e7b57aad51b634b62948a73fb61",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-ccc78cd037dcc469b895894739b2eaec",
            "paragraph_ref": "b",
            "sentence_ids": [
              "b1"
            ],
            "start": 0,
            "end": 41,
            "offset_unit": "paragraph_character",
            "text": "The anchors hold markers site-37715495-02"
          }
        ]
      },
      "category": "educational",
      "severity": "blocking",
      "expected": "Require complementary contributions from different paragraphs.",
      "required_correction": "Require complementary contributions from different paragraphs.",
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
        "question_prompt": "What site-37715495 detail appears at number 9?",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The anchors hold markers site-37715495-00, site-37715495-01, site-37715495-09. 742356: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 3908949: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 5390372: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 466812: The sandbank shifts south after storms, closing a channel that once reached the estuary. 7507401 3732158 4439975 3541017 9318729 7319463"
          },
          {
            "ref": "b",
            "text": "The anchors hold markers site-37715495-02. They are sunk. The ropes and the sails are dry, and the oars are ready. 7974587: The sandbank shifts south after storms, closing a channel that once reached the estuary. 5715188: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 9243817: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 924916 1772224 1661333 8483150 1162387 383785 3921410 3951371 9134311 8390317 7480097 3536652"
          },
          {
            "ref": "c",
            "text": "The anchors hold markers site-37715495-02. 7124888: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 7404028: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 161914: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 7458186: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 385183 4638162 179787 4566391 1215070 4172 1183949 1856224 1855199 733629 654361 9111996 8994465"
          },
          {
            "ref": "d",
            "text": "The anchors hold markers site-37715495-03. 3709771: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 4773714: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 1412033: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3934172: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 6949170 9895057 4114776 8818814 8217163 7488560 3924583 6439667 6293613 9666809 8359023"
          },
          {
            "ref": "e",
            "text": "The anchors hold markers site-37715495-04. 6072292: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 2814556: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 6549149: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 5684378: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 6102179 9733349 17203 1082486 3902940 4838364 9197738"
          },
          {
            "ref": "f",
            "text": "The anchors hold markers site-37715495-05. 1068170: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 2822866: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 3989079: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 8830310: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 8358823 84575 6449679 5008209 4151768 8765014 44218 9447198 1885455 9037772 6178764 1910274"
          },
          {
            "ref": "g",
            "text": "The anchors hold markers site-37715495-06. 5090864: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 5917323: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 7761625: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1399960: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 1614766 2024350 3825783 5216288 3375406 7479566"
          },
          {
            "ref": "h",
            "text": "The anchors hold markers site-37715495-07. 3340847: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 7498370: The sandbank shifts south after storms, closing a channel that once reached the estuary. 1097527: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 9525318: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 2477560 6528209 9795737 950886 1295553 9601439 1914593 5162758 10616 69644 5066532"
          },
          {
            "ref": "i",
            "text": "The anchors hold markers site-37715495-08. 586792: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 6505032: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 2339531: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 9689371: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 2681971 7563465 3985761 6611012 2171033 6333581 8401926"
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

### 2026-12-28 19:56:03 +0330 · refine · before-refinement

[Event 36](events/000036-20261228-195603+0330-refine-before-refinement.json)

```
{
  "draft": {
    "passages": [
      {
        "slot": "passage-a",
        "title": "site-37715495",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The anchors hold markers site-37715495-00, site-37715495-01, site-37715495-09. 742356: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 3908949: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 5390372: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 466812: The sandbank shifts south after storms, closing a channel that once reached the estuary. 7507401 3732158 4439975 3541017 9318729 7319463"
          },
          {
            "ref": "b",
            "text": "The anchors hold markers site-37715495-02. They are sunk. The ropes and the sails are dry, and the oars are ready. 7974587: The sandbank shifts south after storms, closing a channel that once reached the estuary. 5715188: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 9243817: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 924916 1772224 1661333 8483150 1162387 383785 3921410 3951371 9134311 8390317 7480097 3536652"
          },
          {
            "ref": "c",
            "text": "The anchors hold markers site-37715495-02. 7124888: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 7404028: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 161914: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 7458186: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 385183 4638162 179787 4566391 1215070 4172 1183949 1856224 1855199 733629 654361 9111996 8994465"
          },
          {
            "ref": "d",
            "text": "The anchors hold markers site-37715495-03. 3709771: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 4773714: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 1412033: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3934172: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 6949170 9895057 4114776 8818814 8217163 7488560 3924583 6439667 6293613 9666809 8359023"
          },
          {
            "ref": "e",
            "text": "The anchors hold markers site-37715495-04. 6072292: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 2814556: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 6549149: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 5684378: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 6102179 9733349 17203 1082486 3902940 4838364 9197738"
          },
          {
            "ref": "f",
            "text": "The anchors hold markers site-37715495-05. 1068170: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 2822866: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 3989079: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 8830310: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 8358823 84575 6449679 5008209 4151768 8765014 44218 9447198 1885455 9037772 6178764 1910274"
          },
          {
            "ref": "g",
            "text": "The anchors hold markers site-37715495-06. 5090864: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 5917323: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 7761625: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1399960: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 1614766 2024350 3825783 5216288 3375406 7479566"
          },
          {
            "ref": "h",
            "text": "The anchors hold markers site-37715495-07. 3340847: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 7498370: The sandbank shifts south after storms, closing a channel that once reached the estuary. 1097527: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 9525318: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 2477560 6528209 9795737 950886 1295553 9601439 1914593 5162758 10616 69644 5066532"
          },
          {
            "ref": "i",
            "text": "The anchors hold markers site-37715495-08. 586792: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 6505032: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 2339531: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 9689371: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 2681971 7563465 3985761 6611012 2171033 6333581 8401926"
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
        "prompt": "What site-37715495 detail appears at number 1?",
        "justification": "Fixture",
        "family": "SHORT_ANSWER",
        "answer": [
          "site-37715495-00"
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
              "text": "site-37715495-00"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-2",
        "prompt": "What site-37715495 detail appears at number 2?",
        "justification": "Fixture",
        "family": "SHORT_ANSWER",
        "answer": [
          "site-37715495-01"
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
              "text": "site-37715495-01"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-3",
        "prompt": "What site-37715495 detail appears at number 3?",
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
        "prompt": "What site-37715495 detail appears at number 4?",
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
              "text": "site-37715495-03"
            },
            {
              "paragraph": "f",
              "text": "The anchors hold markers site-37715495-05"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-5",
        "prompt": "What site-37715495 detail appears at number 5?",
        "justification": "Fixture",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "group": "g-d",
        "answer": "a",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "e",
              "text": "site-37715495-04"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-6",
        "prompt": "What site-37715495 detail appears at number 6?",
        "justification": "Fixture",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "group": "g-d",
        "answer": "b",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "f",
              "text": "site-37715495-05"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-7",
        "prompt": "What site-37715495 detail appears at number 7?",
        "justification": "Fixture",
        "family": "MATCHING_FEATURES",
        "group": "g-e",
        "answer": "c",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "g",
              "text": "site-37715495-06"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-8",
        "prompt": "What site-37715495 detail appears at number 8?",
        "justification": "Fixture",
        "family": "MATCHING_FEATURES",
        "group": "g-e",
        "answer": "d",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "h",
              "text": "site-37715495-07"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-9",
        "prompt": "What site-37715495 detail appears at number 9?",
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
              "text": "site-37715495-08"
            },
            {
              "paragraph": "b",
              "text": "The anchors hold markers site-37715495-02"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-10",
        "prompt": "What site-37715495 detail appears at number 10?",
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
              "text": "site-37715495-09"
            }
          ],
          "sentence_ids": []
        }
      }
    ],
    "rationale": "Offline fixture"
  },
  "scope": [
    "q-a-9"
  ],
  "defects": [
    {
      "stage": "review",
      "code": "review_synthesis",
      "entity": "q-a-9",
      "path": [
        "questions",
        "q-a-9",
        "evidence"
      ],
      "observed": {
        "explanation": "One paragraph can answer this alone.",
        "evidence_identifiers": [
          "para-4bb0957f33f66bad25564438c17a24a0",
          "para-ccc78cd037dcc469b895894739b2eaec"
        ],
        "anchors": [
          {
            "id": "span-cbde5355feb52e571ce429465ac9f1ee",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-4bb0957f33f66bad25564438c17a24a0",
            "paragraph_ref": "i",
            "sentence_ids": [
              "i1"
            ],
            "start": 25,
            "end": 41,
            "offset_unit": "paragraph_character",
            "text": "site-37715495-08"
          },
          {
            "id": "span-e2438e7b57aad51b634b62948a73fb61",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-ccc78cd037dcc469b895894739b2eaec",
            "paragraph_ref": "b",
            "sentence_ids": [
              "b1"
            ],
            "start": 0,
            "end": 41,
            "offset_unit": "paragraph_character",
            "text": "The anchors hold markers site-37715495-02"
          }
        ]
      },
      "category": "educational",
      "severity": "blocking",
      "expected": "Require complementary contributions from different paragraphs.",
      "required_correction": "Require complementary contributions from different paragraphs.",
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
        "question_prompt": "What site-37715495 detail appears at number 9?",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The anchors hold markers site-37715495-00, site-37715495-01, site-37715495-09. 742356: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 3908949: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 5390372: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 466812: The sandbank shifts south after storms, closing a channel that once reached the estuary. 7507401 3732158 4439975 3541017 9318729 7319463"
          },
          {
            "ref": "b",
            "text": "The anchors hold markers site-37715495-02. They are sunk. The ropes and the sails are dry, and the oars are ready. 7974587: The sandbank shifts south after storms, closing a channel that once reached the estuary. 5715188: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 9243817: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 924916 1772224 1661333 8483150 1162387 383785 3921410 3951371 9134311 8390317 7480097 3536652"
          },
          {
            "ref": "c",
            "text": "The anchors hold markers site-37715495-02. 7124888: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 7404028: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 161914: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 7458186: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 385183 4638162 179787 4566391 1215070 4172 1183949 1856224 1855199 733629 654361 9111996 8994465"
          },
          {
            "ref": "d",
            "text": "The anchors hold markers site-37715495-03. 3709771: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 4773714: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 1412033: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3934172: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 6949170 9895057 4114776 8818814 8217163 7488560 3924583 6439667 6293613 9666809 8359023"
          },
          {
            "ref": "e",
            "text": "The anchors hold markers site-37715495-04. 6072292: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 2814556: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 6549149: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 5684378: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 6102179 9733349 17203 1082486 3902940 4838364 9197738"
          },
          {
            "ref": "f",
            "text": "The anchors hold markers site-37715495-05. 1068170: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 2822866: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 3989079: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 8830310: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 8358823 84575 6449679 5008209 4151768 8765014 44218 9447198 1885455 9037772 6178764 1910274"
          },
          {
            "ref": "g",
            "text": "The anchors hold markers site-37715495-06. 5090864: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 5917323: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 7761625: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1399960: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 1614766 2024350 3825783 5216288 3375406 7479566"
          },
          {
            "ref": "h",
            "text": "The anchors hold markers site-37715495-07. 3340847: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 7498370: The sandbank shifts south after storms, closing a channel that once reached the estuary. 1097527: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 9525318: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 2477560 6528209 9795737 950886 1295553 9601439 1914593 5162758 10616 69644 5066532"
          },
          {
            "ref": "i",
            "text": "The anchors hold markers site-37715495-08. 586792: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 6505032: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 2339531: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 9689371: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 2681971 7563465 3985761 6611012 2171033 6333581 8401926"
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
        "full_passage_in_packet": true
      },
      "recoverability": "refine_question",
      "question_id": "unit-20b2b36cd3a6dd4c712f71d4ba806728",
      "slot_id": "q-a-9",
      "family": "MULTIPLE_CHOICE",
      "competency": "R09",
      "difficulty": "C2",
      "defective_field": [
        "evidence"
      ],
      "reviewer_explanation": "One paragraph can answer this alone.",
      "supporting_evidence": {
        "author": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "i",
              "text": "site-37715495-08"
            },
            {
              "paragraph": "b",
              "text": "The anchors hold markers site-37715495-02"
            }
          ],
          "sentence_ids": []
        },
        "independent": [
          {
            "id": "span-cbde5355feb52e571ce429465ac9f1ee",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-4bb0957f33f66bad25564438c17a24a0",
            "paragraph_ref": "i",
            "sentence_ids": [
              "i1"
            ],
            "start": 25,
            "end": 41,
            "offset_unit": "paragraph_character",
            "text": "site-37715495-08"
          },
          {
            "id": "span-e2438e7b57aad51b634b62948a73fb61",
            "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
            "paragraph_id": "para-ccc78cd037dcc469b895894739b2eaec",
            "paragraph_ref": "b",
            "sentence_ids": [
              "b1"
            ],
            "start": 0,
            "end": 41,
            "offset_unit": "paragraph_character",
            "text": "The anchors hold markers site-37715495-02"
          }
        ]
      },
      "repair_action": "reconstruct_synthesis",
      "editable_fields": null,
      "repair_scope": [
        "q-a-9"
      ]
    }
  ],
  "frozen_passage_fingerprint": "710346848555ab962faf3160a2898398f22aad02570ca5f3895b0c93c86e8091"
}
```

### 2026-12-28 19:56:03 +0330 · refine · operation-started

[Event 37](events/000037-20261228-195603+0330-refine-operation-started.json)

```
{
  "module_id": "0a906245-ecb2-407f-a705-12f045cd0675",
  "operation": "refine",
  "request": {
    "_candidate_id": "0a906245-ecb2-407f-a705-12f045cd0675",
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
            "slot": "q-a-9",
            "family": "MULTIPLE_CHOICE",
            "competency": "R09",
            "difficulty": "C2"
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
        "code": "review_synthesis",
        "entity": "q-a-9",
        "path": [
          "questions",
          "q-a-9",
          "evidence"
        ],
        "observed": {
          "explanation": "One paragraph can answer this alone.",
          "evidence_identifiers": [
            "para-4bb0957f33f66bad25564438c17a24a0",
            "para-ccc78cd037dcc469b895894739b2eaec"
          ],
          "anchors": [
            {
              "id": "span-cbde5355feb52e571ce429465ac9f1ee",
              "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
              "paragraph_id": "para-4bb0957f33f66bad25564438c17a24a0",
              "paragraph_ref": "i",
              "sentence_ids": [
                "i1"
              ],
              "start": 25,
              "end": 41,
              "offset_unit": "paragraph_character",
              "text": "site-37715495-08"
            },
            {
              "id": "span-e2438e7b57aad51b634b62948a73fb61",
              "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
              "paragraph_id": "para-ccc78cd037dcc469b895894739b2eaec",
              "paragraph_ref": "b",
              "sentence_ids": [
                "b1"
              ],
              "start": 0,
              "end": 41,
              "offset_unit": "paragraph_character",
              "text": "The anchors hold markers site-37715495-02"
            }
          ]
        },
        "category": "educational",
        "severity": "blocking",
        "expected": "Require complementary contributions from different paragraphs.",
        "required_correction": "Require complementary contributions from different paragraphs.",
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
          "question_prompt": "What site-37715495 detail appears at number 9?",
          "paragraphs": [
            {
              "ref": "a",
              "text": "The anchors hold markers site-37715495-00, site-37715495-01, site-37715495-09. 742356: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 3908949: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 5390372: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 466812: The sandbank shifts south after storms, closing a channel that once reached the estuary. 7507401 3732158 4439975 3541017 9318729 7319463"
            },
            {
              "ref": "b",
              "text": "The anchors hold markers site-37715495-02. They are sunk. The ropes and the sails are dry, and the oars are ready. 7974587: The sandbank shifts south after storms, closing a channel that once reached the estuary. 5715188: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 9243817: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 924916 1772224 1661333 8483150 1162387 383785 3921410 3951371 9134311 8390317 7480097 3536652"
            },
            {
              "ref": "c",
              "text": "The anchors hold markers site-37715495-02. 7124888: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 7404028: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 161914: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 7458186: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 385183 4638162 179787 4566391 1215070 4172 1183949 1856224 1855199 733629 654361 9111996 8994465"
            },
            {
              "ref": "d",
              "text": "The anchors hold markers site-37715495-03. 3709771: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 4773714: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 1412033: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3934172: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 6949170 9895057 4114776 8818814 8217163 7488560 3924583 6439667 6293613 9666809 8359023"
            },
            {
              "ref": "e",
              "text": "The anchors hold markers site-37715495-04. 6072292: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 2814556: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 6549149: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 5684378: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 6102179 9733349 17203 1082486 3902940 4838364 9197738"
            },
            {
              "ref": "f",
              "text": "The anchors hold markers site-37715495-05. 1068170: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 2822866: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 3989079: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 8830310: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 8358823 84575 6449679 5008209 4151768 8765014 44218 9447198 1885455 9037772 6178764 1910274"
            },
            {
              "ref": "g",
              "text": "The anchors hold markers site-37715495-06. 5090864: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 5917323: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 7761625: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1399960: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 1614766 2024350 3825783 5216288 3375406 7479566"
            },
            {
              "ref": "h",
              "text": "The anchors hold markers site-37715495-07. 3340847: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 7498370: The sandbank shifts south after storms, closing a channel that once reached the estuary. 1097527: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 9525318: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 2477560 6528209 9795737 950886 1295553 9601439 1914593 5162758 10616 69644 5066532"
            },
            {
              "ref": "i",
              "text": "The anchors hold markers site-37715495-08. 586792: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 6505032: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 2339531: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 9689371: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 2681971 7563465 3985761 6611012 2171033 6333581 8401926"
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
          "full_passage_in_packet": true
        },
        "recoverability": "refine_question",
        "question_id": "unit-20b2b36cd3a6dd4c712f71d4ba806728",
        "slot_id": "q-a-9",
        "family": "MULTIPLE_CHOICE",
        "competency": "R09",
        "difficulty": "C2",
        "defective_field": [
          "evidence"
        ],
        "reviewer_explanation": "One paragraph can answer this alone.",
        "supporting_evidence": {
          "author": {
            "kind": "text",
            "anchors": [
              {
                "paragraph": "i",
                "text": "site-37715495-08"
              },
              {
                "paragraph": "b",
                "text": "The anchors hold markers site-37715495-02"
              }
            ],
            "sentence_ids": []
          },
          "independent": [
            {
              "id": "span-cbde5355feb52e571ce429465ac9f1ee",
              "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
              "paragraph_id": "para-4bb0957f33f66bad25564438c17a24a0",
              "paragraph_ref": "i",
              "sentence_ids": [
                "i1"
              ],
              "start": 25,
              "end": 41,
              "offset_unit": "paragraph_character",
              "text": "site-37715495-08"
            },
            {
              "id": "span-e2438e7b57aad51b634b62948a73fb61",
              "passage_id": "passage-ee5a81dea28ae3a257e7b8e69714c13b",
              "paragraph_id": "para-ccc78cd037dcc469b895894739b2eaec",
              "paragraph_ref": "b",
              "sentence_ids": [
                "b1"
              ],
              "start": 0,
              "end": 41,
              "offset_unit": "paragraph_character",
              "text": "The anchors hold markers site-37715495-02"
            }
          ]
        },
        "repair_action": "reconstruct_synthesis",
        "editable_fields": null,
        "repair_scope": [
          "q-a-9"
        ]
      }
    ],
    "previous_draft": {
      "passages": [
        {
          "slot": "passage-a",
          "title": "site-37715495",
          "paragraphs": [
            {
              "ref": "a",
              "text": "The anchors hold markers site-37715495-00, site-37715495-01, site-37715495-09. 742356: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 3908949: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 5390372: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 466812: The sandbank shifts south after storms, closing a channel that once reached the estuary. 7507401 3732158 4439975 3541017 9318729 7319463"
            },
            {
              "ref": "b",
              "text": "The anchors hold markers site-37715495-02. They are sunk. The ropes and the sails are dry, and the oars are ready. 7974587: The sandbank shifts south after storms, closing a channel that once reached the estuary. 5715188: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 9243817: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 924916 1772224 1661333 8483150 1162387 383785 3921410 3951371 9134311 8390317 7480097 3536652"
            },
            {
              "ref": "c",
              "text": "The anchors hold markers site-37715495-02. 7124888: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 7404028: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 161914: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 7458186: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 385183 4638162 179787 4566391 1215070 4172 1183949 1856224 1855199 733629 654361 9111996 8994465"
            },
            {
              "ref": "d",
              "text": "The anchors hold markers site-37715495-03. 3709771: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 4773714: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 1412033: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3934172: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 6949170 9895057 4114776 8818814 8217163 7488560 3924583 6439667 6293613 9666809 8359023"
            },
            {
              "ref": "e",
              "text": "The anchors hold markers site-37715495-04. 6072292: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 2814556: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 6549149: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 5684378: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 6102179 9733349 17203 1082486 3902940 4838364 9197738"
            },
            {
              "ref": "f",
              "text": "The anchors hold markers site-37715495-05. 1068170: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 2822866: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 3989079: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 8830310: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 8358823 84575 6449679 5008209 4151768 8765014 44218 9447198 1885455 9037772 6178764 1910274"
            },
            {
              "ref": "g",
              "text": "The anchors hold markers site-37715495-06. 5090864: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 5917323: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 7761625: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1399960: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 1614766 2024350 3825783 5216288 3375406 7479566"
            },
            {
              "ref": "h",
              "text": "The anchors hold markers site-37715495-07. 3340847: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 7498370: The sandbank shifts south after storms, closing a channel that once reached the estuary. 1097527: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 9525318: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 2477560 6528209 9795737 950886 1295553 9601439 1914593 5162758 10616 69644 5066532"
            },
            {
              "ref": "i",
              "text": "The anchors hold markers site-37715495-08. 586792: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 6505032: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 2339531: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 9689371: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 2681971 7563465 3985761 6611012 2171033 6333581 8401926"
            }
          ],
          "groups": []
        }
      ],
      "questions": [
        {
          "slot": "q-a-9",
          "prompt": "What site-37715495 detail appears at number 9?",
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
                "text": "site-37715495-08"
              },
              {
                "paragraph": "b",
                "text": "The anchors hold markers site-37715495-02"
              }
            ],
            "sentence_ids": []
          }
        }
      ]
    },
    "repair_scope": [
      "q-a-9"
    ],
    "question_dependencies": [],
    "slot_feasibility": [
      {
        "slot": "q-a-9",
        "feasible": true,
        "evidence_sentence_ids": [
          "i1",
          "b1"
        ],
        "rationale": "Synthetic fixture has evidence for the assigned operation.",
        "repair": null
      }
    ],
    "approved_references": [],
    "sentences": [
      {
        "ref": "a",
        "text": "[a1] The anchors hold markers site-37715495-00, site-37715495-01, site-37715495-09. [a2] 742356: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. [a3] 3908949: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [a4] 5390372: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [a5] 466812: The sandbank shifts south after storms, closing a channel that once reached the estuary. [a6] 7507401 3732158 4439975 3541017 9318729 7319463"
      },
      {
        "ref": "b",
        "text": "[b1] The anchors hold markers site-37715495-02. [b2] They are sunk. [b3] The ropes and the sails are dry, and the oars are ready. [b4] 7974587: The sandbank shifts south after storms, closing a channel that once reached the estuary. [b5] 5715188: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [b6] 9243817: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [b7] 924916 1772224 1661333 8483150 1162387 383785 3921410 3951371 9134311 8390317 7480097 3536652"
      },
      {
        "ref": "c",
        "text": "[c1] The anchors hold markers site-37715495-02. [c2] 7124888: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. [c3] 7404028: Buoys remain useful after sunset because reflective panels catch a flashlight beam. [c4] 161914: Buoys remain useful after sunset because reflective panels catch a flashlight beam. [c5] 7458186: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [c6] 385183 4638162 179787 4566391 1215070 4172 1183949 1856224 1855199 733629 654361 9111996 8994465"
      },
      {
        "ref": "d",
        "text": "[d1] The anchors hold markers site-37715495-03. [d2] 3709771: Buoys remain useful after sunset because reflective panels catch a flashlight beam. [d3] 4773714: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [d4] 1412033: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [d5] 3934172: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. [d6] 6949170 9895057 4114776 8818814 8217163 7488560 3924583 6439667 6293613 9666809 8359023"
      },
      {
        "ref": "e",
        "text": "[e1] The anchors hold markers site-37715495-04. [e2] 6072292: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. [e3] 2814556: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. [e4] 6549149: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. [e5] 5684378: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [e6] 6102179 9733349 17203 1082486 3902940 4838364 9197738"
      },
      {
        "ref": "f",
        "text": "[f1] The anchors hold markers site-37715495-05. [f2] 1068170: Buoys remain useful after sunset because reflective panels catch a flashlight beam. [f3] 2822866: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [f4] 3989079: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [f5] 8830310: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. [f6] 8358823 84575 6449679 5008209 4151768 8765014 44218 9447198 1885455 9037772 6178764 1910274"
      },
      {
        "ref": "g",
        "text": "[g1] The anchors hold markers site-37715495-06. [g2] 5090864: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. [g3] 5917323: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. [g4] 7761625: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. [g5] 1399960: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. [g6] 1614766 2024350 3825783 5216288 3375406 7479566"
      },
      {
        "ref": "h",
        "text": "[h1] The anchors hold markers site-37715495-07. [h2] 3340847: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [h3] 7498370: The sandbank shifts south after storms, closing a channel that once reached the estuary. [h4] 1097527: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [h5] 9525318: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. [h6] 2477560 6528209 9795737 950886 1295553 9601439 1914593 5162758 10616 69644 5066532"
      },
      {
        "ref": "i",
        "text": "[i1] The anchors hold markers site-37715495-08. [i2] 586792: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [i3] 6505032: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [i4] 2339531: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [i5] 9689371: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. [i6] 2681971 7563465 3985761 6611012 2171033 6333581 8401926"
      }
    ],
    "passage_version": "d1ff65684ef0a5f3ca6059f70d4eed00cae14fc405eeac84f08ba59aff9115e4",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 78,
        "text": "The anchors hold markers site-37715495-00, site-37715495-01, site-37715495-09."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 79,
        "end": 178,
        "text": "742356: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 179,
        "end": 272,
        "text": "3908949: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 273,
        "end": 367,
        "text": "5390372: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 368,
        "end": 464,
        "text": "466812: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "a6",
        "paragraph": "a",
        "start": 465,
        "end": 512,
        "text": "7507401 3732158 4439975 3541017 9318729 7319463"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-37715495-02."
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
        "end": 212,
        "text": "7974587: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 213,
        "end": 313,
        "text": "5715188: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 314,
        "end": 407,
        "text": "9243817: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 408,
        "end": 501,
        "text": "924916 1772224 1661333 8483150 1162387 383785 3921410 3951371 9134311 8390317 7480097 3536652"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-37715495-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 43,
        "end": 141,
        "text": "7124888: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 142,
        "end": 234,
        "text": "7404028: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 235,
        "end": 326,
        "text": "161914: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 327,
        "end": 420,
        "text": "7458186: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 421,
        "end": 517,
        "text": "385183 4638162 179787 4566391 1215070 4172 1183949 1856224 1855199 733629 654361 9111996 8994465"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-37715495-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 43,
        "end": 135,
        "text": "3709771: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 136,
        "end": 229,
        "text": "4773714: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 230,
        "end": 323,
        "text": "1412033: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 324,
        "end": 422,
        "text": "3934172: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons."
      },
      {
        "id": "d6",
        "paragraph": "d",
        "start": 423,
        "end": 510,
        "text": "6949170 9895057 4114776 8818814 8217163 7488560 3924583 6439667 6293613 9666809 8359023"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-37715495-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 43,
        "end": 143,
        "text": "6072292: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 144,
        "end": 244,
        "text": "2814556: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 245,
        "end": 345,
        "text": "6549149: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 346,
        "end": 439,
        "text": "5684378: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "e6",
        "paragraph": "e",
        "start": 440,
        "end": 493,
        "text": "6102179 9733349 17203 1082486 3902940 4838364 9197738"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-37715495-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 43,
        "end": 135,
        "text": "1068170: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 136,
        "end": 236,
        "text": "2822866: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 237,
        "end": 331,
        "text": "3989079: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 332,
        "end": 432,
        "text": "8830310: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "f6",
        "paragraph": "f",
        "start": 433,
        "end": 524,
        "text": "8358823 84575 6449679 5008209 4151768 8765014 44218 9447198 1885455 9037772 6178764 1910274"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-37715495-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 43,
        "end": 141,
        "text": "5090864: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 142,
        "end": 242,
        "text": "5917323: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 243,
        "end": 341,
        "text": "7761625: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 342,
        "end": 442,
        "text": "1399960: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "start": 443,
        "end": 490,
        "text": "1614766 2024350 3825783 5216288 3375406 7479566"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-37715495-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 43,
        "end": 136,
        "text": "3340847: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 137,
        "end": 234,
        "text": "7498370: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 235,
        "end": 335,
        "text": "1097527: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 336,
        "end": 434,
        "text": "9525318: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "start": 435,
        "end": 517,
        "text": "2477560 6528209 9795737 950886 1295553 9601439 1914593 5162758 10616 69644 5066532"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-37715495-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 43,
        "end": 136,
        "text": "586792: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 137,
        "end": 231,
        "text": "6505032: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 232,
        "end": 325,
        "text": "2339531: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 326,
        "end": 424,
        "text": "9689371: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "start": 425,
        "end": 480,
        "text": "2681971 7563465 3985761 6611012 2171033 6333581 8401926"
      }
    ]
  }
}
```

### 2026-12-28 19:56:03 +0330 · refine · decoded-response

[Event 38](events/000038-20261228-195603+0330-refine-decoded-response.json)

```
{
  "questions": {
    "q-a-9": {
      "slot": "q-a-9",
      "prompt": "What site-37715495 detail appears at number 9? Apply reading criterion 1.",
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
            "text": "site-37715495-08"
          },
          {
            "paragraph": "b",
            "text": "The anchors hold markers site-37715495-02"
          }
        ],
        "sentence_ids": []
      }
    }
  }
}
```

### 2026-12-28 19:56:03 +0330 · refine · validated-response

[Event 39](events/000039-20261228-195603+0330-refine-validated-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "site-37715495",
      "paragraphs": [
        {
          "ref": "a",
          "text": "The anchors hold markers site-37715495-00, site-37715495-01, site-37715495-09. 742356: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 3908949: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 5390372: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 466812: The sandbank shifts south after storms, closing a channel that once reached the estuary. 7507401 3732158 4439975 3541017 9318729 7319463"
        },
        {
          "ref": "b",
          "text": "The anchors hold markers site-37715495-02. They are sunk. The ropes and the sails are dry, and the oars are ready. 7974587: The sandbank shifts south after storms, closing a channel that once reached the estuary. 5715188: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 9243817: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 924916 1772224 1661333 8483150 1162387 383785 3921410 3951371 9134311 8390317 7480097 3536652"
        },
        {
          "ref": "c",
          "text": "The anchors hold markers site-37715495-02. 7124888: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 7404028: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 161914: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 7458186: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 385183 4638162 179787 4566391 1215070 4172 1183949 1856224 1855199 733629 654361 9111996 8994465"
        },
        {
          "ref": "d",
          "text": "The anchors hold markers site-37715495-03. 3709771: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 4773714: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 1412033: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3934172: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 6949170 9895057 4114776 8818814 8217163 7488560 3924583 6439667 6293613 9666809 8359023"
        },
        {
          "ref": "e",
          "text": "The anchors hold markers site-37715495-04. 6072292: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 2814556: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 6549149: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 5684378: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 6102179 9733349 17203 1082486 3902940 4838364 9197738"
        },
        {
          "ref": "f",
          "text": "The anchors hold markers site-37715495-05. 1068170: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 2822866: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 3989079: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 8830310: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 8358823 84575 6449679 5008209 4151768 8765014 44218 9447198 1885455 9037772 6178764 1910274"
        },
        {
          "ref": "g",
          "text": "The anchors hold markers site-37715495-06. 5090864: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 5917323: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 7761625: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1399960: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 1614766 2024350 3825783 5216288 3375406 7479566"
        },
        {
          "ref": "h",
          "text": "The anchors hold markers site-37715495-07. 3340847: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 7498370: The sandbank shifts south after storms, closing a channel that once reached the estuary. 1097527: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 9525318: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 2477560 6528209 9795737 950886 1295553 9601439 1914593 5162758 10616 69644 5066532"
        },
        {
          "ref": "i",
          "text": "The anchors hold markers site-37715495-08. 586792: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 6505032: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 2339531: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 9689371: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 2681971 7563465 3985761 6611012 2171033 6333581 8401926"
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
      "prompt": "What site-37715495 detail appears at number 1?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-37715495-00"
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
            "text": "site-37715495-00"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-2",
      "prompt": "What site-37715495 detail appears at number 2?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-37715495-01"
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
            "text": "site-37715495-01"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-3",
      "prompt": "What site-37715495 detail appears at number 3?",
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
      "prompt": "What site-37715495 detail appears at number 4?",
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
            "text": "site-37715495-03"
          },
          {
            "paragraph": "f",
            "text": "The anchors hold markers site-37715495-05"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-5",
      "prompt": "What site-37715495 detail appears at number 5?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-d",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "e",
            "text": "site-37715495-04"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-6",
      "prompt": "What site-37715495 detail appears at number 6?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-d",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "site-37715495-05"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-7",
      "prompt": "What site-37715495 detail appears at number 7?",
      "justification": "Fixture",
      "family": "MATCHING_FEATURES",
      "group": "g-e",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-37715495-06"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-8",
      "prompt": "What site-37715495 detail appears at number 8?",
      "justification": "Fixture",
      "family": "MATCHING_FEATURES",
      "group": "g-e",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-37715495-07"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-9",
      "prompt": "What site-37715495 detail appears at number 9? Apply reading criterion 1.",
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
            "text": "site-37715495-08"
          },
          {
            "paragraph": "b",
            "text": "The anchors hold markers site-37715495-02"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-10",
      "prompt": "What site-37715495 detail appears at number 10?",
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
            "text": "site-37715495-09"
          }
        ],
        "sentence_ids": []
      }
    }
  ],
  "rationale": "Offline fixture"
}
```

### 2026-12-28 19:56:03 +0330 · refine · refinement-validated

[Event 42](events/000042-20261228-195603+0330-refine-refinement-validated.json)

```
{
  "scope": [
    "q-a-9"
  ],
  "changes": [
    {
      "slot": "q-a-9",
      "before": {
        "slot": "q-a-9",
        "prompt": "What site-37715495 detail appears at number 9?",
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
              "text": "site-37715495-08"
            },
            {
              "paragraph": "b",
              "text": "The anchors hold markers site-37715495-02"
            }
          ],
          "sentence_ids": []
        }
      },
      "after": {
        "slot": "q-a-9",
        "prompt": "What site-37715495 detail appears at number 9? Apply reading criterion 1.",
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
              "text": "site-37715495-08"
            },
            {
              "paragraph": "b",
              "text": "The anchors hold markers site-37715495-02"
            }
          ],
          "sentence_ids": []
        }
      }
    }
  ],
  "unchanged_slots": [
    "q-a-1",
    "q-a-10",
    "q-a-2",
    "q-a-3",
    "q-a-4",
    "q-a-5",
    "q-a-6",
    "q-a-7",
    "q-a-8"
  ],
  "frozen_passage_fingerprint": "194e174d6f7b4fa7739845d0996bea8978b9a30c82f6ee95b8d9584e21c09a2d",
  "requires_fresh_review": true
}
```

### 2026-12-28 19:56:03 +0330 · refine · fresh-review-decision

[Event 51](events/000051-20261228-195603+0330-refine-fresh-review-decision.json)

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
  "completed": "2026-12-28 19:56:03 +0330",
  "last_completed_stage": "approval",
  "final_rejection_reason": "Not available",
  "retry_number": 0,
  "recovery_count": 0,
  "inference_operations_started": 7,
  "reason": null,
  "chain_operations": 7,
  "elapsed_ms": 2062,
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
