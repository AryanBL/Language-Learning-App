# Reading attempt

## Attempt overview

Created 2026-12-28 19:56:11 +0330 (Asia/Tehran). Noted status: rejected.

```
{
  "logging_schema_version": 1,
  "attempt_id": "559281f4-06e3-459f-82ce-220f76c02b16",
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

### 2026-12-28 19:56:11 +0330 · configuration · allocation-resolved

[Event 2](events/000002-20261228-195611+0330-configuration-allocation-resolved.json)

```
{
  "module_id": "0647e3a4-048b-41e4-8b70-8ae9efbfaa70",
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
    "deadline_at": "2026-12-28T16:41:11.667250+00:00"
  }
}
```

### 2026-12-28 19:56:12 +0330 · configuration · allocation-resolved

[Event 35](events/000035-20261228-195612+0330-configuration-allocation-resolved.json)

```
{
  "module_id": "18eea34e-9990-4009-8a63-bc524b40763f",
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
    "deadline_at": "2026-12-28T16:41:11.667250+00:00"
  }
}
```

### 2026-12-28 19:56:13 +0330 · configuration · allocation-resolved

[Event 55](events/000055-20261228-195613+0330-configuration-allocation-resolved.json)

```
{
  "module_id": "946cf051-c460-49d1-908a-0fb98f6a86a6",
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
    "deadline_at": "2026-12-28T16:41:11.667250+00:00"
  }
}
```

## Passage generation

### 2026-12-28 19:56:11 +0330 · passage · operation-started

[Event 4](events/000004-20261228-195611+0330-passage-operation-started.json)

```
{
  "module_id": "0647e3a4-048b-41e4-8b70-8ae9efbfaa70",
  "operation": "generate",
  "request": {
    "_candidate_id": "0647e3a4-048b-41e4-8b70-8ae9efbfaa70",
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

### 2026-12-28 19:56:11 +0330 · passage · decoded-response

[Event 5](events/000005-20261228-195611+0330-passage-decoded-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "site-9005324",
      "paragraphs": [
        {
          "ref": "a",
          "text": "The anchors hold markers site-9005324-00, site-9005324-01, site-9005324-09. 557213: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4582713: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2511646: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 797876: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4448679 7282165 7793866 7581720 9247265 7445805"
        },
        {
          "ref": "b",
          "text": "The anchors hold markers site-9005324-02. They are sunk. The ropes and the sails are dry, and the oars are ready. 8542871: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 9500070: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3042016: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 7665785 3812425 6720757 9629415 3599035 3840624 2236185 6591009 9919030 5280054 71604 5277749 6840657 2945802"
        },
        {
          "ref": "c",
          "text": "The anchors hold markers site-9005324-02. 3447435: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 9266140: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3701833: The sandbank shifts south after storms, closing a channel that once reached the estuary. 1606148: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 2592073 6557317 169708 7175775 1122556 3886040 2050662 5472918 8925170 5426207 5683672"
        },
        {
          "ref": "d",
          "text": "The anchors hold markers site-9005324-03. 7265559: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 8837724: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 4216459: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 4168636: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 9956257 2096918 1758174 3778636 8993691 2692771 8469914 9043720 2684521 6148130 8536526 2733887 6711454"
        },
        {
          "ref": "e",
          "text": "The anchors hold markers site-9005324-04. 2094423: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 3212562: The sandbank shifts south after storms, closing a channel that once reached the estuary. 6789057: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 1246634: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 8215322 7220161 13175 7582573 931523 5386248 821232 9122674 8485605 1435797 613816 4297123 9951552"
        },
        {
          "ref": "f",
          "text": "The anchors hold markers site-9005324-05. 6798120: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1628977: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3059588: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 8498254: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4223194 5680072 3072794 6332179 9415343 565570 1292949 1765140"
        },
        {
          "ref": "g",
          "text": "The anchors hold markers site-9005324-06. 2976528: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 5840763: The sandbank shifts south after storms, closing a channel that once reached the estuary. 1421727: The sandbank shifts south after storms, closing a channel that once reached the estuary. 8684880: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 925287 2567293 726091 6968689 6036900 5447877 4014384 926338 6876737 5781036 9001882 9597952"
        },
        {
          "ref": "h",
          "text": "The anchors hold markers site-9005324-07. 1362518: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 626915: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7093640: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 6954601: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 3423838 9367166 8128467 3068614 1347767 865628"
        },
        {
          "ref": "i",
          "text": "The anchors hold markers site-9005324-08. 6178650: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 5795299: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 8223407: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 1640353: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 635767 4191814 5917349 7174091 7869424 9688939 5488273 992412 9616085 3319496 1119199 5293317"
        }
      ]
    }
  ]
}
```

### 2026-12-28 19:56:11 +0330 · passage · validated-response

[Event 6](events/000006-20261228-195611+0330-passage-validated-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "site-9005324",
      "paragraphs": [
        {
          "ref": "a",
          "text": "The anchors hold markers site-9005324-00, site-9005324-01, site-9005324-09. 557213: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4582713: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2511646: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 797876: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4448679 7282165 7793866 7581720 9247265 7445805"
        },
        {
          "ref": "b",
          "text": "The anchors hold markers site-9005324-02. They are sunk. The ropes and the sails are dry, and the oars are ready. 8542871: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 9500070: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3042016: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 7665785 3812425 6720757 9629415 3599035 3840624 2236185 6591009 9919030 5280054 71604 5277749 6840657 2945802"
        },
        {
          "ref": "c",
          "text": "The anchors hold markers site-9005324-02. 3447435: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 9266140: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3701833: The sandbank shifts south after storms, closing a channel that once reached the estuary. 1606148: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 2592073 6557317 169708 7175775 1122556 3886040 2050662 5472918 8925170 5426207 5683672"
        },
        {
          "ref": "d",
          "text": "The anchors hold markers site-9005324-03. 7265559: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 8837724: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 4216459: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 4168636: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 9956257 2096918 1758174 3778636 8993691 2692771 8469914 9043720 2684521 6148130 8536526 2733887 6711454"
        },
        {
          "ref": "e",
          "text": "The anchors hold markers site-9005324-04. 2094423: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 3212562: The sandbank shifts south after storms, closing a channel that once reached the estuary. 6789057: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 1246634: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 8215322 7220161 13175 7582573 931523 5386248 821232 9122674 8485605 1435797 613816 4297123 9951552"
        },
        {
          "ref": "f",
          "text": "The anchors hold markers site-9005324-05. 6798120: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1628977: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3059588: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 8498254: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4223194 5680072 3072794 6332179 9415343 565570 1292949 1765140"
        },
        {
          "ref": "g",
          "text": "The anchors hold markers site-9005324-06. 2976528: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 5840763: The sandbank shifts south after storms, closing a channel that once reached the estuary. 1421727: The sandbank shifts south after storms, closing a channel that once reached the estuary. 8684880: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 925287 2567293 726091 6968689 6036900 5447877 4014384 926338 6876737 5781036 9001882 9597952"
        },
        {
          "ref": "h",
          "text": "The anchors hold markers site-9005324-07. 1362518: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 626915: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7093640: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 6954601: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 3423838 9367166 8128467 3068614 1347767 865628"
        },
        {
          "ref": "i",
          "text": "The anchors hold markers site-9005324-08. 6178650: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 5795299: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 8223407: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 1640353: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 635767 4191814 5917349 7174091 7869424 9688939 5488273 992412 9616085 3319496 1119199 5293317"
        }
      ]
    }
  ]
}
```

### 2026-12-28 19:56:11 +0330 · passage · passage-validation

[Event 8](events/000008-20261228-195611+0330-passage-passage-validation.json)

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

### 2026-12-28 19:56:12 +0330 · passage · passage-frozen

[Event 18](events/000018-20261228-195612+0330-passage-passage-frozen.json)

```
[
  {
    "slot": "passage-a",
    "title": "site-9005324",
    "paragraphs": [
      {
        "ref": "a",
        "text": "The anchors hold markers site-9005324-00, site-9005324-01, site-9005324-09. 557213: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4582713: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2511646: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 797876: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4448679 7282165 7793866 7581720 9247265 7445805"
      },
      {
        "ref": "b",
        "text": "The anchors hold markers site-9005324-02. They are sunk. The ropes and the sails are dry, and the oars are ready. 8542871: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 9500070: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3042016: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 7665785 3812425 6720757 9629415 3599035 3840624 2236185 6591009 9919030 5280054 71604 5277749 6840657 2945802"
      },
      {
        "ref": "c",
        "text": "The anchors hold markers site-9005324-02. 3447435: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 9266140: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3701833: The sandbank shifts south after storms, closing a channel that once reached the estuary. 1606148: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 2592073 6557317 169708 7175775 1122556 3886040 2050662 5472918 8925170 5426207 5683672"
      },
      {
        "ref": "d",
        "text": "The anchors hold markers site-9005324-03. 7265559: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 8837724: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 4216459: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 4168636: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 9956257 2096918 1758174 3778636 8993691 2692771 8469914 9043720 2684521 6148130 8536526 2733887 6711454"
      },
      {
        "ref": "e",
        "text": "The anchors hold markers site-9005324-04. 2094423: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 3212562: The sandbank shifts south after storms, closing a channel that once reached the estuary. 6789057: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 1246634: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 8215322 7220161 13175 7582573 931523 5386248 821232 9122674 8485605 1435797 613816 4297123 9951552"
      },
      {
        "ref": "f",
        "text": "The anchors hold markers site-9005324-05. 6798120: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1628977: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3059588: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 8498254: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4223194 5680072 3072794 6332179 9415343 565570 1292949 1765140"
      },
      {
        "ref": "g",
        "text": "The anchors hold markers site-9005324-06. 2976528: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 5840763: The sandbank shifts south after storms, closing a channel that once reached the estuary. 1421727: The sandbank shifts south after storms, closing a channel that once reached the estuary. 8684880: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 925287 2567293 726091 6968689 6036900 5447877 4014384 926338 6876737 5781036 9001882 9597952"
      },
      {
        "ref": "h",
        "text": "The anchors hold markers site-9005324-07. 1362518: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 626915: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7093640: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 6954601: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 3423838 9367166 8128467 3068614 1347767 865628"
      },
      {
        "ref": "i",
        "text": "The anchors hold markers site-9005324-08. 6178650: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 5795299: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 8223407: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 1640353: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 635767 4191814 5917349 7174091 7869424 9688939 5488273 992412 9616085 3319496 1119199 5293317"
      }
    ]
  }
]
```

## Question generation

### 2026-12-28 19:56:11 +0330 · question_feasibility · operation-started

[Event 9](events/000009-20261228-195611+0330-question_feasibility-operation-started.json)

```
{
  "module_id": "0647e3a4-048b-41e4-8b70-8ae9efbfaa70",
  "operation": "generate",
  "request": {
    "_candidate_id": "0647e3a4-048b-41e4-8b70-8ae9efbfaa70",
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
        "title": "site-9005324",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The anchors hold markers site-9005324-00, site-9005324-01, site-9005324-09. 557213: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4582713: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2511646: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 797876: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4448679 7282165 7793866 7581720 9247265 7445805"
          },
          {
            "ref": "b",
            "text": "The anchors hold markers site-9005324-02. They are sunk. The ropes and the sails are dry, and the oars are ready. 8542871: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 9500070: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3042016: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 7665785 3812425 6720757 9629415 3599035 3840624 2236185 6591009 9919030 5280054 71604 5277749 6840657 2945802"
          },
          {
            "ref": "c",
            "text": "The anchors hold markers site-9005324-02. 3447435: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 9266140: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3701833: The sandbank shifts south after storms, closing a channel that once reached the estuary. 1606148: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 2592073 6557317 169708 7175775 1122556 3886040 2050662 5472918 8925170 5426207 5683672"
          },
          {
            "ref": "d",
            "text": "The anchors hold markers site-9005324-03. 7265559: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 8837724: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 4216459: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 4168636: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 9956257 2096918 1758174 3778636 8993691 2692771 8469914 9043720 2684521 6148130 8536526 2733887 6711454"
          },
          {
            "ref": "e",
            "text": "The anchors hold markers site-9005324-04. 2094423: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 3212562: The sandbank shifts south after storms, closing a channel that once reached the estuary. 6789057: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 1246634: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 8215322 7220161 13175 7582573 931523 5386248 821232 9122674 8485605 1435797 613816 4297123 9951552"
          },
          {
            "ref": "f",
            "text": "The anchors hold markers site-9005324-05. 6798120: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1628977: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3059588: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 8498254: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4223194 5680072 3072794 6332179 9415343 565570 1292949 1765140"
          },
          {
            "ref": "g",
            "text": "The anchors hold markers site-9005324-06. 2976528: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 5840763: The sandbank shifts south after storms, closing a channel that once reached the estuary. 1421727: The sandbank shifts south after storms, closing a channel that once reached the estuary. 8684880: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 925287 2567293 726091 6968689 6036900 5447877 4014384 926338 6876737 5781036 9001882 9597952"
          },
          {
            "ref": "h",
            "text": "The anchors hold markers site-9005324-07. 1362518: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 626915: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7093640: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 6954601: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 3423838 9367166 8128467 3068614 1347767 865628"
          },
          {
            "ref": "i",
            "text": "The anchors hold markers site-9005324-08. 6178650: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 5795299: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 8223407: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 1640353: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 635767 4191814 5917349 7174091 7869424 9688939 5488273 992412 9616085 3319496 1119199 5293317"
          }
        ]
      }
    ],
    "passage_version": "beebaaffabb0cf5352d7e5a3a20168a0906ce05125e7aa38edb732097e83e49c",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 75,
        "text": "The anchors hold markers site-9005324-00, site-9005324-01, site-9005324-09."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 76,
        "end": 172,
        "text": "557213: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 173,
        "end": 270,
        "text": "4582713: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 271,
        "end": 365,
        "text": "2511646: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 366,
        "end": 465,
        "text": "797876: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "a6",
        "paragraph": "a",
        "start": 466,
        "end": 513,
        "text": "4448679 7282165 7793866 7581720 9247265 7445805"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 41,
        "text": "The anchors hold markers site-9005324-02."
      },
      {
        "id": "b2",
        "paragraph": "b",
        "start": 42,
        "end": 56,
        "text": "They are sunk."
      },
      {
        "id": "b3",
        "paragraph": "b",
        "start": 57,
        "end": 113,
        "text": "The ropes and the sails are dry, and the oars are ready."
      },
      {
        "id": "b4",
        "paragraph": "b",
        "start": 114,
        "end": 206,
        "text": "8542871: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 207,
        "end": 300,
        "text": "9500070: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 301,
        "end": 393,
        "text": "3042016: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 394,
        "end": 503,
        "text": "7665785 3812425 6720757 9629415 3599035 3840624 2236185 6591009 9919030 5280054 71604 5277749 6840657 2945802"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 41,
        "text": "The anchors hold markers site-9005324-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 42,
        "end": 142,
        "text": "3447435: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 143,
        "end": 236,
        "text": "9266140: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 237,
        "end": 334,
        "text": "3701833: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 335,
        "end": 427,
        "text": "1606148: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 428,
        "end": 514,
        "text": "2592073 6557317 169708 7175775 1122556 3886040 2050662 5472918 8925170 5426207 5683672"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 41,
        "text": "The anchors hold markers site-9005324-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 42,
        "end": 142,
        "text": "7265559: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 143,
        "end": 243,
        "text": "8837724: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 244,
        "end": 337,
        "text": "4216459: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 338,
        "end": 432,
        "text": "4168636: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "d6",
        "paragraph": "d",
        "start": 433,
        "end": 536,
        "text": "9956257 2096918 1758174 3778636 8993691 2692771 8469914 9043720 2684521 6148130 8536526 2733887 6711454"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 41,
        "text": "The anchors hold markers site-9005324-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 42,
        "end": 142,
        "text": "2094423: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 143,
        "end": 240,
        "text": "3212562: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 241,
        "end": 333,
        "text": "6789057: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 334,
        "end": 434,
        "text": "1246634: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "e6",
        "paragraph": "e",
        "start": 435,
        "end": 533,
        "text": "8215322 7220161 13175 7582573 931523 5386248 821232 9122674 8485605 1435797 613816 4297123 9951552"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 41,
        "text": "The anchors hold markers site-9005324-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 42,
        "end": 140,
        "text": "6798120: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 141,
        "end": 234,
        "text": "1628977: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 235,
        "end": 333,
        "text": "3059588: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 334,
        "end": 431,
        "text": "8498254: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "f6",
        "paragraph": "f",
        "start": 432,
        "end": 494,
        "text": "4223194 5680072 3072794 6332179 9415343 565570 1292949 1765140"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 41,
        "text": "The anchors hold markers site-9005324-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 42,
        "end": 142,
        "text": "2976528: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 143,
        "end": 240,
        "text": "5840763: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 241,
        "end": 338,
        "text": "1421727: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 339,
        "end": 432,
        "text": "8684880: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "start": 433,
        "end": 525,
        "text": "925287 2567293 726091 6968689 6036900 5447877 4014384 926338 6876737 5781036 9001882 9597952"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 41,
        "text": "The anchors hold markers site-9005324-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 42,
        "end": 142,
        "text": "1362518: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 143,
        "end": 236,
        "text": "626915: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 237,
        "end": 337,
        "text": "7093640: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 338,
        "end": 432,
        "text": "6954601: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "start": 433,
        "end": 479,
        "text": "3423838 9367166 8128467 3068614 1347767 865628"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 41,
        "text": "The anchors hold markers site-9005324-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 42,
        "end": 136,
        "text": "6178650: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 137,
        "end": 237,
        "text": "5795299: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 238,
        "end": 338,
        "text": "8223407: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 339,
        "end": 439,
        "text": "1640353: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "start": 440,
        "end": 533,
        "text": "635767 4191814 5917349 7174091 7869424 9688939 5488273 992412 9616085 3319496 1119199 5293317"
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

### 2026-12-28 19:56:11 +0330 · question_feasibility · decoded-response

[Event 10](events/000010-20261228-195611+0330-question_feasibility-decoded-response.json)

```
{
  "passage_version": "beebaaffabb0cf5352d7e5a3a20168a0906ce05125e7aa38edb732097e83e49c",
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

### 2026-12-28 19:56:11 +0330 · question_feasibility · validated-response

[Event 11](events/000011-20261228-195611+0330-question_feasibility-validated-response.json)

```
{
  "passage_version": "beebaaffabb0cf5352d7e5a3a20168a0906ce05125e7aa38edb732097e83e49c",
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

### 2026-12-28 19:56:11 +0330 · reference_review · operation-started

[Event 13](events/000013-20261228-195611+0330-reference_review-operation-started.json)

```
{
  "module_id": "0647e3a4-048b-41e4-8b70-8ae9efbfaa70",
  "operation": "generate",
  "request": {
    "_candidate_id": "0647e3a4-048b-41e4-8b70-8ae9efbfaa70",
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
        "title": "site-9005324",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The anchors hold markers site-9005324-00, site-9005324-01, site-9005324-09. 557213: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4582713: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2511646: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 797876: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4448679 7282165 7793866 7581720 9247265 7445805"
          },
          {
            "ref": "b",
            "text": "The anchors hold markers site-9005324-02. They are sunk. The ropes and the sails are dry, and the oars are ready. 8542871: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 9500070: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3042016: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 7665785 3812425 6720757 9629415 3599035 3840624 2236185 6591009 9919030 5280054 71604 5277749 6840657 2945802"
          },
          {
            "ref": "c",
            "text": "The anchors hold markers site-9005324-02. 3447435: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 9266140: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3701833: The sandbank shifts south after storms, closing a channel that once reached the estuary. 1606148: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 2592073 6557317 169708 7175775 1122556 3886040 2050662 5472918 8925170 5426207 5683672"
          },
          {
            "ref": "d",
            "text": "The anchors hold markers site-9005324-03. 7265559: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 8837724: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 4216459: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 4168636: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 9956257 2096918 1758174 3778636 8993691 2692771 8469914 9043720 2684521 6148130 8536526 2733887 6711454"
          },
          {
            "ref": "e",
            "text": "The anchors hold markers site-9005324-04. 2094423: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 3212562: The sandbank shifts south after storms, closing a channel that once reached the estuary. 6789057: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 1246634: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 8215322 7220161 13175 7582573 931523 5386248 821232 9122674 8485605 1435797 613816 4297123 9951552"
          },
          {
            "ref": "f",
            "text": "The anchors hold markers site-9005324-05. 6798120: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1628977: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3059588: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 8498254: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4223194 5680072 3072794 6332179 9415343 565570 1292949 1765140"
          },
          {
            "ref": "g",
            "text": "The anchors hold markers site-9005324-06. 2976528: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 5840763: The sandbank shifts south after storms, closing a channel that once reached the estuary. 1421727: The sandbank shifts south after storms, closing a channel that once reached the estuary. 8684880: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 925287 2567293 726091 6968689 6036900 5447877 4014384 926338 6876737 5781036 9001882 9597952"
          },
          {
            "ref": "h",
            "text": "The anchors hold markers site-9005324-07. 1362518: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 626915: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7093640: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 6954601: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 3423838 9367166 8128467 3068614 1347767 865628"
          },
          {
            "ref": "i",
            "text": "The anchors hold markers site-9005324-08. 6178650: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 5795299: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 8223407: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 1640353: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 635767 4191814 5917349 7174091 7869424 9688939 5488273 992412 9616085 3319496 1119199 5293317"
          }
        ]
      }
    ],
    "passage_version": "beebaaffabb0cf5352d7e5a3a20168a0906ce05125e7aa38edb732097e83e49c",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 75,
        "text": "The anchors hold markers site-9005324-00, site-9005324-01, site-9005324-09."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 76,
        "end": 172,
        "text": "557213: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 173,
        "end": 270,
        "text": "4582713: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 271,
        "end": 365,
        "text": "2511646: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 366,
        "end": 465,
        "text": "797876: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "a6",
        "paragraph": "a",
        "start": 466,
        "end": 513,
        "text": "4448679 7282165 7793866 7581720 9247265 7445805"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 41,
        "text": "The anchors hold markers site-9005324-02."
      },
      {
        "id": "b2",
        "paragraph": "b",
        "start": 42,
        "end": 56,
        "text": "They are sunk."
      },
      {
        "id": "b3",
        "paragraph": "b",
        "start": 57,
        "end": 113,
        "text": "The ropes and the sails are dry, and the oars are ready."
      },
      {
        "id": "b4",
        "paragraph": "b",
        "start": 114,
        "end": 206,
        "text": "8542871: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 207,
        "end": 300,
        "text": "9500070: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 301,
        "end": 393,
        "text": "3042016: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 394,
        "end": 503,
        "text": "7665785 3812425 6720757 9629415 3599035 3840624 2236185 6591009 9919030 5280054 71604 5277749 6840657 2945802"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 41,
        "text": "The anchors hold markers site-9005324-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 42,
        "end": 142,
        "text": "3447435: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 143,
        "end": 236,
        "text": "9266140: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 237,
        "end": 334,
        "text": "3701833: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 335,
        "end": 427,
        "text": "1606148: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 428,
        "end": 514,
        "text": "2592073 6557317 169708 7175775 1122556 3886040 2050662 5472918 8925170 5426207 5683672"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 41,
        "text": "The anchors hold markers site-9005324-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 42,
        "end": 142,
        "text": "7265559: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 143,
        "end": 243,
        "text": "8837724: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 244,
        "end": 337,
        "text": "4216459: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 338,
        "end": 432,
        "text": "4168636: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "d6",
        "paragraph": "d",
        "start": 433,
        "end": 536,
        "text": "9956257 2096918 1758174 3778636 8993691 2692771 8469914 9043720 2684521 6148130 8536526 2733887 6711454"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 41,
        "text": "The anchors hold markers site-9005324-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 42,
        "end": 142,
        "text": "2094423: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 143,
        "end": 240,
        "text": "3212562: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 241,
        "end": 333,
        "text": "6789057: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 334,
        "end": 434,
        "text": "1246634: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "e6",
        "paragraph": "e",
        "start": 435,
        "end": 533,
        "text": "8215322 7220161 13175 7582573 931523 5386248 821232 9122674 8485605 1435797 613816 4297123 9951552"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 41,
        "text": "The anchors hold markers site-9005324-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 42,
        "end": 140,
        "text": "6798120: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 141,
        "end": 234,
        "text": "1628977: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 235,
        "end": 333,
        "text": "3059588: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 334,
        "end": 431,
        "text": "8498254: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "f6",
        "paragraph": "f",
        "start": 432,
        "end": 494,
        "text": "4223194 5680072 3072794 6332179 9415343 565570 1292949 1765140"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 41,
        "text": "The anchors hold markers site-9005324-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 42,
        "end": 142,
        "text": "2976528: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 143,
        "end": 240,
        "text": "5840763: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 241,
        "end": 338,
        "text": "1421727: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 339,
        "end": 432,
        "text": "8684880: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "start": 433,
        "end": 525,
        "text": "925287 2567293 726091 6968689 6036900 5447877 4014384 926338 6876737 5781036 9001882 9597952"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 41,
        "text": "The anchors hold markers site-9005324-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 42,
        "end": 142,
        "text": "1362518: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 143,
        "end": 236,
        "text": "626915: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 237,
        "end": 337,
        "text": "7093640: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 338,
        "end": 432,
        "text": "6954601: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "start": 433,
        "end": 479,
        "text": "3423838 9367166 8128467 3068614 1347767 865628"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 41,
        "text": "The anchors hold markers site-9005324-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 42,
        "end": 136,
        "text": "6178650: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 137,
        "end": 237,
        "text": "5795299: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 238,
        "end": 338,
        "text": "8223407: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 339,
        "end": 439,
        "text": "1640353: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "start": 440,
        "end": 533,
        "text": "635767 4191814 5917349 7174091 7869424 9688939 5488273 992412 9616085 3319496 1119199 5293317"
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

### 2026-12-28 19:56:11 +0330 · reference_review · decoded-response

[Event 14](events/000014-20261228-195611+0330-reference_review-decoded-response.json)

```
{
  "passage_version": "beebaaffabb0cf5352d7e5a3a20168a0906ce05125e7aa38edb732097e83e49c",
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

### 2026-12-28 19:56:11 +0330 · reference_review · validated-response

[Event 15](events/000015-20261228-195611+0330-reference_review-validated-response.json)

```
{
  "passage_version": "beebaaffabb0cf5352d7e5a3a20168a0906ce05125e7aa38edb732097e83e49c",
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

### 2026-12-28 19:56:12 +0330 · questions · preflight-verdict

[Event 17](events/000017-20261228-195612+0330-questions-preflight-verdict.json)

```
{
  "passage_version": "beebaaffabb0cf5352d7e5a3a20168a0906ce05125e7aa38edb732097e83e49c",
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

### 2026-12-28 19:56:12 +0330 · questions · operation-started

[Event 19](events/000019-20261228-195612+0330-questions-operation-started.json)

```
{
  "module_id": "0647e3a4-048b-41e4-8b70-8ae9efbfaa70",
  "operation": "generate",
  "request": {
    "_candidate_id": "0647e3a4-048b-41e4-8b70-8ae9efbfaa70",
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
        "title": "site-9005324",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The anchors hold markers site-9005324-00, site-9005324-01, site-9005324-09. 557213: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4582713: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2511646: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 797876: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4448679 7282165 7793866 7581720 9247265 7445805"
          },
          {
            "ref": "b",
            "text": "The anchors hold markers site-9005324-02. They are sunk. The ropes and the sails are dry, and the oars are ready. 8542871: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 9500070: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3042016: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 7665785 3812425 6720757 9629415 3599035 3840624 2236185 6591009 9919030 5280054 71604 5277749 6840657 2945802"
          },
          {
            "ref": "c",
            "text": "The anchors hold markers site-9005324-02. 3447435: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 9266140: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3701833: The sandbank shifts south after storms, closing a channel that once reached the estuary. 1606148: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 2592073 6557317 169708 7175775 1122556 3886040 2050662 5472918 8925170 5426207 5683672"
          },
          {
            "ref": "d",
            "text": "The anchors hold markers site-9005324-03. 7265559: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 8837724: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 4216459: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 4168636: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 9956257 2096918 1758174 3778636 8993691 2692771 8469914 9043720 2684521 6148130 8536526 2733887 6711454"
          },
          {
            "ref": "e",
            "text": "The anchors hold markers site-9005324-04. 2094423: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 3212562: The sandbank shifts south after storms, closing a channel that once reached the estuary. 6789057: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 1246634: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 8215322 7220161 13175 7582573 931523 5386248 821232 9122674 8485605 1435797 613816 4297123 9951552"
          },
          {
            "ref": "f",
            "text": "The anchors hold markers site-9005324-05. 6798120: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1628977: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3059588: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 8498254: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4223194 5680072 3072794 6332179 9415343 565570 1292949 1765140"
          },
          {
            "ref": "g",
            "text": "The anchors hold markers site-9005324-06. 2976528: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 5840763: The sandbank shifts south after storms, closing a channel that once reached the estuary. 1421727: The sandbank shifts south after storms, closing a channel that once reached the estuary. 8684880: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 925287 2567293 726091 6968689 6036900 5447877 4014384 926338 6876737 5781036 9001882 9597952"
          },
          {
            "ref": "h",
            "text": "The anchors hold markers site-9005324-07. 1362518: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 626915: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7093640: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 6954601: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 3423838 9367166 8128467 3068614 1347767 865628"
          },
          {
            "ref": "i",
            "text": "The anchors hold markers site-9005324-08. 6178650: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 5795299: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 8223407: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 1640353: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 635767 4191814 5917349 7174091 7869424 9688939 5488273 992412 9616085 3319496 1119199 5293317"
          }
        ]
      }
    ],
    "passage_version": "beebaaffabb0cf5352d7e5a3a20168a0906ce05125e7aa38edb732097e83e49c",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 75,
        "text": "The anchors hold markers site-9005324-00, site-9005324-01, site-9005324-09."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 76,
        "end": 172,
        "text": "557213: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 173,
        "end": 270,
        "text": "4582713: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 271,
        "end": 365,
        "text": "2511646: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 366,
        "end": 465,
        "text": "797876: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "a6",
        "paragraph": "a",
        "start": 466,
        "end": 513,
        "text": "4448679 7282165 7793866 7581720 9247265 7445805"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 41,
        "text": "The anchors hold markers site-9005324-02."
      },
      {
        "id": "b2",
        "paragraph": "b",
        "start": 42,
        "end": 56,
        "text": "They are sunk."
      },
      {
        "id": "b3",
        "paragraph": "b",
        "start": 57,
        "end": 113,
        "text": "The ropes and the sails are dry, and the oars are ready."
      },
      {
        "id": "b4",
        "paragraph": "b",
        "start": 114,
        "end": 206,
        "text": "8542871: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 207,
        "end": 300,
        "text": "9500070: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 301,
        "end": 393,
        "text": "3042016: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 394,
        "end": 503,
        "text": "7665785 3812425 6720757 9629415 3599035 3840624 2236185 6591009 9919030 5280054 71604 5277749 6840657 2945802"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 41,
        "text": "The anchors hold markers site-9005324-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 42,
        "end": 142,
        "text": "3447435: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 143,
        "end": 236,
        "text": "9266140: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 237,
        "end": 334,
        "text": "3701833: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 335,
        "end": 427,
        "text": "1606148: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 428,
        "end": 514,
        "text": "2592073 6557317 169708 7175775 1122556 3886040 2050662 5472918 8925170 5426207 5683672"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 41,
        "text": "The anchors hold markers site-9005324-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 42,
        "end": 142,
        "text": "7265559: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 143,
        "end": 243,
        "text": "8837724: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 244,
        "end": 337,
        "text": "4216459: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 338,
        "end": 432,
        "text": "4168636: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "d6",
        "paragraph": "d",
        "start": 433,
        "end": 536,
        "text": "9956257 2096918 1758174 3778636 8993691 2692771 8469914 9043720 2684521 6148130 8536526 2733887 6711454"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 41,
        "text": "The anchors hold markers site-9005324-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 42,
        "end": 142,
        "text": "2094423: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 143,
        "end": 240,
        "text": "3212562: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 241,
        "end": 333,
        "text": "6789057: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 334,
        "end": 434,
        "text": "1246634: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "e6",
        "paragraph": "e",
        "start": 435,
        "end": 533,
        "text": "8215322 7220161 13175 7582573 931523 5386248 821232 9122674 8485605 1435797 613816 4297123 9951552"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 41,
        "text": "The anchors hold markers site-9005324-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 42,
        "end": 140,
        "text": "6798120: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 141,
        "end": 234,
        "text": "1628977: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 235,
        "end": 333,
        "text": "3059588: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 334,
        "end": 431,
        "text": "8498254: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "f6",
        "paragraph": "f",
        "start": 432,
        "end": 494,
        "text": "4223194 5680072 3072794 6332179 9415343 565570 1292949 1765140"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 41,
        "text": "The anchors hold markers site-9005324-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 42,
        "end": 142,
        "text": "2976528: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 143,
        "end": 240,
        "text": "5840763: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 241,
        "end": 338,
        "text": "1421727: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 339,
        "end": 432,
        "text": "8684880: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "start": 433,
        "end": 525,
        "text": "925287 2567293 726091 6968689 6036900 5447877 4014384 926338 6876737 5781036 9001882 9597952"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 41,
        "text": "The anchors hold markers site-9005324-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 42,
        "end": 142,
        "text": "1362518: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 143,
        "end": 236,
        "text": "626915: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 237,
        "end": 337,
        "text": "7093640: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 338,
        "end": 432,
        "text": "6954601: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "start": 433,
        "end": 479,
        "text": "3423838 9367166 8128467 3068614 1347767 865628"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 41,
        "text": "The anchors hold markers site-9005324-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 42,
        "end": 136,
        "text": "6178650: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 137,
        "end": 237,
        "text": "5795299: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 238,
        "end": 338,
        "text": "8223407: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 339,
        "end": 439,
        "text": "1640353: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "start": 440,
        "end": 533,
        "text": "635767 4191814 5917349 7174091 7869424 9688939 5488273 992412 9616085 3319496 1119199 5293317"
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

### 2026-12-28 19:56:12 +0330 · questions · decoded-response

[Event 20](events/000020-20261228-195612+0330-questions-decoded-response.json)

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
      "prompt": "What site-9005324 detail appears at number 1?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-9005324-00"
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
            "text": "site-9005324-00"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-2",
      "prompt": "What site-9005324 detail appears at number 2?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-9005324-01"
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
            "text": "site-9005324-01"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-3",
      "prompt": "What site-9005324 detail appears at number 3?",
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
      "prompt": "What site-9005324 detail appears at number 4?",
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
            "text": "site-9005324-03"
          },
          {
            "paragraph": "f",
            "text": "The anchors hold markers site-9005324-05"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-5",
      "prompt": "What site-9005324 detail appears at number 5?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-d",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "e",
            "text": "site-9005324-04"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-6",
      "prompt": "What site-9005324 detail appears at number 6?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-d",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "site-9005324-05"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-7",
      "prompt": "What site-9005324 detail appears at number 7?",
      "justification": "Fixture",
      "family": "MATCHING_FEATURES",
      "group": "g-e",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-9005324-06"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-8",
      "prompt": "What site-9005324 detail appears at number 8?",
      "justification": "Fixture",
      "family": "MATCHING_FEATURES",
      "group": "g-e",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-9005324-07"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-9",
      "prompt": "What site-9005324 detail appears at number 9?",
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
            "text": "site-9005324-08"
          },
          {
            "paragraph": "b",
            "text": "The anchors hold markers site-9005324-02"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-10",
      "prompt": "What site-9005324 detail appears at number 10?",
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
            "text": "site-9005324-09"
          }
        ],
        "sentence_ids": []
      }
    }
  ],
  "rationale": "Offline fixture"
}
```

### 2026-12-28 19:56:12 +0330 · questions · validated-response

[Event 21](events/000021-20261228-195612+0330-questions-validated-response.json)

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
      "prompt": "What site-9005324 detail appears at number 1?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-9005324-00"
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
            "text": "site-9005324-00"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-2",
      "prompt": "What site-9005324 detail appears at number 2?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-9005324-01"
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
            "text": "site-9005324-01"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-3",
      "prompt": "What site-9005324 detail appears at number 3?",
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
      "prompt": "What site-9005324 detail appears at number 4?",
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
            "text": "site-9005324-03"
          },
          {
            "paragraph": "f",
            "text": "The anchors hold markers site-9005324-05"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-5",
      "prompt": "What site-9005324 detail appears at number 5?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-d",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "e",
            "text": "site-9005324-04"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-6",
      "prompt": "What site-9005324 detail appears at number 6?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-d",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "site-9005324-05"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-7",
      "prompt": "What site-9005324 detail appears at number 7?",
      "justification": "Fixture",
      "family": "MATCHING_FEATURES",
      "group": "g-e",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-9005324-06"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-8",
      "prompt": "What site-9005324 detail appears at number 8?",
      "justification": "Fixture",
      "family": "MATCHING_FEATURES",
      "group": "g-e",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-9005324-07"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-9",
      "prompt": "What site-9005324 detail appears at number 9?",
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
            "text": "site-9005324-08"
          },
          {
            "paragraph": "b",
            "text": "The anchors hold markers site-9005324-02"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-10",
      "prompt": "What site-9005324 detail appears at number 10?",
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
            "text": "site-9005324-09"
          }
        ],
        "sentence_ids": []
      }
    }
  ],
  "rationale": "Offline fixture"
}
```

