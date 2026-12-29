# Reading attempt

## Attempt overview

Created 2026-12-28 19:56:08 +0330 (Asia/Tehran). Noted status: rejected.

```
{
  "logging_schema_version": 1,
  "attempt_id": "7e04fe45-07c1-485d-aebf-6b404e6a6f53",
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

### 2026-12-28 19:56:08 +0330 · configuration · allocation-resolved

[Event 2](events/000002-20261228-195608+0330-configuration-allocation-resolved.json)

```
{
  "module_id": "08379ed7-0fea-48c9-b971-a26dd4bd868c",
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
    "deadline_at": "2026-12-28T16:41:08.823490+00:00"
  }
}
```

### 2026-12-28 19:56:09 +0330 · configuration · allocation-resolved

[Event 35](events/000035-20261228-195609+0330-configuration-allocation-resolved.json)

```
{
  "module_id": "fb79df3e-d877-4805-b39f-086ec61a0802",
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
    "deadline_at": "2026-12-28T16:41:08.823490+00:00"
  }
}
```

### 2026-12-28 19:56:10 +0330 · configuration · allocation-resolved

[Event 44](events/000044-20261228-195610+0330-configuration-allocation-resolved.json)

```
{
  "module_id": "bfacdd75-08d5-4b6f-aea9-71fbbc2a9bdc",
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
    "deadline_at": "2026-12-28T16:41:08.823490+00:00"
  }
}
```

## Passage generation

### 2026-12-28 19:56:08 +0330 · passage · operation-started

[Event 4](events/000004-20261228-195608+0330-passage-operation-started.json)

```
{
  "module_id": "08379ed7-0fea-48c9-b971-a26dd4bd868c",
  "operation": "generate",
  "request": {
    "_candidate_id": "08379ed7-0fea-48c9-b971-a26dd4bd868c",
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

### 2026-12-28 19:56:08 +0330 · passage · decoded-response

[Event 5](events/000005-20261228-195608+0330-passage-decoded-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "site-78095368",
      "paragraphs": [
        {
          "ref": "a",
          "text": "The anchors hold markers site-78095368-00, site-78095368-01, site-78095368-09. 8716154: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 6709781: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4400234: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 4171844: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 8503505 8082652 6126192 6397646 2883947 1377245 6493310"
        },
        {
          "ref": "b",
          "text": "The anchors hold markers site-78095368-02. They are sunk. The ropes and the sails are dry, and the oars are ready. 8376390: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 7622988: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 9476919: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 7732904 5846651 5621455 2223957 4176448 8563110 1180101 3688227 3210970 3369799 6574627 4171017"
        },
        {
          "ref": "c",
          "text": "The anchors hold markers site-78095368-02. 7899470: The sandbank shifts south after storms, closing a channel that once reached the estuary. 3396712: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4879454: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2555473: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1962156 2501616 4849208 7338048 7063410 2039806 3417675 355205 5996550"
        },
        {
          "ref": "d",
          "text": "The anchors hold markers site-78095368-03. 3699626: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3973896: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1711823: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7844546: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4470876 8291969 3947272 7832351 8253424 5912729 5957450 3145463"
        },
        {
          "ref": "e",
          "text": "The anchors hold markers site-78095368-04. 7781917: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 5640838: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 4637536: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 8148932: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 3787217 9614770 90079 2372912 8954547 3346618 4690005 9482986 5345276 1247631 6568187 737290 2976354"
        },
        {
          "ref": "f",
          "text": "The anchors hold markers site-78095368-05. 6470358: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 383769: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 2369: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 8546833: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 6813374 4379852 3791037 1775053 9545020 661773 8966133 4524456 8964369 5083434 7486942 3193091 4513089 7634760 2345465 3848189"
        },
        {
          "ref": "g",
          "text": "The anchors hold markers site-78095368-06. 2539837: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 3440866: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 2989172: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 4174959: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 4695016 4793606 4487308 2188772 9545082 5351854 5085686 9094817 5707092"
        },
        {
          "ref": "h",
          "text": "The anchors hold markers site-78095368-07. 3251407: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 1111829: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 2926993: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 5213562: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 3660801 4255539 5066446 6877114 1638848 3078320 9638431"
        },
        {
          "ref": "i",
          "text": "The anchors hold markers site-78095368-08. 9173166: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7927326: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 2352466: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 6263396: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4419453 3610337 3569252 8708743 7981084 3577702 253106 2848281 2890415"
        }
      ]
    }
  ]
}
```

### 2026-12-28 19:56:08 +0330 · passage · validated-response

[Event 6](events/000006-20261228-195608+0330-passage-validated-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "site-78095368",
      "paragraphs": [
        {
          "ref": "a",
          "text": "The anchors hold markers site-78095368-00, site-78095368-01, site-78095368-09. 8716154: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 6709781: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4400234: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 4171844: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 8503505 8082652 6126192 6397646 2883947 1377245 6493310"
        },
        {
          "ref": "b",
          "text": "The anchors hold markers site-78095368-02. They are sunk. The ropes and the sails are dry, and the oars are ready. 8376390: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 7622988: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 9476919: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 7732904 5846651 5621455 2223957 4176448 8563110 1180101 3688227 3210970 3369799 6574627 4171017"
        },
        {
          "ref": "c",
          "text": "The anchors hold markers site-78095368-02. 7899470: The sandbank shifts south after storms, closing a channel that once reached the estuary. 3396712: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4879454: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2555473: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1962156 2501616 4849208 7338048 7063410 2039806 3417675 355205 5996550"
        },
        {
          "ref": "d",
          "text": "The anchors hold markers site-78095368-03. 3699626: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3973896: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1711823: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7844546: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4470876 8291969 3947272 7832351 8253424 5912729 5957450 3145463"
        },
        {
          "ref": "e",
          "text": "The anchors hold markers site-78095368-04. 7781917: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 5640838: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 4637536: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 8148932: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 3787217 9614770 90079 2372912 8954547 3346618 4690005 9482986 5345276 1247631 6568187 737290 2976354"
        },
        {
          "ref": "f",
          "text": "The anchors hold markers site-78095368-05. 6470358: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 383769: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 2369: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 8546833: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 6813374 4379852 3791037 1775053 9545020 661773 8966133 4524456 8964369 5083434 7486942 3193091 4513089 7634760 2345465 3848189"
        },
        {
          "ref": "g",
          "text": "The anchors hold markers site-78095368-06. 2539837: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 3440866: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 2989172: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 4174959: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 4695016 4793606 4487308 2188772 9545082 5351854 5085686 9094817 5707092"
        },
        {
          "ref": "h",
          "text": "The anchors hold markers site-78095368-07. 3251407: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 1111829: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 2926993: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 5213562: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 3660801 4255539 5066446 6877114 1638848 3078320 9638431"
        },
        {
          "ref": "i",
          "text": "The anchors hold markers site-78095368-08. 9173166: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7927326: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 2352466: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 6263396: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4419453 3610337 3569252 8708743 7981084 3577702 253106 2848281 2890415"
        }
      ]
    }
  ]
}
```

### 2026-12-28 19:56:08 +0330 · passage · passage-validation

[Event 8](events/000008-20261228-195608+0330-passage-passage-validation.json)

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

### 2026-12-28 19:56:09 +0330 · passage · passage-frozen

[Event 18](events/000018-20261228-195609+0330-passage-passage-frozen.json)

```
[
  {
    "slot": "passage-a",
    "title": "site-78095368",
    "paragraphs": [
      {
        "ref": "a",
        "text": "The anchors hold markers site-78095368-00, site-78095368-01, site-78095368-09. 8716154: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 6709781: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4400234: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 4171844: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 8503505 8082652 6126192 6397646 2883947 1377245 6493310"
      },
      {
        "ref": "b",
        "text": "The anchors hold markers site-78095368-02. They are sunk. The ropes and the sails are dry, and the oars are ready. 8376390: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 7622988: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 9476919: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 7732904 5846651 5621455 2223957 4176448 8563110 1180101 3688227 3210970 3369799 6574627 4171017"
      },
      {
        "ref": "c",
        "text": "The anchors hold markers site-78095368-02. 7899470: The sandbank shifts south after storms, closing a channel that once reached the estuary. 3396712: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4879454: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2555473: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1962156 2501616 4849208 7338048 7063410 2039806 3417675 355205 5996550"
      },
      {
        "ref": "d",
        "text": "The anchors hold markers site-78095368-03. 3699626: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3973896: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1711823: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7844546: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4470876 8291969 3947272 7832351 8253424 5912729 5957450 3145463"
      },
      {
        "ref": "e",
        "text": "The anchors hold markers site-78095368-04. 7781917: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 5640838: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 4637536: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 8148932: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 3787217 9614770 90079 2372912 8954547 3346618 4690005 9482986 5345276 1247631 6568187 737290 2976354"
      },
      {
        "ref": "f",
        "text": "The anchors hold markers site-78095368-05. 6470358: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 383769: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 2369: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 8546833: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 6813374 4379852 3791037 1775053 9545020 661773 8966133 4524456 8964369 5083434 7486942 3193091 4513089 7634760 2345465 3848189"
      },
      {
        "ref": "g",
        "text": "The anchors hold markers site-78095368-06. 2539837: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 3440866: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 2989172: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 4174959: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 4695016 4793606 4487308 2188772 9545082 5351854 5085686 9094817 5707092"
      },
      {
        "ref": "h",
        "text": "The anchors hold markers site-78095368-07. 3251407: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 1111829: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 2926993: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 5213562: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 3660801 4255539 5066446 6877114 1638848 3078320 9638431"
      },
      {
        "ref": "i",
        "text": "The anchors hold markers site-78095368-08. 9173166: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7927326: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 2352466: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 6263396: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4419453 3610337 3569252 8708743 7981084 3577702 253106 2848281 2890415"
      }
    ]
  }
]
```

## Question generation

### 2026-12-28 19:56:09 +0330 · question_feasibility · operation-started

[Event 9](events/000009-20261228-195609+0330-question_feasibility-operation-started.json)

```
{
  "module_id": "08379ed7-0fea-48c9-b971-a26dd4bd868c",
  "operation": "generate",
  "request": {
    "_candidate_id": "08379ed7-0fea-48c9-b971-a26dd4bd868c",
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
        "title": "site-78095368",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The anchors hold markers site-78095368-00, site-78095368-01, site-78095368-09. 8716154: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 6709781: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4400234: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 4171844: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 8503505 8082652 6126192 6397646 2883947 1377245 6493310"
          },
          {
            "ref": "b",
            "text": "The anchors hold markers site-78095368-02. They are sunk. The ropes and the sails are dry, and the oars are ready. 8376390: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 7622988: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 9476919: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 7732904 5846651 5621455 2223957 4176448 8563110 1180101 3688227 3210970 3369799 6574627 4171017"
          },
          {
            "ref": "c",
            "text": "The anchors hold markers site-78095368-02. 7899470: The sandbank shifts south after storms, closing a channel that once reached the estuary. 3396712: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4879454: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2555473: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1962156 2501616 4849208 7338048 7063410 2039806 3417675 355205 5996550"
          },
          {
            "ref": "d",
            "text": "The anchors hold markers site-78095368-03. 3699626: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3973896: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1711823: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7844546: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4470876 8291969 3947272 7832351 8253424 5912729 5957450 3145463"
          },
          {
            "ref": "e",
            "text": "The anchors hold markers site-78095368-04. 7781917: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 5640838: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 4637536: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 8148932: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 3787217 9614770 90079 2372912 8954547 3346618 4690005 9482986 5345276 1247631 6568187 737290 2976354"
          },
          {
            "ref": "f",
            "text": "The anchors hold markers site-78095368-05. 6470358: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 383769: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 2369: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 8546833: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 6813374 4379852 3791037 1775053 9545020 661773 8966133 4524456 8964369 5083434 7486942 3193091 4513089 7634760 2345465 3848189"
          },
          {
            "ref": "g",
            "text": "The anchors hold markers site-78095368-06. 2539837: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 3440866: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 2989172: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 4174959: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 4695016 4793606 4487308 2188772 9545082 5351854 5085686 9094817 5707092"
          },
          {
            "ref": "h",
            "text": "The anchors hold markers site-78095368-07. 3251407: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 1111829: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 2926993: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 5213562: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 3660801 4255539 5066446 6877114 1638848 3078320 9638431"
          },
          {
            "ref": "i",
            "text": "The anchors hold markers site-78095368-08. 9173166: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7927326: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 2352466: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 6263396: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4419453 3610337 3569252 8708743 7981084 3577702 253106 2848281 2890415"
          }
        ]
      }
    ],
    "passage_version": "3959e05a08d8df457d7af26e5d7f8d8d767a0be4092a82f09cfd1ad5dd720365",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 78,
        "text": "The anchors hold markers site-78095368-00, site-78095368-01, site-78095368-09."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 79,
        "end": 179,
        "text": "8716154: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 180,
        "end": 280,
        "text": "6709781: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 281,
        "end": 379,
        "text": "4400234: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 380,
        "end": 480,
        "text": "4171844: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "a6",
        "paragraph": "a",
        "start": 481,
        "end": 536,
        "text": "8503505 8082652 6126192 6397646 2883947 1377245 6493310"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-78095368-02."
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
        "end": 208,
        "text": "8376390: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 209,
        "end": 302,
        "text": "7622988: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 303,
        "end": 403,
        "text": "9476919: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 404,
        "end": 499,
        "text": "7732904 5846651 5621455 2223957 4176448 8563110 1180101 3688227 3210970 3369799 6574627 4171017"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-78095368-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 43,
        "end": 140,
        "text": "7899470: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 141,
        "end": 238,
        "text": "3396712: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 239,
        "end": 336,
        "text": "4879454: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 337,
        "end": 435,
        "text": "2555473: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 436,
        "end": 506,
        "text": "1962156 2501616 4849208 7338048 7063410 2039806 3417675 355205 5996550"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-78095368-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 43,
        "end": 136,
        "text": "3699626: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 137,
        "end": 235,
        "text": "3973896: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 236,
        "end": 330,
        "text": "1711823: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 331,
        "end": 428,
        "text": "7844546: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "d6",
        "paragraph": "d",
        "start": 429,
        "end": 492,
        "text": "4470876 8291969 3947272 7832351 8253424 5912729 5957450 3145463"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-78095368-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 43,
        "end": 135,
        "text": "7781917: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 136,
        "end": 229,
        "text": "5640838: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 230,
        "end": 330,
        "text": "4637536: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 331,
        "end": 431,
        "text": "8148932: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "e6",
        "paragraph": "e",
        "start": 432,
        "end": 532,
        "text": "3787217 9614770 90079 2372912 8954547 3346618 4690005 9482986 5345276 1247631 6568187 737290 2976354"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-78095368-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 43,
        "end": 143,
        "text": "6470358: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 144,
        "end": 236,
        "text": "383769: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 237,
        "end": 326,
        "text": "2369: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 327,
        "end": 419,
        "text": "8546833: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "f6",
        "paragraph": "f",
        "start": 420,
        "end": 546,
        "text": "6813374 4379852 3791037 1775053 9545020 661773 8966133 4524456 8964369 5083434 7486942 3193091 4513089 7634760 2345465 3848189"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-78095368-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 43,
        "end": 137,
        "text": "2539837: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 138,
        "end": 230,
        "text": "3440866: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 231,
        "end": 331,
        "text": "2989172: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 332,
        "end": 432,
        "text": "4174959: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "start": 433,
        "end": 504,
        "text": "4695016 4793606 4487308 2188772 9545082 5351854 5085686 9094817 5707092"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-78095368-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 43,
        "end": 136,
        "text": "3251407: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 137,
        "end": 237,
        "text": "1111829: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 238,
        "end": 332,
        "text": "2926993: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 333,
        "end": 427,
        "text": "5213562: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "start": 428,
        "end": 483,
        "text": "3660801 4255539 5066446 6877114 1638848 3078320 9638431"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-78095368-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 43,
        "end": 137,
        "text": "9173166: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 138,
        "end": 230,
        "text": "7927326: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 231,
        "end": 329,
        "text": "2352466: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 330,
        "end": 430,
        "text": "6263396: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "start": 431,
        "end": 501,
        "text": "4419453 3610337 3569252 8708743 7981084 3577702 253106 2848281 2890415"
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

### 2026-12-28 19:56:09 +0330 · question_feasibility · decoded-response

[Event 10](events/000010-20261228-195609+0330-question_feasibility-decoded-response.json)

```
{
  "passage_version": "3959e05a08d8df457d7af26e5d7f8d8d767a0be4092a82f09cfd1ad5dd720365",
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

### 2026-12-28 19:56:09 +0330 · question_feasibility · validated-response

[Event 11](events/000011-20261228-195609+0330-question_feasibility-validated-response.json)

```
{
  "passage_version": "3959e05a08d8df457d7af26e5d7f8d8d767a0be4092a82f09cfd1ad5dd720365",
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

### 2026-12-28 19:56:09 +0330 · reference_review · operation-started

[Event 13](events/000013-20261228-195609+0330-reference_review-operation-started.json)

```
{
  "module_id": "08379ed7-0fea-48c9-b971-a26dd4bd868c",
  "operation": "generate",
  "request": {
    "_candidate_id": "08379ed7-0fea-48c9-b971-a26dd4bd868c",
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
        "title": "site-78095368",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The anchors hold markers site-78095368-00, site-78095368-01, site-78095368-09. 8716154: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 6709781: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4400234: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 4171844: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 8503505 8082652 6126192 6397646 2883947 1377245 6493310"
          },
          {
            "ref": "b",
            "text": "The anchors hold markers site-78095368-02. They are sunk. The ropes and the sails are dry, and the oars are ready. 8376390: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 7622988: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 9476919: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 7732904 5846651 5621455 2223957 4176448 8563110 1180101 3688227 3210970 3369799 6574627 4171017"
          },
          {
            "ref": "c",
            "text": "The anchors hold markers site-78095368-02. 7899470: The sandbank shifts south after storms, closing a channel that once reached the estuary. 3396712: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4879454: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2555473: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1962156 2501616 4849208 7338048 7063410 2039806 3417675 355205 5996550"
          },
          {
            "ref": "d",
            "text": "The anchors hold markers site-78095368-03. 3699626: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3973896: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1711823: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7844546: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4470876 8291969 3947272 7832351 8253424 5912729 5957450 3145463"
          },
          {
            "ref": "e",
            "text": "The anchors hold markers site-78095368-04. 7781917: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 5640838: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 4637536: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 8148932: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 3787217 9614770 90079 2372912 8954547 3346618 4690005 9482986 5345276 1247631 6568187 737290 2976354"
          },
          {
            "ref": "f",
            "text": "The anchors hold markers site-78095368-05. 6470358: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 383769: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 2369: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 8546833: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 6813374 4379852 3791037 1775053 9545020 661773 8966133 4524456 8964369 5083434 7486942 3193091 4513089 7634760 2345465 3848189"
          },
          {
            "ref": "g",
            "text": "The anchors hold markers site-78095368-06. 2539837: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 3440866: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 2989172: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 4174959: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 4695016 4793606 4487308 2188772 9545082 5351854 5085686 9094817 5707092"
          },
          {
            "ref": "h",
            "text": "The anchors hold markers site-78095368-07. 3251407: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 1111829: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 2926993: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 5213562: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 3660801 4255539 5066446 6877114 1638848 3078320 9638431"
          },
          {
            "ref": "i",
            "text": "The anchors hold markers site-78095368-08. 9173166: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7927326: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 2352466: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 6263396: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4419453 3610337 3569252 8708743 7981084 3577702 253106 2848281 2890415"
          }
        ]
      }
    ],
    "passage_version": "3959e05a08d8df457d7af26e5d7f8d8d767a0be4092a82f09cfd1ad5dd720365",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 78,
        "text": "The anchors hold markers site-78095368-00, site-78095368-01, site-78095368-09."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 79,
        "end": 179,
        "text": "8716154: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 180,
        "end": 280,
        "text": "6709781: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 281,
        "end": 379,
        "text": "4400234: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 380,
        "end": 480,
        "text": "4171844: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "a6",
        "paragraph": "a",
        "start": 481,
        "end": 536,
        "text": "8503505 8082652 6126192 6397646 2883947 1377245 6493310"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-78095368-02."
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
        "end": 208,
        "text": "8376390: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 209,
        "end": 302,
        "text": "7622988: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 303,
        "end": 403,
        "text": "9476919: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 404,
        "end": 499,
        "text": "7732904 5846651 5621455 2223957 4176448 8563110 1180101 3688227 3210970 3369799 6574627 4171017"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-78095368-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 43,
        "end": 140,
        "text": "7899470: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 141,
        "end": 238,
        "text": "3396712: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 239,
        "end": 336,
        "text": "4879454: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 337,
        "end": 435,
        "text": "2555473: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 436,
        "end": 506,
        "text": "1962156 2501616 4849208 7338048 7063410 2039806 3417675 355205 5996550"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-78095368-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 43,
        "end": 136,
        "text": "3699626: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 137,
        "end": 235,
        "text": "3973896: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 236,
        "end": 330,
        "text": "1711823: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 331,
        "end": 428,
        "text": "7844546: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "d6",
        "paragraph": "d",
        "start": 429,
        "end": 492,
        "text": "4470876 8291969 3947272 7832351 8253424 5912729 5957450 3145463"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-78095368-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 43,
        "end": 135,
        "text": "7781917: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 136,
        "end": 229,
        "text": "5640838: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 230,
        "end": 330,
        "text": "4637536: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 331,
        "end": 431,
        "text": "8148932: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "e6",
        "paragraph": "e",
        "start": 432,
        "end": 532,
        "text": "3787217 9614770 90079 2372912 8954547 3346618 4690005 9482986 5345276 1247631 6568187 737290 2976354"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-78095368-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 43,
        "end": 143,
        "text": "6470358: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 144,
        "end": 236,
        "text": "383769: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 237,
        "end": 326,
        "text": "2369: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 327,
        "end": 419,
        "text": "8546833: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "f6",
        "paragraph": "f",
        "start": 420,
        "end": 546,
        "text": "6813374 4379852 3791037 1775053 9545020 661773 8966133 4524456 8964369 5083434 7486942 3193091 4513089 7634760 2345465 3848189"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-78095368-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 43,
        "end": 137,
        "text": "2539837: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 138,
        "end": 230,
        "text": "3440866: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 231,
        "end": 331,
        "text": "2989172: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 332,
        "end": 432,
        "text": "4174959: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "start": 433,
        "end": 504,
        "text": "4695016 4793606 4487308 2188772 9545082 5351854 5085686 9094817 5707092"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-78095368-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 43,
        "end": 136,
        "text": "3251407: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 137,
        "end": 237,
        "text": "1111829: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 238,
        "end": 332,
        "text": "2926993: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 333,
        "end": 427,
        "text": "5213562: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "start": 428,
        "end": 483,
        "text": "3660801 4255539 5066446 6877114 1638848 3078320 9638431"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-78095368-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 43,
        "end": 137,
        "text": "9173166: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 138,
        "end": 230,
        "text": "7927326: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 231,
        "end": 329,
        "text": "2352466: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 330,
        "end": 430,
        "text": "6263396: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "start": 431,
        "end": 501,
        "text": "4419453 3610337 3569252 8708743 7981084 3577702 253106 2848281 2890415"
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