### 2026-12-28 19:56:12 +0330 · questions · candidate-validated

[Event 23](events/000023-20261228-195612+0330-questions-candidate-validated.json)

```
{
  "questions": [
    {
      "difficulty": "A1",
      "id": "unit-2e5e7d1bcc98beac45c7a7d644860938",
      "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
      "target_band": "C1",
      "competency": "R02",
      "prompt": "What site-9005324 detail appears at number 1?",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 4
      }
    },
    {
      "difficulty": "A1",
      "id": "unit-bb161df78e86063e2cedb720087088bd",
      "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
      "target_band": "C1",
      "competency": "R02",
      "prompt": "What site-9005324 detail appears at number 2?",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 4
      }
    },
    {
      "difficulty": "A2",
      "id": "unit-b3c705eb141e3bd7bc1a38497e56be57",
      "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
      "target_band": "C1",
      "competency": "R06",
      "prompt": "In paragraph B, what does “They” refer to?",
      "family": "REFERENCE_IDENTIFICATION",
      "response": {
        "options": [
          {
            "id": "option-397eed81d1e445ed6fedd7ad3b22e421",
            "text": "The anchors"
          },
          {
            "id": "option-7577bbe0beb2f5b8028d815f46112be1",
            "text": "the sails"
          },
          {
            "id": "option-7c208a378845816be66dccc8cbf6d806",
            "text": "The ropes"
          },
          {
            "id": "option-9b562411e3e088f64b641b50a271637d",
            "text": "the oars"
          }
        ],
        "expression": {
          "id": "expression-0de6193a70bb35de47cd038c8a1e9db4",
          "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
          "paragraph_id": "para-89f5875f98458f48af4ff6b5730d7e8a",
          "start": 42,
          "end": 46,
          "text": "They"
        }
      }
    },
    {
      "difficulty": "B1",
      "id": "unit-3fa9271d9312628a0c89ad5422f317ae",
      "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
      "target_band": "C1",
      "competency": "R01",
      "prompt": "What site-9005324 detail appears at number 4?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-0cfd2481ae8c612c735071f68cf546a2",
            "text": "Option c"
          },
          {
            "id": "option-b5b302adb40e3e2f670fb59b096afc2c",
            "text": "Option b"
          },
          {
            "id": "option-e1f391e3882145e74aac3feec7074d6d",
            "text": "Option a"
          },
          {
            "id": "option-ea2243bedbf29578849f7891543027b9",
            "text": "Option d"
          }
        ]
      }
    },
    {
      "difficulty": "B2",
      "task_id": "group-b43ffcff4fccd79b7b01aafa24537849",
      "id": "unit-61ad98b13a41573ca5df6c8b759e372d",
      "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
      "target_band": "C1",
      "competency": "R08",
      "prompt": "What site-9005324 detail appears at number 5?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-b43ffcff4fccd79b7b01aafa24537849"
      }
    },
    {
      "difficulty": "B2",
      "task_id": "group-b43ffcff4fccd79b7b01aafa24537849",
      "id": "unit-93d8ba0ae796854ea71092487c7e2cb3",
      "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
      "target_band": "C1",
      "competency": "R05",
      "prompt": "What site-9005324 detail appears at number 6?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-b43ffcff4fccd79b7b01aafa24537849"
      }
    },
    {
      "difficulty": "C1",
      "task_id": "group-b5a70224cd72df0713a1bcb47be2adf4",
      "id": "unit-a2820cae9533372b74d27ad778b8b118",
      "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
      "target_band": "C1",
      "competency": "R07",
      "prompt": "What site-9005324 detail appears at number 7?",
      "family": "MATCHING_FEATURES",
      "response": {
        "group_id": "group-b5a70224cd72df0713a1bcb47be2adf4"
      }
    },
    {
      "difficulty": "C1",
      "task_id": "group-b5a70224cd72df0713a1bcb47be2adf4",
      "id": "unit-e65f6c510b4f1e56d501c4811472f9c0",
      "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
      "target_band": "C1",
      "competency": "R04",
      "prompt": "What site-9005324 detail appears at number 8?",
      "family": "MATCHING_FEATURES",
      "response": {
        "group_id": "group-b5a70224cd72df0713a1bcb47be2adf4"
      }
    },
    {
      "difficulty": "C2",
      "id": "unit-bfbe1c0f4384a2abfd9500531eda0a12",
      "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
      "target_band": "C1",
      "competency": "R09",
      "prompt": "What site-9005324 detail appears at number 9?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-29e6569412b96ac56419c178d6231227",
            "text": "Option c"
          },
          {
            "id": "option-66788f4a06181377b2f36f79622174ee",
            "text": "Option d"
          },
          {
            "id": "option-d6b233017cba17289f13fe6c240022a4",
            "text": "Option b"
          },
          {
            "id": "option-f23c21a835a2f87b460a3ec5f311c552",
            "text": "Option a"
          }
        ]
      }
    },
    {
      "difficulty": "C2",
      "id": "unit-835b5576706a3f80c555939fd889dca3",
      "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
      "target_band": "C1",
      "competency": "R03",
      "prompt": "What site-9005324 detail appears at number 10?",
      "family": "VOCABULARY_IN_CONTEXT",
      "response": {
        "options": [
          {
            "id": "option-2d1f31e7c04daf05d0d5bc1fa8dcbd0e",
            "text": "Option a"
          },
          {
            "id": "option-3b6ce149e95766dabfc05c544a07c1eb",
            "text": "Option c"
          },
          {
            "id": "option-457c768754ef435395949cdd8889c902",
            "text": "Option b"
          },
          {
            "id": "option-87515869ef679d0359bb94f42fe0f679",
            "text": "Option d"
          }
        ]
      }
    }
  ],
  "author_answers": [
    {
      "unit_id": "unit-2e5e7d1bcc98beac45c7a7d644860938",
      "answer": [
        "site-9005324-00"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-ad37ca52853edcbd3b588dbd4e31ebf0",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-f59215f5383b41242a030313f2d3f7ed",
            "start": 25,
            "end": 40,
            "text": "site-9005324-00"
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
      "unit_id": "unit-bb161df78e86063e2cedb720087088bd",
      "answer": [
        "site-9005324-01"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-16d8312964067d3fdd869738a2b7f972",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-f59215f5383b41242a030313f2d3f7ed",
            "start": 42,
            "end": 57,
            "text": "site-9005324-01"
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
      "unit_id": "unit-b3c705eb141e3bd7bc1a38497e56be57",
      "answer": "option-397eed81d1e445ed6fedd7ad3b22e421",
      "justification": "The pronoun resumes the preceding subject.",
      "evidence": {
        "anchors": [
          {
            "id": "expression-0de6193a70bb35de47cd038c8a1e9db4",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-89f5875f98458f48af4ff6b5730d7e8a",
            "start": 42,
            "end": 46,
            "text": "They"
          },
          {
            "id": "option-397eed81d1e445ed6fedd7ad3b22e421",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-89f5875f98458f48af4ff6b5730d7e8a",
            "start": 0,
            "end": 11,
            "text": "The anchors"
          },
          {
            "id": "span-e9902e5214d5e7bdaaacfecea8c4a44b",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-89f5875f98458f48af4ff6b5730d7e8a",
            "start": 0,
            "end": 41,
            "text": "The anchors hold markers site-9005324-02."
          },
          {
            "id": "span-f4587b141fe87e977a42dda4ac214c9d",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-89f5875f98458f48af4ff6b5730d7e8a",
            "start": 42,
            "end": 56,
            "text": "They are sunk."
          },
          {
            "id": "span-1183aca21c942f5ea228b58a8dc767e8",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-89f5875f98458f48af4ff6b5730d7e8a",
            "start": 57,
            "end": 113,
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
      "unit_id": "unit-3fa9271d9312628a0c89ad5422f317ae",
      "answer": "option-e1f391e3882145e74aac3feec7074d6d",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-aa7f3b809e7868ca28551a900215aca4",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-3e504150d93550d75b9d5a11870f430f",
            "start": 25,
            "end": 40,
            "text": "site-9005324-03"
          },
          {
            "id": "span-567a0850d0df9acbbebd2b1ca4e3ee5f",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-9e0c9103801a28714e82e3732aad9367",
            "start": 0,
            "end": 40,
            "text": "The anchors hold markers site-9005324-05"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-61ad98b13a41573ca5df6c8b759e372d",
      "answer": "option-335e2b55e3d2449f7a40daa8995c1c2e",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-8e3d5cb7640f5ffc5d3123d1fa68c989",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-dbe471e85603e5f8abd3c7cc7df06e44",
            "start": 25,
            "end": 40,
            "text": "site-9005324-04"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-93d8ba0ae796854ea71092487c7e2cb3",
      "answer": "option-87c0b85c34d21dd37c5ae559ab05539a",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-6446c54242f8f4211f6935f2e744226c",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-9e0c9103801a28714e82e3732aad9367",
            "start": 25,
            "end": 40,
            "text": "site-9005324-05"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-a2820cae9533372b74d27ad778b8b118",
      "answer": "option-cd3592b4dbe0347931f95de534211b8f",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-e7c0e0a1acdff56e43619b51a152d76c",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-a36683cd143869fb53276c67908bf4ac",
            "start": 25,
            "end": 40,
            "text": "site-9005324-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-e65f6c510b4f1e56d501c4811472f9c0",
      "answer": "option-96cf5994dc2cbcd72ec3a483c3cd75bd",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-c33ea33c54e65b09fd0c1ea20a1f7e29",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-86ef3f8f14ce95422199a7c04f16e36b",
            "start": 25,
            "end": 40,
            "text": "site-9005324-07"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-bfbe1c0f4384a2abfd9500531eda0a12",
      "answer": "option-f23c21a835a2f87b460a3ec5f311c552",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-6a405592f3bbd2cee003cc5dd85ad79b",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-1d4c18cef6ff06ac593377120e42abac",
            "start": 25,
            "end": 40,
            "text": "site-9005324-08"
          },
          {
            "id": "span-c9bbb2117a040e545f92f5b47770232e",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-89f5875f98458f48af4ff6b5730d7e8a",
            "start": 0,
            "end": 40,
            "text": "The anchors hold markers site-9005324-02"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-835b5576706a3f80c555939fd889dca3",
      "answer": "option-2d1f31e7c04daf05d0d5bc1fa8dcbd0e",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-e9ac00e3317988e9f22780aa92aad78c",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-f59215f5383b41242a030313f2d3f7ed",
            "start": 59,
            "end": 74,
            "text": "site-9005324-09"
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
      "id": "passage-3567c8db0085f368c17e9b77614dd43f",
      "ordinal": 1,
      "target_band": "C1",
      "genre": "analytical_essay",
      "topic": "public communication",
      "reading_purpose": "information_and_argument",
      "title": "site-9005324",
      "word_count": 675,
      "paragraphs": [
        {
          "id": "para-f59215f5383b41242a030313f2d3f7ed",
          "text": "The anchors hold markers site-9005324-00, site-9005324-01, site-9005324-09. 557213: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4582713: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2511646: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 797876: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4448679 7282165 7793866 7581720 9247265 7445805"
        },
        {
          "id": "para-89f5875f98458f48af4ff6b5730d7e8a",
          "text": "The anchors hold markers site-9005324-02. They are sunk. The ropes and the sails are dry, and the oars are ready. 8542871: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 9500070: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3042016: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 7665785 3812425 6720757 9629415 3599035 3840624 2236185 6591009 9919030 5280054 71604 5277749 6840657 2945802"
        },
        {
          "id": "para-8c0312ab53cd9f5a1bd615776d05ec9f",
          "text": "The anchors hold markers site-9005324-02. 3447435: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 9266140: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3701833: The sandbank shifts south after storms, closing a channel that once reached the estuary. 1606148: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 2592073 6557317 169708 7175775 1122556 3886040 2050662 5472918 8925170 5426207 5683672"
        },
        {
          "id": "para-3e504150d93550d75b9d5a11870f430f",
          "text": "The anchors hold markers site-9005324-03. 7265559: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 8837724: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 4216459: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 4168636: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 9956257 2096918 1758174 3778636 8993691 2692771 8469914 9043720 2684521 6148130 8536526 2733887 6711454"
        },
        {
          "id": "para-dbe471e85603e5f8abd3c7cc7df06e44",
          "text": "The anchors hold markers site-9005324-04. 2094423: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 3212562: The sandbank shifts south after storms, closing a channel that once reached the estuary. 6789057: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 1246634: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 8215322 7220161 13175 7582573 931523 5386248 821232 9122674 8485605 1435797 613816 4297123 9951552"
        },
        {
          "id": "para-9e0c9103801a28714e82e3732aad9367",
          "text": "The anchors hold markers site-9005324-05. 6798120: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1628977: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3059588: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 8498254: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4223194 5680072 3072794 6332179 9415343 565570 1292949 1765140"
        },
        {
          "id": "para-a36683cd143869fb53276c67908bf4ac",
          "text": "The anchors hold markers site-9005324-06. 2976528: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 5840763: The sandbank shifts south after storms, closing a channel that once reached the estuary. 1421727: The sandbank shifts south after storms, closing a channel that once reached the estuary. 8684880: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 925287 2567293 726091 6968689 6036900 5447877 4014384 926338 6876737 5781036 9001882 9597952"
        },
        {
          "id": "para-86ef3f8f14ce95422199a7c04f16e36b",
          "text": "The anchors hold markers site-9005324-07. 1362518: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 626915: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7093640: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 6954601: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 3423838 9367166 8128467 3068614 1347767 865628"
        },
        {
          "id": "para-1d4c18cef6ff06ac593377120e42abac",
          "text": "The anchors hold markers site-9005324-08. 6178650: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 5795299: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 8223407: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 1640353: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 635767 4191814 5917349 7174091 7869424 9688939 5488273 992412 9616085 3319496 1119199 5293317"
        }
      ]
    }
  ],
  "allocation_slots": {
    "q-a-1": {
      "question_id": "unit-2e5e7d1bcc98beac45c7a7d644860938",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-2": {
      "question_id": "unit-bb161df78e86063e2cedb720087088bd",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-3": {
      "question_id": "unit-b3c705eb141e3bd7bc1a38497e56be57",
      "reading_operation": "Resolve a referring expression or interpret a cohesive link."
    },
    "q-a-4": {
      "question_id": "unit-3fa9271d9312628a0c89ad5422f317ae",
      "reading_operation": "Identify the main message or summarize the text as a whole."
    },
    "q-a-5": {
      "question_id": "unit-61ad98b13a41573ca5df6c8b759e372d",
      "reading_operation": "Explain the relationship between a claim, reason, and evidence using the text."
    },
    "q-a-6": {
      "question_id": "unit-93d8ba0ae796854ea71092487c7e2cb3",
      "reading_operation": "Identify the function, order, or relationship of parts of the discourse."
    },
    "q-a-7": {
      "question_id": "unit-a2820cae9533372b74d27ad778b8b118",
      "reading_operation": "Identify the author's position or communicative intent from textual evidence."
    },
    "q-a-8": {
      "question_id": "unit-e65f6c510b4f1e56d501c4811472f9c0",
      "reading_operation": "Derive a warranted implication from textual clues."
    },
    "q-a-9": {
      "question_id": "unit-bfbe1c0f4384a2abfd9500531eda0a12",
      "reading_operation": "Integrate information from separated parts of the same passage into a single supported interpretation."
    },
    "q-a-10": {
      "question_id": "unit-835b5576706a3f80c555939fd889dca3",
      "reading_operation": "Use surrounding language to determine the intended sense of a word or phrase."
    }
  }
}
```

### 2026-12-28 19:56:12 +0330 · questions · candidate-validated

[Event 41](events/000041-20261228-195612+0330-questions-candidate-validated.json)

```
{
  "questions": [
    {
      "difficulty": "A1",
      "id": "unit-2e5e7d1bcc98beac45c7a7d644860938",
      "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
      "target_band": "C1",
      "competency": "R02",
      "prompt": "What site-9005324 detail appears at number 1? Apply reading criterion 1.",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 4
      }
    },
    {
      "difficulty": "A1",
      "id": "unit-bb161df78e86063e2cedb720087088bd",
      "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
      "target_band": "C1",
      "competency": "R02",
      "prompt": "What site-9005324 detail appears at number 2?",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 4
      }
    },
    {
      "difficulty": "A2",
      "id": "unit-b3c705eb141e3bd7bc1a38497e56be57",
      "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
      "target_band": "C1",
      "competency": "R06",
      "prompt": "In paragraph B, what does “They” refer to?",
      "family": "REFERENCE_IDENTIFICATION",
      "response": {
        "options": [
          {
            "id": "option-397eed81d1e445ed6fedd7ad3b22e421",
            "text": "The anchors"
          },
          {
            "id": "option-7577bbe0beb2f5b8028d815f46112be1",
            "text": "the sails"
          },
          {
            "id": "option-7c208a378845816be66dccc8cbf6d806",
            "text": "The ropes"
          },
          {
            "id": "option-9b562411e3e088f64b641b50a271637d",
            "text": "the oars"
          }
        ],
        "expression": {
          "id": "expression-0de6193a70bb35de47cd038c8a1e9db4",
          "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
          "paragraph_id": "para-89f5875f98458f48af4ff6b5730d7e8a",
          "start": 42,
          "end": 46,
          "text": "They"
        }
      }
    },
    {
      "difficulty": "B1",
      "id": "unit-3fa9271d9312628a0c89ad5422f317ae",
      "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
      "target_band": "C1",
      "competency": "R01",
      "prompt": "What site-9005324 detail appears at number 4?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-0cfd2481ae8c612c735071f68cf546a2",
            "text": "Option c"
          },
          {
            "id": "option-b5b302adb40e3e2f670fb59b096afc2c",
            "text": "Option b"
          },
          {
            "id": "option-e1f391e3882145e74aac3feec7074d6d",
            "text": "Option a"
          },
          {
            "id": "option-ea2243bedbf29578849f7891543027b9",
            "text": "Option d"
          }
        ]
      }
    },
    {
      "difficulty": "B2",
      "task_id": "group-b43ffcff4fccd79b7b01aafa24537849",
      "id": "unit-61ad98b13a41573ca5df6c8b759e372d",
      "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
      "target_band": "C1",
      "competency": "R08",
      "prompt": "What site-9005324 detail appears at number 5?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-b43ffcff4fccd79b7b01aafa24537849"
      }
    },
    {
      "difficulty": "B2",
      "task_id": "group-b43ffcff4fccd79b7b01aafa24537849",
      "id": "unit-93d8ba0ae796854ea71092487c7e2cb3",
      "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
      "target_band": "C1",
      "competency": "R05",
      "prompt": "What site-9005324 detail appears at number 6?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-b43ffcff4fccd79b7b01aafa24537849"
      }
    },
    {
      "difficulty": "C1",
      "task_id": "group-b5a70224cd72df0713a1bcb47be2adf4",
      "id": "unit-a2820cae9533372b74d27ad778b8b118",
      "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
      "target_band": "C1",
      "competency": "R07",
      "prompt": "What site-9005324 detail appears at number 7?",
      "family": "MATCHING_FEATURES",
      "response": {
        "group_id": "group-b5a70224cd72df0713a1bcb47be2adf4"
      }
    },
    {
      "difficulty": "C1",
      "task_id": "group-b5a70224cd72df0713a1bcb47be2adf4",
      "id": "unit-e65f6c510b4f1e56d501c4811472f9c0",
      "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
      "target_band": "C1",
      "competency": "R04",
      "prompt": "What site-9005324 detail appears at number 8?",
      "family": "MATCHING_FEATURES",
      "response": {
        "group_id": "group-b5a70224cd72df0713a1bcb47be2adf4"
      }
    },
    {
      "difficulty": "C2",
      "id": "unit-bfbe1c0f4384a2abfd9500531eda0a12",
      "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
      "target_band": "C1",
      "competency": "R09",
      "prompt": "What site-9005324 detail appears at number 9?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-29e6569412b96ac56419c178d6231227",
            "text": "Option c"
          },
          {
            "id": "option-66788f4a06181377b2f36f79622174ee",
            "text": "Option d"
          },
          {
            "id": "option-d6b233017cba17289f13fe6c240022a4",
            "text": "Option b"
          },
          {
            "id": "option-f23c21a835a2f87b460a3ec5f311c552",
            "text": "Option a"
          }
        ]
      }
    },
    {
      "difficulty": "C2",
      "id": "unit-835b5576706a3f80c555939fd889dca3",
      "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
      "target_band": "C1",
      "competency": "R03",
      "prompt": "What site-9005324 detail appears at number 10?",
      "family": "VOCABULARY_IN_CONTEXT",
      "response": {
        "options": [
          {
            "id": "option-2d1f31e7c04daf05d0d5bc1fa8dcbd0e",
            "text": "Option a"
          },
          {
            "id": "option-3b6ce149e95766dabfc05c544a07c1eb",
            "text": "Option c"
          },
          {
            "id": "option-457c768754ef435395949cdd8889c902",
            "text": "Option b"
          },
          {
            "id": "option-87515869ef679d0359bb94f42fe0f679",
            "text": "Option d"
          }
        ]
      }
    }
  ],
  "author_answers": [
    {
      "unit_id": "unit-2e5e7d1bcc98beac45c7a7d644860938",
      "answer": [
        "site-9005324-00"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-ad37ca52853edcbd3b588dbd4e31ebf0",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-f59215f5383b41242a030313f2d3f7ed",
            "start": 25,
            "end": 40,
            "text": "site-9005324-00"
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
      "unit_id": "unit-bb161df78e86063e2cedb720087088bd",
      "answer": [
        "site-9005324-01"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-16d8312964067d3fdd869738a2b7f972",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-f59215f5383b41242a030313f2d3f7ed",
            "start": 42,
            "end": 57,
            "text": "site-9005324-01"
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
      "unit_id": "unit-b3c705eb141e3bd7bc1a38497e56be57",
      "answer": "option-397eed81d1e445ed6fedd7ad3b22e421",
      "justification": "The pronoun resumes the preceding subject.",
      "evidence": {
        "anchors": [
          {
            "id": "expression-0de6193a70bb35de47cd038c8a1e9db4",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-89f5875f98458f48af4ff6b5730d7e8a",
            "start": 42,
            "end": 46,
            "text": "They"
          },
          {
            "id": "option-397eed81d1e445ed6fedd7ad3b22e421",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-89f5875f98458f48af4ff6b5730d7e8a",
            "start": 0,
            "end": 11,
            "text": "The anchors"
          },
          {
            "id": "span-e9902e5214d5e7bdaaacfecea8c4a44b",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-89f5875f98458f48af4ff6b5730d7e8a",
            "start": 0,
            "end": 41,
            "text": "The anchors hold markers site-9005324-02."
          },
          {
            "id": "span-f4587b141fe87e977a42dda4ac214c9d",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-89f5875f98458f48af4ff6b5730d7e8a",
            "start": 42,
            "end": 56,
            "text": "They are sunk."
          },
          {
            "id": "span-1183aca21c942f5ea228b58a8dc767e8",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-89f5875f98458f48af4ff6b5730d7e8a",
            "start": 57,
            "end": 113,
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
      "unit_id": "unit-3fa9271d9312628a0c89ad5422f317ae",
      "answer": "option-e1f391e3882145e74aac3feec7074d6d",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-aa7f3b809e7868ca28551a900215aca4",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-3e504150d93550d75b9d5a11870f430f",
            "start": 25,
            "end": 40,
            "text": "site-9005324-03"
          },
          {
            "id": "span-567a0850d0df9acbbebd2b1ca4e3ee5f",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-9e0c9103801a28714e82e3732aad9367",
            "start": 0,
            "end": 40,
            "text": "The anchors hold markers site-9005324-05"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-61ad98b13a41573ca5df6c8b759e372d",
      "answer": "option-335e2b55e3d2449f7a40daa8995c1c2e",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-8e3d5cb7640f5ffc5d3123d1fa68c989",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-dbe471e85603e5f8abd3c7cc7df06e44",
            "start": 25,
            "end": 40,
            "text": "site-9005324-04"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-93d8ba0ae796854ea71092487c7e2cb3",
      "answer": "option-87c0b85c34d21dd37c5ae559ab05539a",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-6446c54242f8f4211f6935f2e744226c",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-9e0c9103801a28714e82e3732aad9367",
            "start": 25,
            "end": 40,
            "text": "site-9005324-05"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-a2820cae9533372b74d27ad778b8b118",
      "answer": "option-cd3592b4dbe0347931f95de534211b8f",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-e7c0e0a1acdff56e43619b51a152d76c",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-a36683cd143869fb53276c67908bf4ac",
            "start": 25,
            "end": 40,
            "text": "site-9005324-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-e65f6c510b4f1e56d501c4811472f9c0",
      "answer": "option-96cf5994dc2cbcd72ec3a483c3cd75bd",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-c33ea33c54e65b09fd0c1ea20a1f7e29",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-86ef3f8f14ce95422199a7c04f16e36b",
            "start": 25,
            "end": 40,
            "text": "site-9005324-07"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-bfbe1c0f4384a2abfd9500531eda0a12",
      "answer": "option-f23c21a835a2f87b460a3ec5f311c552",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-6a405592f3bbd2cee003cc5dd85ad79b",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-1d4c18cef6ff06ac593377120e42abac",
            "start": 25,
            "end": 40,
            "text": "site-9005324-08"
          },
          {
            "id": "span-c9bbb2117a040e545f92f5b47770232e",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-89f5875f98458f48af4ff6b5730d7e8a",
            "start": 0,
            "end": 40,
            "text": "The anchors hold markers site-9005324-02"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-835b5576706a3f80c555939fd889dca3",
      "answer": "option-2d1f31e7c04daf05d0d5bc1fa8dcbd0e",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-e9ac00e3317988e9f22780aa92aad78c",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-f59215f5383b41242a030313f2d3f7ed",
            "start": 59,
            "end": 74,
            "text": "site-9005324-09"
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
      "id": "passage-3567c8db0085f368c17e9b77614dd43f",
      "ordinal": 1,
      "target_band": "C1",
      "genre": "analytical_essay",
      "topic": "public communication",
      "reading_purpose": "information_and_argument",
      "title": "site-9005324",
      "word_count": 675,
      "paragraphs": [
        {
          "id": "para-f59215f5383b41242a030313f2d3f7ed",
          "text": "The anchors hold markers site-9005324-00, site-9005324-01, site-9005324-09. 557213: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4582713: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2511646: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 797876: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4448679 7282165 7793866 7581720 9247265 7445805"
        },
        {
          "id": "para-89f5875f98458f48af4ff6b5730d7e8a",
          "text": "The anchors hold markers site-9005324-02. They are sunk. The ropes and the sails are dry, and the oars are ready. 8542871: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 9500070: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3042016: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 7665785 3812425 6720757 9629415 3599035 3840624 2236185 6591009 9919030 5280054 71604 5277749 6840657 2945802"
        },
        {
          "id": "para-8c0312ab53cd9f5a1bd615776d05ec9f",
          "text": "The anchors hold markers site-9005324-02. 3447435: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 9266140: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3701833: The sandbank shifts south after storms, closing a channel that once reached the estuary. 1606148: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 2592073 6557317 169708 7175775 1122556 3886040 2050662 5472918 8925170 5426207 5683672"
        },
        {
          "id": "para-3e504150d93550d75b9d5a11870f430f",
          "text": "The anchors hold markers site-9005324-03. 7265559: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 8837724: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 4216459: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 4168636: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 9956257 2096918 1758174 3778636 8993691 2692771 8469914 9043720 2684521 6148130 8536526 2733887 6711454"
        },
        {
          "id": "para-dbe471e85603e5f8abd3c7cc7df06e44",
          "text": "The anchors hold markers site-9005324-04. 2094423: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 3212562: The sandbank shifts south after storms, closing a channel that once reached the estuary. 6789057: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 1246634: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 8215322 7220161 13175 7582573 931523 5386248 821232 9122674 8485605 1435797 613816 4297123 9951552"
        },
        {
          "id": "para-9e0c9103801a28714e82e3732aad9367",
          "text": "The anchors hold markers site-9005324-05. 6798120: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1628977: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3059588: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 8498254: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4223194 5680072 3072794 6332179 9415343 565570 1292949 1765140"
        },
        {
          "id": "para-a36683cd143869fb53276c67908bf4ac",
          "text": "The anchors hold markers site-9005324-06. 2976528: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 5840763: The sandbank shifts south after storms, closing a channel that once reached the estuary. 1421727: The sandbank shifts south after storms, closing a channel that once reached the estuary. 8684880: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 925287 2567293 726091 6968689 6036900 5447877 4014384 926338 6876737 5781036 9001882 9597952"
        },
        {
          "id": "para-86ef3f8f14ce95422199a7c04f16e36b",
          "text": "The anchors hold markers site-9005324-07. 1362518: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 626915: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7093640: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 6954601: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 3423838 9367166 8128467 3068614 1347767 865628"
        },
        {
          "id": "para-1d4c18cef6ff06ac593377120e42abac",
          "text": "The anchors hold markers site-9005324-08. 6178650: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 5795299: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 8223407: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 1640353: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 635767 4191814 5917349 7174091 7869424 9688939 5488273 992412 9616085 3319496 1119199 5293317"
        }
      ]
    }
  ],
  "allocation_slots": {
    "q-a-1": {
      "question_id": "unit-2e5e7d1bcc98beac45c7a7d644860938",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-2": {
      "question_id": "unit-bb161df78e86063e2cedb720087088bd",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-3": {
      "question_id": "unit-b3c705eb141e3bd7bc1a38497e56be57",
      "reading_operation": "Resolve a referring expression or interpret a cohesive link."
    },
    "q-a-4": {
      "question_id": "unit-3fa9271d9312628a0c89ad5422f317ae",
      "reading_operation": "Identify the main message or summarize the text as a whole."
    },
    "q-a-5": {
      "question_id": "unit-61ad98b13a41573ca5df6c8b759e372d",
      "reading_operation": "Explain the relationship between a claim, reason, and evidence using the text."
    },
    "q-a-6": {
      "question_id": "unit-93d8ba0ae796854ea71092487c7e2cb3",
      "reading_operation": "Identify the function, order, or relationship of parts of the discourse."
    },
    "q-a-7": {
      "question_id": "unit-a2820cae9533372b74d27ad778b8b118",
      "reading_operation": "Identify the author's position or communicative intent from textual evidence."
    },
    "q-a-8": {
      "question_id": "unit-e65f6c510b4f1e56d501c4811472f9c0",
      "reading_operation": "Derive a warranted implication from textual clues."
    },
    "q-a-9": {
      "question_id": "unit-bfbe1c0f4384a2abfd9500531eda0a12",
      "reading_operation": "Integrate information from separated parts of the same passage into a single supported interpretation."
    },
    "q-a-10": {
      "question_id": "unit-835b5576706a3f80c555939fd889dca3",
      "reading_operation": "Use surrounding language to determine the intended sense of a word or phrase."
    }
  }
}
```

### 2026-12-28 19:56:13 +0330 · questions · candidate-validated

[Event 61](events/000061-20261228-195613+0330-questions-candidate-validated.json)

```
{
  "questions": [
    {
      "difficulty": "A1",
      "id": "unit-2e5e7d1bcc98beac45c7a7d644860938",
      "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
      "target_band": "C1",
      "competency": "R02",
      "prompt": "What site-9005324 detail appears at number 1? Apply reading criterion 1. Apply reading criterion 2.",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 4
      }
    },
    {
      "difficulty": "A1",
      "id": "unit-bb161df78e86063e2cedb720087088bd",
      "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
      "target_band": "C1",
      "competency": "R02",
      "prompt": "What site-9005324 detail appears at number 2?",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 4
      }
    },
    {
      "difficulty": "A2",
      "id": "unit-b3c705eb141e3bd7bc1a38497e56be57",
      "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
      "target_band": "C1",
      "competency": "R06",
      "prompt": "In paragraph B, what does “They” refer to?",
      "family": "REFERENCE_IDENTIFICATION",
      "response": {
        "options": [
          {
            "id": "option-397eed81d1e445ed6fedd7ad3b22e421",
            "text": "The anchors"
          },
          {
            "id": "option-7577bbe0beb2f5b8028d815f46112be1",
            "text": "the sails"
          },
          {
            "id": "option-7c208a378845816be66dccc8cbf6d806",
            "text": "The ropes"
          },
          {
            "id": "option-9b562411e3e088f64b641b50a271637d",
            "text": "the oars"
          }
        ],
        "expression": {
          "id": "expression-0de6193a70bb35de47cd038c8a1e9db4",
          "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
          "paragraph_id": "para-89f5875f98458f48af4ff6b5730d7e8a",
          "start": 42,
          "end": 46,
          "text": "They"
        }
      }
    },
    {
      "difficulty": "B1",
      "id": "unit-3fa9271d9312628a0c89ad5422f317ae",
      "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
      "target_band": "C1",
      "competency": "R01",
      "prompt": "What site-9005324 detail appears at number 4?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-0cfd2481ae8c612c735071f68cf546a2",
            "text": "Option c"
          },
          {
            "id": "option-b5b302adb40e3e2f670fb59b096afc2c",
            "text": "Option b"
          },
          {
            "id": "option-e1f391e3882145e74aac3feec7074d6d",
            "text": "Option a"
          },
          {
            "id": "option-ea2243bedbf29578849f7891543027b9",
            "text": "Option d"
          }
        ]
      }
    },
    {
      "difficulty": "B2",
      "task_id": "group-b43ffcff4fccd79b7b01aafa24537849",
      "id": "unit-61ad98b13a41573ca5df6c8b759e372d",
      "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
      "target_band": "C1",
      "competency": "R08",
      "prompt": "What site-9005324 detail appears at number 5?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-b43ffcff4fccd79b7b01aafa24537849"
      }
    },
    {
      "difficulty": "B2",
      "task_id": "group-b43ffcff4fccd79b7b01aafa24537849",
      "id": "unit-93d8ba0ae796854ea71092487c7e2cb3",
      "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
      "target_band": "C1",
      "competency": "R05",
      "prompt": "What site-9005324 detail appears at number 6?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-b43ffcff4fccd79b7b01aafa24537849"
      }
    },
    {
      "difficulty": "C1",
      "task_id": "group-b5a70224cd72df0713a1bcb47be2adf4",
      "id": "unit-a2820cae9533372b74d27ad778b8b118",
      "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
      "target_band": "C1",
      "competency": "R07",
      "prompt": "What site-9005324 detail appears at number 7?",
      "family": "MATCHING_FEATURES",
      "response": {
        "group_id": "group-b5a70224cd72df0713a1bcb47be2adf4"
      }
    },
    {
      "difficulty": "C1",
      "task_id": "group-b5a70224cd72df0713a1bcb47be2adf4",
      "id": "unit-e65f6c510b4f1e56d501c4811472f9c0",
      "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
      "target_band": "C1",
      "competency": "R04",
      "prompt": "What site-9005324 detail appears at number 8?",
      "family": "MATCHING_FEATURES",
      "response": {
        "group_id": "group-b5a70224cd72df0713a1bcb47be2adf4"
      }
    },
    {
      "difficulty": "C2",
      "id": "unit-bfbe1c0f4384a2abfd9500531eda0a12",
      "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
      "target_band": "C1",
      "competency": "R09",
      "prompt": "What site-9005324 detail appears at number 9?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-29e6569412b96ac56419c178d6231227",
            "text": "Option c"
          },
          {
            "id": "option-66788f4a06181377b2f36f79622174ee",
            "text": "Option d"
          },
          {
            "id": "option-d6b233017cba17289f13fe6c240022a4",
            "text": "Option b"
          },
          {
            "id": "option-f23c21a835a2f87b460a3ec5f311c552",
            "text": "Option a"
          }
        ]
      }
    },
    {
      "difficulty": "C2",
      "id": "unit-835b5576706a3f80c555939fd889dca3",
      "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
      "target_band": "C1",
      "competency": "R03",
      "prompt": "What site-9005324 detail appears at number 10?",
      "family": "VOCABULARY_IN_CONTEXT",
      "response": {
        "options": [
          {
            "id": "option-2d1f31e7c04daf05d0d5bc1fa8dcbd0e",
            "text": "Option a"
          },
          {
            "id": "option-3b6ce149e95766dabfc05c544a07c1eb",
            "text": "Option c"
          },
          {
            "id": "option-457c768754ef435395949cdd8889c902",
            "text": "Option b"
          },
          {
            "id": "option-87515869ef679d0359bb94f42fe0f679",
            "text": "Option d"
          }
        ]
      }
    }
  ],
  "author_answers": [
    {
      "unit_id": "unit-2e5e7d1bcc98beac45c7a7d644860938",
      "answer": [
        "site-9005324-00"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-ad37ca52853edcbd3b588dbd4e31ebf0",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-f59215f5383b41242a030313f2d3f7ed",
            "start": 25,
            "end": 40,
            "text": "site-9005324-00"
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
      "unit_id": "unit-bb161df78e86063e2cedb720087088bd",
      "answer": [
        "site-9005324-01"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-16d8312964067d3fdd869738a2b7f972",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-f59215f5383b41242a030313f2d3f7ed",
            "start": 42,
            "end": 57,
            "text": "site-9005324-01"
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
      "unit_id": "unit-b3c705eb141e3bd7bc1a38497e56be57",
      "answer": "option-397eed81d1e445ed6fedd7ad3b22e421",
      "justification": "The pronoun resumes the preceding subject.",
      "evidence": {
        "anchors": [
          {
            "id": "expression-0de6193a70bb35de47cd038c8a1e9db4",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-89f5875f98458f48af4ff6b5730d7e8a",
            "start": 42,
            "end": 46,
            "text": "They"
          },
          {
            "id": "option-397eed81d1e445ed6fedd7ad3b22e421",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-89f5875f98458f48af4ff6b5730d7e8a",
            "start": 0,
            "end": 11,
            "text": "The anchors"
          },
          {
            "id": "span-e9902e5214d5e7bdaaacfecea8c4a44b",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-89f5875f98458f48af4ff6b5730d7e8a",
            "start": 0,
            "end": 41,
            "text": "The anchors hold markers site-9005324-02."
          },
          {
            "id": "span-f4587b141fe87e977a42dda4ac214c9d",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-89f5875f98458f48af4ff6b5730d7e8a",
            "start": 42,
            "end": 56,
            "text": "They are sunk."
          },
          {
            "id": "span-1183aca21c942f5ea228b58a8dc767e8",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-89f5875f98458f48af4ff6b5730d7e8a",
            "start": 57,
            "end": 113,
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
      "unit_id": "unit-3fa9271d9312628a0c89ad5422f317ae",
      "answer": "option-e1f391e3882145e74aac3feec7074d6d",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-aa7f3b809e7868ca28551a900215aca4",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-3e504150d93550d75b9d5a11870f430f",
            "start": 25,
            "end": 40,
            "text": "site-9005324-03"
          },
          {
            "id": "span-567a0850d0df9acbbebd2b1ca4e3ee5f",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-9e0c9103801a28714e82e3732aad9367",
            "start": 0,
            "end": 40,
            "text": "The anchors hold markers site-9005324-05"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-61ad98b13a41573ca5df6c8b759e372d",
      "answer": "option-335e2b55e3d2449f7a40daa8995c1c2e",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-8e3d5cb7640f5ffc5d3123d1fa68c989",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-dbe471e85603e5f8abd3c7cc7df06e44",
            "start": 25,
            "end": 40,
            "text": "site-9005324-04"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-93d8ba0ae796854ea71092487c7e2cb3",
      "answer": "option-87c0b85c34d21dd37c5ae559ab05539a",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-6446c54242f8f4211f6935f2e744226c",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-9e0c9103801a28714e82e3732aad9367",
            "start": 25,
            "end": 40,
            "text": "site-9005324-05"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-a2820cae9533372b74d27ad778b8b118",
      "answer": "option-cd3592b4dbe0347931f95de534211b8f",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-e7c0e0a1acdff56e43619b51a152d76c",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-a36683cd143869fb53276c67908bf4ac",
            "start": 25,
            "end": 40,
            "text": "site-9005324-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-e65f6c510b4f1e56d501c4811472f9c0",
      "answer": "option-96cf5994dc2cbcd72ec3a483c3cd75bd",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-c33ea33c54e65b09fd0c1ea20a1f7e29",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-86ef3f8f14ce95422199a7c04f16e36b",
            "start": 25,
            "end": 40,
            "text": "site-9005324-07"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-bfbe1c0f4384a2abfd9500531eda0a12",
      "answer": "option-f23c21a835a2f87b460a3ec5f311c552",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-6a405592f3bbd2cee003cc5dd85ad79b",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-1d4c18cef6ff06ac593377120e42abac",
            "start": 25,
            "end": 40,
            "text": "site-9005324-08"
          },
          {
            "id": "span-c9bbb2117a040e545f92f5b47770232e",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-89f5875f98458f48af4ff6b5730d7e8a",
            "start": 0,
            "end": 40,
            "text": "The anchors hold markers site-9005324-02"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-835b5576706a3f80c555939fd889dca3",
      "answer": "option-2d1f31e7c04daf05d0d5bc1fa8dcbd0e",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-e9ac00e3317988e9f22780aa92aad78c",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-f59215f5383b41242a030313f2d3f7ed",
            "start": 59,
            "end": 74,
            "text": "site-9005324-09"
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
      "id": "passage-3567c8db0085f368c17e9b77614dd43f",
      "ordinal": 1,
      "target_band": "C1",
      "genre": "analytical_essay",
      "topic": "public communication",
      "reading_purpose": "information_and_argument",
      "title": "site-9005324",
      "word_count": 675,
      "paragraphs": [
        {
          "id": "para-f59215f5383b41242a030313f2d3f7ed",
          "text": "The anchors hold markers site-9005324-00, site-9005324-01, site-9005324-09. 557213: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4582713: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2511646: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 797876: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4448679 7282165 7793866 7581720 9247265 7445805"
        },
        {
          "id": "para-89f5875f98458f48af4ff6b5730d7e8a",
          "text": "The anchors hold markers site-9005324-02. They are sunk. The ropes and the sails are dry, and the oars are ready. 8542871: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 9500070: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3042016: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 7665785 3812425 6720757 9629415 3599035 3840624 2236185 6591009 9919030 5280054 71604 5277749 6840657 2945802"
        },
        {
          "id": "para-8c0312ab53cd9f5a1bd615776d05ec9f",
          "text": "The anchors hold markers site-9005324-02. 3447435: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 9266140: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3701833: The sandbank shifts south after storms, closing a channel that once reached the estuary. 1606148: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 2592073 6557317 169708 7175775 1122556 3886040 2050662 5472918 8925170 5426207 5683672"
        },
        {
          "id": "para-3e504150d93550d75b9d5a11870f430f",
          "text": "The anchors hold markers site-9005324-03. 7265559: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 8837724: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 4216459: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 4168636: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 9956257 2096918 1758174 3778636 8993691 2692771 8469914 9043720 2684521 6148130 8536526 2733887 6711454"
        },
        {
          "id": "para-dbe471e85603e5f8abd3c7cc7df06e44",
          "text": "The anchors hold markers site-9005324-04. 2094423: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 3212562: The sandbank shifts south after storms, closing a channel that once reached the estuary. 6789057: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 1246634: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 8215322 7220161 13175 7582573 931523 5386248 821232 9122674 8485605 1435797 613816 4297123 9951552"
        },
        {
          "id": "para-9e0c9103801a28714e82e3732aad9367",
          "text": "The anchors hold markers site-9005324-05. 6798120: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1628977: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3059588: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 8498254: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4223194 5680072 3072794 6332179 9415343 565570 1292949 1765140"
        },
        {
          "id": "para-a36683cd143869fb53276c67908bf4ac",
          "text": "The anchors hold markers site-9005324-06. 2976528: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 5840763: The sandbank shifts south after storms, closing a channel that once reached the estuary. 1421727: The sandbank shifts south after storms, closing a channel that once reached the estuary. 8684880: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 925287 2567293 726091 6968689 6036900 5447877 4014384 926338 6876737 5781036 9001882 9597952"
        },
        {
          "id": "para-86ef3f8f14ce95422199a7c04f16e36b",
          "text": "The anchors hold markers site-9005324-07. 1362518: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 626915: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7093640: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 6954601: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 3423838 9367166 8128467 3068614 1347767 865628"
        },
        {
          "id": "para-1d4c18cef6ff06ac593377120e42abac",
          "text": "The anchors hold markers site-9005324-08. 6178650: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 5795299: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 8223407: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 1640353: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 635767 4191814 5917349 7174091 7869424 9688939 5488273 992412 9616085 3319496 1119199 5293317"
        }
      ]
    }
  ],
  "allocation_slots": {
    "q-a-1": {
      "question_id": "unit-2e5e7d1bcc98beac45c7a7d644860938",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-2": {
      "question_id": "unit-bb161df78e86063e2cedb720087088bd",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-3": {
      "question_id": "unit-b3c705eb141e3bd7bc1a38497e56be57",
      "reading_operation": "Resolve a referring expression or interpret a cohesive link."
    },
    "q-a-4": {
      "question_id": "unit-3fa9271d9312628a0c89ad5422f317ae",
      "reading_operation": "Identify the main message or summarize the text as a whole."
    },
    "q-a-5": {
      "question_id": "unit-61ad98b13a41573ca5df6c8b759e372d",
      "reading_operation": "Explain the relationship between a claim, reason, and evidence using the text."
    },
    "q-a-6": {
      "question_id": "unit-93d8ba0ae796854ea71092487c7e2cb3",
      "reading_operation": "Identify the function, order, or relationship of parts of the discourse."
    },
    "q-a-7": {
      "question_id": "unit-a2820cae9533372b74d27ad778b8b118",
      "reading_operation": "Identify the author's position or communicative intent from textual evidence."
    },
    "q-a-8": {
      "question_id": "unit-e65f6c510b4f1e56d501c4811472f9c0",
      "reading_operation": "Derive a warranted implication from textual clues."
    },
    "q-a-9": {
      "question_id": "unit-bfbe1c0f4384a2abfd9500531eda0a12",
      "reading_operation": "Integrate information from separated parts of the same passage into a single supported interpretation."
    },
    "q-a-10": {
      "question_id": "unit-835b5576706a3f80c555939fd889dca3",
      "reading_operation": "Use surrounding language to determine the intended sense of a word or phrase."
    }
  }
}
```

## Independent answers

### 2026-12-28 19:56:12 +0330 · review · independent-answers

[Event 29](events/000029-20261228-195612+0330-review-independent-answers.json)

```
[
  {
    "unit_id": "unit-2e5e7d1bcc98beac45c7a7d644860938",
    "answer": "site-9005324-00",
    "evidence": {
      "anchors": [
        {
          "id": "span-55b917765f8fde0aaa6f5f8fa74fd433",
          "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
          "paragraph_id": "para-f59215f5383b41242a030313f2d3f7ed",
          "start": 25,
          "end": 40,
          "text": "site-9005324-00"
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
      "site-9005324-00"
    ],
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-bb161df78e86063e2cedb720087088bd",
    "answer": "site-9005324-01",
    "evidence": {
      "anchors": [
        {
          "id": "span-c21e6c89f191fa4dc74aca34247014e7",
          "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
          "paragraph_id": "para-f59215f5383b41242a030313f2d3f7ed",
          "start": 42,
          "end": 57,
          "text": "site-9005324-01"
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
      "site-9005324-01"
    ],
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-b3c705eb141e3bd7bc1a38497e56be57",
    "answer": "option-397eed81d1e445ed6fedd7ad3b22e421",
    "evidence": {
      "anchors": [
        {
          "id": "expression-0de6193a70bb35de47cd038c8a1e9db4",
          "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
          "paragraph_id": "para-89f5875f98458f48af4ff6b5730d7e8a",
          "start": 42,
          "end": 46,
          "text": "They"
        },
        {
          "id": "option-397eed81d1e445ed6fedd7ad3b22e421",
          "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
          "paragraph_id": "para-89f5875f98458f48af4ff6b5730d7e8a",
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
        "option": "option-397eed81d1e445ed6fedd7ad3b22e421",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-7c208a378845816be66dccc8cbf6d806",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-7577bbe0beb2f5b8028d815f46112be1",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-9b562411e3e088f64b641b50a271637d",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-397eed81d1e445ed6fedd7ad3b22e421",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-3fa9271d9312628a0c89ad5422f317ae",
    "answer": "option-e1f391e3882145e74aac3feec7074d6d",
    "evidence": {
      "anchors": [
        {
          "id": "span-a31e6a3a7fed615e1d3834b03e9c79fd",
          "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
          "paragraph_id": "para-3e504150d93550d75b9d5a11870f430f",
          "start": 25,
          "end": 40,
          "text": "site-9005324-03"
        },
        {
          "id": "span-49606279656ea173583b5d8013ef4851",
          "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
          "paragraph_id": "para-9e0c9103801a28714e82e3732aad9367",
          "start": 0,
          "end": 40,
          "text": "The anchors hold markers site-9005324-05"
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
        "option": "option-e1f391e3882145e74aac3feec7074d6d",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-b5b302adb40e3e2f670fb59b096afc2c",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-0cfd2481ae8c612c735071f68cf546a2",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-ea2243bedbf29578849f7891543027b9",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-e1f391e3882145e74aac3feec7074d6d",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-61ad98b13a41573ca5df6c8b759e372d",
    "answer": "option-335e2b55e3d2449f7a40daa8995c1c2e",
    "evidence": {
      "anchors": [
        {
          "id": "span-9db2533706f00cf3d7fa2646c612f84e",
          "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
          "paragraph_id": "para-dbe471e85603e5f8abd3c7cc7df06e44",
          "start": 25,
          "end": 40,
          "text": "site-9005324-04"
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
        "option": "option-335e2b55e3d2449f7a40daa8995c1c2e",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-87c0b85c34d21dd37c5ae559ab05539a",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-eae7734be9a1f82f14790c24be9a256b",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-c106eacd1be2638df6134f126058416d",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-335e2b55e3d2449f7a40daa8995c1c2e",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-93d8ba0ae796854ea71092487c7e2cb3",
    "answer": "option-87c0b85c34d21dd37c5ae559ab05539a",
    "evidence": {
      "anchors": [
        {
          "id": "span-3983907d46eac2fdaa7659ac04b689b6",
          "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
          "paragraph_id": "para-9e0c9103801a28714e82e3732aad9367",
          "start": 25,
          "end": 40,
          "text": "site-9005324-05"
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
        "option": "option-335e2b55e3d2449f7a40daa8995c1c2e",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-87c0b85c34d21dd37c5ae559ab05539a",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-eae7734be9a1f82f14790c24be9a256b",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-c106eacd1be2638df6134f126058416d",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-87c0b85c34d21dd37c5ae559ab05539a",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-a2820cae9533372b74d27ad778b8b118",
    "answer": "option-cd3592b4dbe0347931f95de534211b8f",
    "evidence": {
      "anchors": [
        {
          "id": "span-6d2a91341ff80be394d37aee022d4065",
          "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
          "paragraph_id": "para-a36683cd143869fb53276c67908bf4ac",
          "start": 25,
          "end": 40,
          "text": "site-9005324-06"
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
        "option": "option-a5f30bcced9e016b04bd4c91dab3c98e",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-89e48f4e9fa6c5b18755b606c5eeb54e",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-cd3592b4dbe0347931f95de534211b8f",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-96cf5994dc2cbcd72ec3a483c3cd75bd",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-cd3592b4dbe0347931f95de534211b8f",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-e65f6c510b4f1e56d501c4811472f9c0",
    "answer": "option-96cf5994dc2cbcd72ec3a483c3cd75bd",
    "evidence": {
      "anchors": [
        {
          "id": "span-2963702f6e85c335f7dcaa7b0f1a1a1f",
          "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
          "paragraph_id": "para-86ef3f8f14ce95422199a7c04f16e36b",
          "start": 25,
          "end": 40,
          "text": "site-9005324-07"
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
        "option": "option-a5f30bcced9e016b04bd4c91dab3c98e",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-89e48f4e9fa6c5b18755b606c5eeb54e",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-cd3592b4dbe0347931f95de534211b8f",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-96cf5994dc2cbcd72ec3a483c3cd75bd",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-96cf5994dc2cbcd72ec3a483c3cd75bd",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-bfbe1c0f4384a2abfd9500531eda0a12",
    "answer": "option-f23c21a835a2f87b460a3ec5f311c552",
    "evidence": {
      "anchors": [
        {
          "id": "span-a5681b3c7fcb321302768ede418d4ac8",
          "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
          "paragraph_id": "para-1d4c18cef6ff06ac593377120e42abac",
          "start": 25,
          "end": 40,
          "text": "site-9005324-08"
        },
        {
          "id": "span-dc4913161caa1609a6b8ac6aebc6a1ec",
          "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
          "paragraph_id": "para-89f5875f98458f48af4ff6b5730d7e8a",
          "start": 0,
          "end": 40,
          "text": "The anchors hold markers site-9005324-02"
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
        "option": "option-f23c21a835a2f87b460a3ec5f311c552",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-d6b233017cba17289f13fe6c240022a4",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-29e6569412b96ac56419c178d6231227",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-66788f4a06181377b2f36f79622174ee",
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
          "paragraph": "para-1d4c18cef6ff06ac593377120e42abac",
          "contribution": "Synthetic contribution from i."
        },
        {
          "paragraph": "para-89f5875f98458f48af4ff6b5730d7e8a",
          "contribution": "Synthetic contribution from b."
        }
      ],
      "explanation": "Synthetic fixture combines the specified contributions."
    },
    "author_answer": "option-f23c21a835a2f87b460a3ec5f311c552",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-835b5576706a3f80c555939fd889dca3",
    "answer": "option-2d1f31e7c04daf05d0d5bc1fa8dcbd0e",
    "evidence": {
      "anchors": [
        {
          "id": "span-7e7e9525182f087fe336d81bff0ba620",
          "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
          "paragraph_id": "para-f59215f5383b41242a030313f2d3f7ed",
          "start": 59,
          "end": 74,
          "text": "site-9005324-09"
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
        "option": "option-2d1f31e7c04daf05d0d5bc1fa8dcbd0e",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-457c768754ef435395949cdd8889c902",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-3b6ce149e95766dabfc05c544a07c1eb",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-87515869ef679d0359bb94f42fe0f679",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-2d1f31e7c04daf05d0d5bc1fa8dcbd0e",
    "key_agreement": true,
    "evidence_validation": "passed"
  }
]
```