### 2026-12-28 19:56:09 +0330 · reference_review · decoded-response

[Event 14](events/000014-20261228-195609+0330-reference_review-decoded-response.json)

```
{
  "passage_version": "3959e05a08d8df457d7af26e5d7f8d8d767a0be4092a82f09cfd1ad5dd720365",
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

### 2026-12-28 19:56:09 +0330 · reference_review · validated-response

[Event 15](events/000015-20261228-195609+0330-reference_review-validated-response.json)

```
{
  "passage_version": "3959e05a08d8df457d7af26e5d7f8d8d767a0be4092a82f09cfd1ad5dd720365",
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

### 2026-12-28 19:56:09 +0330 · questions · preflight-verdict

[Event 17](events/000017-20261228-195609+0330-questions-preflight-verdict.json)

```
{
  "passage_version": "3959e05a08d8df457d7af26e5d7f8d8d767a0be4092a82f09cfd1ad5dd720365",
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

### 2026-12-28 19:56:09 +0330 · questions · operation-started

[Event 19](events/000019-20261228-195609+0330-questions-operation-started.json)

```
{
  "module_id": "08379ed7-0fea-48c9-b971-a26dd4bd868c",
  "operation": "generate",
  "request": {
    "_candidate_id": "08379ed7-0fea-48c9-b971-a26dd4bd868c",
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
        "title": "site-78095368",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The anchors hold markers site-78095368-00, site-78095368-01, site-78095368-09. 8716154: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 6709781: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4400234: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 4171844: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 8503505 8082652 6126192 6397646 2883947 1377245 6493310"
          },
          {
            "ref": "b",
            "text": "The anchors hold markers site-78095368-02. They are sunk. The ropes and the sails are dry, and the oars are ready. 8376390: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 7622988: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 9476919: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 7732904 5846651 5621455 2223957 4176448 8563110 1180101 3688227 3210970 3369799 6574627 4171017"
          },
          {
            "ref": "c",
            "text": "The anchors hold markers site-78095368-02. 7899470: The sandbank shifts south after storms, closing a channel that once reached the estuary. 3396712: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4879454: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2555473: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1962156 2501616 4849208 7338048 7063410 2039806 3417675 355205 5996550"
          },
          {
            "ref": "d",
            "text": "The anchors hold markers site-78095368-03. 3699626: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3973896: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1711823: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7844546: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4470876 8291969 3947272 7832351 8253424 5912729 5957450 3145463"
          },
          {
            "ref": "e",
            "text": "The anchors hold markers site-78095368-04. 7781917: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 5640838: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 4637536: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 8148932: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 3787217 9614770 90079 2372912 8954547 3346618 4690005 9482986 5345276 1247631 6568187 737290 2976354"
          },
          {
            "ref": "f",
            "text": "The anchors hold markers site-78095368-05. 6470358: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 383769: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 2369: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 8546833: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 6813374 4379852 3791037 1775053 9545020 661773 8966133 4524456 8964369 5083434 7486942 3193091 4513089 7634760 2345465 3848189"
          },
          {
            "ref": "g",
            "text": "The anchors hold markers site-78095368-06. 2539837: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 3440866: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 2989172: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 4174959: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 4695016 4793606 4487308 2188772 9545082 5351854 5085686 9094817 5707092"
          },
          {
            "ref": "h",
            "text": "The anchors hold markers site-78095368-07. 3251407: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 1111829: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 2926993: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 5213562: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 3660801 4255539 5066446 6877114 1638848 3078320 9638431"
          },
          {
            "ref": "i",
            "text": "The anchors hold markers site-78095368-08. 9173166: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7927326: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 2352466: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 6263396: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4419453 3610337 3569252 8708743 7981084 3577702 253106 2848281 2890415"
          }
        ]
      }
    ],
    "passage_version": "3959e05a08d8df457d7af26e5d7f8d8d767a0be4092a82f09cfd1ad5dd720365",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 78,
        "text": "The anchors hold markers site-78095368-00, site-78095368-01, site-78095368-09."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 79,
        "end": 179,
        "text": "8716154: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 180,
        "end": 280,
        "text": "6709781: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 281,
        "end": 379,
        "text": "4400234: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 380,
        "end": 480,
        "text": "4171844: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "a6",
        "paragraph": "a",
        "start": 481,
        "end": 536,
        "text": "8503505 8082652 6126192 6397646 2883947 1377245 6493310"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-78095368-02."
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
        "end": 208,
        "text": "8376390: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 209,
        "end": 302,
        "text": "7622988: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 303,
        "end": 403,
        "text": "9476919: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 404,
        "end": 499,
        "text": "7732904 5846651 5621455 2223957 4176448 8563110 1180101 3688227 3210970 3369799 6574627 4171017"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-78095368-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 43,
        "end": 140,
        "text": "7899470: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 141,
        "end": 238,
        "text": "3396712: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 239,
        "end": 336,
        "text": "4879454: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 337,
        "end": 435,
        "text": "2555473: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 436,
        "end": 506,
        "text": "1962156 2501616 4849208 7338048 7063410 2039806 3417675 355205 5996550"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-78095368-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 43,
        "end": 136,
        "text": "3699626: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 137,
        "end": 235,
        "text": "3973896: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 236,
        "end": 330,
        "text": "1711823: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 331,
        "end": 428,
        "text": "7844546: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "d6",
        "paragraph": "d",
        "start": 429,
        "end": 492,
        "text": "4470876 8291969 3947272 7832351 8253424 5912729 5957450 3145463"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-78095368-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 43,
        "end": 135,
        "text": "7781917: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 136,
        "end": 229,
        "text": "5640838: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 230,
        "end": 330,
        "text": "4637536: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 331,
        "end": 431,
        "text": "8148932: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "e6",
        "paragraph": "e",
        "start": 432,
        "end": 532,
        "text": "3787217 9614770 90079 2372912 8954547 3346618 4690005 9482986 5345276 1247631 6568187 737290 2976354"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-78095368-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 43,
        "end": 143,
        "text": "6470358: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 144,
        "end": 236,
        "text": "383769: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 237,
        "end": 326,
        "text": "2369: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 327,
        "end": 419,
        "text": "8546833: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "f6",
        "paragraph": "f",
        "start": 420,
        "end": 546,
        "text": "6813374 4379852 3791037 1775053 9545020 661773 8966133 4524456 8964369 5083434 7486942 3193091 4513089 7634760 2345465 3848189"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-78095368-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 43,
        "end": 137,
        "text": "2539837: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 138,
        "end": 230,
        "text": "3440866: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 231,
        "end": 331,
        "text": "2989172: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 332,
        "end": 432,
        "text": "4174959: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "start": 433,
        "end": 504,
        "text": "4695016 4793606 4487308 2188772 9545082 5351854 5085686 9094817 5707092"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-78095368-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 43,
        "end": 136,
        "text": "3251407: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 137,
        "end": 237,
        "text": "1111829: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 238,
        "end": 332,
        "text": "2926993: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 333,
        "end": 427,
        "text": "5213562: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "start": 428,
        "end": 483,
        "text": "3660801 4255539 5066446 6877114 1638848 3078320 9638431"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-78095368-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 43,
        "end": 137,
        "text": "9173166: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 138,
        "end": 230,
        "text": "7927326: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 231,
        "end": 329,
        "text": "2352466: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 330,
        "end": 430,
        "text": "6263396: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "start": 431,
        "end": 501,
        "text": "4419453 3610337 3569252 8708743 7981084 3577702 253106 2848281 2890415"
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

### 2026-12-28 19:56:09 +0330 · questions · decoded-response

[Event 20](events/000020-20261228-195609+0330-questions-decoded-response.json)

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
      "prompt": "What site-78095368 detail appears at number 1?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-78095368-00"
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
            "text": "site-78095368-00"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-2",
      "prompt": "What site-78095368 detail appears at number 2?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-78095368-01"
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
            "text": "site-78095368-01"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-3",
      "prompt": "What site-78095368 detail appears at number 3?",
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
      "prompt": "What site-78095368 detail appears at number 4?",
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
            "text": "site-78095368-03"
          },
          {
            "paragraph": "f",
            "text": "The anchors hold markers site-78095368-05"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-5",
      "prompt": "What site-78095368 detail appears at number 5?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-d",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "e",
            "text": "site-78095368-04"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-6",
      "prompt": "What site-78095368 detail appears at number 6?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-d",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "site-78095368-05"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-7",
      "prompt": "What site-78095368 detail appears at number 7?",
      "justification": "Fixture",
      "family": "MATCHING_FEATURES",
      "group": "g-e",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-78095368-06"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-8",
      "prompt": "What site-78095368 detail appears at number 8?",
      "justification": "Fixture",
      "family": "MATCHING_FEATURES",
      "group": "g-e",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-78095368-07"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-9",
      "prompt": "What site-78095368 detail appears at number 9?",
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
            "text": "site-78095368-08"
          },
          {
            "paragraph": "b",
            "text": "The anchors hold markers site-78095368-02"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-10",
      "prompt": "What site-78095368 detail appears at number 10?",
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
            "text": "site-78095368-09"
          }
        ],
        "sentence_ids": []
      }
    }
  ],
  "rationale": "Offline fixture"
}
```

### 2026-12-28 19:56:09 +0330 · questions · validated-response

[Event 21](events/000021-20261228-195609+0330-questions-validated-response.json)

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
      "prompt": "What site-78095368 detail appears at number 1?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-78095368-00"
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
            "text": "site-78095368-00"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-2",
      "prompt": "What site-78095368 detail appears at number 2?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-78095368-01"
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
            "text": "site-78095368-01"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-3",
      "prompt": "What site-78095368 detail appears at number 3?",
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
      "prompt": "What site-78095368 detail appears at number 4?",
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
            "text": "site-78095368-03"
          },
          {
            "paragraph": "f",
            "text": "The anchors hold markers site-78095368-05"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-5",
      "prompt": "What site-78095368 detail appears at number 5?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-d",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "e",
            "text": "site-78095368-04"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-6",
      "prompt": "What site-78095368 detail appears at number 6?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-d",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "site-78095368-05"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-7",
      "prompt": "What site-78095368 detail appears at number 7?",
      "justification": "Fixture",
      "family": "MATCHING_FEATURES",
      "group": "g-e",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-78095368-06"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-8",
      "prompt": "What site-78095368 detail appears at number 8?",
      "justification": "Fixture",
      "family": "MATCHING_FEATURES",
      "group": "g-e",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-78095368-07"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-9",
      "prompt": "What site-78095368 detail appears at number 9?",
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
            "text": "site-78095368-08"
          },
          {
            "paragraph": "b",
            "text": "The anchors hold markers site-78095368-02"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-10",
      "prompt": "What site-78095368 detail appears at number 10?",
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
            "text": "site-78095368-09"
          }
        ],
        "sentence_ids": []
      }
    }
  ],
  "rationale": "Offline fixture"
}
```

### 2026-12-28 19:56:09 +0330 · questions · candidate-validated

[Event 23](events/000023-20261228-195609+0330-questions-candidate-validated.json)

```
{
  "questions": [
    {
      "difficulty": "A1",
      "id": "unit-2507c68589e9ca10ff80b1ba8f413d4f",
      "passage_id": "passage-79304af9ef3dd71bab77d26e33585372",
      "target_band": "C1",
      "competency": "R02",
      "prompt": "What site-78095368 detail appears at number 1?",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 4
      }
    },
    {
      "difficulty": "A1",
      "id": "unit-5a989b6f97ce2fb8266bee33644e9612",
      "passage_id": "passage-79304af9ef3dd71bab77d26e33585372",
      "target_band": "C1",
      "competency": "R02",
      "prompt": "What site-78095368 detail appears at number 2?",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 4
      }
    },
    {
      "difficulty": "A2",
      "id": "unit-621b431bc16c505dbd573012ec964ded",
      "passage_id": "passage-79304af9ef3dd71bab77d26e33585372",
      "target_band": "C1",
      "competency": "R06",
      "prompt": "In paragraph B, what does “They” refer to?",
      "family": "REFERENCE_IDENTIFICATION",
      "response": {
        "options": [
          {
            "id": "option-0c9051f18faaad1613ddacf93acb510b",
            "text": "the oars"
          },
          {
            "id": "option-42c9d799e055b9c07371cd340db9cdc7",
            "text": "the sails"
          },
          {
            "id": "option-8e27e92f5ca646d6a56443b5dfa14e18",
            "text": "The anchors"
          },
          {
            "id": "option-c88a38409fc8675fe409f5bd6b68d60a",
            "text": "The ropes"
          }
        ],
        "expression": {
          "id": "expression-3eab78396c9d0238c3f106533994cf4a",
          "passage_id": "passage-79304af9ef3dd71bab77d26e33585372",
          "paragraph_id": "para-f3360d4ae881697eb5da491679b1cc16",
          "start": 43,
          "end": 47,
          "text": "They"
        }
      }
    },
    {
      "difficulty": "B1",
      "id": "unit-9c4d411074d1db5a6f7d369a2f6645fb",
      "passage_id": "passage-79304af9ef3dd71bab77d26e33585372",
      "target_band": "C1",
      "competency": "R01",
      "prompt": "What site-78095368 detail appears at number 4?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-11571f35da12fdd23a68092021f8425e",
            "text": "Option c"
          },
          {
            "id": "option-a4e9e4a00c3ed4c94f4a937946959f94",
            "text": "Option a"
          },
          {
            "id": "option-cd1ffd2081c761bd0ea164a9f16f86ba",
            "text": "Option d"
          },
          {
            "id": "option-e1b6488ba826f4293e320efedc18d9b1",
            "text": "Option b"
          }
        ]
      }
    },
    {
      "difficulty": "B2",
      "task_id": "group-ed8b5fce39c41fa675c867e799069fc3",
      "id": "unit-a71bf695ea8f2ad0882125fb403d8816",
      "passage_id": "passage-79304af9ef3dd71bab77d26e33585372",
      "target_band": "C1",
      "competency": "R08",
      "prompt": "What site-78095368 detail appears at number 5?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-ed8b5fce39c41fa675c867e799069fc3"
      }
    },
    {
      "difficulty": "B2",
      "task_id": "group-ed8b5fce39c41fa675c867e799069fc3",
      "id": "unit-c7837e02d738b119a6694f30781ba110",
      "passage_id": "passage-79304af9ef3dd71bab77d26e33585372",
      "target_band": "C1",
      "competency": "R05",
      "prompt": "What site-78095368 detail appears at number 6?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-ed8b5fce39c41fa675c867e799069fc3"
      }
    },
    {
      "difficulty": "C1",
      "task_id": "group-d3067324f9adb27995144d9992c8806d",
      "id": "unit-a83815669194ca94df99e9896845013f",
      "passage_id": "passage-79304af9ef3dd71bab77d26e33585372",
      "target_band": "C1",
      "competency": "R07",
      "prompt": "What site-78095368 detail appears at number 7?",
      "family": "MATCHING_FEATURES",
      "response": {
        "group_id": "group-d3067324f9adb27995144d9992c8806d"
      }
    },
    {
      "difficulty": "C1",
      "task_id": "group-d3067324f9adb27995144d9992c8806d",
      "id": "unit-4a17d781f025ee6e65f3113662ad72f5",
      "passage_id": "passage-79304af9ef3dd71bab77d26e33585372",
      "target_band": "C1",
      "competency": "R04",
      "prompt": "What site-78095368 detail appears at number 8?",
      "family": "MATCHING_FEATURES",
      "response": {
        "group_id": "group-d3067324f9adb27995144d9992c8806d"
      }
    },
    {
      "difficulty": "C2",
      "id": "unit-8be76cd6ec9ffe82fa002e953af8cfb3",
      "passage_id": "passage-79304af9ef3dd71bab77d26e33585372",
      "target_band": "C1",
      "competency": "R09",
      "prompt": "What site-78095368 detail appears at number 9?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-28c80caa5b3e271d0613f380f339876c",
            "text": "Option c"
          },
          {
            "id": "option-353637c2047c721b3f1f5d5a90ad046d",
            "text": "Option d"
          },
          {
            "id": "option-3da26ca577638544d94b3be0ea9a2c74",
            "text": "Option a"
          },
          {
            "id": "option-b72f45ac56923242fdfb996267092578",
            "text": "Option b"
          }
        ]
      }
    },
    {
      "difficulty": "C2",
      "id": "unit-fcecd1f233027fafc280efe07815506a",
      "passage_id": "passage-79304af9ef3dd71bab77d26e33585372",
      "target_band": "C1",
      "competency": "R03",
      "prompt": "What site-78095368 detail appears at number 10?",
      "family": "VOCABULARY_IN_CONTEXT",
      "response": {
        "options": [
          {
            "id": "option-25d40a636fe8887fb9e081e0744334b4",
            "text": "Option d"
          },
          {
            "id": "option-9ac75f6c0a33e5d58b81721cc8fcedc2",
            "text": "Option a"
          },
          {
            "id": "option-f813d23b4d4d0561837148a70a932605",
            "text": "Option b"
          },
          {
            "id": "option-fd5c9600f455608b101d781df5d9321f",
            "text": "Option c"
          }
        ]
      }
    }
  ],
  "author_answers": [
    {
      "unit_id": "unit-2507c68589e9ca10ff80b1ba8f413d4f",
      "answer": [
        "site-78095368-00"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-2d754c6c941373f554a8ee4768e57cd5",
            "passage_id": "passage-79304af9ef3dd71bab77d26e33585372",
            "paragraph_id": "para-87139207608080a9cd1a8448d8af1d57",
            "start": 25,
            "end": 41,
            "text": "site-78095368-00"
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
      "unit_id": "unit-5a989b6f97ce2fb8266bee33644e9612",
      "answer": [
        "site-78095368-01"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-1a5acdabf2c86bef016b59433f9a3290",
            "passage_id": "passage-79304af9ef3dd71bab77d26e33585372",
            "paragraph_id": "para-87139207608080a9cd1a8448d8af1d57",
            "start": 43,
            "end": 59,
            "text": "site-78095368-01"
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
      "unit_id": "unit-621b431bc16c505dbd573012ec964ded",
      "answer": "option-8e27e92f5ca646d6a56443b5dfa14e18",
      "justification": "The pronoun resumes the preceding subject.",
      "evidence": {
        "anchors": [
          {
            "id": "expression-3eab78396c9d0238c3f106533994cf4a",
            "passage_id": "passage-79304af9ef3dd71bab77d26e33585372",
            "paragraph_id": "para-f3360d4ae881697eb5da491679b1cc16",
            "start": 43,
            "end": 47,
            "text": "They"
          },
          {
            "id": "option-8e27e92f5ca646d6a56443b5dfa14e18",
            "passage_id": "passage-79304af9ef3dd71bab77d26e33585372",
            "paragraph_id": "para-f3360d4ae881697eb5da491679b1cc16",
            "start": 0,
            "end": 11,
            "text": "The anchors"
          },
          {
            "id": "span-b0cbae31910b6c60338beacadf9ef55b",
            "passage_id": "passage-79304af9ef3dd71bab77d26e33585372",
            "paragraph_id": "para-f3360d4ae881697eb5da491679b1cc16",
            "start": 0,
            "end": 42,
            "text": "The anchors hold markers site-78095368-02."
          },
          {
            "id": "span-eafb4f07470ebe35ccdf6c1e1a6a873c",
            "passage_id": "passage-79304af9ef3dd71bab77d26e33585372",
            "paragraph_id": "para-f3360d4ae881697eb5da491679b1cc16",
            "start": 43,
            "end": 57,
            "text": "They are sunk."
          },
          {
            "id": "span-5a01f1de54e733fd8d0dc10917a71dc0",
            "passage_id": "passage-79304af9ef3dd71bab77d26e33585372",
            "paragraph_id": "para-f3360d4ae881697eb5da491679b1cc16",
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
      "unit_id": "unit-9c4d411074d1db5a6f7d369a2f6645fb",
      "answer": "option-a4e9e4a00c3ed4c94f4a937946959f94",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-91454af5e2d450b1c2548b343cfc7aa7",
            "passage_id": "passage-79304af9ef3dd71bab77d26e33585372",
            "paragraph_id": "para-75b3b66e7b8c3a40add626b874c34b8f",
            "start": 25,
            "end": 41,
            "text": "site-78095368-03"
          },
          {
            "id": "span-9fff7e344c4bcbf9e31ace22c7a50184",
            "passage_id": "passage-79304af9ef3dd71bab77d26e33585372",
            "paragraph_id": "para-eefd7865864c5be221df42c863fbb33c",
            "start": 0,
            "end": 41,
            "text": "The anchors hold markers site-78095368-05"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-a71bf695ea8f2ad0882125fb403d8816",
      "answer": "option-f40b0209bd22507aeceaa70f5ebb8469",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-b9729406bb29e890ed766ebd2a00027c",
            "passage_id": "passage-79304af9ef3dd71bab77d26e33585372",
            "paragraph_id": "para-61b5e448f9d4194f4579da5b7c7fde11",
            "start": 25,
            "end": 41,
            "text": "site-78095368-04"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-c7837e02d738b119a6694f30781ba110",
      "answer": "option-7f9d4e8604e990565053c7b0e39cd963",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-bf53b49805f48659c283ad3da1f5009f",
            "passage_id": "passage-79304af9ef3dd71bab77d26e33585372",
            "paragraph_id": "para-eefd7865864c5be221df42c863fbb33c",
            "start": 25,
            "end": 41,
            "text": "site-78095368-05"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-a83815669194ca94df99e9896845013f",
      "answer": "option-97eeb99eb9e97cca88e8a2c4bc3a3d76",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-0855d24f13de493e3f3e02547b46de95",
            "passage_id": "passage-79304af9ef3dd71bab77d26e33585372",
            "paragraph_id": "para-c3f62abc07008f4ebeb966603944ab6f",
            "start": 25,
            "end": 41,
            "text": "site-78095368-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-4a17d781f025ee6e65f3113662ad72f5",
      "answer": "option-444e0f5df323ed67baffdf275e90b5f9",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-ca6eff3a9ce6c60aab3f52cce96245bc",
            "passage_id": "passage-79304af9ef3dd71bab77d26e33585372",
            "paragraph_id": "para-d7858d4931c366e07dc8d7413644dba0",
            "start": 25,
            "end": 41,
            "text": "site-78095368-07"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-8be76cd6ec9ffe82fa002e953af8cfb3",
      "answer": "option-3da26ca577638544d94b3be0ea9a2c74",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-f3394b31bc9ed71c6290e9ed5de0a22c",
            "passage_id": "passage-79304af9ef3dd71bab77d26e33585372",
            "paragraph_id": "para-84c33ef031a926fac5c1c86242942127",
            "start": 25,
            "end": 41,
            "text": "site-78095368-08"
          },
          {
            "id": "span-ed22dda1820764efef949c51f6e38370",
            "passage_id": "passage-79304af9ef3dd71bab77d26e33585372",
            "paragraph_id": "para-f3360d4ae881697eb5da491679b1cc16",
            "start": 0,
            "end": 41,
            "text": "The anchors hold markers site-78095368-02"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-fcecd1f233027fafc280efe07815506a",
      "answer": "option-9ac75f6c0a33e5d58b81721cc8fcedc2",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-e18d8b6f7a44ea5880a0d7db309a963d",
            "passage_id": "passage-79304af9ef3dd71bab77d26e33585372",
            "paragraph_id": "para-87139207608080a9cd1a8448d8af1d57",
            "start": 61,
            "end": 77,
            "text": "site-78095368-09"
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
      "id": "passage-79304af9ef3dd71bab77d26e33585372",
      "ordinal": 1,
      "target_band": "C1",
      "genre": "analytical_essay",
      "topic": "public communication",
      "reading_purpose": "information_and_argument",
      "title": "site-78095368",
      "word_count": 675,
      "paragraphs": [
        {
          "id": "para-87139207608080a9cd1a8448d8af1d57",
          "text": "The anchors hold markers site-78095368-00, site-78095368-01, site-78095368-09. 8716154: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 6709781: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4400234: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 4171844: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 8503505 8082652 6126192 6397646 2883947 1377245 6493310"
        },
        {
          "id": "para-f3360d4ae881697eb5da491679b1cc16",
          "text": "The anchors hold markers site-78095368-02. They are sunk. The ropes and the sails are dry, and the oars are ready. 8376390: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 7622988: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 9476919: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 7732904 5846651 5621455 2223957 4176448 8563110 1180101 3688227 3210970 3369799 6574627 4171017"
        },
        {
          "id": "para-292533273fdc9692e751a5b6ded47f2c",
          "text": "The anchors hold markers site-78095368-02. 7899470: The sandbank shifts south after storms, closing a channel that once reached the estuary. 3396712: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4879454: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2555473: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1962156 2501616 4849208 7338048 7063410 2039806 3417675 355205 5996550"
        },
        {
          "id": "para-75b3b66e7b8c3a40add626b874c34b8f",
          "text": "The anchors hold markers site-78095368-03. 3699626: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3973896: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1711823: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7844546: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4470876 8291969 3947272 7832351 8253424 5912729 5957450 3145463"
        },
        {
          "id": "para-61b5e448f9d4194f4579da5b7c7fde11",
          "text": "The anchors hold markers site-78095368-04. 7781917: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 5640838: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 4637536: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 8148932: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 3787217 9614770 90079 2372912 8954547 3346618 4690005 9482986 5345276 1247631 6568187 737290 2976354"
        },
        {
          "id": "para-eefd7865864c5be221df42c863fbb33c",
          "text": "The anchors hold markers site-78095368-05. 6470358: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 383769: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 2369: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 8546833: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 6813374 4379852 3791037 1775053 9545020 661773 8966133 4524456 8964369 5083434 7486942 3193091 4513089 7634760 2345465 3848189"
        },
        {
          "id": "para-c3f62abc07008f4ebeb966603944ab6f",
          "text": "The anchors hold markers site-78095368-06. 2539837: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 3440866: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 2989172: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 4174959: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 4695016 4793606 4487308 2188772 9545082 5351854 5085686 9094817 5707092"
        },
        {
          "id": "para-d7858d4931c366e07dc8d7413644dba0",
          "text": "The anchors hold markers site-78095368-07. 3251407: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 1111829: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 2926993: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 5213562: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 3660801 4255539 5066446 6877114 1638848 3078320 9638431"
        },
        {
          "id": "para-84c33ef031a926fac5c1c86242942127",
          "text": "The anchors hold markers site-78095368-08. 9173166: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7927326: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 2352466: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 6263396: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4419453 3610337 3569252 8708743 7981084 3577702 253106 2848281 2890415"
        }
      ]
    }
  ],
  "allocation_slots": {
    "q-a-1": {
      "question_id": "unit-2507c68589e9ca10ff80b1ba8f413d4f",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-2": {
      "question_id": "unit-5a989b6f97ce2fb8266bee33644e9612",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-3": {
      "question_id": "unit-621b431bc16c505dbd573012ec964ded",
      "reading_operation": "Resolve a referring expression or interpret a cohesive link."
    },
    "q-a-4": {
      "question_id": "unit-9c4d411074d1db5a6f7d369a2f6645fb",
      "reading_operation": "Identify the main message or summarize the text as a whole."
    },
    "q-a-5": {
      "question_id": "unit-a71bf695ea8f2ad0882125fb403d8816",
      "reading_operation": "Explain the relationship between a claim, reason, and evidence using the text."
    },
    "q-a-6": {
      "question_id": "unit-c7837e02d738b119a6694f30781ba110",
      "reading_operation": "Identify the function, order, or relationship of parts of the discourse."
    },
    "q-a-7": {
      "question_id": "unit-a83815669194ca94df99e9896845013f",
      "reading_operation": "Identify the author's position or communicative intent from textual evidence."
    },
    "q-a-8": {
      "question_id": "unit-4a17d781f025ee6e65f3113662ad72f5",
      "reading_operation": "Derive a warranted implication from textual clues."
    },
    "q-a-9": {
      "question_id": "unit-8be76cd6ec9ffe82fa002e953af8cfb3",
      "reading_operation": "Integrate information from separated parts of the same passage into a single supported interpretation."
    },
    "q-a-10": {
      "question_id": "unit-fcecd1f233027fafc280efe07815506a",
      "reading_operation": "Use surrounding language to determine the intended sense of a word or phrase."
    }
  }
}
```