### 2026-12-28 19:56:13 +0330 · review · independent-answers

[Event 48](events/000048-20261228-195613+0330-review-independent-answers.json)

```
[
  {
    "unit_id": "unit-2e5e7d1bcc98beac45c7a7d644860938",
    "answer": "site-9005324-00",
    "evidence": {
      "anchors": [
        {
          "id": "span-9dabfadaadcb9eebd4110708ab437a23",
          "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
          "paragraph_id": "para-f59215f5383b41242a030313f2d3f7ed",
          "start": 25,
          "end": 40,
          "text": "site-9005324-00"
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
      "site-9005324-00"
    ],
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-bb161df78e86063e2cedb720087088bd",
    "answer": "site-9005324-01",
    "evidence": {
      "anchors": [
        {
          "id": "span-89cb92ca8061f5edd03a7236812b4769",
          "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
          "paragraph_id": "para-f59215f5383b41242a030313f2d3f7ed",
          "start": 42,
          "end": 57,
          "text": "site-9005324-01"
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
      "site-9005324-01"
    ],
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-b3c705eb141e3bd7bc1a38497e56be57",
    "answer": "option-397eed81d1e445ed6fedd7ad3b22e421",
    "evidence": {
      "anchors": [
        {
          "id": "expression-0de6193a70bb35de47cd038c8a1e9db4",
          "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
          "paragraph_id": "para-89f5875f98458f48af4ff6b5730d7e8a",
          "start": 42,
          "end": 46,
          "text": "They"
        },
        {
          "id": "option-397eed81d1e445ed6fedd7ad3b22e421",
          "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
          "paragraph_id": "para-89f5875f98458f48af4ff6b5730d7e8a",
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
        "option": "option-397eed81d1e445ed6fedd7ad3b22e421",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-7c208a378845816be66dccc8cbf6d806",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-7577bbe0beb2f5b8028d815f46112be1",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-9b562411e3e088f64b641b50a271637d",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-397eed81d1e445ed6fedd7ad3b22e421",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-3fa9271d9312628a0c89ad5422f317ae",
    "answer": "option-e1f391e3882145e74aac3feec7074d6d",
    "evidence": {
      "anchors": [
        {
          "id": "span-646fd2e2bef108f03477c24c20832398",
          "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
          "paragraph_id": "para-3e504150d93550d75b9d5a11870f430f",
          "start": 25,
          "end": 40,
          "text": "site-9005324-03"
        },
        {
          "id": "span-687b0ea1166bcd6a841e5b6e18fcae30",
          "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
          "paragraph_id": "para-9e0c9103801a28714e82e3732aad9367",
          "start": 0,
          "end": 40,
          "text": "The anchors hold markers site-9005324-05"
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
        "option": "option-e1f391e3882145e74aac3feec7074d6d",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-b5b302adb40e3e2f670fb59b096afc2c",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-0cfd2481ae8c612c735071f68cf546a2",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-ea2243bedbf29578849f7891543027b9",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-e1f391e3882145e74aac3feec7074d6d",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-61ad98b13a41573ca5df6c8b759e372d",
    "answer": "option-335e2b55e3d2449f7a40daa8995c1c2e",
    "evidence": {
      "anchors": [
        {
          "id": "span-fca2da51eb2e64ce02d2183a70f1629d",
          "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
          "paragraph_id": "para-dbe471e85603e5f8abd3c7cc7df06e44",
          "start": 25,
          "end": 40,
          "text": "site-9005324-04"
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
        "option": "option-335e2b55e3d2449f7a40daa8995c1c2e",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-87c0b85c34d21dd37c5ae559ab05539a",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-eae7734be9a1f82f14790c24be9a256b",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-c106eacd1be2638df6134f126058416d",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-335e2b55e3d2449f7a40daa8995c1c2e",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-93d8ba0ae796854ea71092487c7e2cb3",
    "answer": "option-87c0b85c34d21dd37c5ae559ab05539a",
    "evidence": {
      "anchors": [
        {
          "id": "span-e7a7c57e7fa9fc9375477fa9388f17bc",
          "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
          "paragraph_id": "para-9e0c9103801a28714e82e3732aad9367",
          "start": 25,
          "end": 40,
          "text": "site-9005324-05"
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
        "option": "option-335e2b55e3d2449f7a40daa8995c1c2e",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-87c0b85c34d21dd37c5ae559ab05539a",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-eae7734be9a1f82f14790c24be9a256b",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-c106eacd1be2638df6134f126058416d",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-87c0b85c34d21dd37c5ae559ab05539a",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-a2820cae9533372b74d27ad778b8b118",
    "answer": "option-cd3592b4dbe0347931f95de534211b8f",
    "evidence": {
      "anchors": [
        {
          "id": "span-a0b408be27e4f30ec0bdefb2f90f5dbc",
          "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
          "paragraph_id": "para-a36683cd143869fb53276c67908bf4ac",
          "start": 25,
          "end": 40,
          "text": "site-9005324-06"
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
        "option": "option-a5f30bcced9e016b04bd4c91dab3c98e",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-89e48f4e9fa6c5b18755b606c5eeb54e",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-cd3592b4dbe0347931f95de534211b8f",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-96cf5994dc2cbcd72ec3a483c3cd75bd",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-cd3592b4dbe0347931f95de534211b8f",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-e65f6c510b4f1e56d501c4811472f9c0",
    "answer": "option-96cf5994dc2cbcd72ec3a483c3cd75bd",
    "evidence": {
      "anchors": [
        {
          "id": "span-436550817c26b4acbfff6d7bc1cbb728",
          "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
          "paragraph_id": "para-86ef3f8f14ce95422199a7c04f16e36b",
          "start": 25,
          "end": 40,
          "text": "site-9005324-07"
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
        "option": "option-a5f30bcced9e016b04bd4c91dab3c98e",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-89e48f4e9fa6c5b18755b606c5eeb54e",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-cd3592b4dbe0347931f95de534211b8f",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-96cf5994dc2cbcd72ec3a483c3cd75bd",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-96cf5994dc2cbcd72ec3a483c3cd75bd",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-bfbe1c0f4384a2abfd9500531eda0a12",
    "answer": "option-f23c21a835a2f87b460a3ec5f311c552",
    "evidence": {
      "anchors": [
        {
          "id": "span-bda962b976c00747ed880111a0400b14",
          "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
          "paragraph_id": "para-1d4c18cef6ff06ac593377120e42abac",
          "start": 25,
          "end": 40,
          "text": "site-9005324-08"
        },
        {
          "id": "span-ff908215e9b2cb786eb7f9fa9ca0c31e",
          "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
          "paragraph_id": "para-89f5875f98458f48af4ff6b5730d7e8a",
          "start": 0,
          "end": 40,
          "text": "The anchors hold markers site-9005324-02"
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
        "option": "option-f23c21a835a2f87b460a3ec5f311c552",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-d6b233017cba17289f13fe6c240022a4",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-29e6569412b96ac56419c178d6231227",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-66788f4a06181377b2f36f79622174ee",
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
          "paragraph": "para-1d4c18cef6ff06ac593377120e42abac",
          "contribution": "Synthetic contribution from i."
        },
        {
          "paragraph": "para-89f5875f98458f48af4ff6b5730d7e8a",
          "contribution": "Synthetic contribution from b."
        }
      ],
      "explanation": "Synthetic fixture combines the specified contributions."
    },
    "author_answer": "option-f23c21a835a2f87b460a3ec5f311c552",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-835b5576706a3f80c555939fd889dca3",
    "answer": "option-2d1f31e7c04daf05d0d5bc1fa8dcbd0e",
    "evidence": {
      "anchors": [
        {
          "id": "span-7abf2c94018e0ec4d58d175b1c953a83",
          "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
          "paragraph_id": "para-f59215f5383b41242a030313f2d3f7ed",
          "start": 59,
          "end": 74,
          "text": "site-9005324-09"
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
        "option": "option-2d1f31e7c04daf05d0d5bc1fa8dcbd0e",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-457c768754ef435395949cdd8889c902",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-3b6ce149e95766dabfc05c544a07c1eb",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-87515869ef679d0359bb94f42fe0f679",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-2d1f31e7c04daf05d0d5bc1fa8dcbd0e",
    "key_agreement": true,
    "evidence_validation": "passed"
  }
]
```

### 2026-12-28 19:56:13 +0330 · review · independent-answers

[Event 68](events/000068-20261228-195613+0330-review-independent-answers.json)

```
[
  {
    "unit_id": "unit-2e5e7d1bcc98beac45c7a7d644860938",
    "answer": "site-9005324-00",
    "evidence": {
      "anchors": [
        {
          "id": "span-caad9934fbfbee8f330ebcb6f0dd804f",
          "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
          "paragraph_id": "para-f59215f5383b41242a030313f2d3f7ed",
          "start": 25,
          "end": 40,
          "text": "site-9005324-00"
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
      "site-9005324-00"
    ],
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-bb161df78e86063e2cedb720087088bd",
    "answer": "site-9005324-01",
    "evidence": {
      "anchors": [
        {
          "id": "span-cfc2580ad5e45341f4b595e326e0d42b",
          "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
          "paragraph_id": "para-f59215f5383b41242a030313f2d3f7ed",
          "start": 42,
          "end": 57,
          "text": "site-9005324-01"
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
      "site-9005324-01"
    ],
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-b3c705eb141e3bd7bc1a38497e56be57",
    "answer": "option-397eed81d1e445ed6fedd7ad3b22e421",
    "evidence": {
      "anchors": [
        {
          "id": "expression-0de6193a70bb35de47cd038c8a1e9db4",
          "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
          "paragraph_id": "para-89f5875f98458f48af4ff6b5730d7e8a",
          "start": 42,
          "end": 46,
          "text": "They"
        },
        {
          "id": "option-397eed81d1e445ed6fedd7ad3b22e421",
          "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
          "paragraph_id": "para-89f5875f98458f48af4ff6b5730d7e8a",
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
        "option": "option-397eed81d1e445ed6fedd7ad3b22e421",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-7c208a378845816be66dccc8cbf6d806",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-7577bbe0beb2f5b8028d815f46112be1",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-9b562411e3e088f64b641b50a271637d",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-397eed81d1e445ed6fedd7ad3b22e421",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-3fa9271d9312628a0c89ad5422f317ae",
    "answer": "option-e1f391e3882145e74aac3feec7074d6d",
    "evidence": {
      "anchors": [
        {
          "id": "span-77acce402d12b2fe366916088b8276df",
          "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
          "paragraph_id": "para-3e504150d93550d75b9d5a11870f430f",
          "start": 25,
          "end": 40,
          "text": "site-9005324-03"
        },
        {
          "id": "span-75e53ce4f04fbf47c0b5767cc71024e9",
          "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
          "paragraph_id": "para-9e0c9103801a28714e82e3732aad9367",
          "start": 0,
          "end": 40,
          "text": "The anchors hold markers site-9005324-05"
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
        "option": "option-e1f391e3882145e74aac3feec7074d6d",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-b5b302adb40e3e2f670fb59b096afc2c",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-0cfd2481ae8c612c735071f68cf546a2",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-ea2243bedbf29578849f7891543027b9",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-e1f391e3882145e74aac3feec7074d6d",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-61ad98b13a41573ca5df6c8b759e372d",
    "answer": "option-335e2b55e3d2449f7a40daa8995c1c2e",
    "evidence": {
      "anchors": [
        {
          "id": "span-74a80929f5d731f43cc5aac759e387b6",
          "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
          "paragraph_id": "para-dbe471e85603e5f8abd3c7cc7df06e44",
          "start": 25,
          "end": 40,
          "text": "site-9005324-04"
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
        "option": "option-335e2b55e3d2449f7a40daa8995c1c2e",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-87c0b85c34d21dd37c5ae559ab05539a",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-eae7734be9a1f82f14790c24be9a256b",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-c106eacd1be2638df6134f126058416d",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-335e2b55e3d2449f7a40daa8995c1c2e",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-93d8ba0ae796854ea71092487c7e2cb3",
    "answer": "option-87c0b85c34d21dd37c5ae559ab05539a",
    "evidence": {
      "anchors": [
        {
          "id": "span-543a6278acfb3975aff0a5b3299b638f",
          "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
          "paragraph_id": "para-9e0c9103801a28714e82e3732aad9367",
          "start": 25,
          "end": 40,
          "text": "site-9005324-05"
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
        "option": "option-335e2b55e3d2449f7a40daa8995c1c2e",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-87c0b85c34d21dd37c5ae559ab05539a",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-eae7734be9a1f82f14790c24be9a256b",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-c106eacd1be2638df6134f126058416d",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-87c0b85c34d21dd37c5ae559ab05539a",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-a2820cae9533372b74d27ad778b8b118",
    "answer": "option-cd3592b4dbe0347931f95de534211b8f",
    "evidence": {
      "anchors": [
        {
          "id": "span-bfe4acdd7ec6ecba93bddb570fe7bf1a",
          "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
          "paragraph_id": "para-a36683cd143869fb53276c67908bf4ac",
          "start": 25,
          "end": 40,
          "text": "site-9005324-06"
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
        "option": "option-a5f30bcced9e016b04bd4c91dab3c98e",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-89e48f4e9fa6c5b18755b606c5eeb54e",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-cd3592b4dbe0347931f95de534211b8f",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-96cf5994dc2cbcd72ec3a483c3cd75bd",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-cd3592b4dbe0347931f95de534211b8f",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-e65f6c510b4f1e56d501c4811472f9c0",
    "answer": "option-96cf5994dc2cbcd72ec3a483c3cd75bd",
    "evidence": {
      "anchors": [
        {
          "id": "span-3b52436abe9405c5d2ce2b50f4122473",
          "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
          "paragraph_id": "para-86ef3f8f14ce95422199a7c04f16e36b",
          "start": 25,
          "end": 40,
          "text": "site-9005324-07"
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
        "option": "option-a5f30bcced9e016b04bd4c91dab3c98e",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-89e48f4e9fa6c5b18755b606c5eeb54e",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-cd3592b4dbe0347931f95de534211b8f",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-96cf5994dc2cbcd72ec3a483c3cd75bd",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-96cf5994dc2cbcd72ec3a483c3cd75bd",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-bfbe1c0f4384a2abfd9500531eda0a12",
    "answer": "option-f23c21a835a2f87b460a3ec5f311c552",
    "evidence": {
      "anchors": [
        {
          "id": "span-d9c8bc047d03f30d49aaac8226371da7",
          "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
          "paragraph_id": "para-1d4c18cef6ff06ac593377120e42abac",
          "start": 25,
          "end": 40,
          "text": "site-9005324-08"
        },
        {
          "id": "span-f798231c60e742c3aa1acd62d2121c94",
          "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
          "paragraph_id": "para-89f5875f98458f48af4ff6b5730d7e8a",
          "start": 0,
          "end": 40,
          "text": "The anchors hold markers site-9005324-02"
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
        "option": "option-f23c21a835a2f87b460a3ec5f311c552",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-d6b233017cba17289f13fe6c240022a4",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-29e6569412b96ac56419c178d6231227",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-66788f4a06181377b2f36f79622174ee",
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
          "paragraph": "para-1d4c18cef6ff06ac593377120e42abac",
          "contribution": "Synthetic contribution from i."
        },
        {
          "paragraph": "para-89f5875f98458f48af4ff6b5730d7e8a",
          "contribution": "Synthetic contribution from b."
        }
      ],
      "explanation": "Synthetic fixture combines the specified contributions."
    },
    "author_answer": "option-f23c21a835a2f87b460a3ec5f311c552",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-835b5576706a3f80c555939fd889dca3",
    "answer": "option-2d1f31e7c04daf05d0d5bc1fa8dcbd0e",
    "evidence": {
      "anchors": [
        {
          "id": "span-8651631d1247e7c9747a01f25ac99725",
          "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
          "paragraph_id": "para-f59215f5383b41242a030313f2d3f7ed",
          "start": 59,
          "end": 74,
          "text": "site-9005324-09"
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
        "option": "option-2d1f31e7c04daf05d0d5bc1fa8dcbd0e",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-457c768754ef435395949cdd8889c902",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-3b6ce149e95766dabfc05c544a07c1eb",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-87515869ef679d0359bb94f42fe0f679",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-2d1f31e7c04daf05d0d5bc1fa8dcbd0e",
    "key_agreement": true,
    "evidence_validation": "passed"
  }
]
```

## Reviews

### 2026-12-28 19:56:12 +0330 · review · operation-started

[Event 24](events/000024-20261228-195612+0330-review-operation-started.json)

```
{
  "module_id": "0647e3a4-048b-41e4-8b70-8ae9efbfaa70",
  "operation": "review",
  "request": {
    "public": {
      "passages": [
        {
          "id": "passage-3567c8db0085f368c17e9b77614dd43f",
          "slot": "passage-a",
          "band": "C1",
          "genre": "analytical_essay",
          "topic": "public communication",
          "purpose": "information_and_argument",
          "title": "site-9005324",
          "paragraphs": [
            {
              "id": "para-f59215f5383b41242a030313f2d3f7ed",
              "ref": "a",
              "text": "The anchors hold markers site-9005324-00, site-9005324-01, site-9005324-09. 557213: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4582713: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2511646: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 797876: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4448679 7282165 7793866 7581720 9247265 7445805"
            },
            {
              "id": "para-89f5875f98458f48af4ff6b5730d7e8a",
              "ref": "b",
              "text": "The anchors hold markers site-9005324-02. They are sunk. The ropes and the sails are dry, and the oars are ready. 8542871: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 9500070: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3042016: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 7665785 3812425 6720757 9629415 3599035 3840624 2236185 6591009 9919030 5280054 71604 5277749 6840657 2945802"
            },
            {
              "id": "para-8c0312ab53cd9f5a1bd615776d05ec9f",
              "ref": "c",
              "text": "The anchors hold markers site-9005324-02. 3447435: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 9266140: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3701833: The sandbank shifts south after storms, closing a channel that once reached the estuary. 1606148: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 2592073 6557317 169708 7175775 1122556 3886040 2050662 5472918 8925170 5426207 5683672"
            },
            {
              "id": "para-3e504150d93550d75b9d5a11870f430f",
              "ref": "d",
              "text": "The anchors hold markers site-9005324-03. 7265559: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 8837724: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 4216459: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 4168636: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 9956257 2096918 1758174 3778636 8993691 2692771 8469914 9043720 2684521 6148130 8536526 2733887 6711454"
            },
            {
              "id": "para-dbe471e85603e5f8abd3c7cc7df06e44",
              "ref": "e",
              "text": "The anchors hold markers site-9005324-04. 2094423: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 3212562: The sandbank shifts south after storms, closing a channel that once reached the estuary. 6789057: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 1246634: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 8215322 7220161 13175 7582573 931523 5386248 821232 9122674 8485605 1435797 613816 4297123 9951552"
            },
            {
              "id": "para-9e0c9103801a28714e82e3732aad9367",
              "ref": "f",
              "text": "The anchors hold markers site-9005324-05. 6798120: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1628977: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3059588: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 8498254: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4223194 5680072 3072794 6332179 9415343 565570 1292949 1765140"
            },
            {
              "id": "para-a36683cd143869fb53276c67908bf4ac",
              "ref": "g",
              "text": "The anchors hold markers site-9005324-06. 2976528: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 5840763: The sandbank shifts south after storms, closing a channel that once reached the estuary. 1421727: The sandbank shifts south after storms, closing a channel that once reached the estuary. 8684880: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 925287 2567293 726091 6968689 6036900 5447877 4014384 926338 6876737 5781036 9001882 9597952"
            },
            {
              "id": "para-86ef3f8f14ce95422199a7c04f16e36b",
              "ref": "h",
              "text": "The anchors hold markers site-9005324-07. 1362518: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 626915: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7093640: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 6954601: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 3423838 9367166 8128467 3068614 1347767 865628"
            },
            {
              "id": "para-1d4c18cef6ff06ac593377120e42abac",
              "ref": "i",
              "text": "The anchors hold markers site-9005324-08. 6178650: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 5795299: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 8223407: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 1640353: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 635767 4191814 5917349 7174091 7869424 9688939 5488273 992412 9616085 3319496 1119199 5293317"
            }
          ],
          "groups": [
            {
              "ref": "g-d",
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
                  "ref": "d",
                  "text": "Option d"
                },
                {
                  "ref": "c",
                  "text": "Option c"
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
                }
              ],
              "instructions": "Complete the task.",
              "headers": "[redacted]"
            }
          ],
          "sentences": [
            {
              "ref": "a",
              "text": "[a1] The anchors hold markers site-9005324-00, site-9005324-01, site-9005324-09. [a2] 557213: The sandbank shifts south after storms, closing a channel that once reached the estuary. [a3] 4582713: The sandbank shifts south after storms, closing a channel that once reached the estuary. [a4] 2511646: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [a5] 797876: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. [a6] 4448679 7282165 7793866 7581720 9247265 7445805"
            },
            {
              "ref": "b",
              "text": "[b1] The anchors hold markers site-9005324-02. [b2] They are sunk. [b3] The ropes and the sails are dry, and the oars are ready. [b4] 8542871: Buoys remain useful after sunset because reflective panels catch a flashlight beam. [b5] 9500070: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [b6] 3042016: Buoys remain useful after sunset because reflective panels catch a flashlight beam. [b7] 7665785 3812425 6720757 9629415 3599035 3840624 2236185 6591009 9919030 5280054 71604 5277749 6840657 2945802"
            },
            {
              "ref": "c",
              "text": "[c1] The anchors hold markers site-9005324-02. [c2] 3447435: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. [c3] 9266140: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [c4] 3701833: The sandbank shifts south after storms, closing a channel that once reached the estuary. [c5] 1606148: Buoys remain useful after sunset because reflective panels catch a flashlight beam. [c6] 2592073 6557317 169708 7175775 1122556 3886040 2050662 5472918 8925170 5426207 5683672"
            },
            {
              "ref": "d",
              "text": "[d1] The anchors hold markers site-9005324-03. [d2] 7265559: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [d3] 8837724: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [d4] 4216459: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [d5] 4168636: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [d6] 9956257 2096918 1758174 3778636 8993691 2692771 8469914 9043720 2684521 6148130 8536526 2733887 6711454"
            },
            {
              "ref": "e",
              "text": "[e1] The anchors hold markers site-9005324-04. [e2] 2094423: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [e3] 3212562: The sandbank shifts south after storms, closing a channel that once reached the estuary. [e4] 6789057: Buoys remain useful after sunset because reflective panels catch a flashlight beam. [e5] 1246634: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. [e6] 8215322 7220161 13175 7582573 931523 5386248 821232 9122674 8485605 1435797 613816 4297123 9951552"
            },
            {
              "ref": "f",
              "text": "[f1] The anchors hold markers site-9005324-05. [f2] 6798120: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. [f3] 1628977: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [f4] 3059588: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. [f5] 8498254: The sandbank shifts south after storms, closing a channel that once reached the estuary. [f6] 4223194 5680072 3072794 6332179 9415343 565570 1292949 1765140"
            },
            {
              "ref": "g",
              "text": "[g1] The anchors hold markers site-9005324-06. [g2] 2976528: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [g3] 5840763: The sandbank shifts south after storms, closing a channel that once reached the estuary. [g4] 1421727: The sandbank shifts south after storms, closing a channel that once reached the estuary. [g5] 8684880: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [g6] 925287 2567293 726091 6968689 6036900 5447877 4014384 926338 6876737 5781036 9001882 9597952"
            },
            {
              "ref": "h",
              "text": "[h1] The anchors hold markers site-9005324-07. [h2] 1362518: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. [h3] 626915: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [h4] 7093640: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. [h5] 6954601: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [h6] 3423838 9367166 8128467 3068614 1347767 865628"
            },
            {
              "ref": "i",
              "text": "[i1] The anchors hold markers site-9005324-08. [i2] 6178650: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [i3] 5795299: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [i4] 8223407: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [i5] 1640353: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. [i6] 635767 4191814 5917349 7174091 7869424 9688939 5488273 992412 9616085 3319496 1119199 5293317"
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
          "passage_version": "beebaaffabb0cf5352d7e5a3a20168a0906ce05125e7aa38edb732097e83e49c"
        }
      ],
      "questions": [
        {
          "id": "unit-2e5e7d1bcc98beac45c7a7d644860938",
          "slot": "q-a-1",
          "family": "SHORT_ANSWER",
          "prompt": "What site-9005324 detail appears at number 1?",
          "competency": "R02",
          "passage": "passage-a",
          "difficulty": "A1",
          "max_words": 4,
          "contextual_scope": "opening"
        },
        {
          "id": "unit-bb161df78e86063e2cedb720087088bd",
          "slot": "q-a-2",
          "family": "SHORT_ANSWER",
          "prompt": "What site-9005324 detail appears at number 2?",
          "competency": "R02",
          "passage": "passage-a",
          "difficulty": "A1",
          "max_words": 4,
          "contextual_scope": "opening"
        },
        {
          "id": "unit-b3c705eb141e3bd7bc1a38497e56be57",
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
              "ref": "c",
              "text": "the sails"
            },
            {
              "ref": "b",
              "text": "The ropes"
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
          "id": "unit-3fa9271d9312628a0c89ad5422f317ae",
          "slot": "q-a-4",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-9005324 detail appears at number 4?",
          "competency": "R01",
          "passage": "passage-a",
          "difficulty": "B1",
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
          "contextual_scope": "whole_passage"
        },
        {
          "id": "unit-61ad98b13a41573ca5df6c8b759e372d",
          "slot": "q-a-5",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-9005324 detail appears at number 5?",
          "competency": "R08",
          "passage": "passage-a",
          "difficulty": "B2",
          "group": "g-d",
          "contextual_scope": "contextual"
        },
        {
          "id": "unit-93d8ba0ae796854ea71092487c7e2cb3",
          "slot": "q-a-6",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-9005324 detail appears at number 6?",
          "competency": "R05",
          "passage": "passage-a",
          "difficulty": "B2",
          "group": "g-d",
          "contextual_scope": "contextual"
        },
        {
          "id": "unit-a2820cae9533372b74d27ad778b8b118",
          "slot": "q-a-7",
          "family": "MATCHING_FEATURES",
          "prompt": "What site-9005324 detail appears at number 7?",
          "competency": "R07",
          "passage": "passage-a",
          "difficulty": "C1",
          "group": "g-e",
          "contextual_scope": "whole_passage_search"
        },
        {
          "id": "unit-e65f6c510b4f1e56d501c4811472f9c0",
          "slot": "q-a-8",
          "family": "MATCHING_FEATURES",
          "prompt": "What site-9005324 detail appears at number 8?",
          "competency": "R04",
          "passage": "passage-a",
          "difficulty": "C1",
          "group": "g-e",
          "contextual_scope": "contextual"
        },
        {
          "id": "unit-bfbe1c0f4384a2abfd9500531eda0a12",
          "slot": "q-a-9",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-9005324 detail appears at number 9?",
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
              "ref": "b",
              "text": "Option b"
            },
            {
              "ref": "a",
              "text": "Option a"
            }
          ],
          "contextual_scope": "cross_paragraph"
        },
        {
          "id": "unit-835b5576706a3f80c555939fd889dca3",
          "slot": "q-a-10",
          "family": "VOCABULARY_IN_CONTEXT",
          "prompt": "What site-9005324 detail appears at number 10?",
          "competency": "R03",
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
          "contextual_scope": "contextual"
        }
      ]
    }
  }
}
```