## Independent answers

### 2026-12-28 19:56:09 +0330 · review · independent-answers

[Event 29](events/000029-20261228-195609+0330-review-independent-answers.json)

```
[
  {
    "unit_id": "unit-2507c68589e9ca10ff80b1ba8f413d4f",
    "answer": "site-78095368-00",
    "evidence": {
      "anchors": [
        {
          "id": "span-08b3ef5fe58d965bc5d4698dc14d554a",
          "passage_id": "passage-79304af9ef3dd71bab77d26e33585372",
          "paragraph_id": "para-87139207608080a9cd1a8448d8af1d57",
          "start": 25,
          "end": 41,
          "text": "site-78095368-00"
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
      "site-78095368-00"
    ],
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-5a989b6f97ce2fb8266bee33644e9612",
    "answer": "site-78095368-01",
    "evidence": {
      "anchors": [
        {
          "id": "span-521e50f80e80165cf050901d7e74aec3",
          "passage_id": "passage-79304af9ef3dd71bab77d26e33585372",
          "paragraph_id": "para-87139207608080a9cd1a8448d8af1d57",
          "start": 43,
          "end": 59,
          "text": "site-78095368-01"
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
      "site-78095368-01"
    ],
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-621b431bc16c505dbd573012ec964ded",
    "answer": "option-8e27e92f5ca646d6a56443b5dfa14e18",
    "evidence": {
      "anchors": [
        {
          "id": "expression-3eab78396c9d0238c3f106533994cf4a",
          "passage_id": "passage-79304af9ef3dd71bab77d26e33585372",
          "paragraph_id": "para-f3360d4ae881697eb5da491679b1cc16",
          "start": 43,
          "end": 47,
          "text": "They"
        },
        {
          "id": "option-8e27e92f5ca646d6a56443b5dfa14e18",
          "passage_id": "passage-79304af9ef3dd71bab77d26e33585372",
          "paragraph_id": "para-f3360d4ae881697eb5da491679b1cc16",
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
        "option": "option-8e27e92f5ca646d6a56443b5dfa14e18",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-c88a38409fc8675fe409f5bd6b68d60a",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-42c9d799e055b9c07371cd340db9cdc7",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-0c9051f18faaad1613ddacf93acb510b",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-8e27e92f5ca646d6a56443b5dfa14e18",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-9c4d411074d1db5a6f7d369a2f6645fb",
    "answer": null,
    "evidence": null,
    "explanation": "Options a and b are both defensible.",
    "confidence": null,
    "unsolved_reason": "ambiguous",
    "ambiguous": true,
    "unanswerable": false,
    "external_knowledge": false,
    "option_evaluations": [
      {
        "option": "option-a4e9e4a00c3ed4c94f4a937946959f94",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-e1b6488ba826f4293e320efedc18d9b1",
        "support": "supported",
        "defensible": true,
        "partially_correct": true,
        "ambiguous": true,
        "explanation": "Option b expresses a competing reading of the same criterion."
      },
      {
        "option": "option-11571f35da12fdd23a68092021f8425e",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-cd1ffd2081c761bd0ea164a9f16f86ba",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-a4e9e4a00c3ed4c94f4a937946959f94",
    "key_agreement": false,
    "evidence_validation": "unavailable"
  },
  {
    "unit_id": "unit-a71bf695ea8f2ad0882125fb403d8816",
    "answer": "option-f40b0209bd22507aeceaa70f5ebb8469",
    "evidence": {
      "anchors": [
        {
          "id": "span-e733d8ed97dd81cb855b993964969718",
          "passage_id": "passage-79304af9ef3dd71bab77d26e33585372",
          "paragraph_id": "para-61b5e448f9d4194f4579da5b7c7fde11",
          "start": 25,
          "end": 41,
          "text": "site-78095368-04"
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
        "option": "option-f40b0209bd22507aeceaa70f5ebb8469",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-7f9d4e8604e990565053c7b0e39cd963",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-75be14cf0f587702f5e847cc49602e00",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-4e5bb43abc1ef4e104e7246f9185c0da",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-f40b0209bd22507aeceaa70f5ebb8469",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-c7837e02d738b119a6694f30781ba110",
    "answer": "option-7f9d4e8604e990565053c7b0e39cd963",
    "evidence": {
      "anchors": [
        {
          "id": "span-09dc11b584dfcc3a6a24232bae669967",
          "passage_id": "passage-79304af9ef3dd71bab77d26e33585372",
          "paragraph_id": "para-eefd7865864c5be221df42c863fbb33c",
          "start": 25,
          "end": 41,
          "text": "site-78095368-05"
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
        "option": "option-f40b0209bd22507aeceaa70f5ebb8469",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-7f9d4e8604e990565053c7b0e39cd963",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-75be14cf0f587702f5e847cc49602e00",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-4e5bb43abc1ef4e104e7246f9185c0da",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-7f9d4e8604e990565053c7b0e39cd963",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-a83815669194ca94df99e9896845013f",
    "answer": "option-97eeb99eb9e97cca88e8a2c4bc3a3d76",
    "evidence": {
      "anchors": [
        {
          "id": "span-c64b4dd75697c8594c6180eec6a79de5",
          "passage_id": "passage-79304af9ef3dd71bab77d26e33585372",
          "paragraph_id": "para-c3f62abc07008f4ebeb966603944ab6f",
          "start": 25,
          "end": 41,
          "text": "site-78095368-06"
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
        "option": "option-4d4ee380e4497cc5dac7d6e360fadba1",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-9ad6330573492d9ea4efae9a8f1b96a5",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-97eeb99eb9e97cca88e8a2c4bc3a3d76",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-444e0f5df323ed67baffdf275e90b5f9",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-97eeb99eb9e97cca88e8a2c4bc3a3d76",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-4a17d781f025ee6e65f3113662ad72f5",
    "answer": "option-444e0f5df323ed67baffdf275e90b5f9",
    "evidence": {
      "anchors": [
        {
          "id": "span-7831f686b1ab4880bb871c8e548a25b2",
          "passage_id": "passage-79304af9ef3dd71bab77d26e33585372",
          "paragraph_id": "para-d7858d4931c366e07dc8d7413644dba0",
          "start": 25,
          "end": 41,
          "text": "site-78095368-07"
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
        "option": "option-4d4ee380e4497cc5dac7d6e360fadba1",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-9ad6330573492d9ea4efae9a8f1b96a5",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-97eeb99eb9e97cca88e8a2c4bc3a3d76",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-444e0f5df323ed67baffdf275e90b5f9",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-444e0f5df323ed67baffdf275e90b5f9",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-8be76cd6ec9ffe82fa002e953af8cfb3",
    "answer": "option-3da26ca577638544d94b3be0ea9a2c74",
    "evidence": {
      "anchors": [
        {
          "id": "span-e66850057e74ca73894a014a7d04a092",
          "passage_id": "passage-79304af9ef3dd71bab77d26e33585372",
          "paragraph_id": "para-84c33ef031a926fac5c1c86242942127",
          "start": 25,
          "end": 41,
          "text": "site-78095368-08"
        },
        {
          "id": "span-eb03d7b87e37a153bfa0d195b95f3a41",
          "passage_id": "passage-79304af9ef3dd71bab77d26e33585372",
          "paragraph_id": "para-f3360d4ae881697eb5da491679b1cc16",
          "start": 0,
          "end": 41,
          "text": "The anchors hold markers site-78095368-02"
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
        "option": "option-3da26ca577638544d94b3be0ea9a2c74",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-b72f45ac56923242fdfb996267092578",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-28c80caa5b3e271d0613f380f339876c",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-353637c2047c721b3f1f5d5a90ad046d",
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
          "paragraph": "para-84c33ef031a926fac5c1c86242942127",
          "contribution": "Synthetic contribution from i."
        },
        {
          "paragraph": "para-f3360d4ae881697eb5da491679b1cc16",
          "contribution": "Synthetic contribution from b."
        }
      ],
      "explanation": "Synthetic fixture combines the specified contributions."
    },
    "author_answer": "option-3da26ca577638544d94b3be0ea9a2c74",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-fcecd1f233027fafc280efe07815506a",
    "answer": "option-9ac75f6c0a33e5d58b81721cc8fcedc2",
    "evidence": {
      "anchors": [
        {
          "id": "span-de121768edc582fa6172556685548b8d",
          "passage_id": "passage-79304af9ef3dd71bab77d26e33585372",
          "paragraph_id": "para-87139207608080a9cd1a8448d8af1d57",
          "start": 61,
          "end": 77,
          "text": "site-78095368-09"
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
        "option": "option-9ac75f6c0a33e5d58b81721cc8fcedc2",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-f813d23b4d4d0561837148a70a932605",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-fd5c9600f455608b101d781df5d9321f",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-25d40a636fe8887fb9e081e0744334b4",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-9ac75f6c0a33e5d58b81721cc8fcedc2",
    "key_agreement": true,
    "evidence_validation": "passed"
  }
]
```

## Reviews

### 2026-12-28 19:56:09 +0330 · review · operation-started

[Event 24](events/000024-20261228-195609+0330-review-operation-started.json)

```
{
  "module_id": "08379ed7-0fea-48c9-b971-a26dd4bd868c",
  "operation": "review",
  "request": {
    "public": {
      "passages": [
        {
          "id": "passage-79304af9ef3dd71bab77d26e33585372",
          "slot": "passage-a",
          "band": "C1",
          "genre": "analytical_essay",
          "topic": "public communication",
          "purpose": "information_and_argument",
          "title": "site-78095368",
          "paragraphs": [
            {
              "id": "para-87139207608080a9cd1a8448d8af1d57",
              "ref": "a",
              "text": "The anchors hold markers site-78095368-00, site-78095368-01, site-78095368-09. 8716154: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 6709781: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4400234: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 4171844: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 8503505 8082652 6126192 6397646 2883947 1377245 6493310"
            },
            {
              "id": "para-f3360d4ae881697eb5da491679b1cc16",
              "ref": "b",
              "text": "The anchors hold markers site-78095368-02. They are sunk. The ropes and the sails are dry, and the oars are ready. 8376390: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 7622988: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 9476919: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 7732904 5846651 5621455 2223957 4176448 8563110 1180101 3688227 3210970 3369799 6574627 4171017"
            },
            {
              "id": "para-292533273fdc9692e751a5b6ded47f2c",
              "ref": "c",
              "text": "The anchors hold markers site-78095368-02. 7899470: The sandbank shifts south after storms, closing a channel that once reached the estuary. 3396712: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4879454: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2555473: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1962156 2501616 4849208 7338048 7063410 2039806 3417675 355205 5996550"
            },
            {
              "id": "para-75b3b66e7b8c3a40add626b874c34b8f",
              "ref": "d",
              "text": "The anchors hold markers site-78095368-03. 3699626: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3973896: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1711823: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7844546: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4470876 8291969 3947272 7832351 8253424 5912729 5957450 3145463"
            },
            {
              "id": "para-61b5e448f9d4194f4579da5b7c7fde11",
              "ref": "e",
              "text": "The anchors hold markers site-78095368-04. 7781917: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 5640838: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 4637536: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 8148932: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 3787217 9614770 90079 2372912 8954547 3346618 4690005 9482986 5345276 1247631 6568187 737290 2976354"
            },
            {
              "id": "para-eefd7865864c5be221df42c863fbb33c",
              "ref": "f",
              "text": "The anchors hold markers site-78095368-05. 6470358: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 383769: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 2369: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 8546833: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 6813374 4379852 3791037 1775053 9545020 661773 8966133 4524456 8964369 5083434 7486942 3193091 4513089 7634760 2345465 3848189"
            },
            {
              "id": "para-c3f62abc07008f4ebeb966603944ab6f",
              "ref": "g",
              "text": "The anchors hold markers site-78095368-06. 2539837: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 3440866: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 2989172: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 4174959: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 4695016 4793606 4487308 2188772 9545082 5351854 5085686 9094817 5707092"
            },
            {
              "id": "para-d7858d4931c366e07dc8d7413644dba0",
              "ref": "h",
              "text": "The anchors hold markers site-78095368-07. 3251407: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 1111829: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 2926993: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 5213562: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 3660801 4255539 5066446 6877114 1638848 3078320 9638431"
            },
            {
              "id": "para-84c33ef031a926fac5c1c86242942127",
              "ref": "i",
              "text": "The anchors hold markers site-78095368-08. 9173166: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7927326: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 2352466: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 6263396: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4419453 3610337 3569252 8708743 7981084 3577702 253106 2848281 2890415"
            }
          ],
          "groups": [
            {
              "ref": "g-d",
              "reuse": false,
              "options": [
                {
                  "ref": "d",
                  "text": "Option d"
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
                  "ref": "d",
                  "text": "Option d"
                },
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
                }
              ],
              "instructions": "Complete the task.",
              "headers": "[redacted]"
            }
          ],
          "sentences": [
            {
              "ref": "a",
              "text": "[a1] The anchors hold markers site-78095368-00, site-78095368-01, site-78095368-09. [a2] 8716154: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [a3] 6709781: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. [a4] 4400234: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. [a5] 4171844: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. [a6] 8503505 8082652 6126192 6397646 2883947 1377245 6493310"
            },
            {
              "ref": "b",
              "text": "[b1] The anchors hold markers site-78095368-02. [b2] They are sunk. [b3] The ropes and the sails are dry, and the oars are ready. [b4] 8376390: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [b5] 7622988: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [b6] 9476919: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [b7] 7732904 5846651 5621455 2223957 4176448 8563110 1180101 3688227 3210970 3369799 6574627 4171017"
            },
            {
              "ref": "c",
              "text": "[c1] The anchors hold markers site-78095368-02. [c2] 7899470: The sandbank shifts south after storms, closing a channel that once reached the estuary. [c3] 3396712: The sandbank shifts south after storms, closing a channel that once reached the estuary. [c4] 4879454: The sandbank shifts south after storms, closing a channel that once reached the estuary. [c5] 2555473: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. [c6] 1962156 2501616 4849208 7338048 7063410 2039806 3417675 355205 5996550"
            },
            {
              "ref": "d",
              "text": "[d1] The anchors hold markers site-78095368-03. [d2] 3699626: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [d3] 3973896: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. [d4] 1711823: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [d5] 7844546: The sandbank shifts south after storms, closing a channel that once reached the estuary. [d6] 4470876 8291969 3947272 7832351 8253424 5912729 5957450 3145463"
            },
            {
              "ref": "e",
              "text": "[e1] The anchors hold markers site-78095368-04. [e2] 7781917: Buoys remain useful after sunset because reflective panels catch a flashlight beam. [e3] 5640838: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [e4] 4637536: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. [e5] 8148932: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [e6] 3787217 9614770 90079 2372912 8954547 3346618 4690005 9482986 5345276 1247631 6568187 737290 2976354"
            },
            {
              "ref": "f",
              "text": "[f1] The anchors hold markers site-78095368-05. [f2] 6470358: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [f3] 383769: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [f4] 2369: Buoys remain useful after sunset because reflective panels catch a flashlight beam. [f5] 8546833: Buoys remain useful after sunset because reflective panels catch a flashlight beam. [f6] 6813374 4379852 3791037 1775053 9545020 661773 8966133 4524456 8964369 5083434 7486942 3193091 4513089 7634760 2345465 3848189"
            },
            {
              "ref": "g",
              "text": "[g1] The anchors hold markers site-78095368-06. [g2] 2539837: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [g3] 3440866: Buoys remain useful after sunset because reflective panels catch a flashlight beam. [g4] 2989172: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. [g5] 4174959: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. [g6] 4695016 4793606 4487308 2188772 9545082 5351854 5085686 9094817 5707092"
            },
            {
              "ref": "h",
              "text": "[h1] The anchors hold markers site-78095368-07. [h2] 3251407: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [h3] 1111829: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. [h4] 2926993: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [h5] 5213562: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [h6] 3660801 4255539 5066446 6877114 1638848 3078320 9638431"
            },
            {
              "ref": "i",
              "text": "[i1] The anchors hold markers site-78095368-08. [i2] 9173166: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [i3] 7927326: Buoys remain useful after sunset because reflective panels catch a flashlight beam. [i4] 2352466: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. [i5] 6263396: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. [i6] 4419453 3610337 3569252 8708743 7981084 3577702 253106 2848281 2890415"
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
          "passage_version": "3959e05a08d8df457d7af26e5d7f8d8d767a0be4092a82f09cfd1ad5dd720365"
        }
      ],
      "questions": [
        {
          "id": "unit-2507c68589e9ca10ff80b1ba8f413d4f",
          "slot": "q-a-1",
          "family": "SHORT_ANSWER",
          "prompt": "What site-78095368 detail appears at number 1?",
          "competency": "R02",
          "passage": "passage-a",
          "difficulty": "A1",
          "max_words": 4,
          "contextual_scope": "opening"
        },
        {
          "id": "unit-5a989b6f97ce2fb8266bee33644e9612",
          "slot": "q-a-2",
          "family": "SHORT_ANSWER",
          "prompt": "What site-78095368 detail appears at number 2?",
          "competency": "R02",
          "passage": "passage-a",
          "difficulty": "A1",
          "max_words": 4,
          "contextual_scope": "opening"
        },
        {
          "id": "unit-621b431bc16c505dbd573012ec964ded",
          "slot": "q-a-3",
          "family": "REFERENCE_IDENTIFICATION",
          "prompt": "In paragraph B, what does “They” refer to?",
          "competency": "R06",
          "passage": "passage-a",
          "difficulty": "A2",
          "options": [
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
            },
            {
              "ref": "b",
              "text": "The ropes"
            }
          ],
          "expression": {
            "paragraph": "b",
            "text": "They"
          },
          "contextual_scope": "target_and_antecedent"
        },
        {
          "id": "unit-9c4d411074d1db5a6f7d369a2f6645fb",
          "slot": "q-a-4",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-78095368 detail appears at number 4?",
          "competency": "R01",
          "passage": "passage-a",
          "difficulty": "B1",
          "options": [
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
            },
            {
              "ref": "b",
              "text": "Option b"
            }
          ],
          "contextual_scope": "whole_passage"
        },
        {
          "id": "unit-a71bf695ea8f2ad0882125fb403d8816",
          "slot": "q-a-5",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-78095368 detail appears at number 5?",
          "competency": "R08",
          "passage": "passage-a",
          "difficulty": "B2",
          "group": "g-d",
          "contextual_scope": "contextual"
        },
        {
          "id": "unit-c7837e02d738b119a6694f30781ba110",
          "slot": "q-a-6",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-78095368 detail appears at number 6?",
          "competency": "R05",
          "passage": "passage-a",
          "difficulty": "B2",
          "group": "g-d",
          "contextual_scope": "contextual"
        },
        {
          "id": "unit-a83815669194ca94df99e9896845013f",
          "slot": "q-a-7",
          "family": "MATCHING_FEATURES",
          "prompt": "What site-78095368 detail appears at number 7?",
          "competency": "R07",
          "passage": "passage-a",
          "difficulty": "C1",
          "group": "g-e",
          "contextual_scope": "whole_passage_search"
        },
        {
          "id": "unit-4a17d781f025ee6e65f3113662ad72f5",
          "slot": "q-a-8",
          "family": "MATCHING_FEATURES",
          "prompt": "What site-78095368 detail appears at number 8?",
          "competency": "R04",
          "passage": "passage-a",
          "difficulty": "C1",
          "group": "g-e",
          "contextual_scope": "contextual"
        },
        {
          "id": "unit-8be76cd6ec9ffe82fa002e953af8cfb3",
          "slot": "q-a-9",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-78095368 detail appears at number 9?",
          "competency": "R09",
          "passage": "passage-a",
          "difficulty": "C2",
          "options": [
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
            },
            {
              "ref": "b",
              "text": "Option b"
            }
          ],
          "contextual_scope": "cross_paragraph"
        },
        {
          "id": "unit-fcecd1f233027fafc280efe07815506a",
          "slot": "q-a-10",
          "family": "VOCABULARY_IN_CONTEXT",
          "prompt": "What site-78095368 detail appears at number 10?",
          "competency": "R03",
          "passage": "passage-a",
          "difficulty": "C2",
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
          "contextual_scope": "contextual"
        }
      ]
    }
  }
}
```

### 2026-12-28 19:56:09 +0330 · review · decoded-response

[Event 25](events/000025-20261228-195609+0330-review-decoded-response.json)

```
{
  "units": [
    {
      "family": "SHORT_ANSWER",
      "question": "q-a-1",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "site-78095368-00",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-78095368-00"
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
      "answer": "site-78095368-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-78095368-01"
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
      "question": "q-a-4",
      "family": "UNSOLVED",
      "reason": "ambiguous",
      "explanation": "Options a and b are both defensible.",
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
          "support": "supported",
          "defensible": true,
          "partially_correct": true,
          "ambiguous": true,
          "explanation": "Option b expresses a competing reading of the same criterion."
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
            "text": "site-78095368-04"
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
            "text": "site-78095368-05"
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
            "text": "site-78095368-06"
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
            "text": "site-78095368-07"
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
            "text": "site-78095368-08"
          },
          {
            "paragraph": "b",
            "text": "The anchors hold markers site-78095368-02"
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
            "text": "site-78095368-09"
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
    "distractors_plausible": false,
    "free_of_cross_item_leakage": true,
    "fair_and_accessible": true,
    "topic_and_genre_fit": true,
    "writing_burden_appropriate": true,
    "passages_independent": true
  },
  "findings": [
    {
      "dimension": "ambiguity",
      "severity": "blocking",
      "affected": [
        "q-a-4"
      ],
      "reason": "Option b is a second answer to the existing stem."
    },
    {
      "dimension": "distractors",
      "affected": [
        "q-a-4"
      ],
      "severity": "major",
      "reason": "One option is defensible."
    }
  ]
}
```

### 2026-12-28 19:56:09 +0330 · review · normalized-response

[Event 26](events/000026-20261228-195609+0330-review-normalized-response.json)

```
{
  "units": [
    {
      "family": "SHORT_ANSWER",
      "question": "q-a-1",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "site-78095368-00",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-78095368-00"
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
      "answer": "site-78095368-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-78095368-01"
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
      "question": "q-a-4",
      "family": "UNSOLVED",
      "reason": "ambiguous",
      "explanation": "Options a and b are both defensible.",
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
          "support": "supported",
          "defensible": true,
          "partially_correct": true,
          "ambiguous": true,
          "explanation": "Option b expresses a competing reading of the same criterion."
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
            "text": "site-78095368-04"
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
            "text": "site-78095368-05"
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
            "text": "site-78095368-06"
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
            "text": "site-78095368-07"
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
            "text": "site-78095368-08"
          },
          {
            "paragraph": "b",
            "text": "The anchors hold markers site-78095368-02"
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
            "text": "site-78095368-09"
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
    "distractors_plausible": false,
    "free_of_cross_item_leakage": true,
    "fair_and_accessible": true,
    "topic_and_genre_fit": true,
    "writing_burden_appropriate": true,
    "passages_independent": true
  },
  "findings": [
    {
      "dimension": "ambiguity",
      "severity": "blocking",
      "affected": [
        "q-a-4"
      ],
      "reason": "Option b is a second answer to the existing stem."
    },
    {
      "dimension": "distractors",
      "affected": [
        "q-a-4"
      ],
      "severity": "major",
      "reason": "One option is defensible."
    }
  ]
}
```

### 2026-12-28 19:56:09 +0330 · review · validated-response

[Event 27](events/000027-20261228-195609+0330-review-validated-response.json)

```
{
  "quality": {
    "cefr_plausible": true,
    "competency_fit": true,
    "distractors_plausible": false,
    "free_of_cross_item_leakage": true,
    "fair_and_accessible": true,
    "topic_and_genre_fit": true,
    "writing_burden_appropriate": true,
    "passages_independent": true
  },
  "findings": [
    {
      "dimension": "ambiguity",
      "severity": "blocking",
      "affected": [
        "q-a-4"
      ],
      "reason": "Option b is a second answer to the existing stem.",
      "evidence": [],
      "scope": null,
      "intended_difficulty": null,
      "estimated_difficulty": null,
      "reading_operation": null,
      "relationship": null
    },
    {
      "dimension": "distractors",
      "severity": "major",
      "affected": [
        "q-a-4"
      ],
      "reason": "One option is defensible.",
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
      "answer": "site-78095368-00",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-78095368-00"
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
      "answer": "site-78095368-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-78095368-01"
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
      "explanation": "Options a and b are both defensible.",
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
          "support": "supported",
          "defensible": true,
          "partially_correct": true,
          "ambiguous": true,
          "explanation": "Option b expresses a competing reading of the same criterion."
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
      "family": "UNSOLVED",
      "question": "q-a-4",
      "reason": "ambiguous"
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
            "text": "site-78095368-04"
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
            "text": "site-78095368-05"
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
            "text": "site-78095368-06"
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
            "text": "site-78095368-07"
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
            "text": "site-78095368-08"
          },
          {
            "paragraph": "b",
            "text": "The anchors hold markers site-78095368-02"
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
            "text": "site-78095368-09"
          }
        ],
        "sentence_ids": []
      }
    }
  ]
}
```

### 2026-12-28 19:56:09 +0330 · review · canonical-review

[Event 30](events/000030-20261228-195609+0330-review-canonical-review.json)

```
{
  "contract_id": "reading-module-review",
  "contract_version": "2.6.0",
  "units": [
    {
      "unit_id": "unit-2507c68589e9ca10ff80b1ba8f413d4f",
      "answer": "site-78095368-00",
      "evidence": {
        "anchors": [
          {
            "id": "span-08b3ef5fe58d965bc5d4698dc14d554a",
            "passage_id": "passage-79304af9ef3dd71bab77d26e33585372",
            "paragraph_id": "para-87139207608080a9cd1a8448d8af1d57",
            "start": 25,
            "end": 41,
            "text": "site-78095368-00"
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
      "unit_id": "unit-5a989b6f97ce2fb8266bee33644e9612",
      "answer": "site-78095368-01",
      "evidence": {
        "anchors": [
          {
            "id": "span-521e50f80e80165cf050901d7e74aec3",
            "passage_id": "passage-79304af9ef3dd71bab77d26e33585372",
            "paragraph_id": "para-87139207608080a9cd1a8448d8af1d57",
            "start": 43,
            "end": 59,
            "text": "site-78095368-01"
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
      "unit_id": "unit-621b431bc16c505dbd573012ec964ded",
      "answer": "option-8e27e92f5ca646d6a56443b5dfa14e18",
      "evidence": {
        "anchors": [
          {
            "id": "expression-3eab78396c9d0238c3f106533994cf4a",
            "passage_id": "passage-79304af9ef3dd71bab77d26e33585372",
            "paragraph_id": "para-f3360d4ae881697eb5da491679b1cc16",
            "start": 43,
            "end": 47,
            "text": "They"
          },
          {
            "id": "option-8e27e92f5ca646d6a56443b5dfa14e18",
            "passage_id": "passage-79304af9ef3dd71bab77d26e33585372",
            "paragraph_id": "para-f3360d4ae881697eb5da491679b1cc16",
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
          "option": "option-8e27e92f5ca646d6a56443b5dfa14e18",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-c88a38409fc8675fe409f5bd6b68d60a",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-42c9d799e055b9c07371cd340db9cdc7",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-0c9051f18faaad1613ddacf93acb510b",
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
      "unit_id": "unit-9c4d411074d1db5a6f7d369a2f6645fb",
      "answer": null,
      "evidence": null,
      "explanation": "Options a and b are both defensible.",
      "confidence": null,
      "unsolved_reason": "ambiguous",
      "ambiguous": true,
      "unanswerable": false,
      "external_knowledge": false,
      "option_evaluations": [
        {
          "option": "option-a4e9e4a00c3ed4c94f4a937946959f94",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-e1b6488ba826f4293e320efedc18d9b1",
          "support": "supported",
          "defensible": true,
          "partially_correct": true,
          "ambiguous": true,
          "explanation": "Option b expresses a competing reading of the same criterion."
        },
        {
          "option": "option-11571f35da12fdd23a68092021f8425e",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-cd1ffd2081c761bd0ea164a9f16f86ba",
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
      "unit_id": "unit-a71bf695ea8f2ad0882125fb403d8816",
      "answer": "option-f40b0209bd22507aeceaa70f5ebb8469",
      "evidence": {
        "anchors": [
          {
            "id": "span-e733d8ed97dd81cb855b993964969718",
            "passage_id": "passage-79304af9ef3dd71bab77d26e33585372",
            "paragraph_id": "para-61b5e448f9d4194f4579da5b7c7fde11",
            "start": 25,
            "end": 41,
            "text": "site-78095368-04"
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
          "option": "option-f40b0209bd22507aeceaa70f5ebb8469",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-7f9d4e8604e990565053c7b0e39cd963",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-75be14cf0f587702f5e847cc49602e00",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-4e5bb43abc1ef4e104e7246f9185c0da",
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
      "unit_id": "unit-c7837e02d738b119a6694f30781ba110",
      "answer": "option-7f9d4e8604e990565053c7b0e39cd963",
      "evidence": {
        "anchors": [
          {
            "id": "span-09dc11b584dfcc3a6a24232bae669967",
            "passage_id": "passage-79304af9ef3dd71bab77d26e33585372",
            "paragraph_id": "para-eefd7865864c5be221df42c863fbb33c",
            "start": 25,
            "end": 41,
            "text": "site-78095368-05"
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
          "option": "option-f40b0209bd22507aeceaa70f5ebb8469",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-7f9d4e8604e990565053c7b0e39cd963",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-75be14cf0f587702f5e847cc49602e00",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-4e5bb43abc1ef4e104e7246f9185c0da",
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
      "unit_id": "unit-a83815669194ca94df99e9896845013f",
      "answer": "option-97eeb99eb9e97cca88e8a2c4bc3a3d76",
      "evidence": {
        "anchors": [
          {
            "id": "span-c64b4dd75697c8594c6180eec6a79de5",
            "passage_id": "passage-79304af9ef3dd71bab77d26e33585372",
            "paragraph_id": "para-c3f62abc07008f4ebeb966603944ab6f",
            "start": 25,
            "end": 41,
            "text": "site-78095368-06"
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
          "option": "option-4d4ee380e4497cc5dac7d6e360fadba1",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-9ad6330573492d9ea4efae9a8f1b96a5",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-97eeb99eb9e97cca88e8a2c4bc3a3d76",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-444e0f5df323ed67baffdf275e90b5f9",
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
      "unit_id": "unit-4a17d781f025ee6e65f3113662ad72f5",
      "answer": "option-444e0f5df323ed67baffdf275e90b5f9",
      "evidence": {
        "anchors": [
          {
            "id": "span-7831f686b1ab4880bb871c8e548a25b2",
            "passage_id": "passage-79304af9ef3dd71bab77d26e33585372",
            "paragraph_id": "para-d7858d4931c366e07dc8d7413644dba0",
            "start": 25,
            "end": 41,
            "text": "site-78095368-07"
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
          "option": "option-4d4ee380e4497cc5dac7d6e360fadba1",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-9ad6330573492d9ea4efae9a8f1b96a5",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-97eeb99eb9e97cca88e8a2c4bc3a3d76",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-444e0f5df323ed67baffdf275e90b5f9",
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
      "unit_id": "unit-8be76cd6ec9ffe82fa002e953af8cfb3",
      "answer": "option-3da26ca577638544d94b3be0ea9a2c74",
      "evidence": {
        "anchors": [
          {
            "id": "span-e66850057e74ca73894a014a7d04a092",
            "passage_id": "passage-79304af9ef3dd71bab77d26e33585372",
            "paragraph_id": "para-84c33ef031a926fac5c1c86242942127",
            "start": 25,
            "end": 41,
            "text": "site-78095368-08"
          },
          {
            "id": "span-eb03d7b87e37a153bfa0d195b95f3a41",
            "passage_id": "passage-79304af9ef3dd71bab77d26e33585372",
            "paragraph_id": "para-f3360d4ae881697eb5da491679b1cc16",
            "start": 0,
            "end": 41,
            "text": "The anchors hold markers site-78095368-02"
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
          "option": "option-3da26ca577638544d94b3be0ea9a2c74",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-b72f45ac56923242fdfb996267092578",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-28c80caa5b3e271d0613f380f339876c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-353637c2047c721b3f1f5d5a90ad046d",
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
            "paragraph": "para-84c33ef031a926fac5c1c86242942127",
            "contribution": "Synthetic contribution from i."
          },
          {
            "paragraph": "para-f3360d4ae881697eb5da491679b1cc16",
            "contribution": "Synthetic contribution from b."
          }
        ],
        "explanation": "Synthetic fixture combines the specified contributions."
      }
    },
    {
      "unit_id": "unit-fcecd1f233027fafc280efe07815506a",
      "answer": "option-9ac75f6c0a33e5d58b81721cc8fcedc2",
      "evidence": {
        "anchors": [
          {
            "id": "span-de121768edc582fa6172556685548b8d",
            "passage_id": "passage-79304af9ef3dd71bab77d26e33585372",
            "paragraph_id": "para-87139207608080a9cd1a8448d8af1d57",
            "start": 61,
            "end": 77,
            "text": "site-78095368-09"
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
          "option": "option-9ac75f6c0a33e5d58b81721cc8fcedc2",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-f813d23b4d4d0561837148a70a932605",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-fd5c9600f455608b101d781df5d9321f",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-25d40a636fe8887fb9e081e0744334b4",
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
    "distractors_plausible": false,
    "free_of_cross_item_leakage": true,
    "fair_and_accessible": true,
    "topic_and_genre_fit": true,
    "writing_burden_appropriate": true,
    "passages_independent": true
  },
  "findings": [
    {
      "dimension": "ambiguity",
      "affected_ids": [
        "unit-9c4d411074d1db5a6f7d369a2f6645fb"
      ],
      "reason": "Option b is a second answer to the existing stem.",
      "severity": "blocking",
      "evidence_ids": [],
      "scope": null,
      "intended_difficulty": null,
      "estimated_difficulty": null,
      "reading_operation": null,
      "relationship": null
    },
    {
      "dimension": "distractors",
      "affected_ids": [
        "unit-9c4d411074d1db5a6f7d369a2f6645fb"
      ],
      "reason": "One option is defensible.",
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
      "unit_id": "unit-2507c68589e9ca10ff80b1ba8f413d4f",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-5a989b6f97ce2fb8266bee33644e9612",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-621b431bc16c505dbd573012ec964ded",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-9c4d411074d1db5a6f7d369a2f6645fb",
      "source": "unavailable"
    },
    {
      "unit_id": "unit-a71bf695ea8f2ad0882125fb403d8816",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-c7837e02d738b119a6694f30781ba110",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-a83815669194ca94df99e9896845013f",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-4a17d781f025ee6e65f3113662ad72f5",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-8be76cd6ec9ffe82fa002e953af8cfb3",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-fcecd1f233027fafc280efe07815506a",
      "source": "reviewer_selected"
    }
  ]
}
```

### 2026-12-28 19:56:09 +0330 · review · question-dependencies