### 2026-12-28 19:56:12 +0330 · review · decoded-response

[Event 25](events/000025-20261228-195612+0330-review-decoded-response.json)

```
{
  "units": [
    {
      "family": "SHORT_ANSWER",
      "question": "q-a-1",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "site-9005324-00",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-9005324-00"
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
      "answer": "site-9005324-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-9005324-01"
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
            "text": "site-9005324-03"
          },
          {
            "paragraph": "f",
            "text": "The anchors hold markers site-9005324-05"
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
            "text": "site-9005324-04"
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
            "text": "site-9005324-05"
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
            "text": "site-9005324-06"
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
            "text": "site-9005324-07"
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
            "text": "site-9005324-08"
          },
          {
            "paragraph": "b",
            "text": "The anchors hold markers site-9005324-02"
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
            "text": "site-9005324-09"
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
      "dimension": "clarity",
      "affected": [
        "q-a-1"
      ],
      "severity": "major",
      "reason": "The prompt needs an explicit criterion."
    }
  ]
}
```

### 2026-12-28 19:56:12 +0330 · review · normalized-response

[Event 26](events/000026-20261228-195612+0330-review-normalized-response.json)

```
{
  "units": [
    {
      "family": "SHORT_ANSWER",
      "question": "q-a-1",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "site-9005324-00",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-9005324-00"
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
      "answer": "site-9005324-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-9005324-01"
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
            "text": "site-9005324-03"
          },
          {
            "paragraph": "f",
            "text": "The anchors hold markers site-9005324-05"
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
            "text": "site-9005324-04"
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
            "text": "site-9005324-05"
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
            "text": "site-9005324-06"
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
            "text": "site-9005324-07"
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
            "text": "site-9005324-08"
          },
          {
            "paragraph": "b",
            "text": "The anchors hold markers site-9005324-02"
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
            "text": "site-9005324-09"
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
      "dimension": "clarity",
      "affected": [
        "q-a-1"
      ],
      "severity": "major",
      "reason": "The prompt needs an explicit criterion."
    }
  ]
}
```

### 2026-12-28 19:56:12 +0330 · review · validated-response