[Event 31](events/000031-20261228-195609+0330-review-question-dependencies.json)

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
    }
  ]
}
```

## Rejection reasons

### 2026-12-28 19:56:09 +0330 · review · validation-rejected

[Event 32](events/000032-20261228-195609+0330-review-validation-rejected.json)

```
{
  "defects": [
    {
      "stage": "review",
      "code": "review_ambiguous",
      "entity": "q-a-4",
      "path": [
        "questions",
        "q-a-4",
        "options",
        "b"
      ],
      "observed": {
        "explanation": "Options a and b are both defensible.",
        "alternative": {
          "option": "option-e1b6488ba826f4293e320efedc18d9b1",
          "support": "supported",
          "defensible": true,
          "partially_correct": true,
          "ambiguous": true,
          "explanation": "Option b expresses a competing reading of the same criterion."
        }
      },
      "category": "educational",
      "severity": "blocking",
      "expected": "Revise the item so only one answer is defensible.",
      "required_correction": "Revise the item so only one answer is defensible.",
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
        "question_prompt": "What site-78095368 detail appears at number 4?",
        "paragraphs": [],
        "sentence_ids": [],
        "full_passage_in_packet": true
      },
      "recoverability": "refine_question"
    },
    {
      "stage": "review",
      "code": "review_ambiguity",
      "entity": "q-a-4",
      "path": [
        "questions",
        "q-a-4",
        "options",
        "b"
      ],
      "observed": {
        "reason": "Option b is a second answer to the existing stem.",
        "affected_ids": [
          "unit-9c4d411074d1db5a6f7d369a2f6645fb"
        ],
        "affected_slots": [
          "q-a-4"
        ],
        "evidence_identifiers": [],
        "relationship": null
      },
      "category": "educational",
      "severity": "blocking",
      "expected": "Revise the question so only one answer is defensible.",
      "required_correction": "Revise the question so only one answer is defensible.",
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
        "question_prompt": "What site-78095368 detail appears at number 4?",
        "paragraphs": [],
        "sentence_ids": [],
        "full_passage_in_packet": true
      },
      "recoverability": "refine_question"
    },
    {
      "stage": "review",
      "code": "review_distractors",
      "entity": "q-a-4",
      "path": [
        "questions",
        "q-a-4",
        "options",
        "b"
      ],
      "observed": {
        "reason": "One option is defensible.",
        "affected_ids": [
          "unit-9c4d411074d1db5a6f7d369a2f6645fb"
        ],
        "affected_slots": [
          "q-a-4"
        ],
        "evidence_identifiers": [],
        "relationship": null
      },
      "category": "educational",
      "severity": "major",
      "expected": "Replace weak alternatives with plausible but unsupported readings.",
      "required_correction": "Replace weak alternatives with plausible but unsupported readings.",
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
        "question_prompt": "What site-78095368 detail appears at number 4?",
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

### 2026-12-28 19:56:09 +0330 · refinement · validation-rejected

[Event 41](events/000041-20261228-195609+0330-refinement-validation-rejected.json)

```
{
  "defects": [
    {
      "stage": "refinement",
      "code": "refinement_scope",
      "entity": "q-a-4",
      "path": [
        "questions",
        "q-a-4",
        "options",
        "c"
      ],
      "observed": {
        "field": [
          "options",
          "c"
        ],
        "editable_fields": [
          [
            "justification"
          ],
          [
            "options",
            "b"
          ],
          [
            "options",
            "b"
          ],
          [
            "options",
            "b"
          ]
        ]
      },
      "category": "structural",
      "severity": null,
      "expected": "Change only the question fields identified by the repair plan.",
      "required_correction": "Change only the question fields identified by the repair plan.",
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
        "question_prompt": "What site-78095368 detail appears at number 4?",
        "paragraphs": [
          {
            "ref": "d",
            "text": "The anchors hold markers site-78095368-03. 3699626: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3973896: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1711823: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7844546: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4470876 8291969 3947272 7832351 8253424 5912729 5957450 3145463"
          },
          {
            "ref": "f",
            "text": "The anchors hold markers site-78095368-05. 6470358: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 383769: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 2369: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 8546833: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 6813374 4379852 3791037 1775053 9545020 661773 8966133 4524456 8964369 5083434 7486942 3193091 4513089 7634760 2345465 3848189"
          }
        ],
        "sentence_ids": [
          "d1",
          "d2",
          "d3",
          "d4",
          "d5",
          "d6",
          "f1",
          "f2",
          "f3",
          "f4",
          "f5",
          "f6"
        ],
        "full_passage_in_packet": true
      },
      "recoverability": "repair_component"
    }
  ],
  "retrying_stage": false,
  "recovery": "repair_component"
}
```

### 2026-12-28 19:56:10 +0330 · refinement · validation-rejected

[Event 50](events/000050-20261228-195610+0330-refinement-validation-rejected.json)

```
{
  "defects": [
    {
      "stage": "refinement",
      "code": "refinement_scope",
      "entity": "q-a-4",
      "path": [
        "questions",
        "q-a-4",
        "options",
        "c"
      ],
      "observed": {
        "field": [
          "options",
          "c"
        ],
        "editable_fields": [
          [
            "justification"
          ],
          [
            "options",
            "b"
          ],
          [
            "options",
            "b"
          ],
          [
            "options",
            "b"
          ]
        ]
      },
      "category": "structural",
      "severity": null,
      "expected": "Change only the question fields identified by the repair plan.",
      "required_correction": "Change only the question fields identified by the repair plan.",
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
        "question_prompt": "What site-78095368 detail appears at number 4?",
        "paragraphs": [
          {
            "ref": "d",
            "text": "The anchors hold markers site-78095368-03. 3699626: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3973896: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1711823: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7844546: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4470876 8291969 3947272 7832351 8253424 5912729 5957450 3145463"
          },
          {
            "ref": "f",
            "text": "The anchors hold markers site-78095368-05. 6470358: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 383769: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 2369: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 8546833: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 6813374 4379852 3791037 1775053 9545020 661773 8966133 4524456 8964369 5083434 7486942 3193091 4513089 7634760 2345465 3848189"
          }
        ],
        "sentence_ids": [
          "d1",
          "d2",
          "d3",
          "d4",
          "d5",
          "d6",
          "f1",
          "f2",
          "f3",
          "f4",
          "f5",
          "f6"
        ],
        "full_passage_in_packet": true
      },
      "recoverability": "repair_component"
    }
  ],
  "retrying_stage": false,
  "recovery": "repair_component"
}
```

## Refinement

### 2026-12-28 19:56:09 +0330 · refine · before-refinement

[Event 36](events/000036-20261228-195609+0330-refine-before-refinement.json)

```
{
  "draft": {
    "passages": [
      {
        "slot": "passage-a",
        "title": "site-78095368",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The anchors hold markers site-78095368-00, site-78095368-01, site-78095368-09. 8716154: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 6709781: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4400234: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 4171844: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 8503505 8082652 6126192 6397646 2883947 1377245 6493310"
          },
          {
            "ref": "b",
            "text": "The anchors hold markers site-78095368-02. They are sunk. The ropes and the sails are dry, and the oars are ready. 8376390: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 7622988: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 9476919: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 7732904 5846651 5621455 2223957 4176448 8563110 1180101 3688227 3210970 3369799 6574627 4171017"
          },
          {
            "ref": "c",
            "text": "The anchors hold markers site-78095368-02. 7899470: The sandbank shifts south after storms, closing a channel that once reached the estuary. 3396712: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4879454: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2555473: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1962156 2501616 4849208 7338048 7063410 2039806 3417675 355205 5996550"
          },
          {
            "ref": "d",
            "text": "The anchors hold markers site-78095368-03. 3699626: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3973896: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1711823: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7844546: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4470876 8291969 3947272 7832351 8253424 5912729 5957450 3145463"
          },
          {
            "ref": "e",
            "text": "The anchors hold markers site-78095368-04. 7781917: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 5640838: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 4637536: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 8148932: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 3787217 9614770 90079 2372912 8954547 3346618 4690005 9482986 5345276 1247631 6568187 737290 2976354"
          },
          {
            "ref": "f",
            "text": "The anchors hold markers site-78095368-05. 6470358: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 383769: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 2369: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 8546833: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 6813374 4379852 3791037 1775053 9545020 661773 8966133 4524456 8964369 5083434 7486942 3193091 4513089 7634760 2345465 3848189"
          },
          {
            "ref": "g",
            "text": "The anchors hold markers site-78095368-06. 2539837: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 3440866: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 2989172: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 4174959: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 4695016 4793606 4487308 2188772 9545082 5351854 5085686 9094817 5707092"
          },
          {
            "ref": "h",
            "text": "The anchors hold markers site-78095368-07. 3251407: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 1111829: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 2926993: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 5213562: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 3660801 4255539 5066446 6877114 1638848 3078320 9638431"
          },
          {
            "ref": "i",
            "text": "The anchors hold markers site-78095368-08. 9173166: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7927326: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 2352466: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 6263396: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4419453 3610337 3569252 8708743 7981084 3577702 253106 2848281 2890415"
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
        "prompt": "What site-78095368 detail appears at number 1?",
        "justification": "Fixture",
        "family": "SHORT_ANSWER",
        "answer": [
          "site-78095368-00"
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
              "text": "site-78095368-00"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-2",
        "prompt": "What site-78095368 detail appears at number 2?",
        "justification": "Fixture",
        "family": "SHORT_ANSWER",
        "answer": [
          "site-78095368-01"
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
              "text": "site-78095368-01"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-3",
        "prompt": "What site-78095368 detail appears at number 3?",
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
        "prompt": "What site-78095368 detail appears at number 4?",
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
              "text": "site-78095368-03"
            },
            {
              "paragraph": "f",
              "text": "The anchors hold markers site-78095368-05"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-5",
        "prompt": "What site-78095368 detail appears at number 5?",
        "justification": "Fixture",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "group": "g-d",
        "answer": "a",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "e",
              "text": "site-78095368-04"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-6",
        "prompt": "What site-78095368 detail appears at number 6?",
        "justification": "Fixture",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "group": "g-d",
        "answer": "b",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "f",
              "text": "site-78095368-05"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-7",
        "prompt": "What site-78095368 detail appears at number 7?",
        "justification": "Fixture",
        "family": "MATCHING_FEATURES",
        "group": "g-e",
        "answer": "c",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "g",
              "text": "site-78095368-06"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-8",
        "prompt": "What site-78095368 detail appears at number 8?",
        "justification": "Fixture",
        "family": "MATCHING_FEATURES",
        "group": "g-e",
        "answer": "d",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "h",
              "text": "site-78095368-07"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-9",
        "prompt": "What site-78095368 detail appears at number 9?",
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
              "text": "site-78095368-08"
            },
            {
              "paragraph": "b",
              "text": "The anchors hold markers site-78095368-02"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-10",
        "prompt": "What site-78095368 detail appears at number 10?",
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
              "text": "site-78095368-09"
            }
          ],
          "sentence_ids": []
        }
      }
    ],
    "rationale": "Offline fixture"
  },
  "scope": [
    "q-a-4"
  ],
  "defects": [
    {
      "stage": "review",
      "code": "review_ambiguous",
      "entity": "q-a-4",
      "path": [
        "questions",
        "q-a-4",
        "options",
        "b"
      ],
      "observed": {
        "explanation": "Options a and b are both defensible.",
        "alternative": {
          "option": "option-e1b6488ba826f4293e320efedc18d9b1",
          "support": "supported",
          "defensible": true,
          "partially_correct": true,
          "ambiguous": true,
          "explanation": "Option b expresses a competing reading of the same criterion."
        }
      },
      "category": "educational",
      "severity": "blocking",
      "expected": "Revise the item so only one answer is defensible.",
      "required_correction": "Revise the item so only one answer is defensible.",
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
        "question_prompt": "What site-78095368 detail appears at number 4?",
        "paragraphs": [
          {
            "ref": "d",
            "text": "The anchors hold markers site-78095368-03. 3699626: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3973896: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1711823: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7844546: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4470876 8291969 3947272 7832351 8253424 5912729 5957450 3145463"
          },
          {
            "ref": "f",
            "text": "The anchors hold markers site-78095368-05. 6470358: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 383769: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 2369: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 8546833: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 6813374 4379852 3791037 1775053 9545020 661773 8966133 4524456 8964369 5083434 7486942 3193091 4513089 7634760 2345465 3848189"
          }
        ],
        "sentence_ids": [
          "d1",
          "d2",
          "d3",
          "d4",
          "d5",
          "d6",
          "f1",
          "f2",
          "f3",
          "f4",
          "f5",
          "f6"
        ],
        "full_passage_in_packet": true
      },
      "recoverability": "refine_question",
      "question_id": "unit-9c4d411074d1db5a6f7d369a2f6645fb",
      "slot_id": "q-a-4",
      "family": "MULTIPLE_CHOICE",
      "competency": "R01",
      "difficulty": "B1",
      "defective_field": [
        "options",
        "b"
      ],
      "reviewer_explanation": "Options a and b are both defensible.",
      "supporting_evidence": {
        "author": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "d",
              "text": "site-78095368-03"
            },
            {
              "paragraph": "f",
              "text": "The anchors hold markers site-78095368-05"
            }
          ],
          "sentence_ids": []
        },
        "independent": []
      },
      "repair_action": "replace_distractor",
      "editable_fields": [
        [
          "options",
          "b"
        ]
      ],
      "repair_scope": [
        "q-a-4"
      ]
    },
    {
      "stage": "review",
      "code": "review_ambiguity",
      "entity": "q-a-4",
      "path": [
        "questions",
        "q-a-4",
        "options",
        "b"
      ],
      "observed": {
        "reason": "Option b is a second answer to the existing stem.",
        "affected_ids": [
          "unit-9c4d411074d1db5a6f7d369a2f6645fb"
        ],
        "affected_slots": [
          "q-a-4"
        ],
        "evidence_identifiers": [],
        "relationship": null
      },
      "category": "educational",
      "severity": "blocking",
      "expected": "Revise the question so only one answer is defensible.",
      "required_correction": "Revise the question so only one answer is defensible.",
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
        "question_prompt": "What site-78095368 detail appears at number 4?",
        "paragraphs": [
          {
            "ref": "d",
            "text": "The anchors hold markers site-78095368-03. 3699626: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3973896: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1711823: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7844546: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4470876 8291969 3947272 7832351 8253424 5912729 5957450 3145463"
          },
          {
            "ref": "f",
            "text": "The anchors hold markers site-78095368-05. 6470358: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 383769: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 2369: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 8546833: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 6813374 4379852 3791037 1775053 9545020 661773 8966133 4524456 8964369 5083434 7486942 3193091 4513089 7634760 2345465 3848189"
          }
        ],
        "sentence_ids": [
          "d1",
          "d2",
          "d3",
          "d4",
          "d5",
          "d6",
          "f1",
          "f2",
          "f3",
          "f4",
          "f5",
          "f6"
        ],
        "full_passage_in_packet": true
      },
      "recoverability": "refine_question",
      "question_id": "unit-9c4d411074d1db5a6f7d369a2f6645fb",
      "slot_id": "q-a-4",
      "family": "MULTIPLE_CHOICE",
      "competency": "R01",
      "difficulty": "B1",
      "defective_field": [
        "options",
        "b"
      ],
      "reviewer_explanation": "Option b is a second answer to the existing stem.",
      "supporting_evidence": {
        "author": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "d",
              "text": "site-78095368-03"
            },
            {
              "paragraph": "f",
              "text": "The anchors hold markers site-78095368-05"
            }
          ],
          "sentence_ids": []
        },
        "independent": []
      },
      "repair_action": "replace_distractor",
      "editable_fields": [
        [
          "options",
          "b"
        ]
      ],
      "repair_scope": [
        "q-a-4"
      ]
    },
    {
      "stage": "review",
      "code": "review_distractors",
      "entity": "q-a-4",
      "path": [
        "questions",
        "q-a-4",
        "options",
        "b"
      ],
      "observed": {
        "reason": "One option is defensible.",
        "affected_ids": [
          "unit-9c4d411074d1db5a6f7d369a2f6645fb"
        ],
        "affected_slots": [
          "q-a-4"
        ],
        "evidence_identifiers": [],
        "relationship": null
      },
      "category": "educational",
      "severity": "major",
      "expected": "Replace weak alternatives with plausible but unsupported readings.",
      "required_correction": "Replace weak alternatives with plausible but unsupported readings.",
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
        "question_prompt": "What site-78095368 detail appears at number 4?",
        "paragraphs": [
          {
            "ref": "d",
            "text": "The anchors hold markers site-78095368-03. 3699626: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3973896: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1711823: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7844546: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4470876 8291969 3947272 7832351 8253424 5912729 5957450 3145463"
          },
          {
            "ref": "f",
            "text": "The anchors hold markers site-78095368-05. 6470358: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 383769: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 2369: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 8546833: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 6813374 4379852 3791037 1775053 9545020 661773 8966133 4524456 8964369 5083434 7486942 3193091 4513089 7634760 2345465 3848189"
          }
        ],
        "sentence_ids": [
          "d1",
          "d2",
          "d3",
          "d4",
          "d5",
          "d6",
          "f1",
          "f2",
          "f3",
          "f4",
          "f5",
          "f6"
        ],
        "full_passage_in_packet": true
      },
      "recoverability": "refine_question",
      "question_id": "unit-9c4d411074d1db5a6f7d369a2f6645fb",
      "slot_id": "q-a-4",
      "family": "MULTIPLE_CHOICE",
      "competency": "R01",
      "difficulty": "B1",
      "defective_field": [
        "options",
        "b"
      ],
      "reviewer_explanation": "One option is defensible.",
      "supporting_evidence": {
        "author": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "d",
              "text": "site-78095368-03"
            },
            {
              "paragraph": "f",
              "text": "The anchors hold markers site-78095368-05"
            }
          ],
          "sentence_ids": []
        },
        "independent": []
      },
      "repair_action": "replace_distractor",
      "editable_fields": [
        [
          "options",
          "b"
        ]
      ],
      "repair_scope": [
        "q-a-4"
      ]
    }
  ],
  "frozen_passage_fingerprint": "f44d6b82c10ca7418e696b0000a3d7656c4f1931e7977edab26949955b5f2b6b"
}
```

### 2026-12-28 19:56:09 +0330 · refine · operation-started

[Event 37](events/000037-20261228-195609+0330-refine-operation-started.json)

```
{
  "module_id": "fb79df3e-d877-4805-b39f-086ec61a0802",
  "operation": "refine",
  "request": {
    "_candidate_id": "fb79df3e-d877-4805-b39f-086ec61a0802",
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
            "slot": "q-a-4",
            "family": "MULTIPLE_CHOICE",
            "competency": "R01",
            "difficulty": "B1"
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
        "code": "review_ambiguous",
        "entity": "q-a-4",
        "path": [
          "questions",
          "q-a-4",
          "options",
          "b"
        ],
        "observed": {
          "explanation": "Options a and b are both defensible.",
          "alternative": {
            "option": "option-e1b6488ba826f4293e320efedc18d9b1",
            "support": "supported",
            "defensible": true,
            "partially_correct": true,
            "ambiguous": true,
            "explanation": "Option b expresses a competing reading of the same criterion."
          }
        },
        "category": "educational",
        "severity": "blocking",
        "expected": "Revise the item so only one answer is defensible.",
        "required_correction": "Revise the item so only one answer is defensible.",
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
          "question_prompt": "What site-78095368 detail appears at number 4?",
          "paragraphs": [
            {
              "ref": "d",
              "text": "The anchors hold markers site-78095368-03. 3699626: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3973896: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1711823: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7844546: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4470876 8291969 3947272 7832351 8253424 5912729 5957450 3145463"
            },
            {
              "ref": "f",
              "text": "The anchors hold markers site-78095368-05. 6470358: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 383769: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 2369: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 8546833: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 6813374 4379852 3791037 1775053 9545020 661773 8966133 4524456 8964369 5083434 7486942 3193091 4513089 7634760 2345465 3848189"
            }
          ],
          "sentence_ids": [
            "d1",
            "d2",
            "d3",
            "d4",
            "d5",
            "d6",
            "f1",
            "f2",
            "f3",
            "f4",
            "f5",
            "f6"
          ],
          "full_passage_in_packet": true
        },
        "recoverability": "refine_question",
        "question_id": "unit-9c4d411074d1db5a6f7d369a2f6645fb",
        "slot_id": "q-a-4",
        "family": "MULTIPLE_CHOICE",
        "competency": "R01",
        "difficulty": "B1",
        "defective_field": [
          "options",
          "b"
        ],
        "reviewer_explanation": "Options a and b are both defensible.",
        "supporting_evidence": {
          "author": {
            "kind": "text",
            "anchors": [
              {
                "paragraph": "d",
                "text": "site-78095368-03"
              },
              {
                "paragraph": "f",
                "text": "The anchors hold markers site-78095368-05"
              }
            ],
            "sentence_ids": []
          },
          "independent": []
        },
        "repair_action": "replace_distractor",
        "editable_fields": [
          [
            "options",
            "b"
          ]
        ],
        "repair_scope": [
          "q-a-4"
        ]
      },
      {
        "stage": "review",
        "code": "review_ambiguity",
        "entity": "q-a-4",
        "path": [
          "questions",
          "q-a-4",
          "options",
          "b"
        ],
        "observed": {
          "reason": "Option b is a second answer to the existing stem.",
          "affected_ids": [
            "unit-9c4d411074d1db5a6f7d369a2f6645fb"
          ],
          "affected_slots": [
            "q-a-4"
          ],
          "evidence_identifiers": [],
          "relationship": null
        },
        "category": "educational",
        "severity": "blocking",
        "expected": "Revise the question so only one answer is defensible.",
        "required_correction": "Revise the question so only one answer is defensible.",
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
          "question_prompt": "What site-78095368 detail appears at number 4?",
          "paragraphs": [
            {
              "ref": "d",
              "text": "The anchors hold markers site-78095368-03. 3699626: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3973896: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1711823: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7844546: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4470876 8291969 3947272 7832351 8253424 5912729 5957450 3145463"
            },
            {
              "ref": "f",
              "text": "The anchors hold markers site-78095368-05. 6470358: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 383769: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 2369: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 8546833: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 6813374 4379852 3791037 1775053 9545020 661773 8966133 4524456 8964369 5083434 7486942 3193091 4513089 7634760 2345465 3848189"
            }
          ],
          "sentence_ids": [
            "d1",
            "d2",
            "d3",
            "d4",
            "d5",
            "d6",
            "f1",
            "f2",
            "f3",
            "f4",
            "f5",
            "f6"
          ],
          "full_passage_in_packet": true
        },
        "recoverability": "refine_question",
        "question_id": "unit-9c4d411074d1db5a6f7d369a2f6645fb",
        "slot_id": "q-a-4",
        "family": "MULTIPLE_CHOICE",
        "competency": "R01",
        "difficulty": "B1",
        "defective_field": [
          "options",
          "b"
        ],
        "reviewer_explanation": "Option b is a second answer to the existing stem.",
        "supporting_evidence": {
          "author": {
            "kind": "text",
            "anchors": [
              {
                "paragraph": "d",
                "text": "site-78095368-03"
              },
              {
                "paragraph": "f",
                "text": "The anchors hold markers site-78095368-05"
              }
            ],
            "sentence_ids": []
          },
          "independent": []
        },
        "repair_action": "replace_distractor",
        "editable_fields": [
          [
            "options",
            "b"
          ]
        ],
        "repair_scope": [
          "q-a-4"
        ]
      },
      {
        "stage": "review",
        "code": "review_distractors",
        "entity": "q-a-4",
        "path": [
          "questions",
          "q-a-4",
          "options",
          "b"
        ],
        "observed": {
          "reason": "One option is defensible.",
          "affected_ids": [
            "unit-9c4d411074d1db5a6f7d369a2f6645fb"
          ],
          "affected_slots": [
            "q-a-4"
          ],
          "evidence_identifiers": [],
          "relationship": null
        },
        "category": "educational",
        "severity": "major",
        "expected": "Replace weak alternatives with plausible but unsupported readings.",
        "required_correction": "Replace weak alternatives with plausible but unsupported readings.",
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
          "question_prompt": "What site-78095368 detail appears at number 4?",
          "paragraphs": [
            {
              "ref": "d",
              "text": "The anchors hold markers site-78095368-03. 3699626: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3973896: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1711823: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7844546: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4470876 8291969 3947272 7832351 8253424 5912729 5957450 3145463"
            },
            {
              "ref": "f",
              "text": "The anchors hold markers site-78095368-05. 6470358: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 383769: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 2369: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 8546833: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 6813374 4379852 3791037 1775053 9545020 661773 8966133 4524456 8964369 5083434 7486942 3193091 4513089 7634760 2345465 3848189"
            }
          ],
          "sentence_ids": [
            "d1",
            "d2",
            "d3",
            "d4",
            "d5",
            "d6",
            "f1",
            "f2",
            "f3",
            "f4",
            "f5",
            "f6"
          ],
          "full_passage_in_packet": true
        },
        "recoverability": "refine_question",
        "question_id": "unit-9c4d411074d1db5a6f7d369a2f6645fb",
        "slot_id": "q-a-4",
        "family": "MULTIPLE_CHOICE",
        "competency": "R01",
        "difficulty": "B1",
        "defective_field": [
          "options",
          "b"
        ],
        "reviewer_explanation": "One option is defensible.",
        "supporting_evidence": {
          "author": {
            "kind": "text",
            "anchors": [
              {
                "paragraph": "d",
                "text": "site-78095368-03"
              },
              {
                "paragraph": "f",
                "text": "The anchors hold markers site-78095368-05"
              }
            ],
            "sentence_ids": []
          },
          "independent": []
        },
        "repair_action": "replace_distractor",
        "editable_fields": [
          [
            "options",
            "b"
          ]
        ],
        "repair_scope": [
          "q-a-4"
        ]
      }
    ],
    "previous_draft": {
      "passages": [
        {
          "slot": "passage-a",
          "title": "site-78095368",
          "paragraphs": [
            {
              "ref": "a",
              "text": "The anchors hold markers site-78095368-00, site-78095368-01, site-78095368-09. 8716154: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 6709781: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4400234: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 4171844: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 8503505 8082652 6126192 6397646 2883947 1377245 6493310"
            },
            {
              "ref": "b",
              "text": "The anchors hold markers site-78095368-02. They are sunk. The ropes and the sails are dry, and the oars are ready. 8376390: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 7622988: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 9476919: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 7732904 5846651 5621455 2223957 4176448 8563110 1180101 3688227 3210970 3369799 6574627 4171017"
            },
            {
              "ref": "c",
              "text": "The anchors hold markers site-78095368-02. 7899470: The sandbank shifts south after storms, closing a channel that once reached the estuary. 3396712: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4879454: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2555473: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1962156 2501616 4849208 7338048 7063410 2039806 3417675 355205 5996550"
            },
            {
              "ref": "d",
              "text": "The anchors hold markers site-78095368-03. 3699626: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3973896: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1711823: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7844546: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4470876 8291969 3947272 7832351 8253424 5912729 5957450 3145463"
            },
            {
              "ref": "e",
              "text": "The anchors hold markers site-78095368-04. 7781917: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 5640838: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 4637536: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 8148932: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 3787217 9614770 90079 2372912 8954547 3346618 4690005 9482986 5345276 1247631 6568187 737290 2976354"
            },
            {
              "ref": "f",
              "text": "The anchors hold markers site-78095368-05. 6470358: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 383769: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 2369: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 8546833: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 6813374 4379852 3791037 1775053 9545020 661773 8966133 4524456 8964369 5083434 7486942 3193091 4513089 7634760 2345465 3848189"
            },
            {
              "ref": "g",
              "text": "The anchors hold markers site-78095368-06. 2539837: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 3440866: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 2989172: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 4174959: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 4695016 4793606 4487308 2188772 9545082 5351854 5085686 9094817 5707092"
            },
            {
              "ref": "h",
              "text": "The anchors hold markers site-78095368-07. 3251407: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 1111829: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 2926993: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 5213562: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 3660801 4255539 5066446 6877114 1638848 3078320 9638431"
            },
            {
              "ref": "i",
              "text": "The anchors hold markers site-78095368-08. 9173166: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7927326: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 2352466: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 6263396: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4419453 3610337 3569252 8708743 7981084 3577702 253106 2848281 2890415"
            }
          ],
          "groups": []
        }
      ],
      "questions": [
        {
          "slot": "q-a-4",
          "prompt": "What site-78095368 detail appears at number 4?",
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
                "text": "site-78095368-03"
              },
              {
                "paragraph": "f",
                "text": "The anchors hold markers site-78095368-05"
              }
            ],
            "sentence_ids": []
          }
        }
      ]
    },
    "repair_scope": [
      "q-a-4"
    ],
    "question_dependencies": [],
    "slot_feasibility": [
      {
        "slot": "q-a-4",
        "feasible": true,
        "evidence_sentence_ids": [
          "d1",
          "f1"
        ],
        "rationale": "Synthetic fixture has evidence for the assigned operation.",
        "repair": null
      }
    ],
    "approved_references": [],
    "sentences": [
      {
        "ref": "a",
        "text": "[a1] The anchors hold markers site-78095368-00, site-78095368-01, site-78095368-09. [a2] 8716154: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [a3] 6709781: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. [a4] 4400234: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. [a5] 4171844: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. [a6] 8503505 8082652 6126192 6397646 2883947 1377245 6493310"
      },
      {
        "ref": "b",
        "text": "[b1] The anchors hold markers site-78095368-02. [b2] They are sunk. [b3] The ropes and the sails are dry, and the oars are ready. [b4] 8376390: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [b5] 7622988: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [b6] 9476919: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [b7] 7732904 5846651 5621455 2223957 4176448 8563110 1180101 3688227 3210970 3369799 6574627 4171017"
      },
      {
        "ref": "c",
        "text": "[c1] The anchors hold markers site-78095368-02. [c2] 7899470: The sandbank shifts south after storms, closing a channel that once reached the estuary. [c3] 3396712: The sandbank shifts south after storms, closing a channel that once reached the estuary. [c4] 4879454: The sandbank shifts south after storms, closing a channel that once reached the estuary. [c5] 2555473: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. [c6] 1962156 2501616 4849208 7338048 7063410 2039806 3417675 355205 5996550"
      },
      {
        "ref": "d",
        "text": "[d1] The anchors hold markers site-78095368-03. [d2] 3699626: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [d3] 3973896: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. [d4] 1711823: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [d5] 7844546: The sandbank shifts south after storms, closing a channel that once reached the estuary. [d6] 4470876 8291969 3947272 7832351 8253424 5912729 5957450 3145463"
      },
      {
        "ref": "e",
        "text": "[e1] The anchors hold markers site-78095368-04. [e2] 7781917: Buoys remain useful after sunset because reflective panels catch a flashlight beam. [e3] 5640838: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [e4] 4637536: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. [e5] 8148932: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [e6] 3787217 9614770 90079 2372912 8954547 3346618 4690005 9482986 5345276 1247631 6568187 737290 2976354"
      },
      {
        "ref": "f",
        "text": "[f1] The anchors hold markers site-78095368-05. [f2] 6470358: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [f3] 383769: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [f4] 2369: Buoys remain useful after sunset because reflective panels catch a flashlight beam. [f5] 8546833: Buoys remain useful after sunset because reflective panels catch a flashlight beam. [f6] 6813374 4379852 3791037 1775053 9545020 661773 8966133 4524456 8964369 5083434 7486942 3193091 4513089 7634760 2345465 3848189"
      },
      {
        "ref": "g",
        "text": "[g1] The anchors hold markers site-78095368-06. [g2] 2539837: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [g3] 3440866: Buoys remain useful after sunset because reflective panels catch a flashlight beam. [g4] 2989172: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. [g5] 4174959: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. [g6] 4695016 4793606 4487308 2188772 9545082 5351854 5085686 9094817 5707092"
      },
      {
        "ref": "h",
        "text": "[h1] The anchors hold markers site-78095368-07. [h2] 3251407: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [h3] 1111829: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. [h4] 2926993: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [h5] 5213562: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [h6] 3660801 4255539 5066446 6877114 1638848 3078320 9638431"
      },
      {
        "ref": "i",
        "text": "[i1] The anchors hold markers site-78095368-08. [i2] 9173166: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [i3] 7927326: Buoys remain useful after sunset because reflective panels catch a flashlight beam. [i4] 2352466: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. [i5] 6263396: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. [i6] 4419453 3610337 3569252 8708743 7981084 3577702 253106 2848281 2890415"
      }
    ],
    "passage_version": "3959e05a08d8df457d7af26e5d7f8d8d767a0be4092a82f09cfd1ad5dd720365",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 78,
        "text": "The anchors hold markers site-78095368-00, site-78095368-01, site-78095368-09."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 79,
        "end": 179,
        "text": "8716154: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 180,
        "end": 280,
        "text": "6709781: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 281,
        "end": 379,
        "text": "4400234: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 380,
        "end": 480,
        "text": "4171844: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "a6",
        "paragraph": "a",
        "start": 481,
        "end": 536,
        "text": "8503505 8082652 6126192 6397646 2883947 1377245 6493310"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-78095368-02."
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
        "end": 208,
        "text": "8376390: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 209,
        "end": 302,
        "text": "7622988: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 303,
        "end": 403,
        "text": "9476919: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 404,
        "end": 499,
        "text": "7732904 5846651 5621455 2223957 4176448 8563110 1180101 3688227 3210970 3369799 6574627 4171017"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-78095368-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 43,
        "end": 140,
        "text": "7899470: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 141,
        "end": 238,
        "text": "3396712: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 239,
        "end": 336,
        "text": "4879454: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 337,
        "end": 435,
        "text": "2555473: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 436,
        "end": 506,
        "text": "1962156 2501616 4849208 7338048 7063410 2039806 3417675 355205 5996550"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-78095368-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 43,
        "end": 136,
        "text": "3699626: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 137,
        "end": 235,
        "text": "3973896: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 236,
        "end": 330,
        "text": "1711823: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 331,
        "end": 428,
        "text": "7844546: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "d6",
        "paragraph": "d",
        "start": 429,
        "end": 492,
        "text": "4470876 8291969 3947272 7832351 8253424 5912729 5957450 3145463"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-78095368-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 43,
        "end": 135,
        "text": "7781917: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 136,
        "end": 229,
        "text": "5640838: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 230,
        "end": 330,
        "text": "4637536: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 331,
        "end": 431,
        "text": "8148932: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "e6",
        "paragraph": "e",
        "start": 432,
        "end": 532,
        "text": "3787217 9614770 90079 2372912 8954547 3346618 4690005 9482986 5345276 1247631 6568187 737290 2976354"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-78095368-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 43,
        "end": 143,
        "text": "6470358: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 144,
        "end": 236,
        "text": "383769: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 237,
        "end": 326,
        "text": "2369: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 327,
        "end": 419,
        "text": "8546833: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "f6",
        "paragraph": "f",
        "start": 420,
        "end": 546,
        "text": "6813374 4379852 3791037 1775053 9545020 661773 8966133 4524456 8964369 5083434 7486942 3193091 4513089 7634760 2345465 3848189"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-78095368-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 43,
        "end": 137,
        "text": "2539837: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 138,
        "end": 230,
        "text": "3440866: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 231,
        "end": 331,
        "text": "2989172: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 332,
        "end": 432,
        "text": "4174959: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "start": 433,
        "end": 504,
        "text": "4695016 4793606 4487308 2188772 9545082 5351854 5085686 9094817 5707092"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-78095368-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 43,
        "end": 136,
        "text": "3251407: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 137,
        "end": 237,
        "text": "1111829: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 238,
        "end": 332,
        "text": "2926993: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 333,
        "end": 427,
        "text": "5213562: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "start": 428,
        "end": 483,
        "text": "3660801 4255539 5066446 6877114 1638848 3078320 9638431"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-78095368-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 43,
        "end": 137,
        "text": "9173166: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 138,
        "end": 230,
        "text": "7927326: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 231,
        "end": 329,
        "text": "2352466: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 330,
        "end": 430,
        "text": "6263396: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "start": 431,
        "end": 501,
        "text": "4419453 3610337 3569252 8708743 7981084 3577702 253106 2848281 2890415"
      }
    ]
  }
}
```

### 2026-12-28 19:56:09 +0330 · refine · decoded-response

[Event 38](events/000038-20261228-195609+0330-refine-decoded-response.json)

```
{
  "questions": {
    "q-a-4": {
      "slot": "q-a-4",
      "prompt": "What site-78095368 detail appears at number 4?",
      "justification": "Fixture",
      "family": "MULTIPLE_CHOICE",
      "options": [
        {
          "ref": "a",
          "text": "Option a"
        },
        {
          "ref": "b",
          "text": "A new plausible alternative."
        },
        {
          "ref": "c",
          "text": "An unauthorized option change."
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
            "text": "site-78095368-03"
          },
          {
            "paragraph": "f",
            "text": "The anchors hold markers site-78095368-05"
          }
        ],
        "sentence_ids": []
      }
    }
  }
}
```

### 2026-12-28 19:56:09 +0330 · refine · validated-response

[Event 39](events/000039-20261228-195609+0330-refine-validated-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "site-78095368",
      "paragraphs": [
        {
          "ref": "a",
          "text": "The anchors hold markers site-78095368-00, site-78095368-01, site-78095368-09. 8716154: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 6709781: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4400234: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 4171844: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 8503505 8082652 6126192 6397646 2883947 1377245 6493310"
        },
        {
          "ref": "b",
          "text": "The anchors hold markers site-78095368-02. They are sunk. The ropes and the sails are dry, and the oars are ready. 8376390: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 7622988: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 9476919: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 7732904 5846651 5621455 2223957 4176448 8563110 1180101 3688227 3210970 3369799 6574627 4171017"
        },
        {
          "ref": "c",
          "text": "The anchors hold markers site-78095368-02. 7899470: The sandbank shifts south after storms, closing a channel that once reached the estuary. 3396712: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4879454: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2555473: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1962156 2501616 4849208 7338048 7063410 2039806 3417675 355205 5996550"
        },
        {
          "ref": "d",
          "text": "The anchors hold markers site-78095368-03. 3699626: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3973896: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1711823: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7844546: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4470876 8291969 3947272 7832351 8253424 5912729 5957450 3145463"
        },
        {
          "ref": "e",
          "text": "The anchors hold markers site-78095368-04. 7781917: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 5640838: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 4637536: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 8148932: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 3787217 9614770 90079 2372912 8954547 3346618 4690005 9482986 5345276 1247631 6568187 737290 2976354"
        },
        {
          "ref": "f",
          "text": "The anchors hold markers site-78095368-05. 6470358: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 383769: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 2369: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 8546833: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 6813374 4379852 3791037 1775053 9545020 661773 8966133 4524456 8964369 5083434 7486942 3193091 4513089 7634760 2345465 3848189"
        },
        {
          "ref": "g",
          "text": "The anchors hold markers site-78095368-06. 2539837: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 3440866: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 2989172: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 4174959: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 4695016 4793606 4487308 2188772 9545082 5351854 5085686 9094817 5707092"
        },
        {
          "ref": "h",
          "text": "The anchors hold markers site-78095368-07. 3251407: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 1111829: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 2926993: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 5213562: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 3660801 4255539 5066446 6877114 1638848 3078320 9638431"
        },
        {
          "ref": "i",
          "text": "The anchors hold markers site-78095368-08. 9173166: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7927326: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 2352466: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 6263396: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4419453 3610337 3569252 8708743 7981084 3577702 253106 2848281 2890415"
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
      "prompt": "What site-78095368 detail appears at number 1?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-78095368-00"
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
            "text": "site-78095368-00"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-2",
      "prompt": "What site-78095368 detail appears at number 2?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-78095368-01"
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
            "text": "site-78095368-01"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-3",
      "prompt": "What site-78095368 detail appears at number 3?",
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
      "prompt": "What site-78095368 detail appears at number 4?",
      "justification": "Fixture",
      "family": "MULTIPLE_CHOICE",
      "options": [
        {
          "ref": "a",
          "text": "Option a"
        },
        {
          "ref": "b",
          "text": "A new plausible alternative."
        },
        {
          "ref": "c",
          "text": "An unauthorized option change."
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
            "text": "site-78095368-03"
          },
          {
            "paragraph": "f",
            "text": "The anchors hold markers site-78095368-05"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-5",
      "prompt": "What site-78095368 detail appears at number 5?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-d",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "e",
            "text": "site-78095368-04"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-6",
      "prompt": "What site-78095368 detail appears at number 6?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-d",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "site-78095368-05"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-7",
      "prompt": "What site-78095368 detail appears at number 7?",
      "justification": "Fixture",
      "family": "MATCHING_FEATURES",
      "group": "g-e",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-78095368-06"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-8",
      "prompt": "What site-78095368 detail appears at number 8?",
      "justification": "Fixture",
      "family": "MATCHING_FEATURES",
      "group": "g-e",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-78095368-07"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-9",
      "prompt": "What site-78095368 detail appears at number 9?",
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
            "text": "site-78095368-08"
          },
          {
            "paragraph": "b",
            "text": "The anchors hold markers site-78095368-02"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-10",
      "prompt": "What site-78095368 detail appears at number 10?",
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
            "text": "site-78095368-09"
          }
        ],
        "sentence_ids": []
      }
    }
  ],
  "rationale": "Offline fixture"
}
```

### 2026-12-28 19:56:10 +0330 · refine · before-refinement

[Event 45](events/000045-20261228-195610+0330-refine-before-refinement.json)

```
{
  "draft": {
    "passages": [
      {
        "slot": "passage-a",
        "title": "site-78095368",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The anchors hold markers site-78095368-00, site-78095368-01, site-78095368-09. 8716154: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 6709781: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4400234: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 4171844: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 8503505 8082652 6126192 6397646 2883947 1377245 6493310"
          },
          {
            "ref": "b",
            "text": "The anchors hold markers site-78095368-02. They are sunk. The ropes and the sails are dry, and the oars are ready. 8376390: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 7622988: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 9476919: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 7732904 5846651 5621455 2223957 4176448 8563110 1180101 3688227 3210970 3369799 6574627 4171017"
          },
          {
            "ref": "c",
            "text": "The anchors hold markers site-78095368-02. 7899470: The sandbank shifts south after storms, closing a channel that once reached the estuary. 3396712: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4879454: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2555473: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1962156 2501616 4849208 7338048 7063410 2039806 3417675 355205 5996550"
          },
          {
            "ref": "d",
            "text": "The anchors hold markers site-78095368-03. 3699626: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3973896: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1711823: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7844546: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4470876 8291969 3947272 7832351 8253424 5912729 5957450 3145463"
          },
          {
            "ref": "e",
            "text": "The anchors hold markers site-78095368-04. 7781917: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 5640838: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 4637536: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 8148932: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 3787217 9614770 90079 2372912 8954547 3346618 4690005 9482986 5345276 1247631 6568187 737290 2976354"
          },
          {
            "ref": "f",
            "text": "The anchors hold markers site-78095368-05. 6470358: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 383769: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 2369: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 8546833: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 6813374 4379852 3791037 1775053 9545020 661773 8966133 4524456 8964369 5083434 7486942 3193091 4513089 7634760 2345465 3848189"
          },
          {
            "ref": "g",
            "text": "The anchors hold markers site-78095368-06. 2539837: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 3440866: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 2989172: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 4174959: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 4695016 4793606 4487308 2188772 9545082 5351854 5085686 9094817 5707092"
          },
          {
            "ref": "h",
            "text": "The anchors hold markers site-78095368-07. 3251407: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 1111829: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 2926993: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 5213562: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 3660801 4255539 5066446 6877114 1638848 3078320 9638431"
          },
          {
            "ref": "i",
            "text": "The anchors hold markers site-78095368-08. 9173166: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7927326: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 2352466: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 6263396: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4419453 3610337 3569252 8708743 7981084 3577702 253106 2848281 2890415"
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
        "prompt": "What site-78095368 detail appears at number 1?",
        "justification": "Fixture",
        "family": "SHORT_ANSWER",
        "answer": [
          "site-78095368-00"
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
              "text": "site-78095368-00"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-2",
        "prompt": "What site-78095368 detail appears at number 2?",
        "justification": "Fixture",
        "family": "SHORT_ANSWER",
        "answer": [
          "site-78095368-01"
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
              "text": "site-78095368-01"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-3",
        "prompt": "What site-78095368 detail appears at number 3?",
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
        "prompt": "What site-78095368 detail appears at number 4?",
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
              "text": "site-78095368-03"
            },
            {
              "paragraph": "f",
              "text": "The anchors hold markers site-78095368-05"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-5",
        "prompt": "What site-78095368 detail appears at number 5?",
        "justification": "Fixture",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "group": "g-d",
        "answer": "a",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "e",
              "text": "site-78095368-04"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-6",
        "prompt": "What site-78095368 detail appears at number 6?",
        "justification": "Fixture",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "group": "g-d",
        "answer": "b",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "f",
              "text": "site-78095368-05"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-7",
        "prompt": "What site-78095368 detail appears at number 7?",
        "justification": "Fixture",
        "family": "MATCHING_FEATURES",
        "group": "g-e",
        "answer": "c",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "g",
              "text": "site-78095368-06"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-8",
        "prompt": "What site-78095368 detail appears at number 8?",
        "justification": "Fixture",
        "family": "MATCHING_FEATURES",
        "group": "g-e",
        "answer": "d",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "h",
              "text": "site-78095368-07"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-9",
        "prompt": "What site-78095368 detail appears at number 9?",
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
              "text": "site-78095368-08"
            },
            {
              "paragraph": "b",
              "text": "The anchors hold markers site-78095368-02"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-10",
        "prompt": "What site-78095368 detail appears at number 10?",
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
              "text": "site-78095368-09"
            }
          ],
          "sentence_ids": []
        }
      }
    ],
    "rationale": "Offline fixture"
  },
  "scope": [
    "q-a-4"
  ],
  "defects": [
    {
      "stage": "review",
      "code": "review_ambiguous",
      "entity": "q-a-4",
      "path": [
        "questions",
        "q-a-4",
        "options",
        "b"
      ],
      "observed": {
        "explanation": "Options a and b are both defensible.",
        "alternative": {
          "option": "option-e1b6488ba826f4293e320efedc18d9b1",
          "support": "supported",
          "defensible": true,
          "partially_correct": true,
          "ambiguous": true,
          "explanation": "Option b expresses a competing reading of the same criterion."
        }
      },
      "category": "educational",
      "severity": "blocking",
      "expected": "Revise the item so only one answer is defensible.",
      "required_correction": "Revise the item so only one answer is defensible.",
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
        "question_prompt": "What site-78095368 detail appears at number 4?",
        "paragraphs": [
          {
            "ref": "d",
            "text": "The anchors hold markers site-78095368-03. 3699626: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3973896: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1711823: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7844546: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4470876 8291969 3947272 7832351 8253424 5912729 5957450 3145463"
          },
          {
            "ref": "f",
            "text": "The anchors hold markers site-78095368-05. 6470358: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 383769: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 2369: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 8546833: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 6813374 4379852 3791037 1775053 9545020 661773 8966133 4524456 8964369 5083434 7486942 3193091 4513089 7634760 2345465 3848189"
          }
        ],
        "sentence_ids": [
          "d1",
          "d2",
          "d3",
          "d4",
          "d5",
          "d6",
          "f1",
          "f2",
          "f3",
          "f4",
          "f5",
          "f6"
        ],
        "full_passage_in_packet": true
      },
      "recoverability": "refine_question",
      "question_id": "unit-9c4d411074d1db5a6f7d369a2f6645fb",
      "slot_id": "q-a-4",
      "family": "MULTIPLE_CHOICE",
      "competency": "R01",
      "difficulty": "B1",
      "defective_field": [
        "options",
        "b"
      ],
      "reviewer_explanation": "Options a and b are both defensible.",
      "supporting_evidence": {
        "author": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "d",
              "text": "site-78095368-03"
            },
            {
              "paragraph": "f",
              "text": "The anchors hold markers site-78095368-05"
            }
          ],
          "sentence_ids": []
        },
        "independent": []
      },
      "repair_action": "replace_distractor",
      "editable_fields": [
        [
          "options",
          "b"
        ]
      ],
      "repair_scope": [
        "q-a-4"
      ]
    },
    {
      "stage": "review",
      "code": "review_ambiguity",
      "entity": "q-a-4",
      "path": [
        "questions",
        "q-a-4",
        "options",
        "b"
      ],
      "observed": {
        "reason": "Option b is a second answer to the existing stem.",
        "affected_ids": [
          "unit-9c4d411074d1db5a6f7d369a2f6645fb"
        ],
        "affected_slots": [
          "q-a-4"
        ],
        "evidence_identifiers": [],
        "relationship": null
      },
      "category": "educational",
      "severity": "blocking",
      "expected": "Revise the question so only one answer is defensible.",
      "required_correction": "Revise the question so only one answer is defensible.",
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
        "question_prompt": "What site-78095368 detail appears at number 4?",
        "paragraphs": [
          {
            "ref": "d",
            "text": "The anchors hold markers site-78095368-03. 3699626: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3973896: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1711823: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7844546: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4470876 8291969 3947272 7832351 8253424 5912729 5957450 3145463"
          },
          {
            "ref": "f",
            "text": "The anchors hold markers site-78095368-05. 6470358: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 383769: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 2369: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 8546833: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 6813374 4379852 3791037 1775053 9545020 661773 8966133 4524456 8964369 5083434 7486942 3193091 4513089 7634760 2345465 3848189"
          }
        ],
        "sentence_ids": [
          "d1",
          "d2",
          "d3",
          "d4",
          "d5",
          "d6",
          "f1",
          "f2",
          "f3",
          "f4",
          "f5",
          "f6"
        ],
        "full_passage_in_packet": true
      },
      "recoverability": "refine_question",
      "question_id": "unit-9c4d411074d1db5a6f7d369a2f6645fb",
      "slot_id": "q-a-4",
      "family": "MULTIPLE_CHOICE",
      "competency": "R01",
      "difficulty": "B1",
      "defective_field": [
        "options",
        "b"
      ],
      "reviewer_explanation": "Option b is a second answer to the existing stem.",
      "supporting_evidence": {
        "author": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "d",
              "text": "site-78095368-03"
            },
            {
              "paragraph": "f",
              "text": "The anchors hold markers site-78095368-05"
            }
          ],
          "sentence_ids": []
        },
        "independent": []
      },
      "repair_action": "replace_distractor",
      "editable_fields": [
        [
          "options",
          "b"
        ]
      ],
      "repair_scope": [
        "q-a-4"
      ]
    },
    {
      "stage": "review",
      "code": "review_distractors",
      "entity": "q-a-4",
      "path": [
        "questions",
        "q-a-4",
        "options",
        "b"
      ],
      "observed": {
        "reason": "One option is defensible.",
        "affected_ids": [
          "unit-9c4d411074d1db5a6f7d369a2f6645fb"
        ],
        "affected_slots": [
          "q-a-4"
        ],
        "evidence_identifiers": [],
        "relationship": null
      },
      "category": "educational",
      "severity": "major",
      "expected": "Replace weak alternatives with plausible but unsupported readings.",
      "required_correction": "Replace weak alternatives with plausible but unsupported readings.",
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
        "question_prompt": "What site-78095368 detail appears at number 4?",
        "paragraphs": [
          {
            "ref": "d",
            "text": "The anchors hold markers site-78095368-03. 3699626: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3973896: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1711823: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7844546: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4470876 8291969 3947272 7832351 8253424 5912729 5957450 3145463"
          },
          {
            "ref": "f",
            "text": "The anchors hold markers site-78095368-05. 6470358: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 383769: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 2369: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 8546833: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 6813374 4379852 3791037 1775053 9545020 661773 8966133 4524456 8964369 5083434 7486942 3193091 4513089 7634760 2345465 3848189"
          }
        ],
        "sentence_ids": [
          "d1",
          "d2",
          "d3",
          "d4",
          "d5",
          "d6",
          "f1",
          "f2",
          "f3",
          "f4",
          "f5",
          "f6"
        ],
        "full_passage_in_packet": true
      },
      "recoverability": "refine_question",
      "question_id": "unit-9c4d411074d1db5a6f7d369a2f6645fb",
      "slot_id": "q-a-4",
      "family": "MULTIPLE_CHOICE",
      "competency": "R01",
      "difficulty": "B1",
      "defective_field": [
        "options",
        "b"
      ],
      "reviewer_explanation": "One option is defensible.",
      "supporting_evidence": {
        "author": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "d",
              "text": "site-78095368-03"
            },
            {
              "paragraph": "f",
              "text": "The anchors hold markers site-78095368-05"
            }
          ],
          "sentence_ids": []
        },
        "independent": []
      },
      "repair_action": "replace_distractor",
      "editable_fields": [
        [
          "options",
          "b"
        ]
      ],
      "repair_scope": [
        "q-a-4"
      ]
    },
    {
      "stage": "refinement",
      "code": "refinement_scope",
      "entity": "q-a-4",
      "path": [
        "questions",
        "q-a-4",
        "options",
        "c"
      ],
      "observed": {
        "field": [
          "options",
          "c"
        ],
        "editable_fields": [
          [
            "justification"
          ],
          [
            "options",
            "b"
          ],
          [
            "options",
            "b"
          ],
          [
            "options",
            "b"
          ]
        ]
      },
      "category": "structural",
      "severity": null,
      "expected": "Change only the question fields identified by the repair plan.",
      "required_correction": "Change only the question fields identified by the repair plan.",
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
        "question_prompt": "What site-78095368 detail appears at number 4?",
        "paragraphs": [
          {
            "ref": "d",
            "text": "The anchors hold markers site-78095368-03. 3699626: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3973896: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1711823: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7844546: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4470876 8291969 3947272 7832351 8253424 5912729 5957450 3145463"
          },
          {
            "ref": "f",
            "text": "The anchors hold markers site-78095368-05. 6470358: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 383769: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 2369: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 8546833: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 6813374 4379852 3791037 1775053 9545020 661773 8966133 4524456 8964369 5083434 7486942 3193091 4513089 7634760 2345465 3848189"
          }
        ],
        "sentence_ids": [
          "d1",
          "d2",
          "d3",
          "d4",
          "d5",
          "d6",
          "f1",
          "f2",
          "f3",
          "f4",
          "f5",
          "f6"
        ],
        "full_passage_in_packet": true
      },
      "recoverability": "repair_component",
      "question_id": "unit-9c4d411074d1db5a6f7d369a2f6645fb",
      "slot_id": "q-a-4",
      "family": "MULTIPLE_CHOICE",
      "competency": "R01",
      "difficulty": "B1",
      "defective_field": [
        "options",
        "c"
      ],
      "reviewer_explanation": {
        "field": [
          "options",
          "c"
        ],
        "editable_fields": [
          [
            "justification"
          ],
          [
            "options",
            "b"
          ],
          [
            "options",
            "b"
          ],
          [
            "options",
            "b"
          ]
        ]
      },
      "supporting_evidence": {
        "author": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "d",
              "text": "site-78095368-03"
            },
            {
              "paragraph": "f",
              "text": "The anchors hold markers site-78095368-05"
            }
          ],
          "sentence_ids": []
        },
        "independent": []
      },
      "repair_action": "revise_question",
      "editable_fields": null,
      "repair_scope": [
        "q-a-4"
      ]
    }
  ],
  "frozen_passage_fingerprint": "f44d6b82c10ca7418e696b0000a3d7656c4f1931e7977edab26949955b5f2b6b"
}
```

### 2026-12-28 19:56:10 +0330 · refine · operation-started

[Event 46](events/000046-20261228-195610+0330-refine-operation-started.json)

```
{
  "module_id": "bfacdd75-08d5-4b6f-aea9-71fbbc2a9bdc",
  "operation": "refine",
  "request": {
    "_candidate_id": "bfacdd75-08d5-4b6f-aea9-71fbbc2a9bdc",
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
            "slot": "q-a-4",
            "family": "MULTIPLE_CHOICE",
            "competency": "R01",
            "difficulty": "B1"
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
        "code": "review_ambiguous",
        "entity": "q-a-4",
        "path": [
          "questions",
          "q-a-4",
          "options",
          "b"
        ],
        "observed": {
          "explanation": "Options a and b are both defensible.",
          "alternative": {
            "option": "option-e1b6488ba826f4293e320efedc18d9b1",
            "support": "supported",
            "defensible": true,
            "partially_correct": true,
            "ambiguous": true,
            "explanation": "Option b expresses a competing reading of the same criterion."
          }
        },
        "category": "educational",
        "severity": "blocking",
        "expected": "Revise the item so only one answer is defensible.",
        "required_correction": "Revise the item so only one answer is defensible.",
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
          "question_prompt": "What site-78095368 detail appears at number 4?",
          "paragraphs": [
            {
              "ref": "d",
              "text": "The anchors hold markers site-78095368-03. 3699626: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3973896: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1711823: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7844546: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4470876 8291969 3947272 7832351 8253424 5912729 5957450 3145463"
            },
            {
              "ref": "f",
              "text": "The anchors hold markers site-78095368-05. 6470358: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 383769: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 2369: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 8546833: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 6813374 4379852 3791037 1775053 9545020 661773 8966133 4524456 8964369 5083434 7486942 3193091 4513089 7634760 2345465 3848189"
            }
          ],
          "sentence_ids": [
            "d1",
            "d2",
            "d3",
            "d4",
            "d5",
            "d6",
            "f1",
            "f2",
            "f3",
            "f4",
            "f5",
            "f6"
          ],
          "full_passage_in_packet": true
        },
        "recoverability": "refine_question",
        "question_id": "unit-9c4d411074d1db5a6f7d369a2f6645fb",
        "slot_id": "q-a-4",
        "family": "MULTIPLE_CHOICE",
        "competency": "R01",
        "difficulty": "B1",
        "defective_field": [
          "options",
          "b"
        ],
        "reviewer_explanation": "Options a and b are both defensible.",
        "supporting_evidence": {
          "author": {
            "kind": "text",
            "anchors": [
              {
                "paragraph": "d",
                "text": "site-78095368-03"
              },
              {
                "paragraph": "f",
                "text": "The anchors hold markers site-78095368-05"
              }
            ],
            "sentence_ids": []
          },
          "independent": []
        },
        "repair_action": "replace_distractor",
        "editable_fields": [
          [
            "options",
            "b"
          ]
        ],
        "repair_scope": [
          "q-a-4"
        ]
      },
      {
        "stage": "review",
        "code": "review_ambiguity",
        "entity": "q-a-4",
        "path": [
          "questions",
          "q-a-4",
          "options",
          "b"
        ],
        "observed": {
          "reason": "Option b is a second answer to the existing stem.",
          "affected_ids": [
            "unit-9c4d411074d1db5a6f7d369a2f6645fb"
          ],
          "affected_slots": [
            "q-a-4"
          ],
          "evidence_identifiers": [],
          "relationship": null
        },
        "category": "educational",
        "severity": "blocking",
        "expected": "Revise the question so only one answer is defensible.",
        "required_correction": "Revise the question so only one answer is defensible.",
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
          "question_prompt": "What site-78095368 detail appears at number 4?",
          "paragraphs": [
            {
              "ref": "d",
              "text": "The anchors hold markers site-78095368-03. 3699626: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3973896: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1711823: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7844546: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4470876 8291969 3947272 7832351 8253424 5912729 5957450 3145463"
            },
            {
              "ref": "f",
              "text": "The anchors hold markers site-78095368-05. 6470358: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 383769: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 2369: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 8546833: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 6813374 4379852 3791037 1775053 9545020 661773 8966133 4524456 8964369 5083434 7486942 3193091 4513089 7634760 2345465 3848189"
            }
          ],
          "sentence_ids": [
            "d1",
            "d2",
            "d3",
            "d4",
            "d5",
            "d6",
            "f1",
            "f2",
            "f3",
            "f4",
            "f5",
            "f6"
          ],
          "full_passage_in_packet": true
        },
        "recoverability": "refine_question",
        "question_id": "unit-9c4d411074d1db5a6f7d369a2f6645fb",
        "slot_id": "q-a-4",
        "family": "MULTIPLE_CHOICE",
        "competency": "R01",
        "difficulty": "B1",
        "defective_field": [
          "options",
          "b"
        ],
        "reviewer_explanation": "Option b is a second answer to the existing stem.",
        "supporting_evidence": {
          "author": {
            "kind": "text",
            "anchors": [
              {
                "paragraph": "d",
                "text": "site-78095368-03"
              },
              {
                "paragraph": "f",
                "text": "The anchors hold markers site-78095368-05"
              }
            ],
            "sentence_ids": []
          },
          "independent": []
        },
        "repair_action": "replace_distractor",
        "editable_fields": [
          [
            "options",
            "b"
          ]
        ],
        "repair_scope": [
          "q-a-4"
        ]
      },
      {
        "stage": "review",
        "code": "review_distractors",
        "entity": "q-a-4",
        "path": [
          "questions",
          "q-a-4",
          "options",
          "b"
        ],
        "observed": {
          "reason": "One option is defensible.",
          "affected_ids": [
            "unit-9c4d411074d1db5a6f7d369a2f6645fb"
          ],
          "affected_slots": [
            "q-a-4"
          ],
          "evidence_identifiers": [],
          "relationship": null
        },
        "category": "educational",
        "severity": "major",
        "expected": "Replace weak alternatives with plausible but unsupported readings.",
        "required_correction": "Replace weak alternatives with plausible but unsupported readings.",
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
          "question_prompt": "What site-78095368 detail appears at number 4?",
          "paragraphs": [
            {
              "ref": "d",
              "text": "The anchors hold markers site-78095368-03. 3699626: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3973896: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1711823: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7844546: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4470876 8291969 3947272 7832351 8253424 5912729 5957450 3145463"
            },
            {
              "ref": "f",
              "text": "The anchors hold markers site-78095368-05. 6470358: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 383769: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 2369: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 8546833: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 6813374 4379852 3791037 1775053 9545020 661773 8966133 4524456 8964369 5083434 7486942 3193091 4513089 7634760 2345465 3848189"
            }
          ],
          "sentence_ids": [
            "d1",
            "d2",
            "d3",
            "d4",
            "d5",
            "d6",
            "f1",
            "f2",
            "f3",
            "f4",
            "f5",
            "f6"
          ],
          "full_passage_in_packet": true
        },
        "recoverability": "refine_question",
        "question_id": "unit-9c4d411074d1db5a6f7d369a2f6645fb",
        "slot_id": "q-a-4",
        "family": "MULTIPLE_CHOICE",
        "competency": "R01",
        "difficulty": "B1",
        "defective_field": [
          "options",
          "b"
        ],
        "reviewer_explanation": "One option is defensible.",
        "supporting_evidence": {
          "author": {
            "kind": "text",
            "anchors": [
              {
                "paragraph": "d",
                "text": "site-78095368-03"
              },
              {
                "paragraph": "f",
                "text": "The anchors hold markers site-78095368-05"
              }
            ],
            "sentence_ids": []
          },
          "independent": []
        },
        "repair_action": "replace_distractor",
        "editable_fields": [
          [
            "options",
            "b"
          ]
        ],
        "repair_scope": [
          "q-a-4"
        ]
      },
      {
        "stage": "refinement",
        "code": "refinement_scope",
        "entity": "q-a-4",
        "path": [
          "questions",
          "q-a-4",
          "options",
          "c"
        ],
        "observed": {
          "field": [
            "options",
            "c"
          ],
          "editable_fields": [
            [
              "justification"
            ],
            [
              "options",
              "b"
            ],
            [
              "options",
              "b"
            ],
            [
              "options",
              "b"
            ]
          ]
        },
        "category": "structural",
        "severity": null,
        "expected": "Change only the question fields identified by the repair plan.",
        "required_correction": "Change only the question fields identified by the repair plan.",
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
          "question_prompt": "What site-78095368 detail appears at number 4?",
          "paragraphs": [
            {
              "ref": "d",
              "text": "The anchors hold markers site-78095368-03. 3699626: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3973896: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1711823: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7844546: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4470876 8291969 3947272 7832351 8253424 5912729 5957450 3145463"
            },
            {
              "ref": "f",
              "text": "The anchors hold markers site-78095368-05. 6470358: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 383769: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 2369: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 8546833: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 6813374 4379852 3791037 1775053 9545020 661773 8966133 4524456 8964369 5083434 7486942 3193091 4513089 7634760 2345465 3848189"
            }
          ],
          "sentence_ids": [
            "d1",
            "d2",
            "d3",
            "d4",
            "d5",
            "d6",
            "f1",
            "f2",
            "f3",
            "f4",
            "f5",
            "f6"
          ],
          "full_passage_in_packet": true
        },
        "recoverability": "repair_component",
        "question_id": "unit-9c4d411074d1db5a6f7d369a2f6645fb",
        "slot_id": "q-a-4",
        "family": "MULTIPLE_CHOICE",
        "competency": "R01",
        "difficulty": "B1",
        "defective_field": [
          "options",
          "c"
        ],
        "reviewer_explanation": {
          "field": [
            "options",
            "c"
          ],
          "editable_fields": [
            [
              "justification"
            ],
            [
              "options",
              "b"
            ],
            [
              "options",
              "b"
            ],
            [
              "options",
              "b"
            ]
          ]
        },
        "supporting_evidence": {
          "author": {
            "kind": "text",
            "anchors": [
              {
                "paragraph": "d",
                "text": "site-78095368-03"
              },
              {
                "paragraph": "f",
                "text": "The anchors hold markers site-78095368-05"
              }
            ],
            "sentence_ids": []
          },
          "independent": []
        },
        "repair_action": "revise_question",
        "editable_fields": null,
        "repair_scope": [
          "q-a-4"
        ]
      }
    ],
    "previous_draft": {
      "passages": [
        {
          "slot": "passage-a",
          "title": "site-78095368",
          "paragraphs": [
            {
              "ref": "a",
              "text": "The anchors hold markers site-78095368-00, site-78095368-01, site-78095368-09. 8716154: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 6709781: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4400234: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 4171844: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 8503505 8082652 6126192 6397646 2883947 1377245 6493310"
            },
            {
              "ref": "b",
              "text": "The anchors hold markers site-78095368-02. They are sunk. The ropes and the sails are dry, and the oars are ready. 8376390: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 7622988: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 9476919: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 7732904 5846651 5621455 2223957 4176448 8563110 1180101 3688227 3210970 3369799 6574627 4171017"
            },
            {
              "ref": "c",
              "text": "The anchors hold markers site-78095368-02. 7899470: The sandbank shifts south after storms, closing a channel that once reached the estuary. 3396712: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4879454: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2555473: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1962156 2501616 4849208 7338048 7063410 2039806 3417675 355205 5996550"
            },
            {
              "ref": "d",
              "text": "The anchors hold markers site-78095368-03. 3699626: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3973896: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1711823: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7844546: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4470876 8291969 3947272 7832351 8253424 5912729 5957450 3145463"
            },
            {
              "ref": "e",
              "text": "The anchors hold markers site-78095368-04. 7781917: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 5640838: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 4637536: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 8148932: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 3787217 9614770 90079 2372912 8954547 3346618 4690005 9482986 5345276 1247631 6568187 737290 2976354"
            },
            {
              "ref": "f",
              "text": "The anchors hold markers site-78095368-05. 6470358: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 383769: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 2369: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 8546833: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 6813374 4379852 3791037 1775053 9545020 661773 8966133 4524456 8964369 5083434 7486942 3193091 4513089 7634760 2345465 3848189"
            },
            {
              "ref": "g",
              "text": "The anchors hold markers site-78095368-06. 2539837: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 3440866: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 2989172: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 4174959: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 4695016 4793606 4487308 2188772 9545082 5351854 5085686 9094817 5707092"
            },
            {
              "ref": "h",
              "text": "The anchors hold markers site-78095368-07. 3251407: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 1111829: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 2926993: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 5213562: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 3660801 4255539 5066446 6877114 1638848 3078320 9638431"
            },
            {
              "ref": "i",
              "text": "The anchors hold markers site-78095368-08. 9173166: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7927326: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 2352466: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 6263396: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4419453 3610337 3569252 8708743 7981084 3577702 253106 2848281 2890415"
            }
          ],
          "groups": []
        }
      ],
      "questions": [
        {
          "slot": "q-a-4",
          "prompt": "What site-78095368 detail appears at number 4?",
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
                "text": "site-78095368-03"
              },
              {
                "paragraph": "f",
                "text": "The anchors hold markers site-78095368-05"
              }
            ],
            "sentence_ids": []
          }
        }
      ]
    },
    "repair_scope": [
      "q-a-4"
    ],
    "question_dependencies": [],
    "slot_feasibility": [
      {
        "slot": "q-a-4",
        "feasible": true,
        "evidence_sentence_ids": [
          "d1",
          "f1"
        ],
        "rationale": "Synthetic fixture has evidence for the assigned operation.",
        "repair": null
      }
    ],
    "approved_references": [],
    "sentences": [
      {
        "ref": "a",
        "text": "[a1] The anchors hold markers site-78095368-00, site-78095368-01, site-78095368-09. [a2] 8716154: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [a3] 6709781: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. [a4] 4400234: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. [a5] 4171844: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. [a6] 8503505 8082652 6126192 6397646 2883947 1377245 6493310"
      },
      {
        "ref": "b",
        "text": "[b1] The anchors hold markers site-78095368-02. [b2] They are sunk. [b3] The ropes and the sails are dry, and the oars are ready. [b4] 8376390: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [b5] 7622988: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [b6] 9476919: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [b7] 7732904 5846651 5621455 2223957 4176448 8563110 1180101 3688227 3210970 3369799 6574627 4171017"
      },
      {
        "ref": "c",
        "text": "[c1] The anchors hold markers site-78095368-02. [c2] 7899470: The sandbank shifts south after storms, closing a channel that once reached the estuary. [c3] 3396712: The sandbank shifts south after storms, closing a channel that once reached the estuary. [c4] 4879454: The sandbank shifts south after storms, closing a channel that once reached the estuary. [c5] 2555473: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. [c6] 1962156 2501616 4849208 7338048 7063410 2039806 3417675 355205 5996550"
      },
      {
        "ref": "d",
        "text": "[d1] The anchors hold markers site-78095368-03. [d2] 3699626: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [d3] 3973896: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. [d4] 1711823: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [d5] 7844546: The sandbank shifts south after storms, closing a channel that once reached the estuary. [d6] 4470876 8291969 3947272 7832351 8253424 5912729 5957450 3145463"
      },
      {
        "ref": "e",
        "text": "[e1] The anchors hold markers site-78095368-04. [e2] 7781917: Buoys remain useful after sunset because reflective panels catch a flashlight beam. [e3] 5640838: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [e4] 4637536: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. [e5] 8148932: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [e6] 3787217 9614770 90079 2372912 8954547 3346618 4690005 9482986 5345276 1247631 6568187 737290 2976354"
      },
      {
        "ref": "f",
        "text": "[f1] The anchors hold markers site-78095368-05. [f2] 6470358: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [f3] 383769: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [f4] 2369: Buoys remain useful after sunset because reflective panels catch a flashlight beam. [f5] 8546833: Buoys remain useful after sunset because reflective panels catch a flashlight beam. [f6] 6813374 4379852 3791037 1775053 9545020 661773 8966133 4524456 8964369 5083434 7486942 3193091 4513089 7634760 2345465 3848189"
      },
      {
        "ref": "g",
        "text": "[g1] The anchors hold markers site-78095368-06. [g2] 2539837: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [g3] 3440866: Buoys remain useful after sunset because reflective panels catch a flashlight beam. [g4] 2989172: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. [g5] 4174959: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. [g6] 4695016 4793606 4487308 2188772 9545082 5351854 5085686 9094817 5707092"
      },
      {
        "ref": "h",
        "text": "[h1] The anchors hold markers site-78095368-07. [h2] 3251407: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [h3] 1111829: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. [h4] 2926993: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [h5] 5213562: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [h6] 3660801 4255539 5066446 6877114 1638848 3078320 9638431"
      },
      {
        "ref": "i",
        "text": "[i1] The anchors hold markers site-78095368-08. [i2] 9173166: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [i3] 7927326: Buoys remain useful after sunset because reflective panels catch a flashlight beam. [i4] 2352466: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. [i5] 6263396: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. [i6] 4419453 3610337 3569252 8708743 7981084 3577702 253106 2848281 2890415"
      }
    ],
    "passage_version": "3959e05a08d8df457d7af26e5d7f8d8d767a0be4092a82f09cfd1ad5dd720365",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 78,
        "text": "The anchors hold markers site-78095368-00, site-78095368-01, site-78095368-09."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 79,
        "end": 179,
        "text": "8716154: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 180,
        "end": 280,
        "text": "6709781: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 281,
        "end": 379,
        "text": "4400234: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 380,
        "end": 480,
        "text": "4171844: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "a6",
        "paragraph": "a",
        "start": 481,
        "end": 536,
        "text": "8503505 8082652 6126192 6397646 2883947 1377245 6493310"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-78095368-02."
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
        "end": 208,
        "text": "8376390: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 209,
        "end": 302,
        "text": "7622988: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 303,
        "end": 403,
        "text": "9476919: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 404,
        "end": 499,
        "text": "7732904 5846651 5621455 2223957 4176448 8563110 1180101 3688227 3210970 3369799 6574627 4171017"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-78095368-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 43,
        "end": 140,
        "text": "7899470: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 141,
        "end": 238,
        "text": "3396712: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 239,
        "end": 336,
        "text": "4879454: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 337,
        "end": 435,
        "text": "2555473: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 436,
        "end": 506,
        "text": "1962156 2501616 4849208 7338048 7063410 2039806 3417675 355205 5996550"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-78095368-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 43,
        "end": 136,
        "text": "3699626: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 137,
        "end": 235,
        "text": "3973896: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 236,
        "end": 330,
        "text": "1711823: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 331,
        "end": 428,
        "text": "7844546: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "d6",
        "paragraph": "d",
        "start": 429,
        "end": 492,
        "text": "4470876 8291969 3947272 7832351 8253424 5912729 5957450 3145463"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-78095368-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 43,
        "end": 135,
        "text": "7781917: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 136,
        "end": 229,
        "text": "5640838: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 230,
        "end": 330,
        "text": "4637536: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 331,
        "end": 431,
        "text": "8148932: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "e6",
        "paragraph": "e",
        "start": 432,
        "end": 532,
        "text": "3787217 9614770 90079 2372912 8954547 3346618 4690005 9482986 5345276 1247631 6568187 737290 2976354"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-78095368-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 43,
        "end": 143,
        "text": "6470358: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 144,
        "end": 236,
        "text": "383769: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 237,
        "end": 326,
        "text": "2369: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 327,
        "end": 419,
        "text": "8546833: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "f6",
        "paragraph": "f",
        "start": 420,
        "end": 546,
        "text": "6813374 4379852 3791037 1775053 9545020 661773 8966133 4524456 8964369 5083434 7486942 3193091 4513089 7634760 2345465 3848189"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-78095368-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 43,
        "end": 137,
        "text": "2539837: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 138,
        "end": 230,
        "text": "3440866: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 231,
        "end": 331,
        "text": "2989172: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 332,
        "end": 432,
        "text": "4174959: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "start": 433,
        "end": 504,
        "text": "4695016 4793606 4487308 2188772 9545082 5351854 5085686 9094817 5707092"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-78095368-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 43,
        "end": 136,
        "text": "3251407: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 137,
        "end": 237,
        "text": "1111829: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 238,
        "end": 332,
        "text": "2926993: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 333,
        "end": 427,
        "text": "5213562: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "start": 428,
        "end": 483,
        "text": "3660801 4255539 5066446 6877114 1638848 3078320 9638431"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 42,
        "text": "The anchors hold markers site-78095368-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 43,
        "end": 137,
        "text": "9173166: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 138,
        "end": 230,
        "text": "7927326: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 231,
        "end": 329,
        "text": "2352466: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 330,
        "end": 430,
        "text": "6263396: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "start": 431,
        "end": 501,
        "text": "4419453 3610337 3569252 8708743 7981084 3577702 253106 2848281 2890415"
      }
    ]
  }
}
```

### 2026-12-28 19:56:10 +0330 · refine · decoded-response

[Event 47](events/000047-20261228-195610+0330-refine-decoded-response.json)

```
{
  "questions": {
    "q-a-4": {
      "slot": "q-a-4",
      "prompt": "What site-78095368 detail appears at number 4?",
      "justification": "Fixture",
      "family": "MULTIPLE_CHOICE",
      "options": [
        {
          "ref": "a",
          "text": "Option a"
        },
        {
          "ref": "b",
          "text": "A new plausible alternative."
        },
        {
          "ref": "c",
          "text": "An unauthorized option change."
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
            "text": "site-78095368-03"
          },
          {
            "paragraph": "f",
            "text": "The anchors hold markers site-78095368-05"
          }
        ],
        "sentence_ids": []
      }
    }
  }
}
```

### 2026-12-28 19:56:10 +0330 · refine · validated-response

[Event 48](events/000048-20261228-195610+0330-refine-validated-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "site-78095368",
      "paragraphs": [
        {
          "ref": "a",
          "text": "The anchors hold markers site-78095368-00, site-78095368-01, site-78095368-09. 8716154: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 6709781: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4400234: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 4171844: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 8503505 8082652 6126192 6397646 2883947 1377245 6493310"
        },
        {
          "ref": "b",
          "text": "The anchors hold markers site-78095368-02. They are sunk. The ropes and the sails are dry, and the oars are ready. 8376390: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 7622988: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 9476919: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 7732904 5846651 5621455 2223957 4176448 8563110 1180101 3688227 3210970 3369799 6574627 4171017"
        },
        {
          "ref": "c",
          "text": "The anchors hold markers site-78095368-02. 7899470: The sandbank shifts south after storms, closing a channel that once reached the estuary. 3396712: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4879454: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2555473: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1962156 2501616 4849208 7338048 7063410 2039806 3417675 355205 5996550"
        },
        {
          "ref": "d",
          "text": "The anchors hold markers site-78095368-03. 3699626: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3973896: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1711823: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7844546: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4470876 8291969 3947272 7832351 8253424 5912729 5957450 3145463"
        },
        {
          "ref": "e",
          "text": "The anchors hold markers site-78095368-04. 7781917: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 5640838: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 4637536: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 8148932: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 3787217 9614770 90079 2372912 8954547 3346618 4690005 9482986 5345276 1247631 6568187 737290 2976354"
        },
        {
          "ref": "f",
          "text": "The anchors hold markers site-78095368-05. 6470358: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 383769: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 2369: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 8546833: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 6813374 4379852 3791037 1775053 9545020 661773 8966133 4524456 8964369 5083434 7486942 3193091 4513089 7634760 2345465 3848189"
        },
        {
          "ref": "g",
          "text": "The anchors hold markers site-78095368-06. 2539837: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 3440866: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 2989172: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 4174959: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 4695016 4793606 4487308 2188772 9545082 5351854 5085686 9094817 5707092"
        },
        {
          "ref": "h",
          "text": "The anchors hold markers site-78095368-07. 3251407: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 1111829: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 2926993: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 5213562: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 3660801 4255539 5066446 6877114 1638848 3078320 9638431"
        },
        {
          "ref": "i",
          "text": "The anchors hold markers site-78095368-08. 9173166: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7927326: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 2352466: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 6263396: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4419453 3610337 3569252 8708743 7981084 3577702 253106 2848281 2890415"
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
      "prompt": "What site-78095368 detail appears at number 1?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-78095368-00"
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
            "text": "site-78095368-00"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-2",
      "prompt": "What site-78095368 detail appears at number 2?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-78095368-01"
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
            "text": "site-78095368-01"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-3",
      "prompt": "What site-78095368 detail appears at number 3?",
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
      "prompt": "What site-78095368 detail appears at number 4?",
      "justification": "Fixture",
      "family": "MULTIPLE_CHOICE",
      "options": [
        {
          "ref": "a",
          "text": "Option a"
        },
        {
          "ref": "b",
          "text": "A new plausible alternative."
        },
        {
          "ref": "c",
          "text": "An unauthorized option change."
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
            "text": "site-78095368-03"
          },
          {
            "paragraph": "f",
            "text": "The anchors hold markers site-78095368-05"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-5",
      "prompt": "What site-78095368 detail appears at number 5?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-d",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "e",
            "text": "site-78095368-04"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-6",
      "prompt": "What site-78095368 detail appears at number 6?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-d",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "site-78095368-05"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-7",
      "prompt": "What site-78095368 detail appears at number 7?",
      "justification": "Fixture",
      "family": "MATCHING_FEATURES",
      "group": "g-e",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-78095368-06"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-8",
      "prompt": "What site-78095368 detail appears at number 8?",
      "justification": "Fixture",
      "family": "MATCHING_FEATURES",
      "group": "g-e",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-78095368-07"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-9",
      "prompt": "What site-78095368 detail appears at number 9?",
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
            "text": "site-78095368-08"
          },
          {
            "paragraph": "b",
            "text": "The anchors hold markers site-78095368-02"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-10",
      "prompt": "What site-78095368 detail appears at number 10?",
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
            "text": "site-78095368-09"
          }
        ],
        "sentence_ids": []
      }
    }
  ],
  "rationale": "Offline fixture"
}
```