[Event 27](events/000027-20261228-195612+0330-review-validated-response.json)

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
      "dimension": "clarity",
      "severity": "major",
      "affected": [
        "q-a-1"
      ],
      "reason": "The prompt needs an explicit criterion.",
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
      "answer": "site-9005324-00",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-9005324-00"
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
      "answer": "site-9005324-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-9005324-01"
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
            "text": "site-9005324-03"
          },
          {
            "paragraph": "f",
            "text": "The anchors hold markers site-9005324-05"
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
            "text": "site-9005324-04"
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
            "text": "site-9005324-05"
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
            "text": "site-9005324-06"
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
            "text": "site-9005324-07"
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
            "text": "site-9005324-08"
          },
          {
            "paragraph": "b",
            "text": "The anchors hold markers site-9005324-02"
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
            "text": "site-9005324-09"
          }
        ],
        "sentence_ids": []
      }
    }
  ]
}
```

### 2026-12-28 19:56:12 +0330 · review · canonical-review

[Event 30](events/000030-20261228-195612+0330-review-canonical-review.json)

```
{
  "contract_id": "reading-module-review",
  "contract_version": "2.6.0",
  "units": [
    {
      "unit_id": "unit-2e5e7d1bcc98beac45c7a7d644860938",
      "answer": "site-9005324-00",
      "evidence": {
        "anchors": [
          {
            "id": "span-55b917765f8fde0aaa6f5f8fa74fd433",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-f59215f5383b41242a030313f2d3f7ed",
            "start": 25,
            "end": 40,
            "text": "site-9005324-00"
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
      "unit_id": "unit-bb161df78e86063e2cedb720087088bd",
      "answer": "site-9005324-01",
      "evidence": {
        "anchors": [
          {
            "id": "span-c21e6c89f191fa4dc74aca34247014e7",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-f59215f5383b41242a030313f2d3f7ed",
            "start": 42,
            "end": 57,
            "text": "site-9005324-01"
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
      "unit_id": "unit-b3c705eb141e3bd7bc1a38497e56be57",
      "answer": "option-397eed81d1e445ed6fedd7ad3b22e421",
      "evidence": {
        "anchors": [
          {
            "id": "expression-0de6193a70bb35de47cd038c8a1e9db4",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-89f5875f98458f48af4ff6b5730d7e8a",
            "start": 42,
            "end": 46,
            "text": "They"
          },
          {
            "id": "option-397eed81d1e445ed6fedd7ad3b22e421",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-89f5875f98458f48af4ff6b5730d7e8a",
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
          "option": "option-397eed81d1e445ed6fedd7ad3b22e421",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-7c208a378845816be66dccc8cbf6d806",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-7577bbe0beb2f5b8028d815f46112be1",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-9b562411e3e088f64b641b50a271637d",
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
      "unit_id": "unit-3fa9271d9312628a0c89ad5422f317ae",
      "answer": "option-e1f391e3882145e74aac3feec7074d6d",
      "evidence": {
        "anchors": [
          {
            "id": "span-a31e6a3a7fed615e1d3834b03e9c79fd",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-3e504150d93550d75b9d5a11870f430f",
            "start": 25,
            "end": 40,
            "text": "site-9005324-03"
          },
          {
            "id": "span-49606279656ea173583b5d8013ef4851",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-9e0c9103801a28714e82e3732aad9367",
            "start": 0,
            "end": 40,
            "text": "The anchors hold markers site-9005324-05"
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
          "option": "option-e1f391e3882145e74aac3feec7074d6d",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-b5b302adb40e3e2f670fb59b096afc2c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-0cfd2481ae8c612c735071f68cf546a2",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-ea2243bedbf29578849f7891543027b9",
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
      "unit_id": "unit-61ad98b13a41573ca5df6c8b759e372d",
      "answer": "option-335e2b55e3d2449f7a40daa8995c1c2e",
      "evidence": {
        "anchors": [
          {
            "id": "span-9db2533706f00cf3d7fa2646c612f84e",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-dbe471e85603e5f8abd3c7cc7df06e44",
            "start": 25,
            "end": 40,
            "text": "site-9005324-04"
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
          "option": "option-335e2b55e3d2449f7a40daa8995c1c2e",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-87c0b85c34d21dd37c5ae559ab05539a",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-eae7734be9a1f82f14790c24be9a256b",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-c106eacd1be2638df6134f126058416d",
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
      "unit_id": "unit-93d8ba0ae796854ea71092487c7e2cb3",
      "answer": "option-87c0b85c34d21dd37c5ae559ab05539a",
      "evidence": {
        "anchors": [
          {
            "id": "span-3983907d46eac2fdaa7659ac04b689b6",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-9e0c9103801a28714e82e3732aad9367",
            "start": 25,
            "end": 40,
            "text": "site-9005324-05"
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
          "option": "option-335e2b55e3d2449f7a40daa8995c1c2e",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-87c0b85c34d21dd37c5ae559ab05539a",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-eae7734be9a1f82f14790c24be9a256b",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-c106eacd1be2638df6134f126058416d",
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
      "unit_id": "unit-a2820cae9533372b74d27ad778b8b118",
      "answer": "option-cd3592b4dbe0347931f95de534211b8f",
      "evidence": {
        "anchors": [
          {
            "id": "span-6d2a91341ff80be394d37aee022d4065",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-a36683cd143869fb53276c67908bf4ac",
            "start": 25,
            "end": 40,
            "text": "site-9005324-06"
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
          "option": "option-a5f30bcced9e016b04bd4c91dab3c98e",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-89e48f4e9fa6c5b18755b606c5eeb54e",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-cd3592b4dbe0347931f95de534211b8f",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-96cf5994dc2cbcd72ec3a483c3cd75bd",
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
      "unit_id": "unit-e65f6c510b4f1e56d501c4811472f9c0",
      "answer": "option-96cf5994dc2cbcd72ec3a483c3cd75bd",
      "evidence": {
        "anchors": [
          {
            "id": "span-2963702f6e85c335f7dcaa7b0f1a1a1f",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-86ef3f8f14ce95422199a7c04f16e36b",
            "start": 25,
            "end": 40,
            "text": "site-9005324-07"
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
          "option": "option-a5f30bcced9e016b04bd4c91dab3c98e",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-89e48f4e9fa6c5b18755b606c5eeb54e",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-cd3592b4dbe0347931f95de534211b8f",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-96cf5994dc2cbcd72ec3a483c3cd75bd",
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
      "unit_id": "unit-bfbe1c0f4384a2abfd9500531eda0a12",
      "answer": "option-f23c21a835a2f87b460a3ec5f311c552",
      "evidence": {
        "anchors": [
          {
            "id": "span-a5681b3c7fcb321302768ede418d4ac8",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-1d4c18cef6ff06ac593377120e42abac",
            "start": 25,
            "end": 40,
            "text": "site-9005324-08"
          },
          {
            "id": "span-dc4913161caa1609a6b8ac6aebc6a1ec",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-89f5875f98458f48af4ff6b5730d7e8a",
            "start": 0,
            "end": 40,
            "text": "The anchors hold markers site-9005324-02"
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
          "option": "option-f23c21a835a2f87b460a3ec5f311c552",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-d6b233017cba17289f13fe6c240022a4",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-29e6569412b96ac56419c178d6231227",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-66788f4a06181377b2f36f79622174ee",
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
            "paragraph": "para-1d4c18cef6ff06ac593377120e42abac",
            "contribution": "Synthetic contribution from i."
          },
          {
            "paragraph": "para-89f5875f98458f48af4ff6b5730d7e8a",
            "contribution": "Synthetic contribution from b."
          }
        ],
        "explanation": "Synthetic fixture combines the specified contributions."
      }
    },
    {
      "unit_id": "unit-835b5576706a3f80c555939fd889dca3",
      "answer": "option-2d1f31e7c04daf05d0d5bc1fa8dcbd0e",
      "evidence": {
        "anchors": [
          {
            "id": "span-7e7e9525182f087fe336d81bff0ba620",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-f59215f5383b41242a030313f2d3f7ed",
            "start": 59,
            "end": 74,
            "text": "site-9005324-09"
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
          "option": "option-2d1f31e7c04daf05d0d5bc1fa8dcbd0e",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-457c768754ef435395949cdd8889c902",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-3b6ce149e95766dabfc05c544a07c1eb",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-87515869ef679d0359bb94f42fe0f679",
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
      "dimension": "clarity",
      "affected_ids": [
        "unit-2e5e7d1bcc98beac45c7a7d644860938"
      ],
      "reason": "The prompt needs an explicit criterion.",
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
      "unit_id": "unit-2e5e7d1bcc98beac45c7a7d644860938",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-bb161df78e86063e2cedb720087088bd",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-b3c705eb141e3bd7bc1a38497e56be57",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-3fa9271d9312628a0c89ad5422f317ae",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-61ad98b13a41573ca5df6c8b759e372d",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-93d8ba0ae796854ea71092487c7e2cb3",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-a2820cae9533372b74d27ad778b8b118",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-e65f6c510b4f1e56d501c4811472f9c0",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-bfbe1c0f4384a2abfd9500531eda0a12",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-835b5576706a3f80c555939fd889dca3",
      "source": "reviewer_selected"
    }
  ]
}
```

### 2026-12-28 19:56:12 +0330 · review · question-dependencies

[Event 31](events/000031-20261228-195612+0330-review-question-dependencies.json)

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

### 2026-12-28 19:56:12 +0330 · review · operation-started

[Event 43](events/000043-20261228-195612+0330-review-operation-started.json)

```
{
  "module_id": "18eea34e-9990-4009-8a63-bc524b40763f",
  "operation": "review",
  "request": {
    "public": {
      "passages": [
        {
          "id": "passage-3567c8db0085f368c17e9b77614dd43f",
          "slot": "passage-a",
          "band": "C1",
          "genre": "analytical_essay",
          "topic": "public communication",
          "purpose": "information_and_argument",
          "title": "site-9005324",
          "paragraphs": [
            {
              "id": "para-f59215f5383b41242a030313f2d3f7ed",
              "ref": "a",
              "text": "The anchors hold markers site-9005324-00, site-9005324-01, site-9005324-09. 557213: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4582713: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2511646: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 797876: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4448679 7282165 7793866 7581720 9247265 7445805"
            },
            {
              "id": "para-89f5875f98458f48af4ff6b5730d7e8a",
              "ref": "b",
              "text": "The anchors hold markers site-9005324-02. They are sunk. The ropes and the sails are dry, and the oars are ready. 8542871: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 9500070: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3042016: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 7665785 3812425 6720757 9629415 3599035 3840624 2236185 6591009 9919030 5280054 71604 5277749 6840657 2945802"
            },
            {
              "id": "para-8c0312ab53cd9f5a1bd615776d05ec9f",
              "ref": "c",
              "text": "The anchors hold markers site-9005324-02. 3447435: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 9266140: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3701833: The sandbank shifts south after storms, closing a channel that once reached the estuary. 1606148: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 2592073 6557317 169708 7175775 1122556 3886040 2050662 5472918 8925170 5426207 5683672"
            },
            {
              "id": "para-3e504150d93550d75b9d5a11870f430f",
              "ref": "d",
              "text": "The anchors hold markers site-9005324-03. 7265559: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 8837724: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 4216459: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 4168636: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 9956257 2096918 1758174 3778636 8993691 2692771 8469914 9043720 2684521 6148130 8536526 2733887 6711454"
            },
            {
              "id": "para-dbe471e85603e5f8abd3c7cc7df06e44",
              "ref": "e",
              "text": "The anchors hold markers site-9005324-04. 2094423: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 3212562: The sandbank shifts south after storms, closing a channel that once reached the estuary. 6789057: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 1246634: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 8215322 7220161 13175 7582573 931523 5386248 821232 9122674 8485605 1435797 613816 4297123 9951552"
            },
            {
              "id": "para-9e0c9103801a28714e82e3732aad9367",
              "ref": "f",
              "text": "The anchors hold markers site-9005324-05. 6798120: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1628977: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3059588: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 8498254: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4223194 5680072 3072794 6332179 9415343 565570 1292949 1765140"
            },
            {
              "id": "para-a36683cd143869fb53276c67908bf4ac",
              "ref": "g",
              "text": "The anchors hold markers site-9005324-06. 2976528: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 5840763: The sandbank shifts south after storms, closing a channel that once reached the estuary. 1421727: The sandbank shifts south after storms, closing a channel that once reached the estuary. 8684880: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 925287 2567293 726091 6968689 6036900 5447877 4014384 926338 6876737 5781036 9001882 9597952"
            },
            {
              "id": "para-86ef3f8f14ce95422199a7c04f16e36b",
              "ref": "h",
              "text": "The anchors hold markers site-9005324-07. 1362518: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 626915: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7093640: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 6954601: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 3423838 9367166 8128467 3068614 1347767 865628"
            },
            {
              "id": "para-1d4c18cef6ff06ac593377120e42abac",
              "ref": "i",
              "text": "The anchors hold markers site-9005324-08. 6178650: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 5795299: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 8223407: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 1640353: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 635767 4191814 5917349 7174091 7869424 9688939 5488273 992412 9616085 3319496 1119199 5293317"
            }
          ],
          "groups": [
            {
              "ref": "g-d",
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
                  "ref": "d",
                  "text": "Option d"
                },
                {
                  "ref": "c",
                  "text": "Option c"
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
                }
              ],
              "instructions": "Complete the task.",
              "headers": "[redacted]"
            }
          ],
          "sentences": [
            {
              "ref": "a",
              "text": "[a1] The anchors hold markers site-9005324-00, site-9005324-01, site-9005324-09. [a2] 557213: The sandbank shifts south after storms, closing a channel that once reached the estuary. [a3] 4582713: The sandbank shifts south after storms, closing a channel that once reached the estuary. [a4] 2511646: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [a5] 797876: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. [a6] 4448679 7282165 7793866 7581720 9247265 7445805"
            },
            {
              "ref": "b",
              "text": "[b1] The anchors hold markers site-9005324-02. [b2] They are sunk. [b3] The ropes and the sails are dry, and the oars are ready. [b4] 8542871: Buoys remain useful after sunset because reflective panels catch a flashlight beam. [b5] 9500070: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [b6] 3042016: Buoys remain useful after sunset because reflective panels catch a flashlight beam. [b7] 7665785 3812425 6720757 9629415 3599035 3840624 2236185 6591009 9919030 5280054 71604 5277749 6840657 2945802"
            },
            {
              "ref": "c",
              "text": "[c1] The anchors hold markers site-9005324-02. [c2] 3447435: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. [c3] 9266140: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [c4] 3701833: The sandbank shifts south after storms, closing a channel that once reached the estuary. [c5] 1606148: Buoys remain useful after sunset because reflective panels catch a flashlight beam. [c6] 2592073 6557317 169708 7175775 1122556 3886040 2050662 5472918 8925170 5426207 5683672"
            },
            {
              "ref": "d",
              "text": "[d1] The anchors hold markers site-9005324-03. [d2] 7265559: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [d3] 8837724: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [d4] 4216459: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [d5] 4168636: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [d6] 9956257 2096918 1758174 3778636 8993691 2692771 8469914 9043720 2684521 6148130 8536526 2733887 6711454"
            },
            {
              "ref": "e",
              "text": "[e1] The anchors hold markers site-9005324-04. [e2] 2094423: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [e3] 3212562: The sandbank shifts south after storms, closing a channel that once reached the estuary. [e4] 6789057: Buoys remain useful after sunset because reflective panels catch a flashlight beam. [e5] 1246634: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. [e6] 8215322 7220161 13175 7582573 931523 5386248 821232 9122674 8485605 1435797 613816 4297123 9951552"
            },
            {
              "ref": "f",
              "text": "[f1] The anchors hold markers site-9005324-05. [f2] 6798120: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. [f3] 1628977: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [f4] 3059588: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. [f5] 8498254: The sandbank shifts south after storms, closing a channel that once reached the estuary. [f6] 4223194 5680072 3072794 6332179 9415343 565570 1292949 1765140"
            },
            {
              "ref": "g",
              "text": "[g1] The anchors hold markers site-9005324-06. [g2] 2976528: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [g3] 5840763: The sandbank shifts south after storms, closing a channel that once reached the estuary. [g4] 1421727: The sandbank shifts south after storms, closing a channel that once reached the estuary. [g5] 8684880: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [g6] 925287 2567293 726091 6968689 6036900 5447877 4014384 926338 6876737 5781036 9001882 9597952"
            },
            {
              "ref": "h",
              "text": "[h1] The anchors hold markers site-9005324-07. [h2] 1362518: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. [h3] 626915: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [h4] 7093640: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. [h5] 6954601: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [h6] 3423838 9367166 8128467 3068614 1347767 865628"
            },
            {
              "ref": "i",
              "text": "[i1] The anchors hold markers site-9005324-08. [i2] 6178650: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [i3] 5795299: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [i4] 8223407: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [i5] 1640353: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. [i6] 635767 4191814 5917349 7174091 7869424 9688939 5488273 992412 9616085 3319496 1119199 5293317"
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
          "passage_version": "beebaaffabb0cf5352d7e5a3a20168a0906ce05125e7aa38edb732097e83e49c"
        }
      ],
      "questions": [
        {
          "id": "unit-2e5e7d1bcc98beac45c7a7d644860938",
          "slot": "q-a-1",
          "family": "SHORT_ANSWER",
          "prompt": "What site-9005324 detail appears at number 1? Apply reading criterion 1.",
          "competency": "R02",
          "passage": "passage-a",
          "difficulty": "A1",
          "max_words": 4,
          "contextual_scope": "opening"
        },
        {
          "id": "unit-bb161df78e86063e2cedb720087088bd",
          "slot": "q-a-2",
          "family": "SHORT_ANSWER",
          "prompt": "What site-9005324 detail appears at number 2?",
          "competency": "R02",
          "passage": "passage-a",
          "difficulty": "A1",
          "max_words": 4,
          "contextual_scope": "opening"
        },
        {
          "id": "unit-b3c705eb141e3bd7bc1a38497e56be57",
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
              "ref": "c",
              "text": "the sails"
            },
            {
              "ref": "b",
              "text": "The ropes"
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
          "id": "unit-3fa9271d9312628a0c89ad5422f317ae",
          "slot": "q-a-4",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-9005324 detail appears at number 4?",
          "competency": "R01",
          "passage": "passage-a",
          "difficulty": "B1",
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
          "contextual_scope": "whole_passage"
        },
        {
          "id": "unit-61ad98b13a41573ca5df6c8b759e372d",
          "slot": "q-a-5",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-9005324 detail appears at number 5?",
          "competency": "R08",
          "passage": "passage-a",
          "difficulty": "B2",
          "group": "g-d",
          "contextual_scope": "contextual"
        },
        {
          "id": "unit-93d8ba0ae796854ea71092487c7e2cb3",
          "slot": "q-a-6",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-9005324 detail appears at number 6?",
          "competency": "R05",
          "passage": "passage-a",
          "difficulty": "B2",
          "group": "g-d",
          "contextual_scope": "contextual"
        },
        {
          "id": "unit-a2820cae9533372b74d27ad778b8b118",
          "slot": "q-a-7",
          "family": "MATCHING_FEATURES",
          "prompt": "What site-9005324 detail appears at number 7?",
          "competency": "R07",
          "passage": "passage-a",
          "difficulty": "C1",
          "group": "g-e",
          "contextual_scope": "whole_passage_search"
        },
        {
          "id": "unit-e65f6c510b4f1e56d501c4811472f9c0",
          "slot": "q-a-8",
          "family": "MATCHING_FEATURES",
          "prompt": "What site-9005324 detail appears at number 8?",
          "competency": "R04",
          "passage": "passage-a",
          "difficulty": "C1",
          "group": "g-e",
          "contextual_scope": "contextual"
        },
        {
          "id": "unit-bfbe1c0f4384a2abfd9500531eda0a12",
          "slot": "q-a-9",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-9005324 detail appears at number 9?",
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
              "ref": "b",
              "text": "Option b"
            },
            {
              "ref": "a",
              "text": "Option a"
            }
          ],
          "contextual_scope": "cross_paragraph"
        },
        {
          "id": "unit-835b5576706a3f80c555939fd889dca3",
          "slot": "q-a-10",
          "family": "VOCABULARY_IN_CONTEXT",
          "prompt": "What site-9005324 detail appears at number 10?",
          "competency": "R03",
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
          "contextual_scope": "contextual"
        }
      ]
    }
  }
}
```

### 2026-12-28 19:56:12 +0330 · review · decoded-response

[Event 44](events/000044-20261228-195612+0330-review-decoded-response.json)

```
{
  "units": [
    {
      "family": "SHORT_ANSWER",
      "question": "q-a-1",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "site-9005324-00",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-9005324-00"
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
      "answer": "site-9005324-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-9005324-01"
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
            "text": "site-9005324-03"
          },
          {
            "paragraph": "f",
            "text": "The anchors hold markers site-9005324-05"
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
            "text": "site-9005324-04"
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
            "text": "site-9005324-05"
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
            "text": "site-9005324-06"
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
            "text": "site-9005324-07"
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
            "text": "site-9005324-08"
          },
          {
            "paragraph": "b",
            "text": "The anchors hold markers site-9005324-02"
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
            "text": "site-9005324-09"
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
      "dimension": "clarity",
      "affected": [
        "q-a-1"
      ],
      "severity": "major",
      "reason": "The prompt needs an explicit criterion."
    }
  ]
}
```

### 2026-12-28 19:56:12 +0330 · review · normalized-response

[Event 45](events/000045-20261228-195612+0330-review-normalized-response.json)

```
{
  "units": [
    {
      "family": "SHORT_ANSWER",
      "question": "q-a-1",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "site-9005324-00",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-9005324-00"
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
      "answer": "site-9005324-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-9005324-01"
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
            "text": "site-9005324-03"
          },
          {
            "paragraph": "f",
            "text": "The anchors hold markers site-9005324-05"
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
            "text": "site-9005324-04"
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
            "text": "site-9005324-05"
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
            "text": "site-9005324-06"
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
            "text": "site-9005324-07"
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
            "text": "site-9005324-08"
          },
          {
            "paragraph": "b",
            "text": "The anchors hold markers site-9005324-02"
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
            "text": "site-9005324-09"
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
      "dimension": "clarity",
      "affected": [
        "q-a-1"
      ],
      "severity": "major",
      "reason": "The prompt needs an explicit criterion."
    }
  ]
}
```

### 2026-12-28 19:56:12 +0330 · review · validated-response

[Event 46](events/000046-20261228-195612+0330-review-validated-response.json)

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
      "dimension": "clarity",
      "severity": "major",
      "affected": [
        "q-a-1"
      ],
      "reason": "The prompt needs an explicit criterion.",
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
      "answer": "site-9005324-00",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-9005324-00"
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
      "answer": "site-9005324-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-9005324-01"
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
            "text": "site-9005324-03"
          },
          {
            "paragraph": "f",
            "text": "The anchors hold markers site-9005324-05"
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
            "text": "site-9005324-04"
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
            "text": "site-9005324-05"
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
            "text": "site-9005324-06"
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
            "text": "site-9005324-07"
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
            "text": "site-9005324-08"
          },
          {
            "paragraph": "b",
            "text": "The anchors hold markers site-9005324-02"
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
            "text": "site-9005324-09"
          }
        ],
        "sentence_ids": []
      }
    }
  ]
}
```

### 2026-12-28 19:56:13 +0330 · review · canonical-review

[Event 49](events/000049-20261228-195613+0330-review-canonical-review.json)

```
{
  "contract_id": "reading-module-review",
  "contract_version": "2.6.0",
  "units": [
    {
      "unit_id": "unit-2e5e7d1bcc98beac45c7a7d644860938",
      "answer": "site-9005324-00",
      "evidence": {
        "anchors": [
          {
            "id": "span-9dabfadaadcb9eebd4110708ab437a23",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-f59215f5383b41242a030313f2d3f7ed",
            "start": 25,
            "end": 40,
            "text": "site-9005324-00"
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
      "unit_id": "unit-bb161df78e86063e2cedb720087088bd",
      "answer": "site-9005324-01",
      "evidence": {
        "anchors": [
          {
            "id": "span-89cb92ca8061f5edd03a7236812b4769",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-f59215f5383b41242a030313f2d3f7ed",
            "start": 42,
            "end": 57,
            "text": "site-9005324-01"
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
      "unit_id": "unit-b3c705eb141e3bd7bc1a38497e56be57",
      "answer": "option-397eed81d1e445ed6fedd7ad3b22e421",
      "evidence": {
        "anchors": [
          {
            "id": "expression-0de6193a70bb35de47cd038c8a1e9db4",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-89f5875f98458f48af4ff6b5730d7e8a",
            "start": 42,
            "end": 46,
            "text": "They"
          },
          {
            "id": "option-397eed81d1e445ed6fedd7ad3b22e421",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-89f5875f98458f48af4ff6b5730d7e8a",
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
          "option": "option-397eed81d1e445ed6fedd7ad3b22e421",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-7c208a378845816be66dccc8cbf6d806",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-7577bbe0beb2f5b8028d815f46112be1",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-9b562411e3e088f64b641b50a271637d",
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
      "unit_id": "unit-3fa9271d9312628a0c89ad5422f317ae",
      "answer": "option-e1f391e3882145e74aac3feec7074d6d",
      "evidence": {
        "anchors": [
          {
            "id": "span-646fd2e2bef108f03477c24c20832398",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-3e504150d93550d75b9d5a11870f430f",
            "start": 25,
            "end": 40,
            "text": "site-9005324-03"
          },
          {
            "id": "span-687b0ea1166bcd6a841e5b6e18fcae30",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-9e0c9103801a28714e82e3732aad9367",
            "start": 0,
            "end": 40,
            "text": "The anchors hold markers site-9005324-05"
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
          "option": "option-e1f391e3882145e74aac3feec7074d6d",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-b5b302adb40e3e2f670fb59b096afc2c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-0cfd2481ae8c612c735071f68cf546a2",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-ea2243bedbf29578849f7891543027b9",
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
      "unit_id": "unit-61ad98b13a41573ca5df6c8b759e372d",
      "answer": "option-335e2b55e3d2449f7a40daa8995c1c2e",
      "evidence": {
        "anchors": [
          {
            "id": "span-fca2da51eb2e64ce02d2183a70f1629d",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-dbe471e85603e5f8abd3c7cc7df06e44",
            "start": 25,
            "end": 40,
            "text": "site-9005324-04"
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
          "option": "option-335e2b55e3d2449f7a40daa8995c1c2e",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-87c0b85c34d21dd37c5ae559ab05539a",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-eae7734be9a1f82f14790c24be9a256b",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-c106eacd1be2638df6134f126058416d",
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
      "unit_id": "unit-93d8ba0ae796854ea71092487c7e2cb3",
      "answer": "option-87c0b85c34d21dd37c5ae559ab05539a",
      "evidence": {
        "anchors": [
          {
            "id": "span-e7a7c57e7fa9fc9375477fa9388f17bc",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-9e0c9103801a28714e82e3732aad9367",
            "start": 25,
            "end": 40,
            "text": "site-9005324-05"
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
          "option": "option-335e2b55e3d2449f7a40daa8995c1c2e",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-87c0b85c34d21dd37c5ae559ab05539a",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-eae7734be9a1f82f14790c24be9a256b",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-c106eacd1be2638df6134f126058416d",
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
      "unit_id": "unit-a2820cae9533372b74d27ad778b8b118",
      "answer": "option-cd3592b4dbe0347931f95de534211b8f",
      "evidence": {
        "anchors": [
          {
            "id": "span-a0b408be27e4f30ec0bdefb2f90f5dbc",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-a36683cd143869fb53276c67908bf4ac",
            "start": 25,
            "end": 40,
            "text": "site-9005324-06"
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
          "option": "option-a5f30bcced9e016b04bd4c91dab3c98e",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-89e48f4e9fa6c5b18755b606c5eeb54e",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-cd3592b4dbe0347931f95de534211b8f",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-96cf5994dc2cbcd72ec3a483c3cd75bd",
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
      "unit_id": "unit-e65f6c510b4f1e56d501c4811472f9c0",
      "answer": "option-96cf5994dc2cbcd72ec3a483c3cd75bd",
      "evidence": {
        "anchors": [
          {
            "id": "span-436550817c26b4acbfff6d7bc1cbb728",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-86ef3f8f14ce95422199a7c04f16e36b",
            "start": 25,
            "end": 40,
            "text": "site-9005324-07"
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
          "option": "option-a5f30bcced9e016b04bd4c91dab3c98e",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-89e48f4e9fa6c5b18755b606c5eeb54e",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-cd3592b4dbe0347931f95de534211b8f",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-96cf5994dc2cbcd72ec3a483c3cd75bd",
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
      "unit_id": "unit-bfbe1c0f4384a2abfd9500531eda0a12",
      "answer": "option-f23c21a835a2f87b460a3ec5f311c552",
      "evidence": {
        "anchors": [
          {
            "id": "span-bda962b976c00747ed880111a0400b14",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-1d4c18cef6ff06ac593377120e42abac",
            "start": 25,
            "end": 40,
            "text": "site-9005324-08"
          },
          {
            "id": "span-ff908215e9b2cb786eb7f9fa9ca0c31e",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-89f5875f98458f48af4ff6b5730d7e8a",
            "start": 0,
            "end": 40,
            "text": "The anchors hold markers site-9005324-02"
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
          "option": "option-f23c21a835a2f87b460a3ec5f311c552",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-d6b233017cba17289f13fe6c240022a4",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-29e6569412b96ac56419c178d6231227",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-66788f4a06181377b2f36f79622174ee",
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
            "paragraph": "para-1d4c18cef6ff06ac593377120e42abac",
            "contribution": "Synthetic contribution from i."
          },
          {
            "paragraph": "para-89f5875f98458f48af4ff6b5730d7e8a",
            "contribution": "Synthetic contribution from b."
          }
        ],
        "explanation": "Synthetic fixture combines the specified contributions."
      }
    },
    {
      "unit_id": "unit-835b5576706a3f80c555939fd889dca3",
      "answer": "option-2d1f31e7c04daf05d0d5bc1fa8dcbd0e",
      "evidence": {
        "anchors": [
          {
            "id": "span-7abf2c94018e0ec4d58d175b1c953a83",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-f59215f5383b41242a030313f2d3f7ed",
            "start": 59,
            "end": 74,
            "text": "site-9005324-09"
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
          "option": "option-2d1f31e7c04daf05d0d5bc1fa8dcbd0e",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-457c768754ef435395949cdd8889c902",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-3b6ce149e95766dabfc05c544a07c1eb",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-87515869ef679d0359bb94f42fe0f679",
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
      "dimension": "clarity",
      "affected_ids": [
        "unit-2e5e7d1bcc98beac45c7a7d644860938"
      ],
      "reason": "The prompt needs an explicit criterion.",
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
      "unit_id": "unit-2e5e7d1bcc98beac45c7a7d644860938",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-bb161df78e86063e2cedb720087088bd",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-b3c705eb141e3bd7bc1a38497e56be57",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-3fa9271d9312628a0c89ad5422f317ae",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-61ad98b13a41573ca5df6c8b759e372d",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-93d8ba0ae796854ea71092487c7e2cb3",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-a2820cae9533372b74d27ad778b8b118",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-e65f6c510b4f1e56d501c4811472f9c0",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-bfbe1c0f4384a2abfd9500531eda0a12",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-835b5576706a3f80c555939fd889dca3",
      "source": "reviewer_selected"
    }
  ]
}
```

### 2026-12-28 19:56:13 +0330 · review · question-dependencies

[Event 50](events/000050-20261228-195613+0330-review-question-dependencies.json)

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

### 2026-12-28 19:56:13 +0330 · review · operation-started

[Event 63](events/000063-20261228-195613+0330-review-operation-started.json)

```
{
  "module_id": "946cf051-c460-49d1-908a-0fb98f6a86a6",
  "operation": "review",
  "request": {
    "public": {
      "passages": [
        {
          "id": "passage-3567c8db0085f368c17e9b77614dd43f",
          "slot": "passage-a",
          "band": "C1",
          "genre": "analytical_essay",
          "topic": "public communication",
          "purpose": "information_and_argument",
          "title": "site-9005324",
          "paragraphs": [
            {
              "id": "para-f59215f5383b41242a030313f2d3f7ed",
              "ref": "a",
              "text": "The anchors hold markers site-9005324-00, site-9005324-01, site-9005324-09. 557213: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4582713: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2511646: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 797876: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4448679 7282165 7793866 7581720 9247265 7445805"
            },
            {
              "id": "para-89f5875f98458f48af4ff6b5730d7e8a",
              "ref": "b",
              "text": "The anchors hold markers site-9005324-02. They are sunk. The ropes and the sails are dry, and the oars are ready. 8542871: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 9500070: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3042016: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 7665785 3812425 6720757 9629415 3599035 3840624 2236185 6591009 9919030 5280054 71604 5277749 6840657 2945802"
            },
            {
              "id": "para-8c0312ab53cd9f5a1bd615776d05ec9f",
              "ref": "c",
              "text": "The anchors hold markers site-9005324-02. 3447435: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 9266140: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3701833: The sandbank shifts south after storms, closing a channel that once reached the estuary. 1606148: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 2592073 6557317 169708 7175775 1122556 3886040 2050662 5472918 8925170 5426207 5683672"
            },
            {
              "id": "para-3e504150d93550d75b9d5a11870f430f",
              "ref": "d",
              "text": "The anchors hold markers site-9005324-03. 7265559: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 8837724: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 4216459: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 4168636: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 9956257 2096918 1758174 3778636 8993691 2692771 8469914 9043720 2684521 6148130 8536526 2733887 6711454"
            },
            {
              "id": "para-dbe471e85603e5f8abd3c7cc7df06e44",
              "ref": "e",
              "text": "The anchors hold markers site-9005324-04. 2094423: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 3212562: The sandbank shifts south after storms, closing a channel that once reached the estuary. 6789057: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 1246634: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 8215322 7220161 13175 7582573 931523 5386248 821232 9122674 8485605 1435797 613816 4297123 9951552"
            },
            {
              "id": "para-9e0c9103801a28714e82e3732aad9367",
              "ref": "f",
              "text": "The anchors hold markers site-9005324-05. 6798120: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1628977: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3059588: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 8498254: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4223194 5680072 3072794 6332179 9415343 565570 1292949 1765140"
            },
            {
              "id": "para-a36683cd143869fb53276c67908bf4ac",
              "ref": "g",
              "text": "The anchors hold markers site-9005324-06. 2976528: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 5840763: The sandbank shifts south after storms, closing a channel that once reached the estuary. 1421727: The sandbank shifts south after storms, closing a channel that once reached the estuary. 8684880: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 925287 2567293 726091 6968689 6036900 5447877 4014384 926338 6876737 5781036 9001882 9597952"
            },
            {
              "id": "para-86ef3f8f14ce95422199a7c04f16e36b",
              "ref": "h",
              "text": "The anchors hold markers site-9005324-07. 1362518: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 626915: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7093640: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 6954601: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 3423838 9367166 8128467 3068614 1347767 865628"
            },
            {
              "id": "para-1d4c18cef6ff06ac593377120e42abac",
              "ref": "i",
              "text": "The anchors hold markers site-9005324-08. 6178650: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 5795299: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 8223407: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 1640353: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 635767 4191814 5917349 7174091 7869424 9688939 5488273 992412 9616085 3319496 1119199 5293317"
            }
          ],
          "groups": [
            {
              "ref": "g-d",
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
                  "ref": "d",
                  "text": "Option d"
                },
                {
                  "ref": "c",
                  "text": "Option c"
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
                }
              ],
              "instructions": "Complete the task.",
              "headers": "[redacted]"
            }
          ],
          "sentences": [
            {
              "ref": "a",
              "text": "[a1] The anchors hold markers site-9005324-00, site-9005324-01, site-9005324-09. [a2] 557213: The sandbank shifts south after storms, closing a channel that once reached the estuary. [a3] 4582713: The sandbank shifts south after storms, closing a channel that once reached the estuary. [a4] 2511646: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [a5] 797876: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. [a6] 4448679 7282165 7793866 7581720 9247265 7445805"
            },
            {
              "ref": "b",
              "text": "[b1] The anchors hold markers site-9005324-02. [b2] They are sunk. [b3] The ropes and the sails are dry, and the oars are ready. [b4] 8542871: Buoys remain useful after sunset because reflective panels catch a flashlight beam. [b5] 9500070: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [b6] 3042016: Buoys remain useful after sunset because reflective panels catch a flashlight beam. [b7] 7665785 3812425 6720757 9629415 3599035 3840624 2236185 6591009 9919030 5280054 71604 5277749 6840657 2945802"
            },
            {
              "ref": "c",
              "text": "[c1] The anchors hold markers site-9005324-02. [c2] 3447435: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. [c3] 9266140: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [c4] 3701833: The sandbank shifts south after storms, closing a channel that once reached the estuary. [c5] 1606148: Buoys remain useful after sunset because reflective panels catch a flashlight beam. [c6] 2592073 6557317 169708 7175775 1122556 3886040 2050662 5472918 8925170 5426207 5683672"
            },
            {
              "ref": "d",
              "text": "[d1] The anchors hold markers site-9005324-03. [d2] 7265559: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [d3] 8837724: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [d4] 4216459: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [d5] 4168636: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [d6] 9956257 2096918 1758174 3778636 8993691 2692771 8469914 9043720 2684521 6148130 8536526 2733887 6711454"
            },
            {
              "ref": "e",
              "text": "[e1] The anchors hold markers site-9005324-04. [e2] 2094423: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [e3] 3212562: The sandbank shifts south after storms, closing a channel that once reached the estuary. [e4] 6789057: Buoys remain useful after sunset because reflective panels catch a flashlight beam. [e5] 1246634: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. [e6] 8215322 7220161 13175 7582573 931523 5386248 821232 9122674 8485605 1435797 613816 4297123 9951552"
            },
            {
              "ref": "f",
              "text": "[f1] The anchors hold markers site-9005324-05. [f2] 6798120: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. [f3] 1628977: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [f4] 3059588: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. [f5] 8498254: The sandbank shifts south after storms, closing a channel that once reached the estuary. [f6] 4223194 5680072 3072794 6332179 9415343 565570 1292949 1765140"
            },
            {
              "ref": "g",
              "text": "[g1] The anchors hold markers site-9005324-06. [g2] 2976528: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [g3] 5840763: The sandbank shifts south after storms, closing a channel that once reached the estuary. [g4] 1421727: The sandbank shifts south after storms, closing a channel that once reached the estuary. [g5] 8684880: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [g6] 925287 2567293 726091 6968689 6036900 5447877 4014384 926338 6876737 5781036 9001882 9597952"
            },
            {
              "ref": "h",
              "text": "[h1] The anchors hold markers site-9005324-07. [h2] 1362518: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. [h3] 626915: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [h4] 7093640: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. [h5] 6954601: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [h6] 3423838 9367166 8128467 3068614 1347767 865628"
            },
            {
              "ref": "i",
              "text": "[i1] The anchors hold markers site-9005324-08. [i2] 6178650: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [i3] 5795299: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [i4] 8223407: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [i5] 1640353: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. [i6] 635767 4191814 5917349 7174091 7869424 9688939 5488273 992412 9616085 3319496 1119199 5293317"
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
          "passage_version": "beebaaffabb0cf5352d7e5a3a20168a0906ce05125e7aa38edb732097e83e49c"
        }
      ],
      "questions": [
        {
          "id": "unit-2e5e7d1bcc98beac45c7a7d644860938",
          "slot": "q-a-1",
          "family": "SHORT_ANSWER",
          "prompt": "What site-9005324 detail appears at number 1? Apply reading criterion 1. Apply reading criterion 2.",
          "competency": "R02",
          "passage": "passage-a",
          "difficulty": "A1",
          "max_words": 4,
          "contextual_scope": "opening"
        },
        {
          "id": "unit-bb161df78e86063e2cedb720087088bd",
          "slot": "q-a-2",
          "family": "SHORT_ANSWER",
          "prompt": "What site-9005324 detail appears at number 2?",
          "competency": "R02",
          "passage": "passage-a",
          "difficulty": "A1",
          "max_words": 4,
          "contextual_scope": "opening"
        },
        {
          "id": "unit-b3c705eb141e3bd7bc1a38497e56be57",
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
              "ref": "c",
              "text": "the sails"
            },
            {
              "ref": "b",
              "text": "The ropes"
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
          "id": "unit-3fa9271d9312628a0c89ad5422f317ae",
          "slot": "q-a-4",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-9005324 detail appears at number 4?",
          "competency": "R01",
          "passage": "passage-a",
          "difficulty": "B1",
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
          "contextual_scope": "whole_passage"
        },
        {
          "id": "unit-61ad98b13a41573ca5df6c8b759e372d",
          "slot": "q-a-5",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-9005324 detail appears at number 5?",
          "competency": "R08",
          "passage": "passage-a",
          "difficulty": "B2",
          "group": "g-d",
          "contextual_scope": "contextual"
        },
        {
          "id": "unit-93d8ba0ae796854ea71092487c7e2cb3",
          "slot": "q-a-6",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-9005324 detail appears at number 6?",
          "competency": "R05",
          "passage": "passage-a",
          "difficulty": "B2",
          "group": "g-d",
          "contextual_scope": "contextual"
        },
        {
          "id": "unit-a2820cae9533372b74d27ad778b8b118",
          "slot": "q-a-7",
          "family": "MATCHING_FEATURES",
          "prompt": "What site-9005324 detail appears at number 7?",
          "competency": "R07",
          "passage": "passage-a",
          "difficulty": "C1",
          "group": "g-e",
          "contextual_scope": "whole_passage_search"
        },
        {
          "id": "unit-e65f6c510b4f1e56d501c4811472f9c0",
          "slot": "q-a-8",
          "family": "MATCHING_FEATURES",
          "prompt": "What site-9005324 detail appears at number 8?",
          "competency": "R04",
          "passage": "passage-a",
          "difficulty": "C1",
          "group": "g-e",
          "contextual_scope": "contextual"
        },
        {
          "id": "unit-bfbe1c0f4384a2abfd9500531eda0a12",
          "slot": "q-a-9",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-9005324 detail appears at number 9?",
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
              "ref": "b",
              "text": "Option b"
            },
            {
              "ref": "a",
              "text": "Option a"
            }
          ],
          "contextual_scope": "cross_paragraph"
        },
        {
          "id": "unit-835b5576706a3f80c555939fd889dca3",
          "slot": "q-a-10",
          "family": "VOCABULARY_IN_CONTEXT",
          "prompt": "What site-9005324 detail appears at number 10?",
          "competency": "R03",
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
          "contextual_scope": "contextual"
        }
      ]
    }
  }
}
```

### 2026-12-28 19:56:13 +0330 · review · decoded-response

[Event 64](events/000064-20261228-195613+0330-review-decoded-response.json)

```
{
  "units": [
    {
      "family": "SHORT_ANSWER",
      "question": "q-a-1",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "site-9005324-00",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-9005324-00"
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
      "answer": "site-9005324-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-9005324-01"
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
            "text": "site-9005324-03"
          },
          {
            "paragraph": "f",
            "text": "The anchors hold markers site-9005324-05"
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
            "text": "site-9005324-04"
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
            "text": "site-9005324-05"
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
            "text": "site-9005324-06"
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
            "text": "site-9005324-07"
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
            "text": "site-9005324-08"
          },
          {
            "paragraph": "b",
            "text": "The anchors hold markers site-9005324-02"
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
            "text": "site-9005324-09"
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
      "dimension": "clarity",
      "affected": [
        "q-a-1"
      ],
      "severity": "major",
      "reason": "The prompt needs an explicit criterion."
    }
  ]
}
```

### 2026-12-28 19:56:13 +0330 · review · normalized-response

[Event 65](events/000065-20261228-195613+0330-review-normalized-response.json)

```
{
  "units": [
    {
      "family": "SHORT_ANSWER",
      "question": "q-a-1",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "site-9005324-00",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-9005324-00"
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
      "answer": "site-9005324-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-9005324-01"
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
            "text": "site-9005324-03"
          },
          {
            "paragraph": "f",
            "text": "The anchors hold markers site-9005324-05"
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
            "text": "site-9005324-04"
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
            "text": "site-9005324-05"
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
            "text": "site-9005324-06"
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
            "text": "site-9005324-07"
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
            "text": "site-9005324-08"
          },
          {
            "paragraph": "b",
            "text": "The anchors hold markers site-9005324-02"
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
            "text": "site-9005324-09"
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
      "dimension": "clarity",
      "affected": [
        "q-a-1"
      ],
      "severity": "major",
      "reason": "The prompt needs an explicit criterion."
    }
  ]
}
```

### 2026-12-28 19:56:13 +0330 · review · validated-response

[Event 66](events/000066-20261228-195613+0330-review-validated-response.json)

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
      "dimension": "clarity",
      "severity": "major",
      "affected": [
        "q-a-1"
      ],
      "reason": "The prompt needs an explicit criterion.",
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
      "answer": "site-9005324-00",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-9005324-00"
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
      "answer": "site-9005324-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-9005324-01"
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
            "text": "site-9005324-03"
          },
          {
            "paragraph": "f",
            "text": "The anchors hold markers site-9005324-05"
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
            "text": "site-9005324-04"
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
            "text": "site-9005324-05"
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
            "text": "site-9005324-06"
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
            "text": "site-9005324-07"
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
            "text": "site-9005324-08"
          },
          {
            "paragraph": "b",
            "text": "The anchors hold markers site-9005324-02"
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
            "text": "site-9005324-09"
          }
        ],
        "sentence_ids": []
      }
    }
  ]
}
```

### 2026-12-28 19:56:13 +0330 · review · canonical-review

[Event 69](events/000069-20261228-195613+0330-review-canonical-review.json)

```
{
  "contract_id": "reading-module-review",
  "contract_version": "2.6.0",
  "units": [
    {
      "unit_id": "unit-2e5e7d1bcc98beac45c7a7d644860938",
      "answer": "site-9005324-00",
      "evidence": {
        "anchors": [
          {
            "id": "span-caad9934fbfbee8f330ebcb6f0dd804f",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-f59215f5383b41242a030313f2d3f7ed",
            "start": 25,
            "end": 40,
            "text": "site-9005324-00"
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
      "unit_id": "unit-bb161df78e86063e2cedb720087088bd",
      "answer": "site-9005324-01",
      "evidence": {
        "anchors": [
          {
            "id": "span-cfc2580ad5e45341f4b595e326e0d42b",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-f59215f5383b41242a030313f2d3f7ed",
            "start": 42,
            "end": 57,
            "text": "site-9005324-01"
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
      "unit_id": "unit-b3c705eb141e3bd7bc1a38497e56be57",
      "answer": "option-397eed81d1e445ed6fedd7ad3b22e421",
      "evidence": {
        "anchors": [
          {
            "id": "expression-0de6193a70bb35de47cd038c8a1e9db4",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-89f5875f98458f48af4ff6b5730d7e8a",
            "start": 42,
            "end": 46,
            "text": "They"
          },
          {
            "id": "option-397eed81d1e445ed6fedd7ad3b22e421",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-89f5875f98458f48af4ff6b5730d7e8a",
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
          "option": "option-397eed81d1e445ed6fedd7ad3b22e421",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-7c208a378845816be66dccc8cbf6d806",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-7577bbe0beb2f5b8028d815f46112be1",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-9b562411e3e088f64b641b50a271637d",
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
      "unit_id": "unit-3fa9271d9312628a0c89ad5422f317ae",
      "answer": "option-e1f391e3882145e74aac3feec7074d6d",
      "evidence": {
        "anchors": [
          {
            "id": "span-77acce402d12b2fe366916088b8276df",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-3e504150d93550d75b9d5a11870f430f",
            "start": 25,
            "end": 40,
            "text": "site-9005324-03"
          },
          {
            "id": "span-75e53ce4f04fbf47c0b5767cc71024e9",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-9e0c9103801a28714e82e3732aad9367",
            "start": 0,
            "end": 40,
            "text": "The anchors hold markers site-9005324-05"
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
          "option": "option-e1f391e3882145e74aac3feec7074d6d",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-b5b302adb40e3e2f670fb59b096afc2c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-0cfd2481ae8c612c735071f68cf546a2",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-ea2243bedbf29578849f7891543027b9",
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
      "unit_id": "unit-61ad98b13a41573ca5df6c8b759e372d",
      "answer": "option-335e2b55e3d2449f7a40daa8995c1c2e",
      "evidence": {
        "anchors": [
          {
            "id": "span-74a80929f5d731f43cc5aac759e387b6",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-dbe471e85603e5f8abd3c7cc7df06e44",
            "start": 25,
            "end": 40,
            "text": "site-9005324-04"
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
          "option": "option-335e2b55e3d2449f7a40daa8995c1c2e",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-87c0b85c34d21dd37c5ae559ab05539a",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-eae7734be9a1f82f14790c24be9a256b",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-c106eacd1be2638df6134f126058416d",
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
      "unit_id": "unit-93d8ba0ae796854ea71092487c7e2cb3",
      "answer": "option-87c0b85c34d21dd37c5ae559ab05539a",
      "evidence": {
        "anchors": [
          {
            "id": "span-543a6278acfb3975aff0a5b3299b638f",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-9e0c9103801a28714e82e3732aad9367",
            "start": 25,
            "end": 40,
            "text": "site-9005324-05"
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
          "option": "option-335e2b55e3d2449f7a40daa8995c1c2e",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-87c0b85c34d21dd37c5ae559ab05539a",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-eae7734be9a1f82f14790c24be9a256b",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-c106eacd1be2638df6134f126058416d",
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
      "unit_id": "unit-a2820cae9533372b74d27ad778b8b118",
      "answer": "option-cd3592b4dbe0347931f95de534211b8f",
      "evidence": {
        "anchors": [
          {
            "id": "span-bfe4acdd7ec6ecba93bddb570fe7bf1a",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-a36683cd143869fb53276c67908bf4ac",
            "start": 25,
            "end": 40,
            "text": "site-9005324-06"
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
          "option": "option-a5f30bcced9e016b04bd4c91dab3c98e",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-89e48f4e9fa6c5b18755b606c5eeb54e",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-cd3592b4dbe0347931f95de534211b8f",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-96cf5994dc2cbcd72ec3a483c3cd75bd",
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
      "unit_id": "unit-e65f6c510b4f1e56d501c4811472f9c0",
      "answer": "option-96cf5994dc2cbcd72ec3a483c3cd75bd",
      "evidence": {
        "anchors": [
          {
            "id": "span-3b52436abe9405c5d2ce2b50f4122473",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-86ef3f8f14ce95422199a7c04f16e36b",
            "start": 25,
            "end": 40,
            "text": "site-9005324-07"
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
          "option": "option-a5f30bcced9e016b04bd4c91dab3c98e",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-89e48f4e9fa6c5b18755b606c5eeb54e",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-cd3592b4dbe0347931f95de534211b8f",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-96cf5994dc2cbcd72ec3a483c3cd75bd",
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
      "unit_id": "unit-bfbe1c0f4384a2abfd9500531eda0a12",
      "answer": "option-f23c21a835a2f87b460a3ec5f311c552",
      "evidence": {
        "anchors": [
          {
            "id": "span-d9c8bc047d03f30d49aaac8226371da7",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-1d4c18cef6ff06ac593377120e42abac",
            "start": 25,
            "end": 40,
            "text": "site-9005324-08"
          },
          {
            "id": "span-f798231c60e742c3aa1acd62d2121c94",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-89f5875f98458f48af4ff6b5730d7e8a",
            "start": 0,
            "end": 40,
            "text": "The anchors hold markers site-9005324-02"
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
          "option": "option-f23c21a835a2f87b460a3ec5f311c552",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-d6b233017cba17289f13fe6c240022a4",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-29e6569412b96ac56419c178d6231227",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-66788f4a06181377b2f36f79622174ee",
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
            "paragraph": "para-1d4c18cef6ff06ac593377120e42abac",
            "contribution": "Synthetic contribution from i."
          },
          {
            "paragraph": "para-89f5875f98458f48af4ff6b5730d7e8a",
            "contribution": "Synthetic contribution from b."
          }
        ],
        "explanation": "Synthetic fixture combines the specified contributions."
      }
    },
    {
      "unit_id": "unit-835b5576706a3f80c555939fd889dca3",
      "answer": "option-2d1f31e7c04daf05d0d5bc1fa8dcbd0e",
      "evidence": {
        "anchors": [
          {
            "id": "span-8651631d1247e7c9747a01f25ac99725",
            "passage_id": "passage-3567c8db0085f368c17e9b77614dd43f",
            "paragraph_id": "para-f59215f5383b41242a030313f2d3f7ed",
            "start": 59,
            "end": 74,
            "text": "site-9005324-09"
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
          "option": "option-2d1f31e7c04daf05d0d5bc1fa8dcbd0e",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-457c768754ef435395949cdd8889c902",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-3b6ce149e95766dabfc05c544a07c1eb",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-87515869ef679d0359bb94f42fe0f679",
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
      "dimension": "clarity",
      "affected_ids": [
        "unit-2e5e7d1bcc98beac45c7a7d644860938"
      ],
      "reason": "The prompt needs an explicit criterion.",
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
      "unit_id": "unit-2e5e7d1bcc98beac45c7a7d644860938",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-bb161df78e86063e2cedb720087088bd",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-b3c705eb141e3bd7bc1a38497e56be57",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-3fa9271d9312628a0c89ad5422f317ae",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-61ad98b13a41573ca5df6c8b759e372d",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-93d8ba0ae796854ea71092487c7e2cb3",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-a2820cae9533372b74d27ad778b8b118",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-e65f6c510b4f1e56d501c4811472f9c0",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-bfbe1c0f4384a2abfd9500531eda0a12",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-835b5576706a3f80c555939fd889dca3",
      "source": "reviewer_selected"
    }
  ]
}
```

### 2026-12-28 19:56:13 +0330 · review · question-dependencies

[Event 70](events/000070-20261228-195613+0330-review-question-dependencies.json)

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

### 2026-12-28 19:56:12 +0330 · review · validation-rejected

[Event 32](events/000032-20261228-195612+0330-review-validation-rejected.json)

```
{
  "defects": [
    {
      "stage": "review",
      "code": "review_clarity",
      "entity": "q-a-1",
      "path": [
        "questions",
        "q-a-1",
        "prompt"
      ],
      "observed": {
        "reason": "The prompt needs an explicit criterion.",
        "affected_ids": [
          "unit-2e5e7d1bcc98beac45c7a7d644860938"
        ],
        "affected_slots": [
          "q-a-1"
        ],
        "evidence_identifiers": [],
        "relationship": null
      },
      "category": "educational",
      "severity": "major",
      "expected": "Narrow the prompt to one defensible answer from the passage.",
      "required_correction": "Narrow the prompt to one defensible answer from the passage.",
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
        "question_prompt": "What site-9005324 detail appears at number 1?",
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

### 2026-12-28 19:56:13 +0330 · review · validation-rejected

[Event 52](events/000052-20261228-195613+0330-review-validation-rejected.json)

```
{
  "defects": [
    {
      "stage": "review",
      "code": "review_clarity",
      "entity": "q-a-1",
      "path": [
        "questions",
        "q-a-1",
        "prompt"
      ],
      "observed": {
        "reason": "The prompt needs an explicit criterion.",
        "affected_ids": [
          "unit-2e5e7d1bcc98beac45c7a7d644860938"
        ],
        "affected_slots": [
          "q-a-1"
        ],
        "evidence_identifiers": [],
        "relationship": null
      },
      "category": "educational",
      "severity": "major",
      "expected": "Narrow the prompt to one defensible answer from the passage.",
      "required_correction": "Narrow the prompt to one defensible answer from the passage.",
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
        "question_prompt": "What site-9005324 detail appears at number 1? Apply reading criterion 1.",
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

### 2026-12-28 19:56:13 +0330 · review · validation-rejected

[Event 72](events/000072-20261228-195613+0330-review-validation-rejected.json)

```
{
  "defects": [
    {
      "stage": "review",
      "code": "review_clarity",
      "entity": "q-a-1",
      "path": [
        "questions",
        "q-a-1",
        "prompt"
      ],
      "observed": {
        "reason": "The prompt needs an explicit criterion.",
        "affected_ids": [
          "unit-2e5e7d1bcc98beac45c7a7d644860938"
        ],
        "affected_slots": [
          "q-a-1"
        ],
        "evidence_identifiers": [],
        "relationship": null
      },
      "category": "educational",
      "severity": "major",
      "expected": "Narrow the prompt to one defensible answer from the passage.",
      "required_correction": "Narrow the prompt to one defensible answer from the passage.",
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
        "question_prompt": "What site-9005324 detail appears at number 1? Apply reading criterion 1. Apply reading criterion 2.",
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

### 2026-12-28 19:56:12 +0330 · refine · before-refinement

[Event 36](events/000036-20261228-195612+0330-refine-before-refinement.json)

```
{
  "draft": {
    "passages": [
      {
        "slot": "passage-a",
        "title": "site-9005324",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The anchors hold markers site-9005324-00, site-9005324-01, site-9005324-09. 557213: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4582713: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2511646: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 797876: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4448679 7282165 7793866 7581720 9247265 7445805"
          },
          {
            "ref": "b",
            "text": "The anchors hold markers site-9005324-02. They are sunk. The ropes and the sails are dry, and the oars are ready. 8542871: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 9500070: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3042016: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 7665785 3812425 6720757 9629415 3599035 3840624 2236185 6591009 9919030 5280054 71604 5277749 6840657 2945802"
          },
          {
            "ref": "c",
            "text": "The anchors hold markers site-9005324-02. 3447435: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 9266140: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3701833: The sandbank shifts south after storms, closing a channel that once reached the estuary. 1606148: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 2592073 6557317 169708 7175775 1122556 3886040 2050662 5472918 8925170 5426207 5683672"
          },
          {
            "ref": "d",
            "text": "The anchors hold markers site-9005324-03. 7265559: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 8837724: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 4216459: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 4168636: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 9956257 2096918 1758174 3778636 8993691 2692771 8469914 9043720 2684521 6148130 8536526 2733887 6711454"
          },
          {
            "ref": "e",
            "text": "The anchors hold markers site-9005324-04. 2094423: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 3212562: The sandbank shifts south after storms, closing a channel that once reached the estuary. 6789057: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 1246634: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 8215322 7220161 13175 7582573 931523 5386248 821232 9122674 8485605 1435797 613816 4297123 9951552"
          },
          {
            "ref": "f",
            "text": "The anchors hold markers site-9005324-05. 6798120: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1628977: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3059588: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 8498254: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4223194 5680072 3072794 6332179 9415343 565570 1292949 1765140"
          },
          {
            "ref": "g",
            "text": "The anchors hold markers site-9005324-06. 2976528: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 5840763: The sandbank shifts south after storms, closing a channel that once reached the estuary. 1421727: The sandbank shifts south after storms, closing a channel that once reached the estuary. 8684880: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 925287 2567293 726091 6968689 6036900 5447877 4014384 926338 6876737 5781036 9001882 9597952"
          },
          {
            "ref": "h",
            "text": "The anchors hold markers site-9005324-07. 1362518: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 626915: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7093640: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 6954601: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 3423838 9367166 8128467 3068614 1347767 865628"
          },
          {
            "ref": "i",
            "text": "The anchors hold markers site-9005324-08. 6178650: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 5795299: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 8223407: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 1640353: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 635767 4191814 5917349 7174091 7869424 9688939 5488273 992412 9616085 3319496 1119199 5293317"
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
        "prompt": "What site-9005324 detail appears at number 1?",
        "justification": "Fixture",
        "family": "SHORT_ANSWER",
        "answer": [
          "site-9005324-00"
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
              "text": "site-9005324-00"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-2",
        "prompt": "What site-9005324 detail appears at number 2?",
        "justification": "Fixture",
        "family": "SHORT_ANSWER",
        "answer": [
          "site-9005324-01"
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
              "text": "site-9005324-01"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-3",
        "prompt": "What site-9005324 detail appears at number 3?",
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
        "prompt": "What site-9005324 detail appears at number 4?",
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
              "text": "site-9005324-03"
            },
            {
              "paragraph": "f",
              "text": "The anchors hold markers site-9005324-05"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-5",
        "prompt": "What site-9005324 detail appears at number 5?",
        "justification": "Fixture",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "group": "g-d",
        "answer": "a",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "e",
              "text": "site-9005324-04"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-6",
        "prompt": "What site-9005324 detail appears at number 6?",
        "justification": "Fixture",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "group": "g-d",
        "answer": "b",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "f",
              "text": "site-9005324-05"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-7",
        "prompt": "What site-9005324 detail appears at number 7?",
        "justification": "Fixture",
        "family": "MATCHING_FEATURES",
        "group": "g-e",
        "answer": "c",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "g",
              "text": "site-9005324-06"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-8",
        "prompt": "What site-9005324 detail appears at number 8?",
        "justification": "Fixture",
        "family": "MATCHING_FEATURES",
        "group": "g-e",
        "answer": "d",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "h",
              "text": "site-9005324-07"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-9",
        "prompt": "What site-9005324 detail appears at number 9?",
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
              "text": "site-9005324-08"
            },
            {
              "paragraph": "b",
              "text": "The anchors hold markers site-9005324-02"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-10",
        "prompt": "What site-9005324 detail appears at number 10?",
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
              "text": "site-9005324-09"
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
      "code": "review_clarity",
      "entity": "q-a-1",
      "path": [
        "questions",
        "q-a-1",
        "prompt"
      ],
      "observed": {
        "reason": "The prompt needs an explicit criterion.",
        "affected_ids": [
          "unit-2e5e7d1bcc98beac45c7a7d644860938"
        ],
        "affected_slots": [
          "q-a-1"
        ],
        "evidence_identifiers": [],
        "relationship": null
      },
      "category": "educational",
      "severity": "major",
      "expected": "Narrow the prompt to one defensible answer from the passage.",
      "required_correction": "Narrow the prompt to one defensible answer from the passage.",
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
        "question_prompt": "What site-9005324 detail appears at number 1?",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The anchors hold markers site-9005324-00, site-9005324-01, site-9005324-09. 557213: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4582713: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2511646: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 797876: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4448679 7282165 7793866 7581720 9247265 7445805"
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
      "question_id": "unit-2e5e7d1bcc98beac45c7a7d644860938",
      "slot_id": "q-a-1",
      "family": "SHORT_ANSWER",
      "competency": "R02",
      "difficulty": "A1",
      "defective_field": [
        "prompt"
      ],
      "reviewer_explanation": "The prompt needs an explicit criterion.",
      "supporting_evidence": {
        "author": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "a",
              "text": "site-9005324-00"
            }
          ],
          "sentence_ids": []
        },
        "independent": []
      },
      "repair_action": "rewrite_prompt",
      "editable_fields": [
        [
          "prompt"
        ]
      ],
      "repair_scope": [
        "q-a-1"
      ]
    }
  ],
  "frozen_passage_fingerprint": "ed9c0b9cd672aedecabb305f838bcb7ff8d84e9bf2c4c2e91095993a7f34770d"
}
```

### 2026-12-28 19:56:12 +0330 · refine · operation-started

[Event 37](events/000037-20261228-195612+0330-refine-operation-started.json)

```
{
  "module_id": "18eea34e-9990-4009-8a63-bc524b40763f",
  "operation": "refine",
  "request": {
    "_candidate_id": "18eea34e-9990-4009-8a63-bc524b40763f",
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
        "code": "review_clarity",
        "entity": "q-a-1",
        "path": [
          "questions",
          "q-a-1",
          "prompt"
        ],
        "observed": {
          "reason": "The prompt needs an explicit criterion.",
          "affected_ids": [
            "unit-2e5e7d1bcc98beac45c7a7d644860938"
          ],
          "affected_slots": [
            "q-a-1"
          ],
          "evidence_identifiers": [],
          "relationship": null
        },
        "category": "educational",
        "severity": "major",
        "expected": "Narrow the prompt to one defensible answer from the passage.",
        "required_correction": "Narrow the prompt to one defensible answer from the passage.",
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
          "question_prompt": "What site-9005324 detail appears at number 1?",
          "paragraphs": [
            {
              "ref": "a",
              "text": "The anchors hold markers site-9005324-00, site-9005324-01, site-9005324-09. 557213: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4582713: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2511646: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 797876: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4448679 7282165 7793866 7581720 9247265 7445805"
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
        "question_id": "unit-2e5e7d1bcc98beac45c7a7d644860938",
        "slot_id": "q-a-1",
        "family": "SHORT_ANSWER",
        "competency": "R02",
        "difficulty": "A1",
        "defective_field": [
          "prompt"
        ],
        "reviewer_explanation": "The prompt needs an explicit criterion.",
        "supporting_evidence": {
          "author": {
            "kind": "text",
            "anchors": [
              {
                "paragraph": "a",
                "text": "site-9005324-00"
              }
            ],
            "sentence_ids": []
          },
          "independent": []
        },
        "repair_action": "rewrite_prompt",
        "editable_fields": [
          [
            "prompt"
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
          "title": "site-9005324",
          "paragraphs": [
            {
              "ref": "a",
              "text": "The anchors hold markers site-9005324-00, site-9005324-01, site-9005324-09. 557213: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4582713: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2511646: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 797876: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4448679 7282165 7793866 7581720 9247265 7445805"
            },
            {
              "ref": "b",
              "text": "The anchors hold markers site-9005324-02. They are sunk. The ropes and the sails are dry, and the oars are ready. 8542871: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 9500070: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3042016: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 7665785 3812425 6720757 9629415 3599035 3840624 2236185 6591009 9919030 5280054 71604 5277749 6840657 2945802"
            },
            {
              "ref": "c",
              "text": "The anchors hold markers site-9005324-02. 3447435: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 9266140: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3701833: The sandbank shifts south after storms, closing a channel that once reached the estuary. 1606148: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 2592073 6557317 169708 7175775 1122556 3886040 2050662 5472918 8925170 5426207 5683672"
            },
            {
              "ref": "d",
              "text": "The anchors hold markers site-9005324-03. 7265559: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 8837724: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 4216459: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 4168636: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 9956257 2096918 1758174 3778636 8993691 2692771 8469914 9043720 2684521 6148130 8536526 2733887 6711454"
            },
            {
              "ref": "e",
              "text": "The anchors hold markers site-9005324-04. 2094423: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 3212562: The sandbank shifts south after storms, closing a channel that once reached the estuary. 6789057: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 1246634: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 8215322 7220161 13175 7582573 931523 5386248 821232 9122674 8485605 1435797 613816 4297123 9951552"
            },
            {
              "ref": "f",
              "text": "The anchors hold markers site-9005324-05. 6798120: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1628977: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3059588: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 8498254: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4223194 5680072 3072794 6332179 9415343 565570 1292949 1765140"
            },
            {
              "ref": "g",
              "text": "The anchors hold markers site-9005324-06. 2976528: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 5840763: The sandbank shifts south after storms, closing a channel that once reached the estuary. 1421727: The sandbank shifts south after storms, closing a channel that once reached the estuary. 8684880: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 925287 2567293 726091 6968689 6036900 5447877 4014384 926338 6876737 5781036 9001882 9597952"
            },
            {
              "ref": "h",
              "text": "The anchors hold markers site-9005324-07. 1362518: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 626915: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7093640: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 6954601: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 3423838 9367166 8128467 3068614 1347767 865628"
            },
            {
              "ref": "i",
              "text": "The anchors hold markers site-9005324-08. 6178650: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 5795299: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 8223407: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 1640353: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 635767 4191814 5917349 7174091 7869424 9688939 5488273 992412 9616085 3319496 1119199 5293317"
            }
          ],
          "groups": []
        }
      ],
      "questions": [
        {
          "slot": "q-a-1",
          "prompt": "What site-9005324 detail appears at number 1?",
          "justification": "Fixture",
          "family": "SHORT_ANSWER",
          "answer": [
            "site-9005324-00"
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
                "text": "site-9005324-00"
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
        "text": "[a1] The anchors hold markers site-9005324-00, site-9005324-01, site-9005324-09. [a2] 557213: The sandbank shifts south after storms, closing a channel that once reached the estuary. [a3] 4582713: The sandbank shifts south after storms, closing a channel that once reached the estuary. [a4] 2511646: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [a5] 797876: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. [a6] 4448679 7282165 7793866 7581720 9247265 7445805"
      },
      {
        "ref": "b",
        "text": "[b1] The anchors hold markers site-9005324-02. [b2] They are sunk. [b3] The ropes and the sails are dry, and the oars are ready. [b4] 8542871: Buoys remain useful after sunset because reflective panels catch a flashlight beam. [b5] 9500070: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [b6] 3042016: Buoys remain useful after sunset because reflective panels catch a flashlight beam. [b7] 7665785 3812425 6720757 9629415 3599035 3840624 2236185 6591009 9919030 5280054 71604 5277749 6840657 2945802"
      },
      {
        "ref": "c",
        "text": "[c1] The anchors hold markers site-9005324-02. [c2] 3447435: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. [c3] 9266140: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [c4] 3701833: The sandbank shifts south after storms, closing a channel that once reached the estuary. [c5] 1606148: Buoys remain useful after sunset because reflective panels catch a flashlight beam. [c6] 2592073 6557317 169708 7175775 1122556 3886040 2050662 5472918 8925170 5426207 5683672"
      },
      {
        "ref": "d",
        "text": "[d1] The anchors hold markers site-9005324-03. [d2] 7265559: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [d3] 8837724: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [d4] 4216459: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [d5] 4168636: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [d6] 9956257 2096918 1758174 3778636 8993691 2692771 8469914 9043720 2684521 6148130 8536526 2733887 6711454"
      },
      {
        "ref": "e",
        "text": "[e1] The anchors hold markers site-9005324-04. [e2] 2094423: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [e3] 3212562: The sandbank shifts south after storms, closing a channel that once reached the estuary. [e4] 6789057: Buoys remain useful after sunset because reflective panels catch a flashlight beam. [e5] 1246634: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. [e6] 8215322 7220161 13175 7582573 931523 5386248 821232 9122674 8485605 1435797 613816 4297123 9951552"
      },
      {
        "ref": "f",
        "text": "[f1] The anchors hold markers site-9005324-05. [f2] 6798120: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. [f3] 1628977: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [f4] 3059588: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. [f5] 8498254: The sandbank shifts south after storms, closing a channel that once reached the estuary. [f6] 4223194 5680072 3072794 6332179 9415343 565570 1292949 1765140"
      },
      {
        "ref": "g",
        "text": "[g1] The anchors hold markers site-9005324-06. [g2] 2976528: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [g3] 5840763: The sandbank shifts south after storms, closing a channel that once reached the estuary. [g4] 1421727: The sandbank shifts south after storms, closing a channel that once reached the estuary. [g5] 8684880: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [g6] 925287 2567293 726091 6968689 6036900 5447877 4014384 926338 6876737 5781036 9001882 9597952"
      },
      {
        "ref": "h",
        "text": "[h1] The anchors hold markers site-9005324-07. [h2] 1362518: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. [h3] 626915: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [h4] 7093640: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. [h5] 6954601: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [h6] 3423838 9367166 8128467 3068614 1347767 865628"
      },
      {
        "ref": "i",
        "text": "[i1] The anchors hold markers site-9005324-08. [i2] 6178650: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [i3] 5795299: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [i4] 8223407: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [i5] 1640353: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. [i6] 635767 4191814 5917349 7174091 7869424 9688939 5488273 992412 9616085 3319496 1119199 5293317"
      }
    ],
    "passage_version": "beebaaffabb0cf5352d7e5a3a20168a0906ce05125e7aa38edb732097e83e49c",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 75,
        "text": "The anchors hold markers site-9005324-00, site-9005324-01, site-9005324-09."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 76,
        "end": 172,
        "text": "557213: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 173,
        "end": 270,
        "text": "4582713: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 271,
        "end": 365,
        "text": "2511646: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 366,
        "end": 465,
        "text": "797876: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "a6",
        "paragraph": "a",
        "start": 466,
        "end": 513,
        "text": "4448679 7282165 7793866 7581720 9247265 7445805"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 41,
        "text": "The anchors hold markers site-9005324-02."
      },
      {
        "id": "b2",
        "paragraph": "b",
        "start": 42,
        "end": 56,
        "text": "They are sunk."
      },
      {
        "id": "b3",
        "paragraph": "b",
        "start": 57,
        "end": 113,
        "text": "The ropes and the sails are dry, and the oars are ready."
      },
      {
        "id": "b4",
        "paragraph": "b",
        "start": 114,
        "end": 206,
        "text": "8542871: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 207,
        "end": 300,
        "text": "9500070: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 301,
        "end": 393,
        "text": "3042016: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 394,
        "end": 503,
        "text": "7665785 3812425 6720757 9629415 3599035 3840624 2236185 6591009 9919030 5280054 71604 5277749 6840657 2945802"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 41,
        "text": "The anchors hold markers site-9005324-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 42,
        "end": 142,
        "text": "3447435: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 143,
        "end": 236,
        "text": "9266140: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 237,
        "end": 334,
        "text": "3701833: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 335,
        "end": 427,
        "text": "1606148: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 428,
        "end": 514,
        "text": "2592073 6557317 169708 7175775 1122556 3886040 2050662 5472918 8925170 5426207 5683672"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 41,
        "text": "The anchors hold markers site-9005324-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 42,
        "end": 142,
        "text": "7265559: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 143,
        "end": 243,
        "text": "8837724: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 244,
        "end": 337,
        "text": "4216459: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 338,
        "end": 432,
        "text": "4168636: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "d6",
        "paragraph": "d",
        "start": 433,
        "end": 536,
        "text": "9956257 2096918 1758174 3778636 8993691 2692771 8469914 9043720 2684521 6148130 8536526 2733887 6711454"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 41,
        "text": "The anchors hold markers site-9005324-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 42,
        "end": 142,
        "text": "2094423: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 143,
        "end": 240,
        "text": "3212562: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 241,
        "end": 333,
        "text": "6789057: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 334,
        "end": 434,
        "text": "1246634: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "e6",
        "paragraph": "e",
        "start": 435,
        "end": 533,
        "text": "8215322 7220161 13175 7582573 931523 5386248 821232 9122674 8485605 1435797 613816 4297123 9951552"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 41,
        "text": "The anchors hold markers site-9005324-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 42,
        "end": 140,
        "text": "6798120: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 141,
        "end": 234,
        "text": "1628977: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 235,
        "end": 333,
        "text": "3059588: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 334,
        "end": 431,
        "text": "8498254: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "f6",
        "paragraph": "f",
        "start": 432,
        "end": 494,
        "text": "4223194 5680072 3072794 6332179 9415343 565570 1292949 1765140"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 41,
        "text": "The anchors hold markers site-9005324-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 42,
        "end": 142,
        "text": "2976528: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 143,
        "end": 240,
        "text": "5840763: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 241,
        "end": 338,
        "text": "1421727: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 339,
        "end": 432,
        "text": "8684880: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "start": 433,
        "end": 525,
        "text": "925287 2567293 726091 6968689 6036900 5447877 4014384 926338 6876737 5781036 9001882 9597952"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 41,
        "text": "The anchors hold markers site-9005324-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 42,
        "end": 142,
        "text": "1362518: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 143,
        "end": 236,
        "text": "626915: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 237,
        "end": 337,
        "text": "7093640: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 338,
        "end": 432,
        "text": "6954601: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "start": 433,
        "end": 479,
        "text": "3423838 9367166 8128467 3068614 1347767 865628"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 41,
        "text": "The anchors hold markers site-9005324-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 42,
        "end": 136,
        "text": "6178650: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 137,
        "end": 237,
        "text": "5795299: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 238,
        "end": 338,
        "text": "8223407: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 339,
        "end": 439,
        "text": "1640353: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "start": 440,
        "end": 533,
        "text": "635767 4191814 5917349 7174091 7869424 9688939 5488273 992412 9616085 3319496 1119199 5293317"
      }
    ],
    "fixed_visible_text": [
      "What site-9005324 detail appears at number 2?",
      "What site-9005324 detail appears at number 3?",
      "What site-9005324 detail appears at number 4?",
      "What site-9005324 detail appears at number 5?",
      "What site-9005324 detail appears at number 6?",
      "What site-9005324 detail appears at number 7?",
      "What site-9005324 detail appears at number 8?",
      "What site-9005324 detail appears at number 9?",
      "What site-9005324 detail appears at number 10?",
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

### 2026-12-28 19:56:12 +0330 · refine · decoded-response

[Event 38](events/000038-20261228-195612+0330-refine-decoded-response.json)

```
{
  "questions": {
    "q-a-1": {
      "slot": "q-a-1",
      "prompt": "What site-9005324 detail appears at number 1? Apply reading criterion 1.",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-9005324-00"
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
            "text": "site-9005324-00"
          }
        ],
        "sentence_ids": []
      }
    }
  }
}
```

### 2026-12-28 19:56:12 +0330 · refine · validated-response

[Event 39](events/000039-20261228-195612+0330-refine-validated-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "site-9005324",
      "paragraphs": [
        {
          "ref": "a",
          "text": "The anchors hold markers site-9005324-00, site-9005324-01, site-9005324-09. 557213: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4582713: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2511646: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 797876: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4448679 7282165 7793866 7581720 9247265 7445805"
        },
        {
          "ref": "b",
          "text": "The anchors hold markers site-9005324-02. They are sunk. The ropes and the sails are dry, and the oars are ready. 8542871: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 9500070: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3042016: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 7665785 3812425 6720757 9629415 3599035 3840624 2236185 6591009 9919030 5280054 71604 5277749 6840657 2945802"
        },
        {
          "ref": "c",
          "text": "The anchors hold markers site-9005324-02. 3447435: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 9266140: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3701833: The sandbank shifts south after storms, closing a channel that once reached the estuary. 1606148: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 2592073 6557317 169708 7175775 1122556 3886040 2050662 5472918 8925170 5426207 5683672"
        },
        {
          "ref": "d",
          "text": "The anchors hold markers site-9005324-03. 7265559: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 8837724: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 4216459: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 4168636: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 9956257 2096918 1758174 3778636 8993691 2692771 8469914 9043720 2684521 6148130 8536526 2733887 6711454"
        },
        {
          "ref": "e",
          "text": "The anchors hold markers site-9005324-04. 2094423: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 3212562: The sandbank shifts south after storms, closing a channel that once reached the estuary. 6789057: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 1246634: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 8215322 7220161 13175 7582573 931523 5386248 821232 9122674 8485605 1435797 613816 4297123 9951552"
        },
        {
          "ref": "f",
          "text": "The anchors hold markers site-9005324-05. 6798120: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1628977: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3059588: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 8498254: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4223194 5680072 3072794 6332179 9415343 565570 1292949 1765140"
        },
        {
          "ref": "g",
          "text": "The anchors hold markers site-9005324-06. 2976528: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 5840763: The sandbank shifts south after storms, closing a channel that once reached the estuary. 1421727: The sandbank shifts south after storms, closing a channel that once reached the estuary. 8684880: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 925287 2567293 726091 6968689 6036900 5447877 4014384 926338 6876737 5781036 9001882 9597952"
        },
        {
          "ref": "h",
          "text": "The anchors hold markers site-9005324-07. 1362518: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 626915: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7093640: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 6954601: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 3423838 9367166 8128467 3068614 1347767 865628"
        },
        {
          "ref": "i",
          "text": "The anchors hold markers site-9005324-08. 6178650: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 5795299: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 8223407: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 1640353: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 635767 4191814 5917349 7174091 7869424 9688939 5488273 992412 9616085 3319496 1119199 5293317"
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
      "prompt": "What site-9005324 detail appears at number 1? Apply reading criterion 1.",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-9005324-00"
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
            "text": "site-9005324-00"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-2",
      "prompt": "What site-9005324 detail appears at number 2?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-9005324-01"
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
            "text": "site-9005324-01"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-3",
      "prompt": "What site-9005324 detail appears at number 3?",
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
      "prompt": "What site-9005324 detail appears at number 4?",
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
            "text": "site-9005324-03"
          },
          {
            "paragraph": "f",
            "text": "The anchors hold markers site-9005324-05"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-5",
      "prompt": "What site-9005324 detail appears at number 5?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-d",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "e",
            "text": "site-9005324-04"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-6",
      "prompt": "What site-9005324 detail appears at number 6?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-d",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "site-9005324-05"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-7",
      "prompt": "What site-9005324 detail appears at number 7?",
      "justification": "Fixture",
      "family": "MATCHING_FEATURES",
      "group": "g-e",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-9005324-06"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-8",
      "prompt": "What site-9005324 detail appears at number 8?",
      "justification": "Fixture",
      "family": "MATCHING_FEATURES",
      "group": "g-e",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-9005324-07"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-9",
      "prompt": "What site-9005324 detail appears at number 9?",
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
            "text": "site-9005324-08"
          },
          {
            "paragraph": "b",
            "text": "The anchors hold markers site-9005324-02"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-10",
      "prompt": "What site-9005324 detail appears at number 10?",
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
            "text": "site-9005324-09"
          }
        ],
        "sentence_ids": []
      }
    }
  ],
  "rationale": "Offline fixture"
}
```

### 2026-12-28 19:56:12 +0330 · refine · refinement-validated

[Event 42](events/000042-20261228-195612+0330-refine-refinement-validated.json)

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
        "prompt": "What site-9005324 detail appears at number 1?",
        "justification": "Fixture",
        "family": "SHORT_ANSWER",
        "answer": [
          "site-9005324-00"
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
              "text": "site-9005324-00"
            }
          ],
          "sentence_ids": []
        }
      },
      "after": {
        "slot": "q-a-1",
        "prompt": "What site-9005324 detail appears at number 1? Apply reading criterion 1.",
        "justification": "Fixture",
        "family": "SHORT_ANSWER",
        "answer": [
          "site-9005324-00"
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
              "text": "site-9005324-00"
            }
          ],
          "sentence_ids": []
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
  "frozen_passage_fingerprint": "2d739a4b64cc989dedc4ebcece146fd3375f3ba1ff51c4e9b46357bc3f9ec229",
  "requires_fresh_review": true
}
```

### 2026-12-28 19:56:13 +0330 · refine · fresh-review-decision

[Event 51](events/000051-20261228-195613+0330-refine-fresh-review-decision.json)

```
{
  "original_defects_resolved": false,
  "remaining_original_defects": [
    {
      "stage": "review",
      "code": "review_clarity",
      "entity": "q-a-1",
      "path": [
        "questions",
        "q-a-1",
        "prompt"
      ],
      "observed": {
        "reason": "The prompt needs an explicit criterion.",
        "affected_ids": [
          "unit-2e5e7d1bcc98beac45c7a7d644860938"
        ],
        "affected_slots": [
          "q-a-1"
        ],
        "evidence_identifiers": [],
        "relationship": null
      },
      "category": "educational",
      "severity": "major",
      "expected": "Narrow the prompt to one defensible answer from the passage.",
      "required_correction": "Narrow the prompt to one defensible answer from the passage.",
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
        "question_prompt": "What site-9005324 detail appears at number 1?",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The anchors hold markers site-9005324-00, site-9005324-01, site-9005324-09. 557213: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4582713: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2511646: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 797876: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4448679 7282165 7793866 7581720 9247265 7445805"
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
      "question_id": "unit-2e5e7d1bcc98beac45c7a7d644860938",
      "slot_id": "q-a-1",
      "family": "SHORT_ANSWER",
      "competency": "R02",
      "difficulty": "A1",
      "defective_field": [
        "prompt"
      ],
      "reviewer_explanation": "The prompt needs an explicit criterion.",
      "supporting_evidence": {
        "author": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "a",
              "text": "site-9005324-00"
            }
          ],
          "sentence_ids": []
        },
        "independent": []
      },
      "repair_action": "rewrite_prompt",
      "editable_fields": [
        [
          "prompt"
        ]
      ],
      "repair_scope": [
        "q-a-1"
      ]
    }
  ],
  "new_blocking_defects": []
}
```

### 2026-12-28 19:56:13 +0330 · refine · before-refinement

[Event 56](events/000056-20261228-195613+0330-refine-before-refinement.json)

```
{
  "draft": {
    "passages": [
      {
        "slot": "passage-a",
        "title": "site-9005324",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The anchors hold markers site-9005324-00, site-9005324-01, site-9005324-09. 557213: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4582713: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2511646: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 797876: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4448679 7282165 7793866 7581720 9247265 7445805"
          },
          {
            "ref": "b",
            "text": "The anchors hold markers site-9005324-02. They are sunk. The ropes and the sails are dry, and the oars are ready. 8542871: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 9500070: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3042016: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 7665785 3812425 6720757 9629415 3599035 3840624 2236185 6591009 9919030 5280054 71604 5277749 6840657 2945802"
          },
          {
            "ref": "c",
            "text": "The anchors hold markers site-9005324-02. 3447435: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 9266140: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3701833: The sandbank shifts south after storms, closing a channel that once reached the estuary. 1606148: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 2592073 6557317 169708 7175775 1122556 3886040 2050662 5472918 8925170 5426207 5683672"
          },
          {
            "ref": "d",
            "text": "The anchors hold markers site-9005324-03. 7265559: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 8837724: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 4216459: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 4168636: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 9956257 2096918 1758174 3778636 8993691 2692771 8469914 9043720 2684521 6148130 8536526 2733887 6711454"
          },
          {
            "ref": "e",
            "text": "The anchors hold markers site-9005324-04. 2094423: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 3212562: The sandbank shifts south after storms, closing a channel that once reached the estuary. 6789057: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 1246634: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 8215322 7220161 13175 7582573 931523 5386248 821232 9122674 8485605 1435797 613816 4297123 9951552"
          },
          {
            "ref": "f",
            "text": "The anchors hold markers site-9005324-05. 6798120: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1628977: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3059588: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 8498254: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4223194 5680072 3072794 6332179 9415343 565570 1292949 1765140"
          },
          {
            "ref": "g",
            "text": "The anchors hold markers site-9005324-06. 2976528: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 5840763: The sandbank shifts south after storms, closing a channel that once reached the estuary. 1421727: The sandbank shifts south after storms, closing a channel that once reached the estuary. 8684880: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 925287 2567293 726091 6968689 6036900 5447877 4014384 926338 6876737 5781036 9001882 9597952"
          },
          {
            "ref": "h",
            "text": "The anchors hold markers site-9005324-07. 1362518: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 626915: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7093640: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 6954601: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 3423838 9367166 8128467 3068614 1347767 865628"
          },
          {
            "ref": "i",
            "text": "The anchors hold markers site-9005324-08. 6178650: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 5795299: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 8223407: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 1640353: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 635767 4191814 5917349 7174091 7869424 9688939 5488273 992412 9616085 3319496 1119199 5293317"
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
        "prompt": "What site-9005324 detail appears at number 1? Apply reading criterion 1.",
        "justification": "Fixture",
        "family": "SHORT_ANSWER",
        "answer": [
          "site-9005324-00"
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
              "text": "site-9005324-00"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-2",
        "prompt": "What site-9005324 detail appears at number 2?",
        "justification": "Fixture",
        "family": "SHORT_ANSWER",
        "answer": [
          "site-9005324-01"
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
              "text": "site-9005324-01"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-3",
        "prompt": "What site-9005324 detail appears at number 3?",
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
        "prompt": "What site-9005324 detail appears at number 4?",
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
              "text": "site-9005324-03"
            },
            {
              "paragraph": "f",
              "text": "The anchors hold markers site-9005324-05"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-5",
        "prompt": "What site-9005324 detail appears at number 5?",
        "justification": "Fixture",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "group": "g-d",
        "answer": "a",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "e",
              "text": "site-9005324-04"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-6",
        "prompt": "What site-9005324 detail appears at number 6?",
        "justification": "Fixture",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "group": "g-d",
        "answer": "b",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "f",
              "text": "site-9005324-05"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-7",
        "prompt": "What site-9005324 detail appears at number 7?",
        "justification": "Fixture",
        "family": "MATCHING_FEATURES",
        "group": "g-e",
        "answer": "c",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "g",
              "text": "site-9005324-06"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-8",
        "prompt": "What site-9005324 detail appears at number 8?",
        "justification": "Fixture",
        "family": "MATCHING_FEATURES",
        "group": "g-e",
        "answer": "d",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "h",
              "text": "site-9005324-07"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-9",
        "prompt": "What site-9005324 detail appears at number 9?",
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
              "text": "site-9005324-08"
            },
            {
              "paragraph": "b",
              "text": "The anchors hold markers site-9005324-02"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-10",
        "prompt": "What site-9005324 detail appears at number 10?",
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
              "text": "site-9005324-09"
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
      "code": "review_clarity",
      "entity": "q-a-1",
      "path": [
        "questions",
        "q-a-1",
        "prompt"
      ],
      "observed": {
        "reason": "The prompt needs an explicit criterion.",
        "affected_ids": [
          "unit-2e5e7d1bcc98beac45c7a7d644860938"
        ],
        "affected_slots": [
          "q-a-1"
        ],
        "evidence_identifiers": [],
        "relationship": null
      },
      "category": "educational",
      "severity": "major",
      "expected": "Narrow the prompt to one defensible answer from the passage.",
      "required_correction": "Narrow the prompt to one defensible answer from the passage.",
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
        "question_prompt": "What site-9005324 detail appears at number 1? Apply reading criterion 1.",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The anchors hold markers site-9005324-00, site-9005324-01, site-9005324-09. 557213: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4582713: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2511646: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 797876: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4448679 7282165 7793866 7581720 9247265 7445805"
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
      "question_id": "unit-2e5e7d1bcc98beac45c7a7d644860938",
      "slot_id": "q-a-1",
      "family": "SHORT_ANSWER",
      "competency": "R02",
      "difficulty": "A1",
      "defective_field": [
        "prompt"
      ],
      "reviewer_explanation": "The prompt needs an explicit criterion.",
      "supporting_evidence": {
        "author": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "a",
              "text": "site-9005324-00"
            }
          ],
          "sentence_ids": []
        },
        "independent": []
      },
      "repair_action": "rewrite_prompt",
      "editable_fields": [
        [
          "prompt"
        ]
      ],
      "repair_scope": [
        "q-a-1"
      ]
    }
  ],
  "frozen_passage_fingerprint": "ed9c0b9cd672aedecabb305f838bcb7ff8d84e9bf2c4c2e91095993a7f34770d"
}
```

### 2026-12-28 19:56:13 +0330 · refine · operation-started

[Event 57](events/000057-20261228-195613+0330-refine-operation-started.json)

```
{
  "module_id": "946cf051-c460-49d1-908a-0fb98f6a86a6",
  "operation": "refine",
  "request": {
    "_candidate_id": "946cf051-c460-49d1-908a-0fb98f6a86a6",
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
        "code": "review_clarity",
        "entity": "q-a-1",
        "path": [
          "questions",
          "q-a-1",
          "prompt"
        ],
        "observed": {
          "reason": "The prompt needs an explicit criterion.",
          "affected_ids": [
            "unit-2e5e7d1bcc98beac45c7a7d644860938"
          ],
          "affected_slots": [
            "q-a-1"
          ],
          "evidence_identifiers": [],
          "relationship": null
        },
        "category": "educational",
        "severity": "major",
        "expected": "Narrow the prompt to one defensible answer from the passage.",
        "required_correction": "Narrow the prompt to one defensible answer from the passage.",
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
          "question_prompt": "What site-9005324 detail appears at number 1? Apply reading criterion 1.",
          "paragraphs": [
            {
              "ref": "a",
              "text": "The anchors hold markers site-9005324-00, site-9005324-01, site-9005324-09. 557213: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4582713: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2511646: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 797876: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4448679 7282165 7793866 7581720 9247265 7445805"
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
        "question_id": "unit-2e5e7d1bcc98beac45c7a7d644860938",
        "slot_id": "q-a-1",
        "family": "SHORT_ANSWER",
        "competency": "R02",
        "difficulty": "A1",
        "defective_field": [
          "prompt"
        ],
        "reviewer_explanation": "The prompt needs an explicit criterion.",
        "supporting_evidence": {
          "author": {
            "kind": "text",
            "anchors": [
              {
                "paragraph": "a",
                "text": "site-9005324-00"
              }
            ],
            "sentence_ids": []
          },
          "independent": []
        },
        "repair_action": "rewrite_prompt",
        "editable_fields": [
          [
            "prompt"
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
          "title": "site-9005324",
          "paragraphs": [
            {
              "ref": "a",
              "text": "The anchors hold markers site-9005324-00, site-9005324-01, site-9005324-09. 557213: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4582713: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2511646: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 797876: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4448679 7282165 7793866 7581720 9247265 7445805"
            },
            {
              "ref": "b",
              "text": "The anchors hold markers site-9005324-02. They are sunk. The ropes and the sails are dry, and the oars are ready. 8542871: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 9500070: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3042016: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 7665785 3812425 6720757 9629415 3599035 3840624 2236185 6591009 9919030 5280054 71604 5277749 6840657 2945802"
            },
            {
              "ref": "c",
              "text": "The anchors hold markers site-9005324-02. 3447435: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 9266140: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3701833: The sandbank shifts south after storms, closing a channel that once reached the estuary. 1606148: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 2592073 6557317 169708 7175775 1122556 3886040 2050662 5472918 8925170 5426207 5683672"
            },
            {
              "ref": "d",
              "text": "The anchors hold markers site-9005324-03. 7265559: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 8837724: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 4216459: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 4168636: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 9956257 2096918 1758174 3778636 8993691 2692771 8469914 9043720 2684521 6148130 8536526 2733887 6711454"
            },
            {
              "ref": "e",
              "text": "The anchors hold markers site-9005324-04. 2094423: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 3212562: The sandbank shifts south after storms, closing a channel that once reached the estuary. 6789057: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 1246634: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 8215322 7220161 13175 7582573 931523 5386248 821232 9122674 8485605 1435797 613816 4297123 9951552"
            },
            {
              "ref": "f",
              "text": "The anchors hold markers site-9005324-05. 6798120: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1628977: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3059588: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 8498254: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4223194 5680072 3072794 6332179 9415343 565570 1292949 1765140"
            },
            {
              "ref": "g",
              "text": "The anchors hold markers site-9005324-06. 2976528: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 5840763: The sandbank shifts south after storms, closing a channel that once reached the estuary. 1421727: The sandbank shifts south after storms, closing a channel that once reached the estuary. 8684880: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 925287 2567293 726091 6968689 6036900 5447877 4014384 926338 6876737 5781036 9001882 9597952"
            },
            {
              "ref": "h",
              "text": "The anchors hold markers site-9005324-07. 1362518: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 626915: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7093640: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 6954601: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 3423838 9367166 8128467 3068614 1347767 865628"
            },
            {
              "ref": "i",
              "text": "The anchors hold markers site-9005324-08. 6178650: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 5795299: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 8223407: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 1640353: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 635767 4191814 5917349 7174091 7869424 9688939 5488273 992412 9616085 3319496 1119199 5293317"
            }
          ],
          "groups": []
        }
      ],
      "questions": [
        {
          "slot": "q-a-1",
          "prompt": "What site-9005324 detail appears at number 1? Apply reading criterion 1.",
          "justification": "Fixture",
          "family": "SHORT_ANSWER",
          "answer": [
            "site-9005324-00"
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
                "text": "site-9005324-00"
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
        "text": "[a1] The anchors hold markers site-9005324-00, site-9005324-01, site-9005324-09. [a2] 557213: The sandbank shifts south after storms, closing a channel that once reached the estuary. [a3] 4582713: The sandbank shifts south after storms, closing a channel that once reached the estuary. [a4] 2511646: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [a5] 797876: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. [a6] 4448679 7282165 7793866 7581720 9247265 7445805"
      },
      {
        "ref": "b",
        "text": "[b1] The anchors hold markers site-9005324-02. [b2] They are sunk. [b3] The ropes and the sails are dry, and the oars are ready. [b4] 8542871: Buoys remain useful after sunset because reflective panels catch a flashlight beam. [b5] 9500070: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [b6] 3042016: Buoys remain useful after sunset because reflective panels catch a flashlight beam. [b7] 7665785 3812425 6720757 9629415 3599035 3840624 2236185 6591009 9919030 5280054 71604 5277749 6840657 2945802"
      },
      {
        "ref": "c",
        "text": "[c1] The anchors hold markers site-9005324-02. [c2] 3447435: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. [c3] 9266140: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [c4] 3701833: The sandbank shifts south after storms, closing a channel that once reached the estuary. [c5] 1606148: Buoys remain useful after sunset because reflective panels catch a flashlight beam. [c6] 2592073 6557317 169708 7175775 1122556 3886040 2050662 5472918 8925170 5426207 5683672"
      },
      {
        "ref": "d",
        "text": "[d1] The anchors hold markers site-9005324-03. [d2] 7265559: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [d3] 8837724: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [d4] 4216459: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [d5] 4168636: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [d6] 9956257 2096918 1758174 3778636 8993691 2692771 8469914 9043720 2684521 6148130 8536526 2733887 6711454"
      },
      {
        "ref": "e",
        "text": "[e1] The anchors hold markers site-9005324-04. [e2] 2094423: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [e3] 3212562: The sandbank shifts south after storms, closing a channel that once reached the estuary. [e4] 6789057: Buoys remain useful after sunset because reflective panels catch a flashlight beam. [e5] 1246634: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. [e6] 8215322 7220161 13175 7582573 931523 5386248 821232 9122674 8485605 1435797 613816 4297123 9951552"
      },
      {
        "ref": "f",
        "text": "[f1] The anchors hold markers site-9005324-05. [f2] 6798120: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. [f3] 1628977: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [f4] 3059588: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. [f5] 8498254: The sandbank shifts south after storms, closing a channel that once reached the estuary. [f6] 4223194 5680072 3072794 6332179 9415343 565570 1292949 1765140"
      },
      {
        "ref": "g",
        "text": "[g1] The anchors hold markers site-9005324-06. [g2] 2976528: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [g3] 5840763: The sandbank shifts south after storms, closing a channel that once reached the estuary. [g4] 1421727: The sandbank shifts south after storms, closing a channel that once reached the estuary. [g5] 8684880: A sheltered marina often disguises the force of a swell moving beneath its pontoons. [g6] 925287 2567293 726091 6968689 6036900 5447877 4014384 926338 6876737 5781036 9001882 9597952"
      },
      {
        "ref": "h",
        "text": "[h1] The anchors hold markers site-9005324-07. [h2] 1362518: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. [h3] 626915: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [h4] 7093640: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. [h5] 6954601: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [h6] 3423838 9367166 8128467 3068614 1347767 865628"
      },
      {
        "ref": "i",
        "text": "[i1] The anchors hold markers site-9005324-08. [i2] 6178650: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. [i3] 5795299: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [i4] 8223407: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. [i5] 1640353: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. [i6] 635767 4191814 5917349 7174091 7869424 9688939 5488273 992412 9616085 3319496 1119199 5293317"
      }
    ],
    "passage_version": "beebaaffabb0cf5352d7e5a3a20168a0906ce05125e7aa38edb732097e83e49c",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 75,
        "text": "The anchors hold markers site-9005324-00, site-9005324-01, site-9005324-09."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 76,
        "end": 172,
        "text": "557213: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 173,
        "end": 270,
        "text": "4582713: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 271,
        "end": 365,
        "text": "2511646: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 366,
        "end": 465,
        "text": "797876: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "a6",
        "paragraph": "a",
        "start": 466,
        "end": 513,
        "text": "4448679 7282165 7793866 7581720 9247265 7445805"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 41,
        "text": "The anchors hold markers site-9005324-02."
      },
      {
        "id": "b2",
        "paragraph": "b",
        "start": 42,
        "end": 56,
        "text": "They are sunk."
      },
      {
        "id": "b3",
        "paragraph": "b",
        "start": 57,
        "end": 113,
        "text": "The ropes and the sails are dry, and the oars are ready."
      },
      {
        "id": "b4",
        "paragraph": "b",
        "start": 114,
        "end": 206,
        "text": "8542871: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 207,
        "end": 300,
        "text": "9500070: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 301,
        "end": 393,
        "text": "3042016: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 394,
        "end": 503,
        "text": "7665785 3812425 6720757 9629415 3599035 3840624 2236185 6591009 9919030 5280054 71604 5277749 6840657 2945802"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 41,
        "text": "The anchors hold markers site-9005324-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 42,
        "end": 142,
        "text": "3447435: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 143,
        "end": 236,
        "text": "9266140: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 237,
        "end": 334,
        "text": "3701833: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 335,
        "end": 427,
        "text": "1606148: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 428,
        "end": 514,
        "text": "2592073 6557317 169708 7175775 1122556 3886040 2050662 5472918 8925170 5426207 5683672"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 41,
        "text": "The anchors hold markers site-9005324-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 42,
        "end": 142,
        "text": "7265559: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 143,
        "end": 243,
        "text": "8837724: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 244,
        "end": 337,
        "text": "4216459: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 338,
        "end": 432,
        "text": "4168636: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "d6",
        "paragraph": "d",
        "start": 433,
        "end": 536,
        "text": "9956257 2096918 1758174 3778636 8993691 2692771 8469914 9043720 2684521 6148130 8536526 2733887 6711454"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 41,
        "text": "The anchors hold markers site-9005324-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 42,
        "end": 142,
        "text": "2094423: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 143,
        "end": 240,
        "text": "3212562: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 241,
        "end": 333,
        "text": "6789057: Buoys remain useful after sunset because reflective panels catch a flashlight beam."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 334,
        "end": 434,
        "text": "1246634: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "e6",
        "paragraph": "e",
        "start": 435,
        "end": 533,
        "text": "8215322 7220161 13175 7582573 931523 5386248 821232 9122674 8485605 1435797 613816 4297123 9951552"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 41,
        "text": "The anchors hold markers site-9005324-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 42,
        "end": 140,
        "text": "6798120: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 141,
        "end": 234,
        "text": "1628977: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 235,
        "end": 333,
        "text": "3059588: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 334,
        "end": 431,
        "text": "8498254: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "f6",
        "paragraph": "f",
        "start": 432,
        "end": 494,
        "text": "4223194 5680072 3072794 6332179 9415343 565570 1292949 1765140"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 41,
        "text": "The anchors hold markers site-9005324-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 42,
        "end": 142,
        "text": "2976528: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 143,
        "end": 240,
        "text": "5840763: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 241,
        "end": 338,
        "text": "1421727: The sandbank shifts south after storms, closing a channel that once reached the estuary."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 339,
        "end": 432,
        "text": "8684880: A sheltered marina often disguises the force of a swell moving beneath its pontoons."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "start": 433,
        "end": 525,
        "text": "925287 2567293 726091 6968689 6036900 5447877 4014384 926338 6876737 5781036 9001882 9597952"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 41,
        "text": "The anchors hold markers site-9005324-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 42,
        "end": 142,
        "text": "1362518: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 143,
        "end": 236,
        "text": "626915: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 237,
        "end": 337,
        "text": "7093640: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 338,
        "end": 432,
        "text": "6954601: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "start": 433,
        "end": 479,
        "text": "3423838 9367166 8128467 3068614 1347767 865628"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 41,
        "text": "The anchors hold markers site-9005324-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 42,
        "end": 136,
        "text": "6178650: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 137,
        "end": 237,
        "text": "5795299: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 238,
        "end": 338,
        "text": "8223407: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 339,
        "end": 439,
        "text": "1640353: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "start": 440,
        "end": 533,
        "text": "635767 4191814 5917349 7174091 7869424 9688939 5488273 992412 9616085 3319496 1119199 5293317"
      }
    ],
    "fixed_visible_text": [
      "What site-9005324 detail appears at number 2?",
      "What site-9005324 detail appears at number 3?",
      "What site-9005324 detail appears at number 4?",
      "What site-9005324 detail appears at number 5?",
      "What site-9005324 detail appears at number 6?",
      "What site-9005324 detail appears at number 7?",
      "What site-9005324 detail appears at number 8?",
      "What site-9005324 detail appears at number 9?",
      "What site-9005324 detail appears at number 10?",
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

### 2026-12-28 19:56:13 +0330 · refine · decoded-response

[Event 58](events/000058-20261228-195613+0330-refine-decoded-response.json)

```
{
  "questions": {
    "q-a-1": {
      "slot": "q-a-1",
      "prompt": "What site-9005324 detail appears at number 1? Apply reading criterion 1. Apply reading criterion 2.",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-9005324-00"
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
            "text": "site-9005324-00"
          }
        ],
        "sentence_ids": []
      }
    }
  }
}
```

### 2026-12-28 19:56:13 +0330 · refine · validated-response

[Event 59](events/000059-20261228-195613+0330-refine-validated-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "site-9005324",
      "paragraphs": [
        {
          "ref": "a",
          "text": "The anchors hold markers site-9005324-00, site-9005324-01, site-9005324-09. 557213: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4582713: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2511646: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 797876: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4448679 7282165 7793866 7581720 9247265 7445805"
        },
        {
          "ref": "b",
          "text": "The anchors hold markers site-9005324-02. They are sunk. The ropes and the sails are dry, and the oars are ready. 8542871: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 9500070: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3042016: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 7665785 3812425 6720757 9629415 3599035 3840624 2236185 6591009 9919030 5280054 71604 5277749 6840657 2945802"
        },
        {
          "ref": "c",
          "text": "The anchors hold markers site-9005324-02. 3447435: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 9266140: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3701833: The sandbank shifts south after storms, closing a channel that once reached the estuary. 1606148: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 2592073 6557317 169708 7175775 1122556 3886040 2050662 5472918 8925170 5426207 5683672"
        },
        {
          "ref": "d",
          "text": "The anchors hold markers site-9005324-03. 7265559: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 8837724: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 4216459: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 4168636: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 9956257 2096918 1758174 3778636 8993691 2692771 8469914 9043720 2684521 6148130 8536526 2733887 6711454"
        },
        {
          "ref": "e",
          "text": "The anchors hold markers site-9005324-04. 2094423: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 3212562: The sandbank shifts south after storms, closing a channel that once reached the estuary. 6789057: Buoys remain useful after sunset because reflective panels catch a flashlight beam. 1246634: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 8215322 7220161 13175 7582573 931523 5386248 821232 9122674 8485605 1435797 613816 4297123 9951552"
        },
        {
          "ref": "f",
          "text": "The anchors hold markers site-9005324-05. 6798120: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 1628977: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 3059588: When the harbor mouth silts up, commercial crews follow a route marked by paired beacons. 8498254: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4223194 5680072 3072794 6332179 9415343 565570 1292949 1765140"
        },
        {
          "ref": "g",
          "text": "The anchors hold markers site-9005324-06. 2976528: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 5840763: The sandbank shifts south after storms, closing a channel that once reached the estuary. 1421727: The sandbank shifts south after storms, closing a channel that once reached the estuary. 8684880: A sheltered marina often disguises the force of a swell moving beneath its pontoons. 925287 2567293 726091 6968689 6036900 5447877 4014384 926338 6876737 5781036 9001882 9597952"
        },
        {
          "ref": "h",
          "text": "The anchors hold markers site-9005324-07. 1362518: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 626915: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 7093640: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 6954601: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 3423838 9367166 8128467 3068614 1347767 865628"
        },
        {
          "ref": "i",
          "text": "The anchors hold markers site-9005324-08. 6178650: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 5795299: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 8223407: Sheltered moorings retain heat, whereas temperatures beside the breakwater fall after dusk. 1640353: A hand-drawn chart marks the shoal with purple shading to distinguish it from deeper water. 635767 4191814 5917349 7174091 7869424 9688939 5488273 992412 9616085 3319496 1119199 5293317"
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
      "prompt": "What site-9005324 detail appears at number 1? Apply reading criterion 1. Apply reading criterion 2.",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-9005324-00"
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
            "text": "site-9005324-00"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-2",
      "prompt": "What site-9005324 detail appears at number 2?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-9005324-01"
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
            "text": "site-9005324-01"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-3",
      "prompt": "What site-9005324 detail appears at number 3?",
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
      "prompt": "What site-9005324 detail appears at number 4?",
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
            "text": "site-9005324-03"
          },
          {
            "paragraph": "f",
            "text": "The anchors hold markers site-9005324-05"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-5",
      "prompt": "What site-9005324 detail appears at number 5?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-d",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "e",
            "text": "site-9005324-04"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-6",
      "prompt": "What site-9005324 detail appears at number 6?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-d",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "site-9005324-05"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-7",
      "prompt": "What site-9005324 detail appears at number 7?",
      "justification": "Fixture",
      "family": "MATCHING_FEATURES",
      "group": "g-e",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-9005324-06"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-8",
      "prompt": "What site-9005324 detail appears at number 8?",
      "justification": "Fixture",
      "family": "MATCHING_FEATURES",
      "group": "g-e",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-9005324-07"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-9",
      "prompt": "What site-9005324 detail appears at number 9?",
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
            "text": "site-9005324-08"
          },
          {
            "paragraph": "b",
            "text": "The anchors hold markers site-9005324-02"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-10",
      "prompt": "What site-9005324 detail appears at number 10?",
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
            "text": "site-9005324-09"
          }
        ],
        "sentence_ids": []
      }
    }
  ],
  "rationale": "Offline fixture"
}
```

### 2026-12-28 19:56:13 +0330 · refine · refinement-validated

[Event 62](events/000062-20261228-195613+0330-refine-refinement-validated.json)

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
        "prompt": "What site-9005324 detail appears at number 1? Apply reading criterion 1.",
        "justification": "Fixture",
        "family": "SHORT_ANSWER",
        "answer": [
          "site-9005324-00"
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
              "text": "site-9005324-00"
            }
          ],
          "sentence_ids": []
        }
      },
      "after": {
        "slot": "q-a-1",
        "prompt": "What site-9005324 detail appears at number 1? Apply reading criterion 1. Apply reading criterion 2.",
        "justification": "Fixture",
        "family": "SHORT_ANSWER",
        "answer": [
          "site-9005324-00"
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
              "text": "site-9005324-00"
            }
          ],
          "sentence_ids": []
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
  "frozen_passage_fingerprint": "2d739a4b64cc989dedc4ebcece146fd3375f3ba1ff51c4e9b46357bc3f9ec229",
  "requires_fresh_review": true
}
```

### 2026-12-28 19:56:13 +0330 · refine · fresh-review-decision

[Event 71](events/000071-20261228-195613+0330-refine-fresh-review-decision.json)

```
{
  "original_defects_resolved": false,
  "remaining_original_defects": [
    {
      "stage": "review",
      "code": "review_clarity",
      "entity": "q-a-1",
      "path": [
        "questions",
        "q-a-1",
        "prompt"
      ],
      "observed": {
        "reason": "The prompt needs an explicit criterion.",
        "affected_ids": [
          "unit-2e5e7d1bcc98beac45c7a7d644860938"
        ],
        "affected_slots": [
          "q-a-1"
        ],
        "evidence_identifiers": [],
        "relationship": null
      },
      "category": "educational",
      "severity": "major",
      "expected": "Narrow the prompt to one defensible answer from the passage.",
      "required_correction": "Narrow the prompt to one defensible answer from the passage.",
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
        "question_prompt": "What site-9005324 detail appears at number 1? Apply reading criterion 1.",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The anchors hold markers site-9005324-00, site-9005324-01, site-9005324-09. 557213: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4582713: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2511646: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 797876: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4448679 7282165 7793866 7581720 9247265 7445805"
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
      "question_id": "unit-2e5e7d1bcc98beac45c7a7d644860938",
      "slot_id": "q-a-1",
      "family": "SHORT_ANSWER",
      "competency": "R02",
      "difficulty": "A1",
      "defective_field": [
        "prompt"
      ],
      "reviewer_explanation": "The prompt needs an explicit criterion.",
      "supporting_evidence": {
        "author": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "a",
              "text": "site-9005324-00"
            }
          ],
          "sentence_ids": []
        },
        "independent": []
      },
      "repair_action": "rewrite_prompt",
      "editable_fields": [
        [
          "prompt"
        ]
      ],
      "repair_scope": [
        "q-a-1"
      ]
    }
  ],
  "new_blocking_defects": []
}
```

### 2026-12-28 19:56:13 +0330 · refine · unresolved-failure

[Event 73](events/000073-20261228-195613+0330-refine-unresolved-failure.json)

```
[
  {
    "stage": "review",
    "code": "review_clarity",
    "entity": "q-a-1",
    "path": [
      "questions",
      "q-a-1",
      "prompt"
    ],
    "observed": {
      "reason": "The prompt needs an explicit criterion.",
      "affected_ids": [
        "unit-2e5e7d1bcc98beac45c7a7d644860938"
      ],
      "affected_slots": [
        "q-a-1"
      ],
      "evidence_identifiers": [],
      "relationship": null
    },
    "category": "educational",
    "severity": "major",
    "expected": "Narrow the prompt to one defensible answer from the passage.",
    "required_correction": "Narrow the prompt to one defensible answer from the passage.",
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
      "question_prompt": "What site-9005324 detail appears at number 1? Apply reading criterion 1. Apply reading criterion 2.",
      "paragraphs": [
        {
          "ref": "a",
          "text": "The anchors hold markers site-9005324-00, site-9005324-01, site-9005324-09. 557213: The sandbank shifts south after storms, closing a channel that once reached the estuary. 4582713: The sandbank shifts south after storms, closing a channel that once reached the estuary. 2511646: During a neap tide, a shallow inlet may stay calm while the narrows become turbulent. 797876: At low tide, the exposed mud absorbs the vibration that otherwise travels through the hull. 4448679 7282165 7793866 7581720 9247265 7445805"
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
    "question_id": "unit-2e5e7d1bcc98beac45c7a7d644860938",
    "slot_id": "q-a-1",
    "family": "SHORT_ANSWER",
    "competency": "R02",
    "difficulty": "A1",
    "defective_field": [
      "prompt"
    ],
    "reviewer_explanation": "The prompt needs an explicit criterion.",
    "supporting_evidence": {
      "author": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-9005324-00"
          }
        ],
        "sentence_ids": []
      },
      "independent": []
    },
    "repair_action": "rewrite_prompt",
    "editable_fields": [
      [
        "prompt"
      ]
    ],
    "repair_scope": [
      "q-a-1"
    ]
  }
]
```

## Final result

```
{
  "status": "rejected",
  "completed": "2026-12-28 19:56:14 +0330",
  "last_completed_stage": "review",
  "final_rejection_reason": "review_clarity",
  "retry_number": 0,
  "recovery_count": 0,
  "inference_operations_started": 9,
  "reason": "review_clarity",
  "chain_operations": 9,
  "elapsed_ms": 2811,
  "usage": {
    "operations": 9,
    "requests_attempted": 0,
    "responses_received": 0,
    "validation_failures": 0,
    "total_tokens": {
      "sum": 90,
      "observations": 9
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
    "review": "failed"
  },
  "reported_cost": "Not available"
}
```