### 2026-12-28 19:56:10 +0330 · refine · unresolved-failure

[Event 51](events/000051-20261228-195610+0330-refine-unresolved-failure.json)

```
[
  {
    "stage": "review",
    "code": "review_ambiguity",
    "entity": "q-a-4",
    "path": [
      "questions",
      "q-a-4",
      "options",
      "b"
    ],
    "observed": {
      "reason": "Option b is a second answer to the existing stem.",
      "affected_ids": [
        "unit-9c4d411074d1db5a6f7d369a2f6645fb"
      ],
      "affected_slots": [
        "q-a-4"
      ],
      "evidence_identifiers": [],
      "relationship": null
    },
    "category": "educational",
    "severity": "blocking",
    "expected": "Revise the question so only one answer is defensible.",
    "required_correction": "Revise the question so only one answer is defensible.",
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
      "question_prompt": "What site-78095368 detail appears at number 4?",
      "paragraphs": [
        {
          "ref": "d",
          "text": "The anchors hold markers site-78095368-03. 3699626: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3973896: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1711823: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7844546: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4470876 8291969 3947272 7832351 8253424 5912729 5957450 3145463"
        },
        {
          "ref": "f",
          "text": "The anchors hold markers site-78095368-05. 6470358: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 383769: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 2369: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 8546833: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 6813374 4379852 3791037 1775053 9545020 661773 8966133 4524456 8964369 5083434 7486942 3193091 4513089 7634760 2345465 3848189"
        }
      ],
      "sentence_ids": [
        "d1",
        "d2",
        "d3",
        "d4",
        "d5",
        "d6",
        "f1",
        "f2",
        "f3",
        "f4",
        "f5",
        "f6"
      ],
      "full_passage_in_packet": true
    },
    "recoverability": "refine_question",
    "question_id": "unit-9c4d411074d1db5a6f7d369a2f6645fb",
    "slot_id": "q-a-4",
    "family": "MULTIPLE_CHOICE",
    "competency": "R01",
    "difficulty": "B1",
    "defective_field": [
      "options",
      "b"
    ],
    "reviewer_explanation": "Option b is a second answer to the existing stem.",
    "supporting_evidence": {
      "author": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "d",
            "text": "site-78095368-03"
          },
          {
            "paragraph": "f",
            "text": "The anchors hold markers site-78095368-05"
          }
        ],
        "sentence_ids": []
      },
      "independent": []
    },
    "repair_action": "replace_distractor",
    "editable_fields": [
      [
        "options",
        "b"
      ]
    ],
    "repair_scope": [
      "q-a-4"
    ]
  },
  {
    "stage": "review",
    "code": "review_distractors",
    "entity": "q-a-4",
    "path": [
      "questions",
      "q-a-4",
      "options",
      "b"
    ],
    "observed": {
      "reason": "One option is defensible.",
      "affected_ids": [
        "unit-9c4d411074d1db5a6f7d369a2f6645fb"
      ],
      "affected_slots": [
        "q-a-4"
      ],
      "evidence_identifiers": [],
      "relationship": null
    },
    "category": "educational",
    "severity": "major",
    "expected": "Replace weak alternatives with plausible but unsupported readings.",
    "required_correction": "Replace weak alternatives with plausible but unsupported readings.",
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
      "question_prompt": "What site-78095368 detail appears at number 4?",
      "paragraphs": [
        {
          "ref": "d",
          "text": "The anchors hold markers site-78095368-03. 3699626: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3973896: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1711823: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7844546: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4470876 8291969 3947272 7832351 8253424 5912729 5957450 3145463"
        },
        {
          "ref": "f",
          "text": "The anchors hold markers site-78095368-05. 6470358: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 383769: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 2369: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 8546833: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 6813374 4379852 3791037 1775053 9545020 661773 8966133 4524456 8964369 5083434 7486942 3193091 4513089 7634760 2345465 3848189"
        }
      ],
      "sentence_ids": [
        "d1",
        "d2",
        "d3",
        "d4",
        "d5",
        "d6",
        "f1",
        "f2",
        "f3",
        "f4",
        "f5",
        "f6"
      ],
      "full_passage_in_packet": true
    },
    "recoverability": "refine_question",
    "question_id": "unit-9c4d411074d1db5a6f7d369a2f6645fb",
    "slot_id": "q-a-4",
    "family": "MULTIPLE_CHOICE",
    "competency": "R01",
    "difficulty": "B1",
    "defective_field": [
      "options",
      "b"
    ],
    "reviewer_explanation": "One option is defensible.",
    "supporting_evidence": {
      "author": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "d",
            "text": "site-78095368-03"
          },
          {
            "paragraph": "f",
            "text": "The anchors hold markers site-78095368-05"
          }
        ],
        "sentence_ids": []
      },
      "independent": []
    },
    "repair_action": "replace_distractor",
    "editable_fields": [
      [
        "options",
        "b"
      ]
    ],
    "repair_scope": [
      "q-a-4"
    ]
  }
]
```

## Final result

```
{
  "status": "rejected",
  "completed": "2026-12-28 19:56:10 +0330",
  "last_completed_stage": "refine",
  "final_rejection_reason": "refinement_scope",
  "retry_number": 0,
  "recovery_count": 0,
  "inference_operations_started": 7,
  "reason": "refinement_scope",
  "chain_operations": 7,
  "elapsed_ms": 2004,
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
    "refinement": "failed"
  },
  "reported_cost": "Not available"
}
```
