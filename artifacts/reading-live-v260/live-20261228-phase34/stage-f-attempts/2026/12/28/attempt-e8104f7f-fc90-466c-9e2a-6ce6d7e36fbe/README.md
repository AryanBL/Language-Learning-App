# Reading attempt

## Attempt overview

Created 2026-12-28 19:56:04 +0330 (Asia/Tehran). Noted status: approved.

```
{
  "logging_schema_version": 1,
  "attempt_id": "e8104f7f-fc90-466c-9e2a-6ce6d7e36fbe",
  "parent_attempt_id": null,
  "retry_number": 0,
  "timezone": "Asia/Tehran",
  "source_host": "AryanDesktop",
  "reading_skill_version": "2.6.0",
  "blueprint_version": "2.6.0",
  "cefr_level": "B2",
  "language": "en",
  "provider_and_model": {
    "provider": "injected"
  }
}
```

[Timeline](timeline.md) · [Attempt metadata](attempt.json)

## Generation configuration

### 2026-12-28 19:56:05 +0330 · configuration · allocation-resolved

[Event 2](events/000002-20261228-195605+0330-configuration-allocation-resolved.json)

```
{
  "module_id": "947864a8-9e33-4aec-981e-98eccc7fc623",
  "blueprint": {
    "id": "B2",
    "version": "2.6.0",
    "competency_version": "1.0.0",
    "intended_use": "full module",
    "target_band": "B2",
    "passage_count": 1,
    "scoring_unit_count": 10,
    "require_independent_passages": true,
    "passage_specs": [
      {
        "difficulty_bands": {
          "R02": "A1",
          "R03": "A2",
          "R06": "A2",
          "R01": "B1",
          "R04": "B1",
          "R08": "B2",
          "R07": "C1",
          "R09": "C2",
          "R05": "C2"
        },
        "paragraphs": {
          "min": 7,
          "max": 9
        },
        "blocks": [
          "short:02,02",
          "vocab:03",
          "ref:06",
          "choice:01",
          "endings:04,08,05",
          "choice:07,09"
        ],
        "band": "B2",
        "count": 1,
        "scoring_units_per_passage": 10,
        "words": {
          "min": 600,
          "max": 750,
          "target": 675
        },
        "genre_purposes": {
          "opinion_article": "information_and_argument",
          "feature_article": "information_and_argument",
          "formal_correspondence": "correspondence",
          "reflective_narrative": "leisure"
        },
        "allowed_topics": [
          "public services",
          "technology in daily life",
          "community decisions"
        ],
        "complexity": "Open with short everyday sentences and two prominent concrete facts. Develop increasingly nuanced claims, qualifications and perspectives so the text also supports the C1 and C2 question slots.",
        "allowed_competencies": [
          "R02",
          "R03",
          "R06",
          "R01",
          "R04",
          "R08",
          "R07",
          "R09",
          "R05"
        ],
        "family_max_units_per_passage": {
          "SHORT_ANSWER": 4,
          "VOCABULARY_IN_CONTEXT": 4,
          "REFERENCE_IDENTIFICATION": 4,
          "MULTIPLE_CHOICE": 4,
          "MATCHING_SENTENCE_ENDINGS": 4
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
        "R07"
      ],
      [
        "R08"
      ],
      [
        "R01",
        "R02",
        "R03",
        "R05",
        "R06"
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
      "band": "B2",
      "genre": "opinion_article",
      "topic": "public services",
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
          "family": "VOCABULARY_IN_CONTEXT",
          "competency": "R03",
          "difficulty": "A2"
        },
        {
          "slot": "q-a-4",
          "family": "REFERENCE_IDENTIFICATION",
          "competency": "R06",
          "difficulty": "A2"
        },
        {
          "slot": "q-a-5",
          "family": "MULTIPLE_CHOICE",
          "competency": "R01",
          "difficulty": "B1"
        },
        {
          "slot": "q-a-6",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "competency": "R04",
          "difficulty": "B1",
          "group": "g-e"
        },
        {
          "slot": "q-a-7",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "competency": "R08",
          "difficulty": "B2",
          "group": "g-e"
        },
        {
          "slot": "q-a-8",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "competency": "R05",
          "difficulty": "C2",
          "group": "g-e"
        },
        {
          "slot": "q-a-9",
          "family": "MULTIPLE_CHOICE",
          "competency": "R07",
          "difficulty": "C1"
        },
        {
          "slot": "q-a-10",
          "family": "MULTIPLE_CHOICE",
          "competency": "R09",
          "difficulty": "C2"
        }
      ],
      "word_budget": [
        67,
        83
      ],
      "groups": [
        {
          "ref": "g-e",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "questions": [
            "q-a-6",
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
    "deadline_at": "2026-12-28T16:41:05.193427+00:00"
  }
}
```

### 2026-12-28 19:56:06 +0330 · configuration · allocation-resolved

[Event 35](events/000035-20261228-195606+0330-configuration-allocation-resolved.json)

```
{
  "module_id": "0d4bcc5d-c4ea-48d1-a3bc-22990c72641f",
  "blueprint": {
    "id": "B2",
    "version": "2.6.0",
    "competency_version": "1.0.0",
    "intended_use": "full module",
    "target_band": "B2",
    "passage_count": 1,
    "scoring_unit_count": 10,
    "require_independent_passages": true,
    "passage_specs": [
      {
        "difficulty_bands": {
          "R02": "A1",
          "R03": "A2",
          "R06": "A2",
          "R01": "B1",
          "R04": "B1",
          "R08": "B2",
          "R07": "C1",
          "R09": "C2",
          "R05": "C2"
        },
        "paragraphs": {
          "min": 7,
          "max": 9
        },
        "blocks": [
          "short:02,02",
          "vocab:03",
          "ref:06",
          "choice:01",
          "endings:04,08,05",
          "choice:07,09"
        ],
        "band": "B2",
        "count": 1,
        "scoring_units_per_passage": 10,
        "words": {
          "min": 600,
          "max": 750,
          "target": 675
        },
        "genre_purposes": {
          "opinion_article": "information_and_argument",
          "feature_article": "information_and_argument",
          "formal_correspondence": "correspondence",
          "reflective_narrative": "leisure"
        },
        "allowed_topics": [
          "public services",
          "technology in daily life",
          "community decisions"
        ],
        "complexity": "Open with short everyday sentences and two prominent concrete facts. Develop increasingly nuanced claims, qualifications and perspectives so the text also supports the C1 and C2 question slots.",
        "allowed_competencies": [
          "R02",
          "R03",
          "R06",
          "R01",
          "R04",
          "R08",
          "R07",
          "R09",
          "R05"
        ],
        "family_max_units_per_passage": {
          "SHORT_ANSWER": 4,
          "VOCABULARY_IN_CONTEXT": 4,
          "REFERENCE_IDENTIFICATION": 4,
          "MULTIPLE_CHOICE": 4,
          "MATCHING_SENTENCE_ENDINGS": 4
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
        "R07"
      ],
      [
        "R08"
      ],
      [
        "R01",
        "R02",
        "R03",
        "R05",
        "R06"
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
      "band": "B2",
      "genre": "opinion_article",
      "topic": "public services",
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
          "family": "VOCABULARY_IN_CONTEXT",
          "competency": "R03",
          "difficulty": "A2"
        },
        {
          "slot": "q-a-4",
          "family": "REFERENCE_IDENTIFICATION",
          "competency": "R06",
          "difficulty": "A2"
        },
        {
          "slot": "q-a-5",
          "family": "MULTIPLE_CHOICE",
          "competency": "R01",
          "difficulty": "B1"
        },
        {
          "slot": "q-a-6",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "competency": "R04",
          "difficulty": "B1",
          "group": "g-e"
        },
        {
          "slot": "q-a-7",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "competency": "R08",
          "difficulty": "B2",
          "group": "g-e"
        },
        {
          "slot": "q-a-8",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "competency": "R05",
          "difficulty": "C2",
          "group": "g-e"
        },
        {
          "slot": "q-a-9",
          "family": "MULTIPLE_CHOICE",
          "competency": "R07",
          "difficulty": "C1"
        },
        {
          "slot": "q-a-10",
          "family": "MULTIPLE_CHOICE",
          "competency": "R09",
          "difficulty": "C2"
        }
      ],
      "word_budget": [
        67,
        83
      ],
      "groups": [
        {
          "ref": "g-e",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "questions": [
            "q-a-6",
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
    "deadline_at": "2026-12-28T16:41:05.193427+00:00"
  }
}
```

### 2026-12-28 19:56:06 +0330 · configuration · allocation-resolved

[Event 55](events/000055-20261228-195606+0330-configuration-allocation-resolved.json)

```
{
  "module_id": "43197173-05f0-450f-803e-242d4a53e786",
  "blueprint": {
    "id": "B2",
    "version": "2.6.0",
    "competency_version": "1.0.0",
    "intended_use": "full module",
    "target_band": "B2",
    "passage_count": 1,
    "scoring_unit_count": 10,
    "require_independent_passages": true,
    "passage_specs": [
      {
        "difficulty_bands": {
          "R02": "A1",
          "R03": "A2",
          "R06": "A2",
          "R01": "B1",
          "R04": "B1",
          "R08": "B2",
          "R07": "C1",
          "R09": "C2",
          "R05": "C2"
        },
        "paragraphs": {
          "min": 7,
          "max": 9
        },
        "blocks": [
          "short:02,02",
          "vocab:03",
          "ref:06",
          "choice:01",
          "endings:04,08,05",
          "choice:07,09"
        ],
        "band": "B2",
        "count": 1,
        "scoring_units_per_passage": 10,
        "words": {
          "min": 600,
          "max": 750,
          "target": 675
        },
        "genre_purposes": {
          "opinion_article": "information_and_argument",
          "feature_article": "information_and_argument",
          "formal_correspondence": "correspondence",
          "reflective_narrative": "leisure"
        },
        "allowed_topics": [
          "public services",
          "technology in daily life",
          "community decisions"
        ],
        "complexity": "Open with short everyday sentences and two prominent concrete facts. Develop increasingly nuanced claims, qualifications and perspectives so the text also supports the C1 and C2 question slots.",
        "allowed_competencies": [
          "R02",
          "R03",
          "R06",
          "R01",
          "R04",
          "R08",
          "R07",
          "R09",
          "R05"
        ],
        "family_max_units_per_passage": {
          "SHORT_ANSWER": 4,
          "VOCABULARY_IN_CONTEXT": 4,
          "REFERENCE_IDENTIFICATION": 4,
          "MULTIPLE_CHOICE": 4,
          "MATCHING_SENTENCE_ENDINGS": 4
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
        "R07"
      ],
      [
        "R08"
      ],
      [
        "R01",
        "R02",
        "R03",
        "R05",
        "R06"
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
      "band": "B2",
      "genre": "opinion_article",
      "topic": "public services",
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
          "family": "VOCABULARY_IN_CONTEXT",
          "competency": "R03",
          "difficulty": "A2"
        },
        {
          "slot": "q-a-4",
          "family": "REFERENCE_IDENTIFICATION",
          "competency": "R06",
          "difficulty": "A2"
        },
        {
          "slot": "q-a-5",
          "family": "MULTIPLE_CHOICE",
          "competency": "R01",
          "difficulty": "B1"
        },
        {
          "slot": "q-a-6",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "competency": "R04",
          "difficulty": "B1",
          "group": "g-e"
        },
        {
          "slot": "q-a-7",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "competency": "R08",
          "difficulty": "B2",
          "group": "g-e"
        },
        {
          "slot": "q-a-8",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "competency": "R05",
          "difficulty": "C2",
          "group": "g-e"
        },
        {
          "slot": "q-a-9",
          "family": "MULTIPLE_CHOICE",
          "competency": "R07",
          "difficulty": "C1"
        },
        {
          "slot": "q-a-10",
          "family": "MULTIPLE_CHOICE",
          "competency": "R09",
          "difficulty": "C2"
        }
      ],
      "word_budget": [
        67,
        83
      ],
      "groups": [
        {
          "ref": "g-e",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "questions": [
            "q-a-6",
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
    "deadline_at": "2026-12-28T16:41:05.193427+00:00"
  }
}
```

## Passage generation

### 2026-12-28 19:56:05 +0330 · passage · operation-started

[Event 4](events/000004-20261228-195605+0330-passage-operation-started.json)

```
{
  "module_id": "947864a8-9e33-4aec-981e-98eccc7fc623",
  "operation": "generate",
  "request": {
    "_candidate_id": "947864a8-9e33-4aec-981e-98eccc7fc623",
    "slots": [
      {
        "slot": "passage-a",
        "band": "B2",
        "genre": "opinion_article",
        "topic": "public services",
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
            "family": "VOCABULARY_IN_CONTEXT",
            "competency": "R03",
            "difficulty": "A2"
          },
          {
            "slot": "q-a-4",
            "family": "REFERENCE_IDENTIFICATION",
            "competency": "R06",
            "difficulty": "A2"
          },
          {
            "slot": "q-a-5",
            "family": "MULTIPLE_CHOICE",
            "competency": "R01",
            "difficulty": "B1"
          },
          {
            "slot": "q-a-6",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "competency": "R04",
            "difficulty": "B1",
            "group": "g-e"
          },
          {
            "slot": "q-a-7",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "competency": "R08",
            "difficulty": "B2",
            "group": "g-e"
          },
          {
            "slot": "q-a-8",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "competency": "R05",
            "difficulty": "C2",
            "group": "g-e"
          },
          {
            "slot": "q-a-9",
            "family": "MULTIPLE_CHOICE",
            "competency": "R07",
            "difficulty": "C1"
          },
          {
            "slot": "q-a-10",
            "family": "MULTIPLE_CHOICE",
            "competency": "R09",
            "difficulty": "C2"
          }
        ],
        "word_budget": [
          67,
          83
        ],
        "groups": [
          {
            "ref": "g-e",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "questions": [
              "q-a-6",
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
      "level": "B2",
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
          "family": "VOCABULARY_IN_CONTEXT",
          "competency": "R03",
          "difficulty": "A2",
          "reading_operation": "Use surrounding language to determine the intended sense of a word or phrase.",
          "evidence_scope": "contextual",
          "requirement": "A word or phrase whose intended sense is recoverable from surrounding language."
        },
        {
          "slot": "q-a-4",
          "family": "REFERENCE_IDENTIFICATION",
          "competency": "R06",
          "difficulty": "A2",
          "reading_operation": "Resolve a referring expression or interpret a cohesive link.",
          "evidence_scope": "target_and_antecedent",
          "requirement": "A referring expression with one defensible grammatical or discourse antecedent. Include a prior antecedent of at most four words and three plausible alternative noun phrases that the text rules out."
        },
        {
          "slot": "q-a-5",
          "family": "MULTIPLE_CHOICE",
          "competency": "R01",
          "difficulty": "B1",
          "reading_operation": "Identify the main message or summarize the text as a whole.",
          "evidence_scope": "whole_passage",
          "requirement": "A coherent central message developed across the passage."
        },
        {
          "slot": "q-a-6",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "competency": "R04",
          "difficulty": "B1",
          "group": "g-e",
          "reading_operation": "Derive a warranted implication from textual clues.",
          "evidence_scope": "contextual",
          "requirement": "Complementary textual clues that jointly warrant a conclusion left unstated. Develop relationships with distinct, defensible completions."
        },
        {
          "slot": "q-a-7",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "competency": "R08",
          "difficulty": "B2",
          "group": "g-e",
          "reading_operation": "Explain the relationship between a claim, reason, and evidence using the text.",
          "evidence_scope": "contextual",
          "requirement": "An identifiable claim and the reason or evidence the writer uses to support it. Develop relationships with distinct, defensible completions."
        },
        {
          "slot": "q-a-8",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "competency": "R05",
          "difficulty": "C2",
          "group": "g-e",
          "reading_operation": "Identify the function, order, or relationship of parts of the discourse.",
          "evidence_scope": "contextual",
          "requirement": "A discernible function, contrast, qualification or progression in the discourse. Develop relationships with distinct, defensible completions."
        },
        {
          "slot": "q-a-9",
          "family": "MULTIPLE_CHOICE",
          "competency": "R07",
          "difficulty": "C1",
          "reading_operation": "Identify the author's position or communicative intent from textual evidence.",
          "evidence_scope": "whole_passage_search",
          "requirement": "A discernible authorial attitude, stance, purpose or claim distinct from other views."
        },
        {
          "slot": "q-a-10",
          "family": "MULTIPLE_CHOICE",
          "competency": "R09",
          "difficulty": "C2",
          "reading_operation": "Integrate information from separated parts of the same passage into a single supported interpretation.",
          "evidence_scope": "cross_paragraph",
          "requirement": "Complementary information in separate paragraphs that must be combined."
        }
      ]
    },
    "segment": "passage",
    "_http_reserve": 4
  }
}
```

### 2026-12-28 19:56:05 +0330 · passage · decoded-response

[Event 5](events/000005-20261228-195605+0330-passage-decoded-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "site-520277",
      "paragraphs": [
        {
          "ref": "a",
          "text": "The register lists site-520277-00, site-520277-01, site-520277-09. 5647536: After lunch, visitors could examine the notes next to the window near the staircase. 2086144: The group met without a formal chair, since nobody had offered to lead the discussion. 5945423: The manager cancelled the appointment and put the newspapers back on their original shelf. 6858021: The group met without a formal chair, since nobody had offered to lead the discussion. 5850104 317842 8769187 8543288 4914192 3872488 3747594"
        },
        {
          "ref": "b",
          "text": "The register lists site-520277-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 9638324: Before the holidays, the committee asked residents to write one observation on a postcard. 9373224: The manager cancelled the appointment and put the newspapers back on their original shelf. 1856931: Once the shelves were empty, people brought the books down to the tram stop together. 8068254 3456875 2869572 812099 7874936 6769622 4370134 7274091 5938130 9413828"
        },
        {
          "ref": "c",
          "text": "The register lists site-520277-02. 195608: The night staff disagreed with the decision and asked the director to leave the gate open. 6628866: The night staff disagreed with the decision and asked the director to leave the gate open. 9675192: Older visitors wanted a bench beside the water so they could rest during the walk. 2883453: Before the holidays, the committee asked residents to write one observation on a postcard. 6314745 9138677 2118450 5394638 8647415 4012841"
        },
        {
          "ref": "d",
          "text": "The register lists site-520277-03. 4210440: The night staff disagreed with the decision and asked the director to leave the gate open. 1517928: The new assistant was patient with callers and always let them explain what had happened. 3247319: A month earlier, these changes would have seemed impossible to everyone in the room. 2932843: At first, the application arrived in a sealed envelope that someone left by the main door. 2750896 7692793 5335084 358134 6548097 7754340"
        },
        {
          "ref": "e",
          "text": "The register lists site-520277-04. 8136304: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 5017877: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 3002368: Before the holidays, the committee asked residents to write one observation on a postcard. 5519424: At first, the application arrived in a sealed envelope that someone left by the main door. 4633406 2243437 2513935 9433404 915393 6671164 941654"
        },
        {
          "ref": "f",
          "text": "The register lists site-520277-05. 9386831: Once the shelves were empty, people brought the books down to the tram stop together. 5891532: People agreed to keep detailed records and come back before the end of the month. 8271674: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9465416: During the second visit, each child received a card with a picture of the garden. 4782633 9561540 4797319 6672983 7370067 7848062 9114713 3904499"
        },
        {
          "ref": "g",
          "text": "The register lists site-520277-06. 7239204: The manager cancelled the appointment and put the newspapers back on their original shelf. 4173583: One director worried that changing the entrance would make the building harder to find. 541826: When the rain stopped, the younger volunteers carried every box back inside. 8908450: Before the holidays, the committee asked residents to write one observation on a postcard. 5683418 9932553 2965455 399994 9613124 2549791 6253485 7697881 4282829 7471380 6556332 3175762 7165427"
        },
        {
          "ref": "h",
          "text": "The register lists site-520277-07. 9891010: The night staff disagreed with the decision and asked the director to leave the gate open. 9374876: One director worried that changing the entrance would make the building harder to find. 5770969: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 6002596: Older visitors wanted a bench beside the water so they could rest during the walk. 4496880 5623788 5343801 4442489 9028832 7742818 1406726"
        },
        {
          "ref": "i",
          "text": "The register lists site-520277-08. 2685124: The manager cancelled the appointment and put the newspapers back on their original shelf. 2919745: One director worried that changing the entrance would make the building harder to find. 1024541: At first, the application arrived in a sealed envelope that someone left by the main door. 9301814: People agreed to keep detailed records and come back before the end of the month. 1761236 3061723 1422109 3277951 8107976 4970329 3254246 53435"
        }
      ]
    }
  ]
}
```

### 2026-12-28 19:56:05 +0330 · passage · validated-response

[Event 6](events/000006-20261228-195605+0330-passage-validated-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "site-520277",
      "paragraphs": [
        {
          "ref": "a",
          "text": "The register lists site-520277-00, site-520277-01, site-520277-09. 5647536: After lunch, visitors could examine the notes next to the window near the staircase. 2086144: The group met without a formal chair, since nobody had offered to lead the discussion. 5945423: The manager cancelled the appointment and put the newspapers back on their original shelf. 6858021: The group met without a formal chair, since nobody had offered to lead the discussion. 5850104 317842 8769187 8543288 4914192 3872488 3747594"
        },
        {
          "ref": "b",
          "text": "The register lists site-520277-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 9638324: Before the holidays, the committee asked residents to write one observation on a postcard. 9373224: The manager cancelled the appointment and put the newspapers back on their original shelf. 1856931: Once the shelves were empty, people brought the books down to the tram stop together. 8068254 3456875 2869572 812099 7874936 6769622 4370134 7274091 5938130 9413828"
        },
        {
          "ref": "c",
          "text": "The register lists site-520277-02. 195608: The night staff disagreed with the decision and asked the director to leave the gate open. 6628866: The night staff disagreed with the decision and asked the director to leave the gate open. 9675192: Older visitors wanted a bench beside the water so they could rest during the walk. 2883453: Before the holidays, the committee asked residents to write one observation on a postcard. 6314745 9138677 2118450 5394638 8647415 4012841"
        },
        {
          "ref": "d",
          "text": "The register lists site-520277-03. 4210440: The night staff disagreed with the decision and asked the director to leave the gate open. 1517928: The new assistant was patient with callers and always let them explain what had happened. 3247319: A month earlier, these changes would have seemed impossible to everyone in the room. 2932843: At first, the application arrived in a sealed envelope that someone left by the main door. 2750896 7692793 5335084 358134 6548097 7754340"
        },
        {
          "ref": "e",
          "text": "The register lists site-520277-04. 8136304: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 5017877: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 3002368: Before the holidays, the committee asked residents to write one observation on a postcard. 5519424: At first, the application arrived in a sealed envelope that someone left by the main door. 4633406 2243437 2513935 9433404 915393 6671164 941654"
        },
        {
          "ref": "f",
          "text": "The register lists site-520277-05. 9386831: Once the shelves were empty, people brought the books down to the tram stop together. 5891532: People agreed to keep detailed records and come back before the end of the month. 8271674: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9465416: During the second visit, each child received a card with a picture of the garden. 4782633 9561540 4797319 6672983 7370067 7848062 9114713 3904499"
        },
        {
          "ref": "g",
          "text": "The register lists site-520277-06. 7239204: The manager cancelled the appointment and put the newspapers back on their original shelf. 4173583: One director worried that changing the entrance would make the building harder to find. 541826: When the rain stopped, the younger volunteers carried every box back inside. 8908450: Before the holidays, the committee asked residents to write one observation on a postcard. 5683418 9932553 2965455 399994 9613124 2549791 6253485 7697881 4282829 7471380 6556332 3175762 7165427"
        },
        {
          "ref": "h",
          "text": "The register lists site-520277-07. 9891010: The night staff disagreed with the decision and asked the director to leave the gate open. 9374876: One director worried that changing the entrance would make the building harder to find. 5770969: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 6002596: Older visitors wanted a bench beside the water so they could rest during the walk. 4496880 5623788 5343801 4442489 9028832 7742818 1406726"
        },
        {
          "ref": "i",
          "text": "The register lists site-520277-08. 2685124: The manager cancelled the appointment and put the newspapers back on their original shelf. 2919745: One director worried that changing the entrance would make the building harder to find. 1024541: At first, the application arrived in a sealed envelope that someone left by the main door. 9301814: People agreed to keep detailed records and come back before the end of the month. 1761236 3061723 1422109 3277951 8107976 4970329 3254246 53435"
        }
      ]
    }
  ]
}
```

### 2026-12-28 19:56:05 +0330 · passage · passage-validation

[Event 8](events/000008-20261228-195605+0330-passage-passage-validation.json)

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

### 2026-12-28 19:56:05 +0330 · passage · passage-frozen

[Event 18](events/000018-20261228-195605+0330-passage-passage-frozen.json)

```
[
  {
    "slot": "passage-a",
    "title": "site-520277",
    "paragraphs": [
      {
        "ref": "a",
        "text": "The register lists site-520277-00, site-520277-01, site-520277-09. 5647536: After lunch, visitors could examine the notes next to the window near the staircase. 2086144: The group met without a formal chair, since nobody had offered to lead the discussion. 5945423: The manager cancelled the appointment and put the newspapers back on their original shelf. 6858021: The group met without a formal chair, since nobody had offered to lead the discussion. 5850104 317842 8769187 8543288 4914192 3872488 3747594"
      },
      {
        "ref": "b",
        "text": "The register lists site-520277-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 9638324: Before the holidays, the committee asked residents to write one observation on a postcard. 9373224: The manager cancelled the appointment and put the newspapers back on their original shelf. 1856931: Once the shelves were empty, people brought the books down to the tram stop together. 8068254 3456875 2869572 812099 7874936 6769622 4370134 7274091 5938130 9413828"
      },
      {
        "ref": "c",
        "text": "The register lists site-520277-02. 195608: The night staff disagreed with the decision and asked the director to leave the gate open. 6628866: The night staff disagreed with the decision and asked the director to leave the gate open. 9675192: Older visitors wanted a bench beside the water so they could rest during the walk. 2883453: Before the holidays, the committee asked residents to write one observation on a postcard. 6314745 9138677 2118450 5394638 8647415 4012841"
      },
      {
        "ref": "d",
        "text": "The register lists site-520277-03. 4210440: The night staff disagreed with the decision and asked the director to leave the gate open. 1517928: The new assistant was patient with callers and always let them explain what had happened. 3247319: A month earlier, these changes would have seemed impossible to everyone in the room. 2932843: At first, the application arrived in a sealed envelope that someone left by the main door. 2750896 7692793 5335084 358134 6548097 7754340"
      },
      {
        "ref": "e",
        "text": "The register lists site-520277-04. 8136304: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 5017877: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 3002368: Before the holidays, the committee asked residents to write one observation on a postcard. 5519424: At first, the application arrived in a sealed envelope that someone left by the main door. 4633406 2243437 2513935 9433404 915393 6671164 941654"
      },
      {
        "ref": "f",
        "text": "The register lists site-520277-05. 9386831: Once the shelves were empty, people brought the books down to the tram stop together. 5891532: People agreed to keep detailed records and come back before the end of the month. 8271674: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9465416: During the second visit, each child received a card with a picture of the garden. 4782633 9561540 4797319 6672983 7370067 7848062 9114713 3904499"
      },
      {
        "ref": "g",
        "text": "The register lists site-520277-06. 7239204: The manager cancelled the appointment and put the newspapers back on their original shelf. 4173583: One director worried that changing the entrance would make the building harder to find. 541826: When the rain stopped, the younger volunteers carried every box back inside. 8908450: Before the holidays, the committee asked residents to write one observation on a postcard. 5683418 9932553 2965455 399994 9613124 2549791 6253485 7697881 4282829 7471380 6556332 3175762 7165427"
      },
      {
        "ref": "h",
        "text": "The register lists site-520277-07. 9891010: The night staff disagreed with the decision and asked the director to leave the gate open. 9374876: One director worried that changing the entrance would make the building harder to find. 5770969: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 6002596: Older visitors wanted a bench beside the water so they could rest during the walk. 4496880 5623788 5343801 4442489 9028832 7742818 1406726"
      },
      {
        "ref": "i",
        "text": "The register lists site-520277-08. 2685124: The manager cancelled the appointment and put the newspapers back on their original shelf. 2919745: One director worried that changing the entrance would make the building harder to find. 1024541: At first, the application arrived in a sealed envelope that someone left by the main door. 9301814: People agreed to keep detailed records and come back before the end of the month. 1761236 3061723 1422109 3277951 8107976 4970329 3254246 53435"
      }
    ]
  }
]
```

## Question generation

### 2026-12-28 19:56:05 +0330 · question_feasibility · operation-started

[Event 9](events/000009-20261228-195605+0330-question_feasibility-operation-started.json)

```
{
  "module_id": "947864a8-9e33-4aec-981e-98eccc7fc623",
  "operation": "generate",
  "request": {
    "_candidate_id": "947864a8-9e33-4aec-981e-98eccc7fc623",
    "slots": [
      {
        "slot": "passage-a",
        "band": "B2",
        "genre": "opinion_article",
        "topic": "public services",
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
            "family": "VOCABULARY_IN_CONTEXT",
            "competency": "R03",
            "difficulty": "A2"
          },
          {
            "slot": "q-a-4",
            "family": "REFERENCE_IDENTIFICATION",
            "competency": "R06",
            "difficulty": "A2"
          },
          {
            "slot": "q-a-5",
            "family": "MULTIPLE_CHOICE",
            "competency": "R01",
            "difficulty": "B1"
          },
          {
            "slot": "q-a-6",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "competency": "R04",
            "difficulty": "B1",
            "group": "g-e"
          },
          {
            "slot": "q-a-7",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "competency": "R08",
            "difficulty": "B2",
            "group": "g-e"
          },
          {
            "slot": "q-a-8",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "competency": "R05",
            "difficulty": "C2",
            "group": "g-e"
          },
          {
            "slot": "q-a-9",
            "family": "MULTIPLE_CHOICE",
            "competency": "R07",
            "difficulty": "C1"
          },
          {
            "slot": "q-a-10",
            "family": "MULTIPLE_CHOICE",
            "competency": "R09",
            "difficulty": "C2"
          }
        ],
        "word_budget": [
          67,
          83
        ],
        "groups": [
          {
            "ref": "g-e",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "questions": [
              "q-a-6",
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
        "title": "site-520277",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-520277-00, site-520277-01, site-520277-09. 5647536: After lunch, visitors could examine the notes next to the window near the staircase. 2086144: The group met without a formal chair, since nobody had offered to lead the discussion. 5945423: The manager cancelled the appointment and put the newspapers back on their original shelf. 6858021: The group met without a formal chair, since nobody had offered to lead the discussion. 5850104 317842 8769187 8543288 4914192 3872488 3747594"
          },
          {
            "ref": "b",
            "text": "The register lists site-520277-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 9638324: Before the holidays, the committee asked residents to write one observation on a postcard. 9373224: The manager cancelled the appointment and put the newspapers back on their original shelf. 1856931: Once the shelves were empty, people brought the books down to the tram stop together. 8068254 3456875 2869572 812099 7874936 6769622 4370134 7274091 5938130 9413828"
          },
          {
            "ref": "c",
            "text": "The register lists site-520277-02. 195608: The night staff disagreed with the decision and asked the director to leave the gate open. 6628866: The night staff disagreed with the decision and asked the director to leave the gate open. 9675192: Older visitors wanted a bench beside the water so they could rest during the walk. 2883453: Before the holidays, the committee asked residents to write one observation on a postcard. 6314745 9138677 2118450 5394638 8647415 4012841"
          },
          {
            "ref": "d",
            "text": "The register lists site-520277-03. 4210440: The night staff disagreed with the decision and asked the director to leave the gate open. 1517928: The new assistant was patient with callers and always let them explain what had happened. 3247319: A month earlier, these changes would have seemed impossible to everyone in the room. 2932843: At first, the application arrived in a sealed envelope that someone left by the main door. 2750896 7692793 5335084 358134 6548097 7754340"
          },
          {
            "ref": "e",
            "text": "The register lists site-520277-04. 8136304: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 5017877: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 3002368: Before the holidays, the committee asked residents to write one observation on a postcard. 5519424: At first, the application arrived in a sealed envelope that someone left by the main door. 4633406 2243437 2513935 9433404 915393 6671164 941654"
          },
          {
            "ref": "f",
            "text": "The register lists site-520277-05. 9386831: Once the shelves were empty, people brought the books down to the tram stop together. 5891532: People agreed to keep detailed records and come back before the end of the month. 8271674: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9465416: During the second visit, each child received a card with a picture of the garden. 4782633 9561540 4797319 6672983 7370067 7848062 9114713 3904499"
          },
          {
            "ref": "g",
            "text": "The register lists site-520277-06. 7239204: The manager cancelled the appointment and put the newspapers back on their original shelf. 4173583: One director worried that changing the entrance would make the building harder to find. 541826: When the rain stopped, the younger volunteers carried every box back inside. 8908450: Before the holidays, the committee asked residents to write one observation on a postcard. 5683418 9932553 2965455 399994 9613124 2549791 6253485 7697881 4282829 7471380 6556332 3175762 7165427"
          },
          {
            "ref": "h",
            "text": "The register lists site-520277-07. 9891010: The night staff disagreed with the decision and asked the director to leave the gate open. 9374876: One director worried that changing the entrance would make the building harder to find. 5770969: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 6002596: Older visitors wanted a bench beside the water so they could rest during the walk. 4496880 5623788 5343801 4442489 9028832 7742818 1406726"
          },
          {
            "ref": "i",
            "text": "The register lists site-520277-08. 2685124: The manager cancelled the appointment and put the newspapers back on their original shelf. 2919745: One director worried that changing the entrance would make the building harder to find. 1024541: At first, the application arrived in a sealed envelope that someone left by the main door. 9301814: People agreed to keep detailed records and come back before the end of the month. 1761236 3061723 1422109 3277951 8107976 4970329 3254246 53435"
          }
        ]
      }
    ],
    "passage_version": "22ac474df1814b75eb45ffdc598c46d126d58dd51fb941fce365a823e8f2913f",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 66,
        "text": "The register lists site-520277-00, site-520277-01, site-520277-09."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 67,
        "end": 160,
        "text": "5647536: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 161,
        "end": 256,
        "text": "2086144: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 257,
        "end": 356,
        "text": "5945423: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 357,
        "end": 452,
        "text": "6858021: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "a6",
        "paragraph": "a",
        "start": 453,
        "end": 507,
        "text": "5850104 317842 8769187 8543288 4914192 3872488 3747594"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 34,
        "text": "The register lists site-520277-03."
      },
      {
        "id": "b2",
        "paragraph": "b",
        "start": 35,
        "end": 46,
        "text": "It is open."
      },
      {
        "id": "b3",
        "paragraph": "b",
        "start": 47,
        "end": 117,
        "text": "The cabinet and the ledger are locked, and the noticeboard is covered."
      },
      {
        "id": "b4",
        "paragraph": "b",
        "start": 118,
        "end": 217,
        "text": "9638324: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 218,
        "end": 317,
        "text": "9373224: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 318,
        "end": 412,
        "text": "1856931: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 413,
        "end": 491,
        "text": "8068254 3456875 2869572 812099 7874936 6769622 4370134 7274091 5938130 9413828"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 34,
        "text": "The register lists site-520277-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 35,
        "end": 133,
        "text": "195608: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 134,
        "end": 233,
        "text": "6628866: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 234,
        "end": 325,
        "text": "9675192: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 326,
        "end": 425,
        "text": "2883453: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 426,
        "end": 473,
        "text": "6314745 9138677 2118450 5394638 8647415 4012841"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 34,
        "text": "The register lists site-520277-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 35,
        "end": 134,
        "text": "4210440: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 135,
        "end": 233,
        "text": "1517928: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 234,
        "end": 327,
        "text": "3247319: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 328,
        "end": 427,
        "text": "2932843: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "d6",
        "paragraph": "d",
        "start": 428,
        "end": 474,
        "text": "2750896 7692793 5335084 358134 6548097 7754340"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 34,
        "text": "The register lists site-520277-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 35,
        "end": 133,
        "text": "8136304: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 134,
        "end": 232,
        "text": "5017877: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 233,
        "end": 332,
        "text": "3002368: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 333,
        "end": 432,
        "text": "5519424: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "e6",
        "paragraph": "e",
        "start": 433,
        "end": 486,
        "text": "4633406 2243437 2513935 9433404 915393 6671164 941654"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 34,
        "text": "The register lists site-520277-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 35,
        "end": 129,
        "text": "9386831: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 130,
        "end": 220,
        "text": "5891532: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 221,
        "end": 321,
        "text": "8271674: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 322,
        "end": 412,
        "text": "9465416: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "f6",
        "paragraph": "f",
        "start": 413,
        "end": 476,
        "text": "4782633 9561540 4797319 6672983 7370067 7848062 9114713 3904499"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 34,
        "text": "The register lists site-520277-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 35,
        "end": 134,
        "text": "7239204: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 135,
        "end": 231,
        "text": "4173583: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 232,
        "end": 316,
        "text": "541826: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 317,
        "end": 416,
        "text": "8908450: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "start": 417,
        "end": 519,
        "text": "5683418 9932553 2965455 399994 9613124 2549791 6253485 7697881 4282829 7471380 6556332 3175762 7165427"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 34,
        "text": "The register lists site-520277-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 35,
        "end": 134,
        "text": "9891010: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 135,
        "end": 231,
        "text": "9374876: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 232,
        "end": 330,
        "text": "5770969: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 331,
        "end": 422,
        "text": "6002596: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "start": 423,
        "end": 478,
        "text": "4496880 5623788 5343801 4442489 9028832 7742818 1406726"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 34,
        "text": "The register lists site-520277-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 35,
        "end": 134,
        "text": "2685124: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 135,
        "end": 231,
        "text": "2919745: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 232,
        "end": 331,
        "text": "1024541: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 332,
        "end": 422,
        "text": "9301814: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "start": 423,
        "end": 484,
        "text": "1761236 3061723 1422109 3277951 8107976 4970329 3254246 53435"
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
        "family": "VOCABULARY_IN_CONTEXT",
        "competency": "R03",
        "difficulty": "A2",
        "reading_operation": "Use surrounding language to determine the intended sense of a word or phrase.",
        "evidence_scope": "contextual",
        "requirement": "A word or phrase whose intended sense is recoverable from surrounding language."
      },
      {
        "slot": "q-a-4",
        "family": "REFERENCE_IDENTIFICATION",
        "competency": "R06",
        "difficulty": "A2",
        "reading_operation": "Resolve a referring expression or interpret a cohesive link.",
        "evidence_scope": "target_and_antecedent",
        "requirement": "A referring expression with one defensible grammatical or discourse antecedent. Include a prior antecedent of at most four words and three plausible alternative noun phrases that the text rules out."
      },
      {
        "slot": "q-a-5",
        "family": "MULTIPLE_CHOICE",
        "competency": "R01",
        "difficulty": "B1",
        "reading_operation": "Identify the main message or summarize the text as a whole.",
        "evidence_scope": "whole_passage",
        "requirement": "A coherent central message developed across the passage."
      },
      {
        "slot": "q-a-6",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "competency": "R04",
        "difficulty": "B1",
        "group": "g-e",
        "reading_operation": "Derive a warranted implication from textual clues.",
        "evidence_scope": "contextual",
        "requirement": "Complementary textual clues that jointly warrant a conclusion left unstated. Develop relationships with distinct, defensible completions."
      },
      {
        "slot": "q-a-7",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "competency": "R08",
        "difficulty": "B2",
        "group": "g-e",
        "reading_operation": "Explain the relationship between a claim, reason, and evidence using the text.",
        "evidence_scope": "contextual",
        "requirement": "An identifiable claim and the reason or evidence the writer uses to support it. Develop relationships with distinct, defensible completions."
      },
      {
        "slot": "q-a-8",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "competency": "R05",
        "difficulty": "C2",
        "group": "g-e",
        "reading_operation": "Identify the function, order, or relationship of parts of the discourse.",
        "evidence_scope": "contextual",
        "requirement": "A discernible function, contrast, qualification or progression in the discourse. Develop relationships with distinct, defensible completions."
      },
      {
        "slot": "q-a-9",
        "family": "MULTIPLE_CHOICE",
        "competency": "R07",
        "difficulty": "C1",
        "reading_operation": "Identify the author's position or communicative intent from textual evidence.",
        "evidence_scope": "whole_passage_search",
        "requirement": "A discernible authorial attitude, stance, purpose or claim distinct from other views."
      },
      {
        "slot": "q-a-10",
        "family": "MULTIPLE_CHOICE",
        "competency": "R09",
        "difficulty": "C2",
        "reading_operation": "Integrate information from separated parts of the same passage into a single supported interpretation.",
        "evidence_scope": "cross_paragraph",
        "requirement": "Complementary information in separate paragraphs that must be combined."
      }
    ],
    "segment": "question_feasibility",
    "_http_reserve": 3
  }
}
```

### 2026-12-28 19:56:05 +0330 · question_feasibility · decoded-response

[Event 10](events/000010-20261228-195605+0330-question_feasibility-decoded-response.json)

```
{
  "passage_version": "22ac474df1814b75eb45ffdc598c46d126d58dd51fb941fce365a823e8f2913f",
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
        "c1"
      ],
      "rationale": "Synthetic fixture has evidence for the assigned operation."
    },
    {
      "slot": "q-a-4",
      "feasible": true,
      "evidence_sentence_ids": [
        "b1",
        "b2",
        "b3"
      ],
      "rationale": "Synthetic fixture has evidence for the assigned operation."
    },
    {
      "slot": "q-a-5",
      "feasible": true,
      "evidence_sentence_ids": [
        "e1",
        "g1"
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
        "i1"
      ],
      "rationale": "Synthetic fixture has evidence for the assigned operation."
    },
    {
      "slot": "q-a-10",
      "feasible": true,
      "evidence_sentence_ids": [
        "a1",
        "c1"
      ],
      "rationale": "Synthetic fixture has evidence for the assigned operation."
    }
  ],
  "reference_candidates": [
    {
      "id": "ref-register",
      "slot": "q-a-4",
      "reference_type": "pronoun",
      "target": {
        "paragraph": "b",
        "text": "It",
        "sentence_id": "b2"
      },
      "antecedent": {
        "paragraph": "b",
        "text": "The register",
        "sentence_id": "b1"
      },
      "context_sentence_ids": [
        "b1",
        "b2",
        "b3"
      ],
      "grammatical_explanation": "The pronoun resumes the preceding subject.",
      "distractors": [
        "The cabinet",
        "the ledger",
        "the noticeboard"
      ]
    }
  ],
  "coherence_issue": null
}
```

### 2026-12-28 19:56:05 +0330 · question_feasibility · validated-response

[Event 11](events/000011-20261228-195605+0330-question_feasibility-validated-response.json)

```
{
  "passage_version": "22ac474df1814b75eb45ffdc598c46d126d58dd51fb941fce365a823e8f2913f",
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
        "c1"
      ],
      "rationale": "Synthetic fixture has evidence for the assigned operation.",
      "repair": null
    },
    {
      "slot": "q-a-4",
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
      "slot": "q-a-5",
      "feasible": true,
      "evidence_sentence_ids": [
        "e1",
        "g1"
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
        "i1"
      ],
      "rationale": "Synthetic fixture has evidence for the assigned operation.",
      "repair": null
    },
    {
      "slot": "q-a-10",
      "feasible": true,
      "evidence_sentence_ids": [
        "a1",
        "c1"
      ],
      "rationale": "Synthetic fixture has evidence for the assigned operation.",
      "repair": null
    }
  ],
  "reference_candidates": [
    {
      "id": "ref-register",
      "slot": "q-a-4",
      "reference_type": "pronoun",
      "target": {
        "paragraph": "b",
        "text": "It",
        "sentence_id": "b2"
      },
      "antecedent": {
        "paragraph": "b",
        "text": "The register",
        "sentence_id": "b1"
      },
      "context_sentence_ids": [
        "b1",
        "b2",
        "b3"
      ],
      "grammatical_explanation": "The pronoun resumes the preceding subject.",
      "distractors": [
        "The cabinet",
        "the ledger",
        "the noticeboard"
      ]
    }
  ],
  "coherence_issue": null
}
```

### 2026-12-28 19:56:05 +0330 · reference_review · operation-started

[Event 13](events/000013-20261228-195605+0330-reference_review-operation-started.json)

```
{
  "module_id": "947864a8-9e33-4aec-981e-98eccc7fc623",
  "operation": "generate",
  "request": {
    "_candidate_id": "947864a8-9e33-4aec-981e-98eccc7fc623",
    "slots": [
      {
        "slot": "passage-a",
        "band": "B2",
        "genre": "opinion_article",
        "topic": "public services",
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
            "family": "VOCABULARY_IN_CONTEXT",
            "competency": "R03",
            "difficulty": "A2"
          },
          {
            "slot": "q-a-4",
            "family": "REFERENCE_IDENTIFICATION",
            "competency": "R06",
            "difficulty": "A2"
          },
          {
            "slot": "q-a-5",
            "family": "MULTIPLE_CHOICE",
            "competency": "R01",
            "difficulty": "B1"
          },
          {
            "slot": "q-a-6",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "competency": "R04",
            "difficulty": "B1",
            "group": "g-e"
          },
          {
            "slot": "q-a-7",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "competency": "R08",
            "difficulty": "B2",
            "group": "g-e"
          },
          {
            "slot": "q-a-8",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "competency": "R05",
            "difficulty": "C2",
            "group": "g-e"
          },
          {
            "slot": "q-a-9",
            "family": "MULTIPLE_CHOICE",
            "competency": "R07",
            "difficulty": "C1"
          },
          {
            "slot": "q-a-10",
            "family": "MULTIPLE_CHOICE",
            "competency": "R09",
            "difficulty": "C2"
          }
        ],
        "word_budget": [
          67,
          83
        ],
        "groups": [
          {
            "ref": "g-e",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "questions": [
              "q-a-6",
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
        "title": "site-520277",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-520277-00, site-520277-01, site-520277-09. 5647536: After lunch, visitors could examine the notes next to the window near the staircase. 2086144: The group met without a formal chair, since nobody had offered to lead the discussion. 5945423: The manager cancelled the appointment and put the newspapers back on their original shelf. 6858021: The group met without a formal chair, since nobody had offered to lead the discussion. 5850104 317842 8769187 8543288 4914192 3872488 3747594"
          },
          {
            "ref": "b",
            "text": "The register lists site-520277-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 9638324: Before the holidays, the committee asked residents to write one observation on a postcard. 9373224: The manager cancelled the appointment and put the newspapers back on their original shelf. 1856931: Once the shelves were empty, people brought the books down to the tram stop together. 8068254 3456875 2869572 812099 7874936 6769622 4370134 7274091 5938130 9413828"
          },
          {
            "ref": "c",
            "text": "The register lists site-520277-02. 195608: The night staff disagreed with the decision and asked the director to leave the gate open. 6628866: The night staff disagreed with the decision and asked the director to leave the gate open. 9675192: Older visitors wanted a bench beside the water so they could rest during the walk. 2883453: Before the holidays, the committee asked residents to write one observation on a postcard. 6314745 9138677 2118450 5394638 8647415 4012841"
          },
          {
            "ref": "d",
            "text": "The register lists site-520277-03. 4210440: The night staff disagreed with the decision and asked the director to leave the gate open. 1517928: The new assistant was patient with callers and always let them explain what had happened. 3247319: A month earlier, these changes would have seemed impossible to everyone in the room. 2932843: At first, the application arrived in a sealed envelope that someone left by the main door. 2750896 7692793 5335084 358134 6548097 7754340"
          },
          {
            "ref": "e",
            "text": "The register lists site-520277-04. 8136304: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 5017877: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 3002368: Before the holidays, the committee asked residents to write one observation on a postcard. 5519424: At first, the application arrived in a sealed envelope that someone left by the main door. 4633406 2243437 2513935 9433404 915393 6671164 941654"
          },
          {
            "ref": "f",
            "text": "The register lists site-520277-05. 9386831: Once the shelves were empty, people brought the books down to the tram stop together. 5891532: People agreed to keep detailed records and come back before the end of the month. 8271674: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9465416: During the second visit, each child received a card with a picture of the garden. 4782633 9561540 4797319 6672983 7370067 7848062 9114713 3904499"
          },
          {
            "ref": "g",
            "text": "The register lists site-520277-06. 7239204: The manager cancelled the appointment and put the newspapers back on their original shelf. 4173583: One director worried that changing the entrance would make the building harder to find. 541826: When the rain stopped, the younger volunteers carried every box back inside. 8908450: Before the holidays, the committee asked residents to write one observation on a postcard. 5683418 9932553 2965455 399994 9613124 2549791 6253485 7697881 4282829 7471380 6556332 3175762 7165427"
          },
          {
            "ref": "h",
            "text": "The register lists site-520277-07. 9891010: The night staff disagreed with the decision and asked the director to leave the gate open. 9374876: One director worried that changing the entrance would make the building harder to find. 5770969: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 6002596: Older visitors wanted a bench beside the water so they could rest during the walk. 4496880 5623788 5343801 4442489 9028832 7742818 1406726"
          },
          {
            "ref": "i",
            "text": "The register lists site-520277-08. 2685124: The manager cancelled the appointment and put the newspapers back on their original shelf. 2919745: One director worried that changing the entrance would make the building harder to find. 1024541: At first, the application arrived in a sealed envelope that someone left by the main door. 9301814: People agreed to keep detailed records and come back before the end of the month. 1761236 3061723 1422109 3277951 8107976 4970329 3254246 53435"
          }
        ]
      }
    ],
    "passage_version": "22ac474df1814b75eb45ffdc598c46d126d58dd51fb941fce365a823e8f2913f",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 66,
        "text": "The register lists site-520277-00, site-520277-01, site-520277-09."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 67,
        "end": 160,
        "text": "5647536: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 161,
        "end": 256,
        "text": "2086144: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 257,
        "end": 356,
        "text": "5945423: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 357,
        "end": 452,
        "text": "6858021: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "a6",
        "paragraph": "a",
        "start": 453,
        "end": 507,
        "text": "5850104 317842 8769187 8543288 4914192 3872488 3747594"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 34,
        "text": "The register lists site-520277-03."
      },
      {
        "id": "b2",
        "paragraph": "b",
        "start": 35,
        "end": 46,
        "text": "It is open."
      },
      {
        "id": "b3",
        "paragraph": "b",
        "start": 47,
        "end": 117,
        "text": "The cabinet and the ledger are locked, and the noticeboard is covered."
      },
      {
        "id": "b4",
        "paragraph": "b",
        "start": 118,
        "end": 217,
        "text": "9638324: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 218,
        "end": 317,
        "text": "9373224: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 318,
        "end": 412,
        "text": "1856931: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 413,
        "end": 491,
        "text": "8068254 3456875 2869572 812099 7874936 6769622 4370134 7274091 5938130 9413828"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 34,
        "text": "The register lists site-520277-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 35,
        "end": 133,
        "text": "195608: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 134,
        "end": 233,
        "text": "6628866: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 234,
        "end": 325,
        "text": "9675192: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 326,
        "end": 425,
        "text": "2883453: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 426,
        "end": 473,
        "text": "6314745 9138677 2118450 5394638 8647415 4012841"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 34,
        "text": "The register lists site-520277-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 35,
        "end": 134,
        "text": "4210440: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 135,
        "end": 233,
        "text": "1517928: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 234,
        "end": 327,
        "text": "3247319: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 328,
        "end": 427,
        "text": "2932843: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "d6",
        "paragraph": "d",
        "start": 428,
        "end": 474,
        "text": "2750896 7692793 5335084 358134 6548097 7754340"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 34,
        "text": "The register lists site-520277-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 35,
        "end": 133,
        "text": "8136304: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 134,
        "end": 232,
        "text": "5017877: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 233,
        "end": 332,
        "text": "3002368: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 333,
        "end": 432,
        "text": "5519424: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "e6",
        "paragraph": "e",
        "start": 433,
        "end": 486,
        "text": "4633406 2243437 2513935 9433404 915393 6671164 941654"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 34,
        "text": "The register lists site-520277-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 35,
        "end": 129,
        "text": "9386831: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 130,
        "end": 220,
        "text": "5891532: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 221,
        "end": 321,
        "text": "8271674: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 322,
        "end": 412,
        "text": "9465416: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "f6",
        "paragraph": "f",
        "start": 413,
        "end": 476,
        "text": "4782633 9561540 4797319 6672983 7370067 7848062 9114713 3904499"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 34,
        "text": "The register lists site-520277-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 35,
        "end": 134,
        "text": "7239204: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 135,
        "end": 231,
        "text": "4173583: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 232,
        "end": 316,
        "text": "541826: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 317,
        "end": 416,
        "text": "8908450: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "start": 417,
        "end": 519,
        "text": "5683418 9932553 2965455 399994 9613124 2549791 6253485 7697881 4282829 7471380 6556332 3175762 7165427"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 34,
        "text": "The register lists site-520277-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 35,
        "end": 134,
        "text": "9891010: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 135,
        "end": 231,
        "text": "9374876: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 232,
        "end": 330,
        "text": "5770969: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 331,
        "end": 422,
        "text": "6002596: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "start": 423,
        "end": 478,
        "text": "4496880 5623788 5343801 4442489 9028832 7742818 1406726"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 34,
        "text": "The register lists site-520277-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 35,
        "end": 134,
        "text": "2685124: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 135,
        "end": 231,
        "text": "2919745: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 232,
        "end": 331,
        "text": "1024541: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 332,
        "end": 422,
        "text": "9301814: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "start": 423,
        "end": 484,
        "text": "1761236 3061723 1422109 3277951 8107976 4970329 3254246 53435"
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
        "family": "VOCABULARY_IN_CONTEXT",
        "competency": "R03",
        "difficulty": "A2",
        "reading_operation": "Use surrounding language to determine the intended sense of a word or phrase.",
        "evidence_scope": "contextual",
        "requirement": "A word or phrase whose intended sense is recoverable from surrounding language."
      },
      {
        "slot": "q-a-4",
        "family": "REFERENCE_IDENTIFICATION",
        "competency": "R06",
        "difficulty": "A2",
        "reading_operation": "Resolve a referring expression or interpret a cohesive link.",
        "evidence_scope": "target_and_antecedent",
        "requirement": "A referring expression with one defensible grammatical or discourse antecedent. Include a prior antecedent of at most four words and three plausible alternative noun phrases that the text rules out."
      },
      {
        "slot": "q-a-5",
        "family": "MULTIPLE_CHOICE",
        "competency": "R01",
        "difficulty": "B1",
        "reading_operation": "Identify the main message or summarize the text as a whole.",
        "evidence_scope": "whole_passage",
        "requirement": "A coherent central message developed across the passage."
      },
      {
        "slot": "q-a-6",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "competency": "R04",
        "difficulty": "B1",
        "group": "g-e",
        "reading_operation": "Derive a warranted implication from textual clues.",
        "evidence_scope": "contextual",
        "requirement": "Complementary textual clues that jointly warrant a conclusion left unstated. Develop relationships with distinct, defensible completions."
      },
      {
        "slot": "q-a-7",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "competency": "R08",
        "difficulty": "B2",
        "group": "g-e",
        "reading_operation": "Explain the relationship between a claim, reason, and evidence using the text.",
        "evidence_scope": "contextual",
        "requirement": "An identifiable claim and the reason or evidence the writer uses to support it. Develop relationships with distinct, defensible completions."
      },
      {
        "slot": "q-a-8",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "competency": "R05",
        "difficulty": "C2",
        "group": "g-e",
        "reading_operation": "Identify the function, order, or relationship of parts of the discourse.",
        "evidence_scope": "contextual",
        "requirement": "A discernible function, contrast, qualification or progression in the discourse. Develop relationships with distinct, defensible completions."
      },
      {
        "slot": "q-a-9",
        "family": "MULTIPLE_CHOICE",
        "competency": "R07",
        "difficulty": "C1",
        "reading_operation": "Identify the author's position or communicative intent from textual evidence.",
        "evidence_scope": "whole_passage_search",
        "requirement": "A discernible authorial attitude, stance, purpose or claim distinct from other views."
      },
      {
        "slot": "q-a-10",
        "family": "MULTIPLE_CHOICE",
        "competency": "R09",
        "difficulty": "C2",
        "reading_operation": "Integrate information from separated parts of the same passage into a single supported interpretation.",
        "evidence_scope": "cross_paragraph",
        "requirement": "Complementary information in separate paragraphs that must be combined."
      }
    ],
    "reference_candidates": [
      {
        "id": "ref-register",
        "slot": "q-a-4",
        "reference_type": "pronoun",
        "target": {
          "paragraph": "b",
          "text": "It",
          "sentence_id": "b2"
        },
        "context_sentence_ids": [
          "b1",
          "b2",
          "b3"
        ],
        "options": [
          "The cabinet",
          "the ledger",
          "the noticeboard",
          "The register"
        ]
      }
    ],
    "segment": "reference_review",
    "_http_reserve": 2
  }
}
```

### 2026-12-28 19:56:05 +0330 · reference_review · decoded-response

[Event 14](events/000014-20261228-195605+0330-reference_review-decoded-response.json)

```
{
  "passage_version": "22ac474df1814b75eb45ffdc598c46d126d58dd51fb941fce365a823e8f2913f",
  "verdicts": [
    {
      "id": "ref-register",
      "verdict": "unique",
      "resolved_antecedent": {
        "paragraph": "b",
        "sentence_id": "b1",
        "text": "The register"
      },
      "explanation": "The pronoun resumes the preceding subject.",
      "distractors": [
        {
          "text": "The cabinet",
          "plausible": true,
          "ruled_out": true,
          "explanation": "The object is introduced after the pronoun's clause."
        },
        {
          "text": "the ledger",
          "plausible": true,
          "ruled_out": true,
          "explanation": "The object is introduced after the pronoun's clause."
        },
        {
          "text": "the noticeboard",
          "plausible": true,
          "ruled_out": true,
          "explanation": "The object is introduced after the pronoun's clause."
        }
      ]
    }
  ]
}
```

### 2026-12-28 19:56:05 +0330 · reference_review · validated-response

[Event 15](events/000015-20261228-195605+0330-reference_review-validated-response.json)

```
{
  "passage_version": "22ac474df1814b75eb45ffdc598c46d126d58dd51fb941fce365a823e8f2913f",
  "verdicts": [
    {
      "id": "ref-register",
      "verdict": "unique",
      "resolved_antecedent": {
        "paragraph": "b",
        "text": "The register",
        "sentence_id": "b1"
      },
      "explanation": "The pronoun resumes the preceding subject.",
      "distractors": [
        {
          "text": "The cabinet",
          "plausible": true,
          "ruled_out": true,
          "explanation": "The object is introduced after the pronoun's clause."
        },
        {
          "text": "the ledger",
          "plausible": true,
          "ruled_out": true,
          "explanation": "The object is introduced after the pronoun's clause."
        },
        {
          "text": "the noticeboard",
          "plausible": true,
          "ruled_out": true,
          "explanation": "The object is introduced after the pronoun's clause."
        }
      ]
    }
  ]
}
```

### 2026-12-28 19:56:05 +0330 · questions · preflight-verdict

[Event 17](events/000017-20261228-195605+0330-questions-preflight-verdict.json)

```
{
  "passage_version": "22ac474df1814b75eb45ffdc598c46d126d58dd51fb941fce365a823e8f2913f",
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
        "c1"
      ],
      "rationale": "Synthetic fixture has evidence for the assigned operation.",
      "repair": null
    },
    {
      "slot": "q-a-4",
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
      "slot": "q-a-5",
      "feasible": true,
      "evidence_sentence_ids": [
        "e1",
        "g1"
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
        "i1"
      ],
      "rationale": "Synthetic fixture has evidence for the assigned operation.",
      "repair": null
    },
    {
      "slot": "q-a-10",
      "feasible": true,
      "evidence_sentence_ids": [
        "a1",
        "c1"
      ],
      "rationale": "Synthetic fixture has evidence for the assigned operation.",
      "repair": null
    }
  ],
  "approved": [
    {
      "candidate": {
        "id": "ref-register",
        "slot": "q-a-4",
        "reference_type": "pronoun",
        "target": {
          "paragraph": "b",
          "text": "It",
          "sentence_id": "b2"
        },
        "antecedent": {
          "paragraph": "b",
          "text": "The register",
          "sentence_id": "b1"
        },
        "context_sentence_ids": [
          "b1",
          "b2",
          "b3"
        ],
        "grammatical_explanation": "The pronoun resumes the preceding subject.",
        "distractors": [
          "The cabinet",
          "the ledger",
          "the noticeboard"
        ]
      },
      "review": {
        "id": "ref-register",
        "verdict": "unique",
        "resolved_antecedent": {
          "paragraph": "b",
          "text": "The register",
          "sentence_id": "b1"
        },
        "explanation": "The pronoun resumes the preceding subject.",
        "distractors": [
          {
            "text": "The cabinet",
            "plausible": true,
            "ruled_out": true,
            "explanation": "The object is introduced after the pronoun's clause."
          },
          {
            "text": "the ledger",
            "plausible": true,
            "ruled_out": true,
            "explanation": "The object is introduced after the pronoun's clause."
          },
          {
            "text": "the noticeboard",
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

### 2026-12-28 19:56:05 +0330 · questions · operation-started

[Event 19](events/000019-20261228-195605+0330-questions-operation-started.json)

```
{
  "module_id": "947864a8-9e33-4aec-981e-98eccc7fc623",
  "operation": "generate",
  "request": {
    "_candidate_id": "947864a8-9e33-4aec-981e-98eccc7fc623",
    "slots": [
      {
        "slot": "passage-a",
        "band": "B2",
        "genre": "opinion_article",
        "topic": "public services",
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
            "family": "VOCABULARY_IN_CONTEXT",
            "competency": "R03",
            "difficulty": "A2"
          },
          {
            "slot": "q-a-4",
            "family": "REFERENCE_IDENTIFICATION",
            "competency": "R06",
            "difficulty": "A2"
          },
          {
            "slot": "q-a-5",
            "family": "MULTIPLE_CHOICE",
            "competency": "R01",
            "difficulty": "B1"
          },
          {
            "slot": "q-a-6",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "competency": "R04",
            "difficulty": "B1",
            "group": "g-e"
          },
          {
            "slot": "q-a-7",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "competency": "R08",
            "difficulty": "B2",
            "group": "g-e"
          },
          {
            "slot": "q-a-8",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "competency": "R05",
            "difficulty": "C2",
            "group": "g-e"
          },
          {
            "slot": "q-a-9",
            "family": "MULTIPLE_CHOICE",
            "competency": "R07",
            "difficulty": "C1"
          },
          {
            "slot": "q-a-10",
            "family": "MULTIPLE_CHOICE",
            "competency": "R09",
            "difficulty": "C2"
          }
        ],
        "word_budget": [
          67,
          83
        ],
        "groups": [
          {
            "ref": "g-e",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "questions": [
              "q-a-6",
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
        "title": "site-520277",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-520277-00, site-520277-01, site-520277-09. 5647536: After lunch, visitors could examine the notes next to the window near the staircase. 2086144: The group met without a formal chair, since nobody had offered to lead the discussion. 5945423: The manager cancelled the appointment and put the newspapers back on their original shelf. 6858021: The group met without a formal chair, since nobody had offered to lead the discussion. 5850104 317842 8769187 8543288 4914192 3872488 3747594"
          },
          {
            "ref": "b",
            "text": "The register lists site-520277-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 9638324: Before the holidays, the committee asked residents to write one observation on a postcard. 9373224: The manager cancelled the appointment and put the newspapers back on their original shelf. 1856931: Once the shelves were empty, people brought the books down to the tram stop together. 8068254 3456875 2869572 812099 7874936 6769622 4370134 7274091 5938130 9413828"
          },
          {
            "ref": "c",
            "text": "The register lists site-520277-02. 195608: The night staff disagreed with the decision and asked the director to leave the gate open. 6628866: The night staff disagreed with the decision and asked the director to leave the gate open. 9675192: Older visitors wanted a bench beside the water so they could rest during the walk. 2883453: Before the holidays, the committee asked residents to write one observation on a postcard. 6314745 9138677 2118450 5394638 8647415 4012841"
          },
          {
            "ref": "d",
            "text": "The register lists site-520277-03. 4210440: The night staff disagreed with the decision and asked the director to leave the gate open. 1517928: The new assistant was patient with callers and always let them explain what had happened. 3247319: A month earlier, these changes would have seemed impossible to everyone in the room. 2932843: At first, the application arrived in a sealed envelope that someone left by the main door. 2750896 7692793 5335084 358134 6548097 7754340"
          },
          {
            "ref": "e",
            "text": "The register lists site-520277-04. 8136304: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 5017877: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 3002368: Before the holidays, the committee asked residents to write one observation on a postcard. 5519424: At first, the application arrived in a sealed envelope that someone left by the main door. 4633406 2243437 2513935 9433404 915393 6671164 941654"
          },
          {
            "ref": "f",
            "text": "The register lists site-520277-05. 9386831: Once the shelves were empty, people brought the books down to the tram stop together. 5891532: People agreed to keep detailed records and come back before the end of the month. 8271674: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9465416: During the second visit, each child received a card with a picture of the garden. 4782633 9561540 4797319 6672983 7370067 7848062 9114713 3904499"
          },
          {
            "ref": "g",
            "text": "The register lists site-520277-06. 7239204: The manager cancelled the appointment and put the newspapers back on their original shelf. 4173583: One director worried that changing the entrance would make the building harder to find. 541826: When the rain stopped, the younger volunteers carried every box back inside. 8908450: Before the holidays, the committee asked residents to write one observation on a postcard. 5683418 9932553 2965455 399994 9613124 2549791 6253485 7697881 4282829 7471380 6556332 3175762 7165427"
          },
          {
            "ref": "h",
            "text": "The register lists site-520277-07. 9891010: The night staff disagreed with the decision and asked the director to leave the gate open. 9374876: One director worried that changing the entrance would make the building harder to find. 5770969: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 6002596: Older visitors wanted a bench beside the water so they could rest during the walk. 4496880 5623788 5343801 4442489 9028832 7742818 1406726"
          },
          {
            "ref": "i",
            "text": "The register lists site-520277-08. 2685124: The manager cancelled the appointment and put the newspapers back on their original shelf. 2919745: One director worried that changing the entrance would make the building harder to find. 1024541: At first, the application arrived in a sealed envelope that someone left by the main door. 9301814: People agreed to keep detailed records and come back before the end of the month. 1761236 3061723 1422109 3277951 8107976 4970329 3254246 53435"
          }
        ]
      }
    ],
    "passage_version": "22ac474df1814b75eb45ffdc598c46d126d58dd51fb941fce365a823e8f2913f",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 66,
        "text": "The register lists site-520277-00, site-520277-01, site-520277-09."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 67,
        "end": 160,
        "text": "5647536: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 161,
        "end": 256,
        "text": "2086144: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 257,
        "end": 356,
        "text": "5945423: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 357,
        "end": 452,
        "text": "6858021: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "a6",
        "paragraph": "a",
        "start": 453,
        "end": 507,
        "text": "5850104 317842 8769187 8543288 4914192 3872488 3747594"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 34,
        "text": "The register lists site-520277-03."
      },
      {
        "id": "b2",
        "paragraph": "b",
        "start": 35,
        "end": 46,
        "text": "It is open."
      },
      {
        "id": "b3",
        "paragraph": "b",
        "start": 47,
        "end": 117,
        "text": "The cabinet and the ledger are locked, and the noticeboard is covered."
      },
      {
        "id": "b4",
        "paragraph": "b",
        "start": 118,
        "end": 217,
        "text": "9638324: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 218,
        "end": 317,
        "text": "9373224: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 318,
        "end": 412,
        "text": "1856931: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 413,
        "end": 491,
        "text": "8068254 3456875 2869572 812099 7874936 6769622 4370134 7274091 5938130 9413828"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 34,
        "text": "The register lists site-520277-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 35,
        "end": 133,
        "text": "195608: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 134,
        "end": 233,
        "text": "6628866: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 234,
        "end": 325,
        "text": "9675192: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 326,
        "end": 425,
        "text": "2883453: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 426,
        "end": 473,
        "text": "6314745 9138677 2118450 5394638 8647415 4012841"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 34,
        "text": "The register lists site-520277-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 35,
        "end": 134,
        "text": "4210440: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 135,
        "end": 233,
        "text": "1517928: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 234,
        "end": 327,
        "text": "3247319: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 328,
        "end": 427,
        "text": "2932843: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "d6",
        "paragraph": "d",
        "start": 428,
        "end": 474,
        "text": "2750896 7692793 5335084 358134 6548097 7754340"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 34,
        "text": "The register lists site-520277-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 35,
        "end": 133,
        "text": "8136304: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 134,
        "end": 232,
        "text": "5017877: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 233,
        "end": 332,
        "text": "3002368: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 333,
        "end": 432,
        "text": "5519424: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "e6",
        "paragraph": "e",
        "start": 433,
        "end": 486,
        "text": "4633406 2243437 2513935 9433404 915393 6671164 941654"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 34,
        "text": "The register lists site-520277-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 35,
        "end": 129,
        "text": "9386831: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 130,
        "end": 220,
        "text": "5891532: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 221,
        "end": 321,
        "text": "8271674: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 322,
        "end": 412,
        "text": "9465416: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "f6",
        "paragraph": "f",
        "start": 413,
        "end": 476,
        "text": "4782633 9561540 4797319 6672983 7370067 7848062 9114713 3904499"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 34,
        "text": "The register lists site-520277-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 35,
        "end": 134,
        "text": "7239204: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 135,
        "end": 231,
        "text": "4173583: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 232,
        "end": 316,
        "text": "541826: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 317,
        "end": 416,
        "text": "8908450: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "start": 417,
        "end": 519,
        "text": "5683418 9932553 2965455 399994 9613124 2549791 6253485 7697881 4282829 7471380 6556332 3175762 7165427"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 34,
        "text": "The register lists site-520277-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 35,
        "end": 134,
        "text": "9891010: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 135,
        "end": 231,
        "text": "9374876: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 232,
        "end": 330,
        "text": "5770969: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 331,
        "end": 422,
        "text": "6002596: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "start": 423,
        "end": 478,
        "text": "4496880 5623788 5343801 4442489 9028832 7742818 1406726"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 34,
        "text": "The register lists site-520277-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 35,
        "end": 134,
        "text": "2685124: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 135,
        "end": 231,
        "text": "2919745: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 232,
        "end": 331,
        "text": "1024541: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 332,
        "end": 422,
        "text": "9301814: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "start": 423,
        "end": 484,
        "text": "1761236 3061723 1422109 3277951 8107976 4970329 3254246 53435"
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
          "c1"
        ],
        "rationale": "Synthetic fixture has evidence for the assigned operation.",
        "repair": null
      },
      {
        "slot": "q-a-4",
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
        "slot": "q-a-5",
        "feasible": true,
        "evidence_sentence_ids": [
          "e1",
          "g1"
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
          "i1"
        ],
        "rationale": "Synthetic fixture has evidence for the assigned operation.",
        "repair": null
      },
      {
        "slot": "q-a-10",
        "feasible": true,
        "evidence_sentence_ids": [
          "a1",
          "c1"
        ],
        "rationale": "Synthetic fixture has evidence for the assigned operation.",
        "repair": null
      }
    ],
    "approved_references": [
      {
        "id": "ref-register",
        "slot": "q-a-4",
        "reference_type": "pronoun",
        "target": {
          "paragraph": "b",
          "text": "It",
          "sentence_id": "b2"
        },
        "antecedent": {
          "paragraph": "b",
          "text": "The register",
          "sentence_id": "b1"
        },
        "context_sentence_ids": [
          "b1",
          "b2",
          "b3"
        ],
        "grammatical_explanation": "The pronoun resumes the preceding subject.",
        "distractors": [
          "The cabinet",
          "the ledger",
          "the noticeboard"
        ]
      }
    ],
    "segment": "questions",
    "_http_reserve": 1
  }
}
```

### 2026-12-28 19:56:05 +0330 · questions · decoded-response

[Event 20](events/000020-20261228-195605+0330-questions-decoded-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "groups": [
        {
          "ref": "g-e",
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
        }
      ]
    }
  ],
  "questions": [
    {
      "slot": "q-a-1",
      "prompt": "What site-520277 detail appears at number 1?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-520277-00"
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
            "text": "site-520277-00"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-2",
      "prompt": "What site-520277 detail appears at number 2?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-520277-01"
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
            "text": "site-520277-01"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-3",
      "prompt": "What site-520277 detail appears at number 3?",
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
            "paragraph": "c",
            "text": "site-520277-02"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-4",
      "prompt": "What site-520277 detail appears at number 4?",
      "justification": "Fixture",
      "family": "REFERENCE_IDENTIFICATION",
      "options": [
        {
          "ref": "a",
          "text": "The register"
        },
        {
          "ref": "b",
          "text": "The cabinet"
        },
        {
          "ref": "c",
          "text": "the ledger"
        },
        {
          "ref": "d",
          "text": "the noticeboard"
        }
      ],
      "answer": "a",
      "expression": {
        "paragraph": "b",
        "text": "It"
      },
      "referent": {
        "paragraph": "b",
        "text": "The register"
      },
      "additional_anchors": []
    },
    {
      "slot": "q-a-5",
      "prompt": "What site-520277 detail appears at number 5?",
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
            "paragraph": "e",
            "text": "site-520277-04"
          },
          {
            "paragraph": "g",
            "text": "The register lists site-520277-06"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-6",
      "prompt": "What site-520277 detail appears at number 6?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-e",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "site-520277-05"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-7",
      "prompt": "What site-520277 detail appears at number 7?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-e",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-520277-06"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-8",
      "prompt": "What site-520277 detail appears at number 8?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-e",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-520277-07"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-9",
      "prompt": "What site-520277 detail appears at number 9?",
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
            "text": "site-520277-08"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-10",
      "prompt": "What site-520277 detail appears at number 10?",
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
            "paragraph": "a",
            "text": "site-520277-09"
          },
          {
            "paragraph": "c",
            "text": "The register lists site-520277-02"
          }
        ],
        "sentence_ids": []
      }
    }
  ],
  "rationale": "Offline fixture"
}
```

### 2026-12-28 19:56:05 +0330 · questions · validated-response

[Event 21](events/000021-20261228-195605+0330-questions-validated-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "groups": [
        {
          "ref": "g-e",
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
        }
      ]
    }
  ],
  "questions": [
    {
      "slot": "q-a-1",
      "prompt": "What site-520277 detail appears at number 1?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-520277-00"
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
            "text": "site-520277-00"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-2",
      "prompt": "What site-520277 detail appears at number 2?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-520277-01"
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
            "text": "site-520277-01"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-3",
      "prompt": "What site-520277 detail appears at number 3?",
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
            "paragraph": "c",
            "text": "site-520277-02"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-4",
      "prompt": "What site-520277 detail appears at number 4?",
      "justification": "Fixture",
      "family": "REFERENCE_IDENTIFICATION",
      "options": [
        {
          "ref": "a",
          "text": "The register"
        },
        {
          "ref": "b",
          "text": "The cabinet"
        },
        {
          "ref": "c",
          "text": "the ledger"
        },
        {
          "ref": "d",
          "text": "the noticeboard"
        }
      ],
      "answer": "a",
      "expression": {
        "paragraph": "b",
        "text": "It"
      },
      "referent": {
        "paragraph": "b",
        "text": "The register"
      },
      "additional_anchors": []
    },
    {
      "slot": "q-a-5",
      "prompt": "What site-520277 detail appears at number 5?",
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
            "paragraph": "e",
            "text": "site-520277-04"
          },
          {
            "paragraph": "g",
            "text": "The register lists site-520277-06"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-6",
      "prompt": "What site-520277 detail appears at number 6?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-e",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "site-520277-05"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-7",
      "prompt": "What site-520277 detail appears at number 7?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-e",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-520277-06"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-8",
      "prompt": "What site-520277 detail appears at number 8?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-e",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-520277-07"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-9",
      "prompt": "What site-520277 detail appears at number 9?",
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
            "text": "site-520277-08"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-10",
      "prompt": "What site-520277 detail appears at number 10?",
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
            "paragraph": "a",
            "text": "site-520277-09"
          },
          {
            "paragraph": "c",
            "text": "The register lists site-520277-02"
          }
        ],
        "sentence_ids": []
      }
    }
  ],
  "rationale": "Offline fixture"
}
```

### 2026-12-28 19:56:05 +0330 · questions · candidate-validated

[Event 23](events/000023-20261228-195605+0330-questions-candidate-validated.json)

```
{
  "questions": [
    {
      "difficulty": "A1",
      "id": "unit-bfd347d2d11120ff2b05e63fc7f6c07d",
      "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
      "target_band": "B2",
      "competency": "R02",
      "prompt": "What site-520277 detail appears at number 1?",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 4
      }
    },
    {
      "difficulty": "A1",
      "id": "unit-56fd25d900ec5e80971ce682724855e7",
      "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
      "target_band": "B2",
      "competency": "R02",
      "prompt": "What site-520277 detail appears at number 2?",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 4
      }
    },
    {
      "difficulty": "A2",
      "id": "unit-fe9f2bb060202d2fbeec24ebe6aa5790",
      "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
      "target_band": "B2",
      "competency": "R03",
      "prompt": "What site-520277 detail appears at number 3?",
      "family": "VOCABULARY_IN_CONTEXT",
      "response": {
        "options": [
          {
            "id": "option-30ad6ca54656ebcc2f8f777e731102ba",
            "text": "Option d"
          },
          {
            "id": "option-6b14c922063fc42fcda792cc88327a19",
            "text": "Option b"
          },
          {
            "id": "option-de80b7ec559620efdaf1eedd691ea257",
            "text": "Option a"
          },
          {
            "id": "option-f99af08f738b2f275f35641d2a9ffea9",
            "text": "Option c"
          }
        ]
      }
    },
    {
      "difficulty": "A2",
      "id": "unit-d9ba4b902071b053c5c42d581ad07446",
      "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
      "target_band": "B2",
      "competency": "R06",
      "prompt": "In paragraph B, what does “It” refer to?",
      "family": "REFERENCE_IDENTIFICATION",
      "response": {
        "options": [
          {
            "id": "option-2b78bd042a1d9b232f0e09f727593048",
            "text": "the ledger"
          },
          {
            "id": "option-8c4df8ec43984d8463e16eb20e85bccd",
            "text": "The cabinet"
          },
          {
            "id": "option-9d7bcfb44bc898d809b7ddfb54314ff1",
            "text": "The register"
          },
          {
            "id": "option-e603fc867d2b69a6ff6813177a63dd29",
            "text": "the noticeboard"
          }
        ],
        "expression": {
          "id": "expression-bdfe58c47f970e863745e836f933d94e",
          "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
          "paragraph_id": "para-1e1795d79af09a1223ae888659839794",
          "start": 35,
          "end": 37,
          "text": "It"
        }
      }
    },
    {
      "difficulty": "B1",
      "id": "unit-ce213a17a3cea5564babc45c36cdd0db",
      "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
      "target_band": "B2",
      "competency": "R01",
      "prompt": "What site-520277 detail appears at number 5?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-9e7c24b31670ebf57eabad5d8d5b29ed",
            "text": "Option a"
          },
          {
            "id": "option-a2900415352be7f59b067f77fca51b54",
            "text": "Option d"
          },
          {
            "id": "option-ac9c68a56299e2a1508740b62e65d320",
            "text": "Option b"
          },
          {
            "id": "option-af04ef06465a207496d9b2abf75e6fd6",
            "text": "Option c"
          }
        ]
      }
    },
    {
      "difficulty": "B1",
      "task_id": "group-f2f3535fc02a4e9d431cf407398bf9d5",
      "id": "unit-61ea0635590f925130c4b123f3d3826c",
      "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
      "target_band": "B2",
      "competency": "R04",
      "prompt": "What site-520277 detail appears at number 6?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-f2f3535fc02a4e9d431cf407398bf9d5"
      }
    },
    {
      "difficulty": "B2",
      "task_id": "group-f2f3535fc02a4e9d431cf407398bf9d5",
      "id": "unit-18e12f61352bdde73cdba91d883f47a3",
      "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
      "target_band": "B2",
      "competency": "R08",
      "prompt": "What site-520277 detail appears at number 7?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-f2f3535fc02a4e9d431cf407398bf9d5"
      }
    },
    {
      "difficulty": "C2",
      "task_id": "group-f2f3535fc02a4e9d431cf407398bf9d5",
      "id": "unit-bd14440dacfa404de299446f8c6e8517",
      "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
      "target_band": "B2",
      "competency": "R05",
      "prompt": "What site-520277 detail appears at number 8?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-f2f3535fc02a4e9d431cf407398bf9d5"
      }
    },
    {
      "difficulty": "C1",
      "id": "unit-60cf0a281837b895f714e3830ae7b977",
      "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
      "target_band": "B2",
      "competency": "R07",
      "prompt": "What site-520277 detail appears at number 9?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-6f4f274e9951f67297233a934bbd58db",
            "text": "Option c"
          },
          {
            "id": "option-75c81ed64a2422c4646dea104dc8ad4b",
            "text": "Option a"
          },
          {
            "id": "option-df12ff7498eab50f4e71fc6674647b05",
            "text": "Option b"
          },
          {
            "id": "option-efe0fd5636447eef3b729974e34e54b2",
            "text": "Option d"
          }
        ]
      }
    },
    {
      "difficulty": "C2",
      "id": "unit-b084286e89d19d36338796386f05b75d",
      "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
      "target_band": "B2",
      "competency": "R09",
      "prompt": "What site-520277 detail appears at number 10?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-2340998f6a2d22885e5e935c5589beeb",
            "text": "Option d"
          },
          {
            "id": "option-55be04691b8d147141dd547a3adeb226",
            "text": "Option a"
          },
          {
            "id": "option-a3f4c193262c3a473ba286d45d99d64f",
            "text": "Option c"
          },
          {
            "id": "option-ba38f978d73f72bb58c0e650e8881263",
            "text": "Option b"
          }
        ]
      }
    }
  ],
  "author_answers": [
    {
      "unit_id": "unit-bfd347d2d11120ff2b05e63fc7f6c07d",
      "answer": [
        "site-520277-00"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-47c5bb448a8bab3f5375af5aa2874156",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-2e4eb6ef81ceea7d996efeacbdc60a3d",
            "start": 19,
            "end": 33,
            "text": "site-520277-00"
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
      "unit_id": "unit-56fd25d900ec5e80971ce682724855e7",
      "answer": [
        "site-520277-01"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-22d61f00668c3e8e158da19b688db16b",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-2e4eb6ef81ceea7d996efeacbdc60a3d",
            "start": 35,
            "end": 49,
            "text": "site-520277-01"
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
      "unit_id": "unit-fe9f2bb060202d2fbeec24ebe6aa5790",
      "answer": "option-de80b7ec559620efdaf1eedd691ea257",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-5ab2d0788d4fa6a004fd1cd53ed65b9a",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-9790e56d8a3f0a25d9e0372f2f795bba",
            "start": 19,
            "end": 33,
            "text": "site-520277-02"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-d9ba4b902071b053c5c42d581ad07446",
      "answer": "option-9d7bcfb44bc898d809b7ddfb54314ff1",
      "justification": "The pronoun resumes the preceding subject.",
      "evidence": {
        "anchors": [
          {
            "id": "expression-bdfe58c47f970e863745e836f933d94e",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-1e1795d79af09a1223ae888659839794",
            "start": 35,
            "end": 37,
            "text": "It"
          },
          {
            "id": "option-9d7bcfb44bc898d809b7ddfb54314ff1",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-1e1795d79af09a1223ae888659839794",
            "start": 0,
            "end": 12,
            "text": "The register"
          },
          {
            "id": "span-47a99f41d828a24f999356989a8f525b",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-1e1795d79af09a1223ae888659839794",
            "start": 0,
            "end": 34,
            "text": "The register lists site-520277-03."
          },
          {
            "id": "span-90eb075df764d081c4bf0f54ad36202e",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-1e1795d79af09a1223ae888659839794",
            "start": 35,
            "end": 46,
            "text": "It is open."
          },
          {
            "id": "span-2d4e3fcafb72f52f38f680f32cb2f31b",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-1e1795d79af09a1223ae888659839794",
            "start": 47,
            "end": 117,
            "text": "The cabinet and the ledger are locked, and the noticeboard is covered."
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-ce213a17a3cea5564babc45c36cdd0db",
      "answer": "option-9e7c24b31670ebf57eabad5d8d5b29ed",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-78b3a8b42c8aa5c04c73e99c67749cde",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-a5c980e69b4b54cff5978dc69e9a9e0c",
            "start": 19,
            "end": 33,
            "text": "site-520277-04"
          },
          {
            "id": "span-3642caa6eaac71acbe322563c2d80cb6",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-14bd65e558d3e7ffac7005d1ad652b0a",
            "start": 0,
            "end": 33,
            "text": "The register lists site-520277-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-61ea0635590f925130c4b123f3d3826c",
      "answer": "option-1dfc67fb087ec60804c07fbb4bb8c2a5",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-c327d6121a7f2979780d2ee2da7bed7b",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-58c8329db7e0b79311b1f3a580c82f02",
            "start": 19,
            "end": 33,
            "text": "site-520277-05"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-18e12f61352bdde73cdba91d883f47a3",
      "answer": "option-256df9f7e35f865ab3ec1fdf7e5f2d9f",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-445b96e701be305dc0acff0842fb4a8f",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-14bd65e558d3e7ffac7005d1ad652b0a",
            "start": 19,
            "end": 33,
            "text": "site-520277-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-bd14440dacfa404de299446f8c6e8517",
      "answer": "option-b59dc9b0b7b5750b1a0b12206cb5e68d",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-231fedfcb29d2b8853278611a85400d4",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-94cb4464f64c6a358b3faf0f4eed85fd",
            "start": 19,
            "end": 33,
            "text": "site-520277-07"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-60cf0a281837b895f714e3830ae7b977",
      "answer": "option-75c81ed64a2422c4646dea104dc8ad4b",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-63037c2cfda6503a9a9206fc05df04bc",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-3976da98426ef6cab14c2858e8958cbd",
            "start": 19,
            "end": 33,
            "text": "site-520277-08"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-b084286e89d19d36338796386f05b75d",
      "answer": "option-55be04691b8d147141dd547a3adeb226",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-fbfbae7e7ca8e790686473fac050ae00",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-2e4eb6ef81ceea7d996efeacbdc60a3d",
            "start": 51,
            "end": 65,
            "text": "site-520277-09"
          },
          {
            "id": "span-4888cd20ca3b9756793b903c139f7414",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-9790e56d8a3f0a25d9e0372f2f795bba",
            "start": 0,
            "end": 33,
            "text": "The register lists site-520277-02"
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
      "id": "passage-78544e05ce534f871d7fb30326b4f386",
      "ordinal": 1,
      "target_band": "B2",
      "genre": "opinion_article",
      "topic": "public services",
      "reading_purpose": "information_and_argument",
      "title": "site-520277",
      "word_count": 675,
      "paragraphs": [
        {
          "id": "para-2e4eb6ef81ceea7d996efeacbdc60a3d",
          "text": "The register lists site-520277-00, site-520277-01, site-520277-09. 5647536: After lunch, visitors could examine the notes next to the window near the staircase. 2086144: The group met without a formal chair, since nobody had offered to lead the discussion. 5945423: The manager cancelled the appointment and put the newspapers back on their original shelf. 6858021: The group met without a formal chair, since nobody had offered to lead the discussion. 5850104 317842 8769187 8543288 4914192 3872488 3747594"
        },
        {
          "id": "para-1e1795d79af09a1223ae888659839794",
          "text": "The register lists site-520277-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 9638324: Before the holidays, the committee asked residents to write one observation on a postcard. 9373224: The manager cancelled the appointment and put the newspapers back on their original shelf. 1856931: Once the shelves were empty, people brought the books down to the tram stop together. 8068254 3456875 2869572 812099 7874936 6769622 4370134 7274091 5938130 9413828"
        },
        {
          "id": "para-9790e56d8a3f0a25d9e0372f2f795bba",
          "text": "The register lists site-520277-02. 195608: The night staff disagreed with the decision and asked the director to leave the gate open. 6628866: The night staff disagreed with the decision and asked the director to leave the gate open. 9675192: Older visitors wanted a bench beside the water so they could rest during the walk. 2883453: Before the holidays, the committee asked residents to write one observation on a postcard. 6314745 9138677 2118450 5394638 8647415 4012841"
        },
        {
          "id": "para-3523dd8d8847774e8054aecfc77f54b3",
          "text": "The register lists site-520277-03. 4210440: The night staff disagreed with the decision and asked the director to leave the gate open. 1517928: The new assistant was patient with callers and always let them explain what had happened. 3247319: A month earlier, these changes would have seemed impossible to everyone in the room. 2932843: At first, the application arrived in a sealed envelope that someone left by the main door. 2750896 7692793 5335084 358134 6548097 7754340"
        },
        {
          "id": "para-a5c980e69b4b54cff5978dc69e9a9e0c",
          "text": "The register lists site-520277-04. 8136304: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 5017877: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 3002368: Before the holidays, the committee asked residents to write one observation on a postcard. 5519424: At first, the application arrived in a sealed envelope that someone left by the main door. 4633406 2243437 2513935 9433404 915393 6671164 941654"
        },
        {
          "id": "para-58c8329db7e0b79311b1f3a580c82f02",
          "text": "The register lists site-520277-05. 9386831: Once the shelves were empty, people brought the books down to the tram stop together. 5891532: People agreed to keep detailed records and come back before the end of the month. 8271674: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9465416: During the second visit, each child received a card with a picture of the garden. 4782633 9561540 4797319 6672983 7370067 7848062 9114713 3904499"
        },
        {
          "id": "para-14bd65e558d3e7ffac7005d1ad652b0a",
          "text": "The register lists site-520277-06. 7239204: The manager cancelled the appointment and put the newspapers back on their original shelf. 4173583: One director worried that changing the entrance would make the building harder to find. 541826: When the rain stopped, the younger volunteers carried every box back inside. 8908450: Before the holidays, the committee asked residents to write one observation on a postcard. 5683418 9932553 2965455 399994 9613124 2549791 6253485 7697881 4282829 7471380 6556332 3175762 7165427"
        },
        {
          "id": "para-94cb4464f64c6a358b3faf0f4eed85fd",
          "text": "The register lists site-520277-07. 9891010: The night staff disagreed with the decision and asked the director to leave the gate open. 9374876: One director worried that changing the entrance would make the building harder to find. 5770969: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 6002596: Older visitors wanted a bench beside the water so they could rest during the walk. 4496880 5623788 5343801 4442489 9028832 7742818 1406726"
        },
        {
          "id": "para-3976da98426ef6cab14c2858e8958cbd",
          "text": "The register lists site-520277-08. 2685124: The manager cancelled the appointment and put the newspapers back on their original shelf. 2919745: One director worried that changing the entrance would make the building harder to find. 1024541: At first, the application arrived in a sealed envelope that someone left by the main door. 9301814: People agreed to keep detailed records and come back before the end of the month. 1761236 3061723 1422109 3277951 8107976 4970329 3254246 53435"
        }
      ]
    }
  ],
  "allocation_slots": {
    "q-a-1": {
      "question_id": "unit-bfd347d2d11120ff2b05e63fc7f6c07d",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-2": {
      "question_id": "unit-56fd25d900ec5e80971ce682724855e7",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-3": {
      "question_id": "unit-fe9f2bb060202d2fbeec24ebe6aa5790",
      "reading_operation": "Use surrounding language to determine the intended sense of a word or phrase."
    },
    "q-a-4": {
      "question_id": "unit-d9ba4b902071b053c5c42d581ad07446",
      "reading_operation": "Resolve a referring expression or interpret a cohesive link."
    },
    "q-a-5": {
      "question_id": "unit-ce213a17a3cea5564babc45c36cdd0db",
      "reading_operation": "Identify the main message or summarize the text as a whole."
    },
    "q-a-6": {
      "question_id": "unit-61ea0635590f925130c4b123f3d3826c",
      "reading_operation": "Derive a warranted implication from textual clues."
    },
    "q-a-7": {
      "question_id": "unit-18e12f61352bdde73cdba91d883f47a3",
      "reading_operation": "Explain the relationship between a claim, reason, and evidence using the text."
    },
    "q-a-8": {
      "question_id": "unit-bd14440dacfa404de299446f8c6e8517",
      "reading_operation": "Identify the function, order, or relationship of parts of the discourse."
    },
    "q-a-9": {
      "question_id": "unit-60cf0a281837b895f714e3830ae7b977",
      "reading_operation": "Identify the author's position or communicative intent from textual evidence."
    },
    "q-a-10": {
      "question_id": "unit-b084286e89d19d36338796386f05b75d",
      "reading_operation": "Integrate information from separated parts of the same passage into a single supported interpretation."
    }
  }
}
```

### 2026-12-28 19:56:06 +0330 · questions · candidate-validated

[Event 41](events/000041-20261228-195606+0330-questions-candidate-validated.json)

```
{
  "questions": [
    {
      "difficulty": "A1",
      "id": "unit-bfd347d2d11120ff2b05e63fc7f6c07d",
      "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
      "target_band": "B2",
      "competency": "R02",
      "prompt": "What site-520277 detail appears at number 1? Apply reading criterion 1.",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 4
      }
    },
    {
      "difficulty": "A1",
      "id": "unit-56fd25d900ec5e80971ce682724855e7",
      "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
      "target_band": "B2",
      "competency": "R02",
      "prompt": "What site-520277 detail appears at number 2?",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 4
      }
    },
    {
      "difficulty": "A2",
      "id": "unit-fe9f2bb060202d2fbeec24ebe6aa5790",
      "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
      "target_band": "B2",
      "competency": "R03",
      "prompt": "What site-520277 detail appears at number 3?",
      "family": "VOCABULARY_IN_CONTEXT",
      "response": {
        "options": [
          {
            "id": "option-30ad6ca54656ebcc2f8f777e731102ba",
            "text": "Option d"
          },
          {
            "id": "option-6b14c922063fc42fcda792cc88327a19",
            "text": "Option b"
          },
          {
            "id": "option-de80b7ec559620efdaf1eedd691ea257",
            "text": "Option a"
          },
          {
            "id": "option-f99af08f738b2f275f35641d2a9ffea9",
            "text": "Option c"
          }
        ]
      }
    },
    {
      "difficulty": "A2",
      "id": "unit-d9ba4b902071b053c5c42d581ad07446",
      "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
      "target_band": "B2",
      "competency": "R06",
      "prompt": "In paragraph B, what does “It” refer to?",
      "family": "REFERENCE_IDENTIFICATION",
      "response": {
        "options": [
          {
            "id": "option-2b78bd042a1d9b232f0e09f727593048",
            "text": "the ledger"
          },
          {
            "id": "option-8c4df8ec43984d8463e16eb20e85bccd",
            "text": "The cabinet"
          },
          {
            "id": "option-9d7bcfb44bc898d809b7ddfb54314ff1",
            "text": "The register"
          },
          {
            "id": "option-e603fc867d2b69a6ff6813177a63dd29",
            "text": "the noticeboard"
          }
        ],
        "expression": {
          "id": "expression-bdfe58c47f970e863745e836f933d94e",
          "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
          "paragraph_id": "para-1e1795d79af09a1223ae888659839794",
          "start": 35,
          "end": 37,
          "text": "It"
        }
      }
    },
    {
      "difficulty": "B1",
      "id": "unit-ce213a17a3cea5564babc45c36cdd0db",
      "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
      "target_band": "B2",
      "competency": "R01",
      "prompt": "What site-520277 detail appears at number 5?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-9e7c24b31670ebf57eabad5d8d5b29ed",
            "text": "Option a"
          },
          {
            "id": "option-a2900415352be7f59b067f77fca51b54",
            "text": "Option d"
          },
          {
            "id": "option-ac9c68a56299e2a1508740b62e65d320",
            "text": "Option b"
          },
          {
            "id": "option-af04ef06465a207496d9b2abf75e6fd6",
            "text": "Option c"
          }
        ]
      }
    },
    {
      "difficulty": "B1",
      "task_id": "group-f2f3535fc02a4e9d431cf407398bf9d5",
      "id": "unit-61ea0635590f925130c4b123f3d3826c",
      "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
      "target_band": "B2",
      "competency": "R04",
      "prompt": "What site-520277 detail appears at number 6?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-f2f3535fc02a4e9d431cf407398bf9d5"
      }
    },
    {
      "difficulty": "B2",
      "task_id": "group-f2f3535fc02a4e9d431cf407398bf9d5",
      "id": "unit-18e12f61352bdde73cdba91d883f47a3",
      "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
      "target_band": "B2",
      "competency": "R08",
      "prompt": "What site-520277 detail appears at number 7?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-f2f3535fc02a4e9d431cf407398bf9d5"
      }
    },
    {
      "difficulty": "C2",
      "task_id": "group-f2f3535fc02a4e9d431cf407398bf9d5",
      "id": "unit-bd14440dacfa404de299446f8c6e8517",
      "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
      "target_band": "B2",
      "competency": "R05",
      "prompt": "What site-520277 detail appears at number 8?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-f2f3535fc02a4e9d431cf407398bf9d5"
      }
    },
    {
      "difficulty": "C1",
      "id": "unit-60cf0a281837b895f714e3830ae7b977",
      "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
      "target_band": "B2",
      "competency": "R07",
      "prompt": "What site-520277 detail appears at number 9?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-6f4f274e9951f67297233a934bbd58db",
            "text": "Option c"
          },
          {
            "id": "option-75c81ed64a2422c4646dea104dc8ad4b",
            "text": "Option a"
          },
          {
            "id": "option-df12ff7498eab50f4e71fc6674647b05",
            "text": "Option b"
          },
          {
            "id": "option-efe0fd5636447eef3b729974e34e54b2",
            "text": "Option d"
          }
        ]
      }
    },
    {
      "difficulty": "C2",
      "id": "unit-b084286e89d19d36338796386f05b75d",
      "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
      "target_band": "B2",
      "competency": "R09",
      "prompt": "What site-520277 detail appears at number 10?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-2340998f6a2d22885e5e935c5589beeb",
            "text": "Option d"
          },
          {
            "id": "option-55be04691b8d147141dd547a3adeb226",
            "text": "Option a"
          },
          {
            "id": "option-a3f4c193262c3a473ba286d45d99d64f",
            "text": "Option c"
          },
          {
            "id": "option-ba38f978d73f72bb58c0e650e8881263",
            "text": "Option b"
          }
        ]
      }
    }
  ],
  "author_answers": [
    {
      "unit_id": "unit-bfd347d2d11120ff2b05e63fc7f6c07d",
      "answer": [
        "site-520277-00"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-47c5bb448a8bab3f5375af5aa2874156",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-2e4eb6ef81ceea7d996efeacbdc60a3d",
            "start": 19,
            "end": 33,
            "text": "site-520277-00"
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
      "unit_id": "unit-56fd25d900ec5e80971ce682724855e7",
      "answer": [
        "site-520277-01"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-22d61f00668c3e8e158da19b688db16b",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-2e4eb6ef81ceea7d996efeacbdc60a3d",
            "start": 35,
            "end": 49,
            "text": "site-520277-01"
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
      "unit_id": "unit-fe9f2bb060202d2fbeec24ebe6aa5790",
      "answer": "option-de80b7ec559620efdaf1eedd691ea257",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-5ab2d0788d4fa6a004fd1cd53ed65b9a",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-9790e56d8a3f0a25d9e0372f2f795bba",
            "start": 19,
            "end": 33,
            "text": "site-520277-02"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-d9ba4b902071b053c5c42d581ad07446",
      "answer": "option-9d7bcfb44bc898d809b7ddfb54314ff1",
      "justification": "The pronoun resumes the preceding subject.",
      "evidence": {
        "anchors": [
          {
            "id": "expression-bdfe58c47f970e863745e836f933d94e",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-1e1795d79af09a1223ae888659839794",
            "start": 35,
            "end": 37,
            "text": "It"
          },
          {
            "id": "option-9d7bcfb44bc898d809b7ddfb54314ff1",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-1e1795d79af09a1223ae888659839794",
            "start": 0,
            "end": 12,
            "text": "The register"
          },
          {
            "id": "span-47a99f41d828a24f999356989a8f525b",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-1e1795d79af09a1223ae888659839794",
            "start": 0,
            "end": 34,
            "text": "The register lists site-520277-03."
          },
          {
            "id": "span-90eb075df764d081c4bf0f54ad36202e",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-1e1795d79af09a1223ae888659839794",
            "start": 35,
            "end": 46,
            "text": "It is open."
          },
          {
            "id": "span-2d4e3fcafb72f52f38f680f32cb2f31b",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-1e1795d79af09a1223ae888659839794",
            "start": 47,
            "end": 117,
            "text": "The cabinet and the ledger are locked, and the noticeboard is covered."
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-ce213a17a3cea5564babc45c36cdd0db",
      "answer": "option-9e7c24b31670ebf57eabad5d8d5b29ed",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-78b3a8b42c8aa5c04c73e99c67749cde",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-a5c980e69b4b54cff5978dc69e9a9e0c",
            "start": 19,
            "end": 33,
            "text": "site-520277-04"
          },
          {
            "id": "span-3642caa6eaac71acbe322563c2d80cb6",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-14bd65e558d3e7ffac7005d1ad652b0a",
            "start": 0,
            "end": 33,
            "text": "The register lists site-520277-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-61ea0635590f925130c4b123f3d3826c",
      "answer": "option-1dfc67fb087ec60804c07fbb4bb8c2a5",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-c327d6121a7f2979780d2ee2da7bed7b",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-58c8329db7e0b79311b1f3a580c82f02",
            "start": 19,
            "end": 33,
            "text": "site-520277-05"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-18e12f61352bdde73cdba91d883f47a3",
      "answer": "option-256df9f7e35f865ab3ec1fdf7e5f2d9f",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-445b96e701be305dc0acff0842fb4a8f",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-14bd65e558d3e7ffac7005d1ad652b0a",
            "start": 19,
            "end": 33,
            "text": "site-520277-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-bd14440dacfa404de299446f8c6e8517",
      "answer": "option-b59dc9b0b7b5750b1a0b12206cb5e68d",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-231fedfcb29d2b8853278611a85400d4",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-94cb4464f64c6a358b3faf0f4eed85fd",
            "start": 19,
            "end": 33,
            "text": "site-520277-07"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-60cf0a281837b895f714e3830ae7b977",
      "answer": "option-75c81ed64a2422c4646dea104dc8ad4b",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-63037c2cfda6503a9a9206fc05df04bc",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-3976da98426ef6cab14c2858e8958cbd",
            "start": 19,
            "end": 33,
            "text": "site-520277-08"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-b084286e89d19d36338796386f05b75d",
      "answer": "option-55be04691b8d147141dd547a3adeb226",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-fbfbae7e7ca8e790686473fac050ae00",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-2e4eb6ef81ceea7d996efeacbdc60a3d",
            "start": 51,
            "end": 65,
            "text": "site-520277-09"
          },
          {
            "id": "span-4888cd20ca3b9756793b903c139f7414",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-9790e56d8a3f0a25d9e0372f2f795bba",
            "start": 0,
            "end": 33,
            "text": "The register lists site-520277-02"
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
      "id": "passage-78544e05ce534f871d7fb30326b4f386",
      "ordinal": 1,
      "target_band": "B2",
      "genre": "opinion_article",
      "topic": "public services",
      "reading_purpose": "information_and_argument",
      "title": "site-520277",
      "word_count": 675,
      "paragraphs": [
        {
          "id": "para-2e4eb6ef81ceea7d996efeacbdc60a3d",
          "text": "The register lists site-520277-00, site-520277-01, site-520277-09. 5647536: After lunch, visitors could examine the notes next to the window near the staircase. 2086144: The group met without a formal chair, since nobody had offered to lead the discussion. 5945423: The manager cancelled the appointment and put the newspapers back on their original shelf. 6858021: The group met without a formal chair, since nobody had offered to lead the discussion. 5850104 317842 8769187 8543288 4914192 3872488 3747594"
        },
        {
          "id": "para-1e1795d79af09a1223ae888659839794",
          "text": "The register lists site-520277-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 9638324: Before the holidays, the committee asked residents to write one observation on a postcard. 9373224: The manager cancelled the appointment and put the newspapers back on their original shelf. 1856931: Once the shelves were empty, people brought the books down to the tram stop together. 8068254 3456875 2869572 812099 7874936 6769622 4370134 7274091 5938130 9413828"
        },
        {
          "id": "para-9790e56d8a3f0a25d9e0372f2f795bba",
          "text": "The register lists site-520277-02. 195608: The night staff disagreed with the decision and asked the director to leave the gate open. 6628866: The night staff disagreed with the decision and asked the director to leave the gate open. 9675192: Older visitors wanted a bench beside the water so they could rest during the walk. 2883453: Before the holidays, the committee asked residents to write one observation on a postcard. 6314745 9138677 2118450 5394638 8647415 4012841"
        },
        {
          "id": "para-3523dd8d8847774e8054aecfc77f54b3",
          "text": "The register lists site-520277-03. 4210440: The night staff disagreed with the decision and asked the director to leave the gate open. 1517928: The new assistant was patient with callers and always let them explain what had happened. 3247319: A month earlier, these changes would have seemed impossible to everyone in the room. 2932843: At first, the application arrived in a sealed envelope that someone left by the main door. 2750896 7692793 5335084 358134 6548097 7754340"
        },
        {
          "id": "para-a5c980e69b4b54cff5978dc69e9a9e0c",
          "text": "The register lists site-520277-04. 8136304: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 5017877: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 3002368: Before the holidays, the committee asked residents to write one observation on a postcard. 5519424: At first, the application arrived in a sealed envelope that someone left by the main door. 4633406 2243437 2513935 9433404 915393 6671164 941654"
        },
        {
          "id": "para-58c8329db7e0b79311b1f3a580c82f02",
          "text": "The register lists site-520277-05. 9386831: Once the shelves were empty, people brought the books down to the tram stop together. 5891532: People agreed to keep detailed records and come back before the end of the month. 8271674: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9465416: During the second visit, each child received a card with a picture of the garden. 4782633 9561540 4797319 6672983 7370067 7848062 9114713 3904499"
        },
        {
          "id": "para-14bd65e558d3e7ffac7005d1ad652b0a",
          "text": "The register lists site-520277-06. 7239204: The manager cancelled the appointment and put the newspapers back on their original shelf. 4173583: One director worried that changing the entrance would make the building harder to find. 541826: When the rain stopped, the younger volunteers carried every box back inside. 8908450: Before the holidays, the committee asked residents to write one observation on a postcard. 5683418 9932553 2965455 399994 9613124 2549791 6253485 7697881 4282829 7471380 6556332 3175762 7165427"
        },
        {
          "id": "para-94cb4464f64c6a358b3faf0f4eed85fd",
          "text": "The register lists site-520277-07. 9891010: The night staff disagreed with the decision and asked the director to leave the gate open. 9374876: One director worried that changing the entrance would make the building harder to find. 5770969: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 6002596: Older visitors wanted a bench beside the water so they could rest during the walk. 4496880 5623788 5343801 4442489 9028832 7742818 1406726"
        },
        {
          "id": "para-3976da98426ef6cab14c2858e8958cbd",
          "text": "The register lists site-520277-08. 2685124: The manager cancelled the appointment and put the newspapers back on their original shelf. 2919745: One director worried that changing the entrance would make the building harder to find. 1024541: At first, the application arrived in a sealed envelope that someone left by the main door. 9301814: People agreed to keep detailed records and come back before the end of the month. 1761236 3061723 1422109 3277951 8107976 4970329 3254246 53435"
        }
      ]
    }
  ],
  "allocation_slots": {
    "q-a-1": {
      "question_id": "unit-bfd347d2d11120ff2b05e63fc7f6c07d",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-2": {
      "question_id": "unit-56fd25d900ec5e80971ce682724855e7",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-3": {
      "question_id": "unit-fe9f2bb060202d2fbeec24ebe6aa5790",
      "reading_operation": "Use surrounding language to determine the intended sense of a word or phrase."
    },
    "q-a-4": {
      "question_id": "unit-d9ba4b902071b053c5c42d581ad07446",
      "reading_operation": "Resolve a referring expression or interpret a cohesive link."
    },
    "q-a-5": {
      "question_id": "unit-ce213a17a3cea5564babc45c36cdd0db",
      "reading_operation": "Identify the main message or summarize the text as a whole."
    },
    "q-a-6": {
      "question_id": "unit-61ea0635590f925130c4b123f3d3826c",
      "reading_operation": "Derive a warranted implication from textual clues."
    },
    "q-a-7": {
      "question_id": "unit-18e12f61352bdde73cdba91d883f47a3",
      "reading_operation": "Explain the relationship between a claim, reason, and evidence using the text."
    },
    "q-a-8": {
      "question_id": "unit-bd14440dacfa404de299446f8c6e8517",
      "reading_operation": "Identify the function, order, or relationship of parts of the discourse."
    },
    "q-a-9": {
      "question_id": "unit-60cf0a281837b895f714e3830ae7b977",
      "reading_operation": "Identify the author's position or communicative intent from textual evidence."
    },
    "q-a-10": {
      "question_id": "unit-b084286e89d19d36338796386f05b75d",
      "reading_operation": "Integrate information from separated parts of the same passage into a single supported interpretation."
    }
  }
}
```

### 2026-12-28 19:56:07 +0330 · questions · candidate-validated

[Event 61](events/000061-20261228-195607+0330-questions-candidate-validated.json)

```
{
  "questions": [
    {
      "difficulty": "A1",
      "id": "unit-bfd347d2d11120ff2b05e63fc7f6c07d",
      "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
      "target_band": "B2",
      "competency": "R02",
      "prompt": "What site-520277 detail appears at number 1? Apply reading criterion 1. Apply reading criterion 2.",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 4
      }
    },
    {
      "difficulty": "A1",
      "id": "unit-56fd25d900ec5e80971ce682724855e7",
      "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
      "target_band": "B2",
      "competency": "R02",
      "prompt": "What site-520277 detail appears at number 2?",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 4
      }
    },
    {
      "difficulty": "A2",
      "id": "unit-fe9f2bb060202d2fbeec24ebe6aa5790",
      "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
      "target_band": "B2",
      "competency": "R03",
      "prompt": "What site-520277 detail appears at number 3?",
      "family": "VOCABULARY_IN_CONTEXT",
      "response": {
        "options": [
          {
            "id": "option-30ad6ca54656ebcc2f8f777e731102ba",
            "text": "Option d"
          },
          {
            "id": "option-6b14c922063fc42fcda792cc88327a19",
            "text": "Option b"
          },
          {
            "id": "option-de80b7ec559620efdaf1eedd691ea257",
            "text": "Option a"
          },
          {
            "id": "option-f99af08f738b2f275f35641d2a9ffea9",
            "text": "Option c"
          }
        ]
      }
    },
    {
      "difficulty": "A2",
      "id": "unit-d9ba4b902071b053c5c42d581ad07446",
      "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
      "target_band": "B2",
      "competency": "R06",
      "prompt": "In paragraph B, what does “It” refer to?",
      "family": "REFERENCE_IDENTIFICATION",
      "response": {
        "options": [
          {
            "id": "option-2b78bd042a1d9b232f0e09f727593048",
            "text": "the ledger"
          },
          {
            "id": "option-8c4df8ec43984d8463e16eb20e85bccd",
            "text": "The cabinet"
          },
          {
            "id": "option-9d7bcfb44bc898d809b7ddfb54314ff1",
            "text": "The register"
          },
          {
            "id": "option-e603fc867d2b69a6ff6813177a63dd29",
            "text": "the noticeboard"
          }
        ],
        "expression": {
          "id": "expression-bdfe58c47f970e863745e836f933d94e",
          "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
          "paragraph_id": "para-1e1795d79af09a1223ae888659839794",
          "start": 35,
          "end": 37,
          "text": "It"
        }
      }
    },
    {
      "difficulty": "B1",
      "id": "unit-ce213a17a3cea5564babc45c36cdd0db",
      "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
      "target_band": "B2",
      "competency": "R01",
      "prompt": "What site-520277 detail appears at number 5? Apply reading criterion 2.",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-9e7c24b31670ebf57eabad5d8d5b29ed",
            "text": "Option a"
          },
          {
            "id": "option-a2900415352be7f59b067f77fca51b54",
            "text": "Option d"
          },
          {
            "id": "option-ac9c68a56299e2a1508740b62e65d320",
            "text": "Option b"
          },
          {
            "id": "option-af04ef06465a207496d9b2abf75e6fd6",
            "text": "Option c"
          }
        ]
      }
    },
    {
      "difficulty": "B1",
      "task_id": "group-f2f3535fc02a4e9d431cf407398bf9d5",
      "id": "unit-61ea0635590f925130c4b123f3d3826c",
      "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
      "target_band": "B2",
      "competency": "R04",
      "prompt": "What site-520277 detail appears at number 6?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-f2f3535fc02a4e9d431cf407398bf9d5"
      }
    },
    {
      "difficulty": "B2",
      "task_id": "group-f2f3535fc02a4e9d431cf407398bf9d5",
      "id": "unit-18e12f61352bdde73cdba91d883f47a3",
      "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
      "target_band": "B2",
      "competency": "R08",
      "prompt": "What site-520277 detail appears at number 7?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-f2f3535fc02a4e9d431cf407398bf9d5"
      }
    },
    {
      "difficulty": "C2",
      "task_id": "group-f2f3535fc02a4e9d431cf407398bf9d5",
      "id": "unit-bd14440dacfa404de299446f8c6e8517",
      "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
      "target_band": "B2",
      "competency": "R05",
      "prompt": "What site-520277 detail appears at number 8?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-f2f3535fc02a4e9d431cf407398bf9d5"
      }
    },
    {
      "difficulty": "C1",
      "id": "unit-60cf0a281837b895f714e3830ae7b977",
      "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
      "target_band": "B2",
      "competency": "R07",
      "prompt": "What site-520277 detail appears at number 9?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-6f4f274e9951f67297233a934bbd58db",
            "text": "Option c"
          },
          {
            "id": "option-75c81ed64a2422c4646dea104dc8ad4b",
            "text": "Option a"
          },
          {
            "id": "option-df12ff7498eab50f4e71fc6674647b05",
            "text": "Option b"
          },
          {
            "id": "option-efe0fd5636447eef3b729974e34e54b2",
            "text": "Option d"
          }
        ]
      }
    },
    {
      "difficulty": "C2",
      "id": "unit-b084286e89d19d36338796386f05b75d",
      "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
      "target_band": "B2",
      "competency": "R09",
      "prompt": "What site-520277 detail appears at number 10?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-2340998f6a2d22885e5e935c5589beeb",
            "text": "Option d"
          },
          {
            "id": "option-55be04691b8d147141dd547a3adeb226",
            "text": "Option a"
          },
          {
            "id": "option-a3f4c193262c3a473ba286d45d99d64f",
            "text": "Option c"
          },
          {
            "id": "option-ba38f978d73f72bb58c0e650e8881263",
            "text": "Option b"
          }
        ]
      }
    }
  ],
  "author_answers": [
    {
      "unit_id": "unit-bfd347d2d11120ff2b05e63fc7f6c07d",
      "answer": [
        "site-520277-00"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-47c5bb448a8bab3f5375af5aa2874156",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-2e4eb6ef81ceea7d996efeacbdc60a3d",
            "start": 19,
            "end": 33,
            "text": "site-520277-00"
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
      "unit_id": "unit-56fd25d900ec5e80971ce682724855e7",
      "answer": [
        "site-520277-01"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-22d61f00668c3e8e158da19b688db16b",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-2e4eb6ef81ceea7d996efeacbdc60a3d",
            "start": 35,
            "end": 49,
            "text": "site-520277-01"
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
      "unit_id": "unit-fe9f2bb060202d2fbeec24ebe6aa5790",
      "answer": "option-de80b7ec559620efdaf1eedd691ea257",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-5ab2d0788d4fa6a004fd1cd53ed65b9a",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-9790e56d8a3f0a25d9e0372f2f795bba",
            "start": 19,
            "end": 33,
            "text": "site-520277-02"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-d9ba4b902071b053c5c42d581ad07446",
      "answer": "option-9d7bcfb44bc898d809b7ddfb54314ff1",
      "justification": "The pronoun resumes the preceding subject.",
      "evidence": {
        "anchors": [
          {
            "id": "expression-bdfe58c47f970e863745e836f933d94e",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-1e1795d79af09a1223ae888659839794",
            "start": 35,
            "end": 37,
            "text": "It"
          },
          {
            "id": "option-9d7bcfb44bc898d809b7ddfb54314ff1",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-1e1795d79af09a1223ae888659839794",
            "start": 0,
            "end": 12,
            "text": "The register"
          },
          {
            "id": "span-47a99f41d828a24f999356989a8f525b",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-1e1795d79af09a1223ae888659839794",
            "start": 0,
            "end": 34,
            "text": "The register lists site-520277-03."
          },
          {
            "id": "span-90eb075df764d081c4bf0f54ad36202e",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-1e1795d79af09a1223ae888659839794",
            "start": 35,
            "end": 46,
            "text": "It is open."
          },
          {
            "id": "span-2d4e3fcafb72f52f38f680f32cb2f31b",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-1e1795d79af09a1223ae888659839794",
            "start": 47,
            "end": 117,
            "text": "The cabinet and the ledger are locked, and the noticeboard is covered."
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-ce213a17a3cea5564babc45c36cdd0db",
      "answer": "option-9e7c24b31670ebf57eabad5d8d5b29ed",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-78b3a8b42c8aa5c04c73e99c67749cde",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-a5c980e69b4b54cff5978dc69e9a9e0c",
            "start": 19,
            "end": 33,
            "text": "site-520277-04"
          },
          {
            "id": "span-3642caa6eaac71acbe322563c2d80cb6",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-14bd65e558d3e7ffac7005d1ad652b0a",
            "start": 0,
            "end": 33,
            "text": "The register lists site-520277-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-61ea0635590f925130c4b123f3d3826c",
      "answer": "option-1dfc67fb087ec60804c07fbb4bb8c2a5",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-c327d6121a7f2979780d2ee2da7bed7b",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-58c8329db7e0b79311b1f3a580c82f02",
            "start": 19,
            "end": 33,
            "text": "site-520277-05"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-18e12f61352bdde73cdba91d883f47a3",
      "answer": "option-256df9f7e35f865ab3ec1fdf7e5f2d9f",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-445b96e701be305dc0acff0842fb4a8f",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-14bd65e558d3e7ffac7005d1ad652b0a",
            "start": 19,
            "end": 33,
            "text": "site-520277-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-bd14440dacfa404de299446f8c6e8517",
      "answer": "option-b59dc9b0b7b5750b1a0b12206cb5e68d",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-231fedfcb29d2b8853278611a85400d4",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-94cb4464f64c6a358b3faf0f4eed85fd",
            "start": 19,
            "end": 33,
            "text": "site-520277-07"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-60cf0a281837b895f714e3830ae7b977",
      "answer": "option-75c81ed64a2422c4646dea104dc8ad4b",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-63037c2cfda6503a9a9206fc05df04bc",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-3976da98426ef6cab14c2858e8958cbd",
            "start": 19,
            "end": 33,
            "text": "site-520277-08"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-b084286e89d19d36338796386f05b75d",
      "answer": "option-55be04691b8d147141dd547a3adeb226",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-fbfbae7e7ca8e790686473fac050ae00",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-2e4eb6ef81ceea7d996efeacbdc60a3d",
            "start": 51,
            "end": 65,
            "text": "site-520277-09"
          },
          {
            "id": "span-4888cd20ca3b9756793b903c139f7414",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-9790e56d8a3f0a25d9e0372f2f795bba",
            "start": 0,
            "end": 33,
            "text": "The register lists site-520277-02"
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
      "id": "passage-78544e05ce534f871d7fb30326b4f386",
      "ordinal": 1,
      "target_band": "B2",
      "genre": "opinion_article",
      "topic": "public services",
      "reading_purpose": "information_and_argument",
      "title": "site-520277",
      "word_count": 675,
      "paragraphs": [
        {
          "id": "para-2e4eb6ef81ceea7d996efeacbdc60a3d",
          "text": "The register lists site-520277-00, site-520277-01, site-520277-09. 5647536: After lunch, visitors could examine the notes next to the window near the staircase. 2086144: The group met without a formal chair, since nobody had offered to lead the discussion. 5945423: The manager cancelled the appointment and put the newspapers back on their original shelf. 6858021: The group met without a formal chair, since nobody had offered to lead the discussion. 5850104 317842 8769187 8543288 4914192 3872488 3747594"
        },
        {
          "id": "para-1e1795d79af09a1223ae888659839794",
          "text": "The register lists site-520277-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 9638324: Before the holidays, the committee asked residents to write one observation on a postcard. 9373224: The manager cancelled the appointment and put the newspapers back on their original shelf. 1856931: Once the shelves were empty, people brought the books down to the tram stop together. 8068254 3456875 2869572 812099 7874936 6769622 4370134 7274091 5938130 9413828"
        },
        {
          "id": "para-9790e56d8a3f0a25d9e0372f2f795bba",
          "text": "The register lists site-520277-02. 195608: The night staff disagreed with the decision and asked the director to leave the gate open. 6628866: The night staff disagreed with the decision and asked the director to leave the gate open. 9675192: Older visitors wanted a bench beside the water so they could rest during the walk. 2883453: Before the holidays, the committee asked residents to write one observation on a postcard. 6314745 9138677 2118450 5394638 8647415 4012841"
        },
        {
          "id": "para-3523dd8d8847774e8054aecfc77f54b3",
          "text": "The register lists site-520277-03. 4210440: The night staff disagreed with the decision and asked the director to leave the gate open. 1517928: The new assistant was patient with callers and always let them explain what had happened. 3247319: A month earlier, these changes would have seemed impossible to everyone in the room. 2932843: At first, the application arrived in a sealed envelope that someone left by the main door. 2750896 7692793 5335084 358134 6548097 7754340"
        },
        {
          "id": "para-a5c980e69b4b54cff5978dc69e9a9e0c",
          "text": "The register lists site-520277-04. 8136304: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 5017877: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 3002368: Before the holidays, the committee asked residents to write one observation on a postcard. 5519424: At first, the application arrived in a sealed envelope that someone left by the main door. 4633406 2243437 2513935 9433404 915393 6671164 941654"
        },
        {
          "id": "para-58c8329db7e0b79311b1f3a580c82f02",
          "text": "The register lists site-520277-05. 9386831: Once the shelves were empty, people brought the books down to the tram stop together. 5891532: People agreed to keep detailed records and come back before the end of the month. 8271674: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9465416: During the second visit, each child received a card with a picture of the garden. 4782633 9561540 4797319 6672983 7370067 7848062 9114713 3904499"
        },
        {
          "id": "para-14bd65e558d3e7ffac7005d1ad652b0a",
          "text": "The register lists site-520277-06. 7239204: The manager cancelled the appointment and put the newspapers back on their original shelf. 4173583: One director worried that changing the entrance would make the building harder to find. 541826: When the rain stopped, the younger volunteers carried every box back inside. 8908450: Before the holidays, the committee asked residents to write one observation on a postcard. 5683418 9932553 2965455 399994 9613124 2549791 6253485 7697881 4282829 7471380 6556332 3175762 7165427"
        },
        {
          "id": "para-94cb4464f64c6a358b3faf0f4eed85fd",
          "text": "The register lists site-520277-07. 9891010: The night staff disagreed with the decision and asked the director to leave the gate open. 9374876: One director worried that changing the entrance would make the building harder to find. 5770969: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 6002596: Older visitors wanted a bench beside the water so they could rest during the walk. 4496880 5623788 5343801 4442489 9028832 7742818 1406726"
        },
        {
          "id": "para-3976da98426ef6cab14c2858e8958cbd",
          "text": "The register lists site-520277-08. 2685124: The manager cancelled the appointment and put the newspapers back on their original shelf. 2919745: One director worried that changing the entrance would make the building harder to find. 1024541: At first, the application arrived in a sealed envelope that someone left by the main door. 9301814: People agreed to keep detailed records and come back before the end of the month. 1761236 3061723 1422109 3277951 8107976 4970329 3254246 53435"
        }
      ]
    }
  ],
  "allocation_slots": {
    "q-a-1": {
      "question_id": "unit-bfd347d2d11120ff2b05e63fc7f6c07d",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-2": {
      "question_id": "unit-56fd25d900ec5e80971ce682724855e7",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-3": {
      "question_id": "unit-fe9f2bb060202d2fbeec24ebe6aa5790",
      "reading_operation": "Use surrounding language to determine the intended sense of a word or phrase."
    },
    "q-a-4": {
      "question_id": "unit-d9ba4b902071b053c5c42d581ad07446",
      "reading_operation": "Resolve a referring expression or interpret a cohesive link."
    },
    "q-a-5": {
      "question_id": "unit-ce213a17a3cea5564babc45c36cdd0db",
      "reading_operation": "Identify the main message or summarize the text as a whole."
    },
    "q-a-6": {
      "question_id": "unit-61ea0635590f925130c4b123f3d3826c",
      "reading_operation": "Derive a warranted implication from textual clues."
    },
    "q-a-7": {
      "question_id": "unit-18e12f61352bdde73cdba91d883f47a3",
      "reading_operation": "Explain the relationship between a claim, reason, and evidence using the text."
    },
    "q-a-8": {
      "question_id": "unit-bd14440dacfa404de299446f8c6e8517",
      "reading_operation": "Identify the function, order, or relationship of parts of the discourse."
    },
    "q-a-9": {
      "question_id": "unit-60cf0a281837b895f714e3830ae7b977",
      "reading_operation": "Identify the author's position or communicative intent from textual evidence."
    },
    "q-a-10": {
      "question_id": "unit-b084286e89d19d36338796386f05b75d",
      "reading_operation": "Integrate information from separated parts of the same passage into a single supported interpretation."
    }
  }
}
```

## Independent answers

### 2026-12-28 19:56:05 +0330 · review · independent-answers

[Event 29](events/000029-20261228-195605+0330-review-independent-answers.json)

```
[
  {
    "unit_id": "unit-bfd347d2d11120ff2b05e63fc7f6c07d",
    "answer": "site-520277-00",
    "evidence": {
      "anchors": [
        {
          "id": "span-20d1c54cda01e2a0205d77764433a454",
          "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
          "paragraph_id": "para-2e4eb6ef81ceea7d996efeacbdc60a3d",
          "start": 19,
          "end": 33,
          "text": "site-520277-00"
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
      "site-520277-00"
    ],
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-56fd25d900ec5e80971ce682724855e7",
    "answer": "site-520277-01",
    "evidence": {
      "anchors": [
        {
          "id": "span-2658aa28ca3ee052b7d25acd6fed95d2",
          "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
          "paragraph_id": "para-2e4eb6ef81ceea7d996efeacbdc60a3d",
          "start": 35,
          "end": 49,
          "text": "site-520277-01"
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
      "site-520277-01"
    ],
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-fe9f2bb060202d2fbeec24ebe6aa5790",
    "answer": "option-de80b7ec559620efdaf1eedd691ea257",
    "evidence": {
      "anchors": [
        {
          "id": "span-e2d380cc8e974014d30a343ea20cc1a1",
          "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
          "paragraph_id": "para-9790e56d8a3f0a25d9e0372f2f795bba",
          "start": 19,
          "end": 33,
          "text": "site-520277-02"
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
        "option": "option-de80b7ec559620efdaf1eedd691ea257",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-6b14c922063fc42fcda792cc88327a19",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-f99af08f738b2f275f35641d2a9ffea9",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-30ad6ca54656ebcc2f8f777e731102ba",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-de80b7ec559620efdaf1eedd691ea257",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-d9ba4b902071b053c5c42d581ad07446",
    "answer": "option-9d7bcfb44bc898d809b7ddfb54314ff1",
    "evidence": {
      "anchors": [
        {
          "id": "expression-bdfe58c47f970e863745e836f933d94e",
          "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
          "paragraph_id": "para-1e1795d79af09a1223ae888659839794",
          "start": 35,
          "end": 37,
          "text": "It"
        },
        {
          "id": "option-9d7bcfb44bc898d809b7ddfb54314ff1",
          "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
          "paragraph_id": "para-1e1795d79af09a1223ae888659839794",
          "start": 0,
          "end": 12,
          "text": "The register"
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
        "option": "option-9d7bcfb44bc898d809b7ddfb54314ff1",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-8c4df8ec43984d8463e16eb20e85bccd",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-2b78bd042a1d9b232f0e09f727593048",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-e603fc867d2b69a6ff6813177a63dd29",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-9d7bcfb44bc898d809b7ddfb54314ff1",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-ce213a17a3cea5564babc45c36cdd0db",
    "answer": "option-9e7c24b31670ebf57eabad5d8d5b29ed",
    "evidence": {
      "anchors": [
        {
          "id": "span-dcff2509efc77355e6011fc7c65d614e",
          "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
          "paragraph_id": "para-a5c980e69b4b54cff5978dc69e9a9e0c",
          "start": 19,
          "end": 33,
          "text": "site-520277-04"
        },
        {
          "id": "span-619f4a62eef7508267e6eb8e1f3397db",
          "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
          "paragraph_id": "para-14bd65e558d3e7ffac7005d1ad652b0a",
          "start": 0,
          "end": 33,
          "text": "The register lists site-520277-06"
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
        "option": "option-9e7c24b31670ebf57eabad5d8d5b29ed",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-ac9c68a56299e2a1508740b62e65d320",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-af04ef06465a207496d9b2abf75e6fd6",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-a2900415352be7f59b067f77fca51b54",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-9e7c24b31670ebf57eabad5d8d5b29ed",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-61ea0635590f925130c4b123f3d3826c",
    "answer": "option-1dfc67fb087ec60804c07fbb4bb8c2a5",
    "evidence": {
      "anchors": [
        {
          "id": "span-aee5e3c4b90d4fe22ec76174861881bb",
          "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
          "paragraph_id": "para-58c8329db7e0b79311b1f3a580c82f02",
          "start": 19,
          "end": 33,
          "text": "site-520277-05"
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
        "option": "option-19db8f5de82f62769b2067083c54fb58",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-1dfc67fb087ec60804c07fbb4bb8c2a5",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-256df9f7e35f865ab3ec1fdf7e5f2d9f",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-b59dc9b0b7b5750b1a0b12206cb5e68d",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-1dfc67fb087ec60804c07fbb4bb8c2a5",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-18e12f61352bdde73cdba91d883f47a3",
    "answer": "option-256df9f7e35f865ab3ec1fdf7e5f2d9f",
    "evidence": {
      "anchors": [
        {
          "id": "span-194c369269636b45050dffad2a926fc5",
          "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
          "paragraph_id": "para-14bd65e558d3e7ffac7005d1ad652b0a",
          "start": 19,
          "end": 33,
          "text": "site-520277-06"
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
        "option": "option-19db8f5de82f62769b2067083c54fb58",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-1dfc67fb087ec60804c07fbb4bb8c2a5",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-256df9f7e35f865ab3ec1fdf7e5f2d9f",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-b59dc9b0b7b5750b1a0b12206cb5e68d",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-256df9f7e35f865ab3ec1fdf7e5f2d9f",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-bd14440dacfa404de299446f8c6e8517",
    "answer": "option-b59dc9b0b7b5750b1a0b12206cb5e68d",
    "evidence": {
      "anchors": [
        {
          "id": "span-98879a830419d417d808af16fd0b41a0",
          "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
          "paragraph_id": "para-94cb4464f64c6a358b3faf0f4eed85fd",
          "start": 19,
          "end": 33,
          "text": "site-520277-07"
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
        "option": "option-19db8f5de82f62769b2067083c54fb58",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-1dfc67fb087ec60804c07fbb4bb8c2a5",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-256df9f7e35f865ab3ec1fdf7e5f2d9f",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-b59dc9b0b7b5750b1a0b12206cb5e68d",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-b59dc9b0b7b5750b1a0b12206cb5e68d",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-60cf0a281837b895f714e3830ae7b977",
    "answer": "option-75c81ed64a2422c4646dea104dc8ad4b",
    "evidence": {
      "anchors": [
        {
          "id": "span-c930717c4bf224f0e6b394584b050907",
          "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
          "paragraph_id": "para-3976da98426ef6cab14c2858e8958cbd",
          "start": 19,
          "end": 33,
          "text": "site-520277-08"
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
        "option": "option-75c81ed64a2422c4646dea104dc8ad4b",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-df12ff7498eab50f4e71fc6674647b05",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-6f4f274e9951f67297233a934bbd58db",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-efe0fd5636447eef3b729974e34e54b2",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-75c81ed64a2422c4646dea104dc8ad4b",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-b084286e89d19d36338796386f05b75d",
    "answer": "option-55be04691b8d147141dd547a3adeb226",
    "evidence": {
      "anchors": [
        {
          "id": "span-bcd71fe9b735a68a8cacbbfc2b2f299b",
          "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
          "paragraph_id": "para-2e4eb6ef81ceea7d996efeacbdc60a3d",
          "start": 51,
          "end": 65,
          "text": "site-520277-09"
        },
        {
          "id": "span-3cf471808f346dec47638cf8115289ee",
          "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
          "paragraph_id": "para-9790e56d8a3f0a25d9e0372f2f795bba",
          "start": 0,
          "end": 33,
          "text": "The register lists site-520277-02"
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
        "option": "option-55be04691b8d147141dd547a3adeb226",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-ba38f978d73f72bb58c0e650e8881263",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-a3f4c193262c3a473ba286d45d99d64f",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-2340998f6a2d22885e5e935c5589beeb",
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
          "paragraph": "para-2e4eb6ef81ceea7d996efeacbdc60a3d",
          "contribution": "Synthetic contribution from a."
        },
        {
          "paragraph": "para-9790e56d8a3f0a25d9e0372f2f795bba",
          "contribution": "Synthetic contribution from c."
        }
      ],
      "explanation": "Synthetic fixture combines the specified contributions."
    },
    "author_answer": "option-55be04691b8d147141dd547a3adeb226",
    "key_agreement": true,
    "evidence_validation": "passed"
  }
]
```

### 2026-12-28 19:56:06 +0330 · review · independent-answers

[Event 48](events/000048-20261228-195606+0330-review-independent-answers.json)

```
[
  {
    "unit_id": "unit-bfd347d2d11120ff2b05e63fc7f6c07d",
    "answer": "site-520277-00",
    "evidence": {
      "anchors": [
        {
          "id": "span-05cc85eedd2f7fbca73734ba78c7d8ad",
          "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
          "paragraph_id": "para-2e4eb6ef81ceea7d996efeacbdc60a3d",
          "start": 19,
          "end": 33,
          "text": "site-520277-00"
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
      "site-520277-00"
    ],
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-56fd25d900ec5e80971ce682724855e7",
    "answer": "site-520277-01",
    "evidence": {
      "anchors": [
        {
          "id": "span-651a7c577a00a1b800723e0cc92867a3",
          "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
          "paragraph_id": "para-2e4eb6ef81ceea7d996efeacbdc60a3d",
          "start": 35,
          "end": 49,
          "text": "site-520277-01"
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
      "site-520277-01"
    ],
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-fe9f2bb060202d2fbeec24ebe6aa5790",
    "answer": "option-de80b7ec559620efdaf1eedd691ea257",
    "evidence": {
      "anchors": [
        {
          "id": "span-9a1d19fd4777996678684496db48c6e2",
          "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
          "paragraph_id": "para-9790e56d8a3f0a25d9e0372f2f795bba",
          "start": 19,
          "end": 33,
          "text": "site-520277-02"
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
        "option": "option-de80b7ec559620efdaf1eedd691ea257",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-6b14c922063fc42fcda792cc88327a19",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-f99af08f738b2f275f35641d2a9ffea9",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-30ad6ca54656ebcc2f8f777e731102ba",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-de80b7ec559620efdaf1eedd691ea257",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-d9ba4b902071b053c5c42d581ad07446",
    "answer": "option-9d7bcfb44bc898d809b7ddfb54314ff1",
    "evidence": {
      "anchors": [
        {
          "id": "expression-bdfe58c47f970e863745e836f933d94e",
          "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
          "paragraph_id": "para-1e1795d79af09a1223ae888659839794",
          "start": 35,
          "end": 37,
          "text": "It"
        },
        {
          "id": "option-9d7bcfb44bc898d809b7ddfb54314ff1",
          "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
          "paragraph_id": "para-1e1795d79af09a1223ae888659839794",
          "start": 0,
          "end": 12,
          "text": "The register"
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
        "option": "option-9d7bcfb44bc898d809b7ddfb54314ff1",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-8c4df8ec43984d8463e16eb20e85bccd",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-2b78bd042a1d9b232f0e09f727593048",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-e603fc867d2b69a6ff6813177a63dd29",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-9d7bcfb44bc898d809b7ddfb54314ff1",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-ce213a17a3cea5564babc45c36cdd0db",
    "answer": "option-9e7c24b31670ebf57eabad5d8d5b29ed",
    "evidence": {
      "anchors": [
        {
          "id": "span-7b8b15c8417dff4901d5e29a241a9601",
          "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
          "paragraph_id": "para-a5c980e69b4b54cff5978dc69e9a9e0c",
          "start": 19,
          "end": 33,
          "text": "site-520277-04"
        },
        {
          "id": "span-9b86e2772214234173a5186d8c05861a",
          "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
          "paragraph_id": "para-14bd65e558d3e7ffac7005d1ad652b0a",
          "start": 0,
          "end": 33,
          "text": "The register lists site-520277-06"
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
        "option": "option-9e7c24b31670ebf57eabad5d8d5b29ed",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-ac9c68a56299e2a1508740b62e65d320",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-af04ef06465a207496d9b2abf75e6fd6",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-a2900415352be7f59b067f77fca51b54",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-9e7c24b31670ebf57eabad5d8d5b29ed",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-61ea0635590f925130c4b123f3d3826c",
    "answer": "option-1dfc67fb087ec60804c07fbb4bb8c2a5",
    "evidence": {
      "anchors": [
        {
          "id": "span-87c0e0a6e39b527536c868e649e63571",
          "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
          "paragraph_id": "para-58c8329db7e0b79311b1f3a580c82f02",
          "start": 19,
          "end": 33,
          "text": "site-520277-05"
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
        "option": "option-19db8f5de82f62769b2067083c54fb58",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-1dfc67fb087ec60804c07fbb4bb8c2a5",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-256df9f7e35f865ab3ec1fdf7e5f2d9f",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-b59dc9b0b7b5750b1a0b12206cb5e68d",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-1dfc67fb087ec60804c07fbb4bb8c2a5",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-18e12f61352bdde73cdba91d883f47a3",
    "answer": "option-256df9f7e35f865ab3ec1fdf7e5f2d9f",
    "evidence": {
      "anchors": [
        {
          "id": "span-3eb77e6cc77016d61430547e7164010d",
          "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
          "paragraph_id": "para-14bd65e558d3e7ffac7005d1ad652b0a",
          "start": 19,
          "end": 33,
          "text": "site-520277-06"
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
        "option": "option-19db8f5de82f62769b2067083c54fb58",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-1dfc67fb087ec60804c07fbb4bb8c2a5",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-256df9f7e35f865ab3ec1fdf7e5f2d9f",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-b59dc9b0b7b5750b1a0b12206cb5e68d",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-256df9f7e35f865ab3ec1fdf7e5f2d9f",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-bd14440dacfa404de299446f8c6e8517",
    "answer": "option-b59dc9b0b7b5750b1a0b12206cb5e68d",
    "evidence": {
      "anchors": [
        {
          "id": "span-d07f59ec74721376d2b4471f81cd8bf6",
          "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
          "paragraph_id": "para-94cb4464f64c6a358b3faf0f4eed85fd",
          "start": 19,
          "end": 33,
          "text": "site-520277-07"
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
        "option": "option-19db8f5de82f62769b2067083c54fb58",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-1dfc67fb087ec60804c07fbb4bb8c2a5",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-256df9f7e35f865ab3ec1fdf7e5f2d9f",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-b59dc9b0b7b5750b1a0b12206cb5e68d",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-b59dc9b0b7b5750b1a0b12206cb5e68d",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-60cf0a281837b895f714e3830ae7b977",
    "answer": "option-75c81ed64a2422c4646dea104dc8ad4b",
    "evidence": {
      "anchors": [
        {
          "id": "span-6b2884e5d89169cde5deba4a7260c1f7",
          "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
          "paragraph_id": "para-3976da98426ef6cab14c2858e8958cbd",
          "start": 19,
          "end": 33,
          "text": "site-520277-08"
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
        "option": "option-75c81ed64a2422c4646dea104dc8ad4b",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-df12ff7498eab50f4e71fc6674647b05",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-6f4f274e9951f67297233a934bbd58db",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-efe0fd5636447eef3b729974e34e54b2",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-75c81ed64a2422c4646dea104dc8ad4b",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-b084286e89d19d36338796386f05b75d",
    "answer": "option-55be04691b8d147141dd547a3adeb226",
    "evidence": {
      "anchors": [
        {
          "id": "span-69beaa2ac9ce4396751573880a0569cd",
          "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
          "paragraph_id": "para-2e4eb6ef81ceea7d996efeacbdc60a3d",
          "start": 51,
          "end": 65,
          "text": "site-520277-09"
        },
        {
          "id": "span-030c90fae5ff5b9e4de075c947f1ec4c",
          "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
          "paragraph_id": "para-9790e56d8a3f0a25d9e0372f2f795bba",
          "start": 0,
          "end": 33,
          "text": "The register lists site-520277-02"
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
        "option": "option-55be04691b8d147141dd547a3adeb226",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-ba38f978d73f72bb58c0e650e8881263",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-a3f4c193262c3a473ba286d45d99d64f",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-2340998f6a2d22885e5e935c5589beeb",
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
          "paragraph": "para-2e4eb6ef81ceea7d996efeacbdc60a3d",
          "contribution": "Synthetic contribution from a."
        },
        {
          "paragraph": "para-9790e56d8a3f0a25d9e0372f2f795bba",
          "contribution": "Synthetic contribution from c."
        }
      ],
      "explanation": "Synthetic fixture combines the specified contributions."
    },
    "author_answer": "option-55be04691b8d147141dd547a3adeb226",
    "key_agreement": true,
    "evidence_validation": "passed"
  }
]
```

### 2026-12-28 19:56:07 +0330 · review · independent-answers

[Event 68](events/000068-20261228-195607+0330-review-independent-answers.json)

```
[
  {
    "unit_id": "unit-bfd347d2d11120ff2b05e63fc7f6c07d",
    "answer": "site-520277-00",
    "evidence": {
      "anchors": [
        {
          "id": "span-a9418b98103e21995cff73fdcde34e4c",
          "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
          "paragraph_id": "para-2e4eb6ef81ceea7d996efeacbdc60a3d",
          "start": 19,
          "end": 33,
          "text": "site-520277-00"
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
      "site-520277-00"
    ],
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-56fd25d900ec5e80971ce682724855e7",
    "answer": "site-520277-01",
    "evidence": {
      "anchors": [
        {
          "id": "span-849936aecfc21e1be29aca2266c2463b",
          "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
          "paragraph_id": "para-2e4eb6ef81ceea7d996efeacbdc60a3d",
          "start": 35,
          "end": 49,
          "text": "site-520277-01"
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
      "site-520277-01"
    ],
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-fe9f2bb060202d2fbeec24ebe6aa5790",
    "answer": "option-de80b7ec559620efdaf1eedd691ea257",
    "evidence": {
      "anchors": [
        {
          "id": "span-54fb96956b3aea546593cddf97d83c56",
          "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
          "paragraph_id": "para-9790e56d8a3f0a25d9e0372f2f795bba",
          "start": 19,
          "end": 33,
          "text": "site-520277-02"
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
        "option": "option-de80b7ec559620efdaf1eedd691ea257",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-6b14c922063fc42fcda792cc88327a19",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-f99af08f738b2f275f35641d2a9ffea9",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-30ad6ca54656ebcc2f8f777e731102ba",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-de80b7ec559620efdaf1eedd691ea257",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-d9ba4b902071b053c5c42d581ad07446",
    "answer": "option-9d7bcfb44bc898d809b7ddfb54314ff1",
    "evidence": {
      "anchors": [
        {
          "id": "expression-bdfe58c47f970e863745e836f933d94e",
          "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
          "paragraph_id": "para-1e1795d79af09a1223ae888659839794",
          "start": 35,
          "end": 37,
          "text": "It"
        },
        {
          "id": "option-9d7bcfb44bc898d809b7ddfb54314ff1",
          "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
          "paragraph_id": "para-1e1795d79af09a1223ae888659839794",
          "start": 0,
          "end": 12,
          "text": "The register"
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
        "option": "option-9d7bcfb44bc898d809b7ddfb54314ff1",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-8c4df8ec43984d8463e16eb20e85bccd",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-2b78bd042a1d9b232f0e09f727593048",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-e603fc867d2b69a6ff6813177a63dd29",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-9d7bcfb44bc898d809b7ddfb54314ff1",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-ce213a17a3cea5564babc45c36cdd0db",
    "answer": "option-9e7c24b31670ebf57eabad5d8d5b29ed",
    "evidence": {
      "anchors": [
        {
          "id": "span-8d3fb069155e249cdb0be341390ef413",
          "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
          "paragraph_id": "para-a5c980e69b4b54cff5978dc69e9a9e0c",
          "start": 19,
          "end": 33,
          "text": "site-520277-04"
        },
        {
          "id": "span-3aab359d69b7927420d2e8cd2ae0988f",
          "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
          "paragraph_id": "para-14bd65e558d3e7ffac7005d1ad652b0a",
          "start": 0,
          "end": 33,
          "text": "The register lists site-520277-06"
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
        "option": "option-9e7c24b31670ebf57eabad5d8d5b29ed",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-ac9c68a56299e2a1508740b62e65d320",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-af04ef06465a207496d9b2abf75e6fd6",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-a2900415352be7f59b067f77fca51b54",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-9e7c24b31670ebf57eabad5d8d5b29ed",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-61ea0635590f925130c4b123f3d3826c",
    "answer": "option-1dfc67fb087ec60804c07fbb4bb8c2a5",
    "evidence": {
      "anchors": [
        {
          "id": "span-f2acd976c408ef193aa9ccbc651556d4",
          "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
          "paragraph_id": "para-58c8329db7e0b79311b1f3a580c82f02",
          "start": 19,
          "end": 33,
          "text": "site-520277-05"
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
        "option": "option-19db8f5de82f62769b2067083c54fb58",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-1dfc67fb087ec60804c07fbb4bb8c2a5",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-256df9f7e35f865ab3ec1fdf7e5f2d9f",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-b59dc9b0b7b5750b1a0b12206cb5e68d",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-1dfc67fb087ec60804c07fbb4bb8c2a5",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-18e12f61352bdde73cdba91d883f47a3",
    "answer": "option-256df9f7e35f865ab3ec1fdf7e5f2d9f",
    "evidence": {
      "anchors": [
        {
          "id": "span-4e6d0fddacd6689496c0ee8bc1e4c013",
          "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
          "paragraph_id": "para-14bd65e558d3e7ffac7005d1ad652b0a",
          "start": 19,
          "end": 33,
          "text": "site-520277-06"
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
        "option": "option-19db8f5de82f62769b2067083c54fb58",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-1dfc67fb087ec60804c07fbb4bb8c2a5",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-256df9f7e35f865ab3ec1fdf7e5f2d9f",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-b59dc9b0b7b5750b1a0b12206cb5e68d",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-256df9f7e35f865ab3ec1fdf7e5f2d9f",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-bd14440dacfa404de299446f8c6e8517",
    "answer": "option-b59dc9b0b7b5750b1a0b12206cb5e68d",
    "evidence": {
      "anchors": [
        {
          "id": "span-ce2b94d4cb9b6c541c8ea566acabd056",
          "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
          "paragraph_id": "para-94cb4464f64c6a358b3faf0f4eed85fd",
          "start": 19,
          "end": 33,
          "text": "site-520277-07"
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
        "option": "option-19db8f5de82f62769b2067083c54fb58",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-1dfc67fb087ec60804c07fbb4bb8c2a5",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-256df9f7e35f865ab3ec1fdf7e5f2d9f",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-b59dc9b0b7b5750b1a0b12206cb5e68d",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-b59dc9b0b7b5750b1a0b12206cb5e68d",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-60cf0a281837b895f714e3830ae7b977",
    "answer": "option-75c81ed64a2422c4646dea104dc8ad4b",
    "evidence": {
      "anchors": [
        {
          "id": "span-924b3990cf974a2acfdeb134dcf69a93",
          "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
          "paragraph_id": "para-3976da98426ef6cab14c2858e8958cbd",
          "start": 19,
          "end": 33,
          "text": "site-520277-08"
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
        "option": "option-75c81ed64a2422c4646dea104dc8ad4b",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-df12ff7498eab50f4e71fc6674647b05",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-6f4f274e9951f67297233a934bbd58db",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-efe0fd5636447eef3b729974e34e54b2",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-75c81ed64a2422c4646dea104dc8ad4b",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-b084286e89d19d36338796386f05b75d",
    "answer": "option-55be04691b8d147141dd547a3adeb226",
    "evidence": {
      "anchors": [
        {
          "id": "span-bb81040490955ebb0c3c6d5316dbbc8f",
          "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
          "paragraph_id": "para-2e4eb6ef81ceea7d996efeacbdc60a3d",
          "start": 51,
          "end": 65,
          "text": "site-520277-09"
        },
        {
          "id": "span-a83a397c7939f689f00bc5e1a422bb68",
          "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
          "paragraph_id": "para-9790e56d8a3f0a25d9e0372f2f795bba",
          "start": 0,
          "end": 33,
          "text": "The register lists site-520277-02"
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
        "option": "option-55be04691b8d147141dd547a3adeb226",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-ba38f978d73f72bb58c0e650e8881263",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-a3f4c193262c3a473ba286d45d99d64f",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-2340998f6a2d22885e5e935c5589beeb",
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
          "paragraph": "para-2e4eb6ef81ceea7d996efeacbdc60a3d",
          "contribution": "Synthetic contribution from a."
        },
        {
          "paragraph": "para-9790e56d8a3f0a25d9e0372f2f795bba",
          "contribution": "Synthetic contribution from c."
        }
      ],
      "explanation": "Synthetic fixture combines the specified contributions."
    },
    "author_answer": "option-55be04691b8d147141dd547a3adeb226",
    "key_agreement": true,
    "evidence_validation": "passed"
  }
]
```

## Reviews

### 2026-12-28 19:56:05 +0330 · review · operation-started

[Event 24](events/000024-20261228-195605+0330-review-operation-started.json)

```
{
  "module_id": "947864a8-9e33-4aec-981e-98eccc7fc623",
  "operation": "review",
  "request": {
    "public": {
      "passages": [
        {
          "id": "passage-78544e05ce534f871d7fb30326b4f386",
          "slot": "passage-a",
          "band": "B2",
          "genre": "opinion_article",
          "topic": "public services",
          "purpose": "information_and_argument",
          "title": "site-520277",
          "paragraphs": [
            {
              "id": "para-2e4eb6ef81ceea7d996efeacbdc60a3d",
              "ref": "a",
              "text": "The register lists site-520277-00, site-520277-01, site-520277-09. 5647536: After lunch, visitors could examine the notes next to the window near the staircase. 2086144: The group met without a formal chair, since nobody had offered to lead the discussion. 5945423: The manager cancelled the appointment and put the newspapers back on their original shelf. 6858021: The group met without a formal chair, since nobody had offered to lead the discussion. 5850104 317842 8769187 8543288 4914192 3872488 3747594"
            },
            {
              "id": "para-1e1795d79af09a1223ae888659839794",
              "ref": "b",
              "text": "The register lists site-520277-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 9638324: Before the holidays, the committee asked residents to write one observation on a postcard. 9373224: The manager cancelled the appointment and put the newspapers back on their original shelf. 1856931: Once the shelves were empty, people brought the books down to the tram stop together. 8068254 3456875 2869572 812099 7874936 6769622 4370134 7274091 5938130 9413828"
            },
            {
              "id": "para-9790e56d8a3f0a25d9e0372f2f795bba",
              "ref": "c",
              "text": "The register lists site-520277-02. 195608: The night staff disagreed with the decision and asked the director to leave the gate open. 6628866: The night staff disagreed with the decision and asked the director to leave the gate open. 9675192: Older visitors wanted a bench beside the water so they could rest during the walk. 2883453: Before the holidays, the committee asked residents to write one observation on a postcard. 6314745 9138677 2118450 5394638 8647415 4012841"
            },
            {
              "id": "para-3523dd8d8847774e8054aecfc77f54b3",
              "ref": "d",
              "text": "The register lists site-520277-03. 4210440: The night staff disagreed with the decision and asked the director to leave the gate open. 1517928: The new assistant was patient with callers and always let them explain what had happened. 3247319: A month earlier, these changes would have seemed impossible to everyone in the room. 2932843: At first, the application arrived in a sealed envelope that someone left by the main door. 2750896 7692793 5335084 358134 6548097 7754340"
            },
            {
              "id": "para-a5c980e69b4b54cff5978dc69e9a9e0c",
              "ref": "e",
              "text": "The register lists site-520277-04. 8136304: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 5017877: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 3002368: Before the holidays, the committee asked residents to write one observation on a postcard. 5519424: At first, the application arrived in a sealed envelope that someone left by the main door. 4633406 2243437 2513935 9433404 915393 6671164 941654"
            },
            {
              "id": "para-58c8329db7e0b79311b1f3a580c82f02",
              "ref": "f",
              "text": "The register lists site-520277-05. 9386831: Once the shelves were empty, people brought the books down to the tram stop together. 5891532: People agreed to keep detailed records and come back before the end of the month. 8271674: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9465416: During the second visit, each child received a card with a picture of the garden. 4782633 9561540 4797319 6672983 7370067 7848062 9114713 3904499"
            },
            {
              "id": "para-14bd65e558d3e7ffac7005d1ad652b0a",
              "ref": "g",
              "text": "The register lists site-520277-06. 7239204: The manager cancelled the appointment and put the newspapers back on their original shelf. 4173583: One director worried that changing the entrance would make the building harder to find. 541826: When the rain stopped, the younger volunteers carried every box back inside. 8908450: Before the holidays, the committee asked residents to write one observation on a postcard. 5683418 9932553 2965455 399994 9613124 2549791 6253485 7697881 4282829 7471380 6556332 3175762 7165427"
            },
            {
              "id": "para-94cb4464f64c6a358b3faf0f4eed85fd",
              "ref": "h",
              "text": "The register lists site-520277-07. 9891010: The night staff disagreed with the decision and asked the director to leave the gate open. 9374876: One director worried that changing the entrance would make the building harder to find. 5770969: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 6002596: Older visitors wanted a bench beside the water so they could rest during the walk. 4496880 5623788 5343801 4442489 9028832 7742818 1406726"
            },
            {
              "id": "para-3976da98426ef6cab14c2858e8958cbd",
              "ref": "i",
              "text": "The register lists site-520277-08. 2685124: The manager cancelled the appointment and put the newspapers back on their original shelf. 2919745: One director worried that changing the entrance would make the building harder to find. 1024541: At first, the application arrived in a sealed envelope that someone left by the main door. 9301814: People agreed to keep detailed records and come back before the end of the month. 1761236 3061723 1422109 3277951 8107976 4970329 3254246 53435"
            }
          ],
          "groups": [
            {
              "ref": "g-e",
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
              ],
              "instructions": "Complete the task.",
              "headers": "[redacted]"
            }
          ],
          "sentences": [
            {
              "ref": "a",
              "text": "[a1] The register lists site-520277-00, site-520277-01, site-520277-09. [a2] 5647536: After lunch, visitors could examine the notes next to the window near the staircase. [a3] 2086144: The group met without a formal chair, since nobody had offered to lead the discussion. [a4] 5945423: The manager cancelled the appointment and put the newspapers back on their original shelf. [a5] 6858021: The group met without a formal chair, since nobody had offered to lead the discussion. [a6] 5850104 317842 8769187 8543288 4914192 3872488 3747594"
            },
            {
              "ref": "b",
              "text": "[b1] The register lists site-520277-03. [b2] It is open. [b3] The cabinet and the ledger are locked, and the noticeboard is covered. [b4] 9638324: Before the holidays, the committee asked residents to write one observation on a postcard. [b5] 9373224: The manager cancelled the appointment and put the newspapers back on their original shelf. [b6] 1856931: Once the shelves were empty, people brought the books down to the tram stop together. [b7] 8068254 3456875 2869572 812099 7874936 6769622 4370134 7274091 5938130 9413828"
            },
            {
              "ref": "c",
              "text": "[c1] The register lists site-520277-02. [c2] 195608: The night staff disagreed with the decision and asked the director to leave the gate open. [c3] 6628866: The night staff disagreed with the decision and asked the director to leave the gate open. [c4] 9675192: Older visitors wanted a bench beside the water so they could rest during the walk. [c5] 2883453: Before the holidays, the committee asked residents to write one observation on a postcard. [c6] 6314745 9138677 2118450 5394638 8647415 4012841"
            },
            {
              "ref": "d",
              "text": "[d1] The register lists site-520277-03. [d2] 4210440: The night staff disagreed with the decision and asked the director to leave the gate open. [d3] 1517928: The new assistant was patient with callers and always let them explain what had happened. [d4] 3247319: A month earlier, these changes would have seemed impossible to everyone in the room. [d5] 2932843: At first, the application arrived in a sealed envelope that someone left by the main door. [d6] 2750896 7692793 5335084 358134 6548097 7754340"
            },
            {
              "ref": "e",
              "text": "[e1] The register lists site-520277-04. [e2] 8136304: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. [e3] 5017877: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. [e4] 3002368: Before the holidays, the committee asked residents to write one observation on a postcard. [e5] 5519424: At first, the application arrived in a sealed envelope that someone left by the main door. [e6] 4633406 2243437 2513935 9433404 915393 6671164 941654"
            },
            {
              "ref": "f",
              "text": "[f1] The register lists site-520277-05. [f2] 9386831: Once the shelves were empty, people brought the books down to the tram stop together. [f3] 5891532: People agreed to keep detailed records and come back before the end of the month. [f4] 8271674: Several neighbours hoped to share the equipment, although the old timetable made that hard. [f5] 9465416: During the second visit, each child received a card with a picture of the garden. [f6] 4782633 9561540 4797319 6672983 7370067 7848062 9114713 3904499"
            },
            {
              "ref": "g",
              "text": "[g1] The register lists site-520277-06. [g2] 7239204: The manager cancelled the appointment and put the newspapers back on their original shelf. [g3] 4173583: One director worried that changing the entrance would make the building harder to find. [g4] 541826: When the rain stopped, the younger volunteers carried every box back inside. [g5] 8908450: Before the holidays, the committee asked residents to write one observation on a postcard. [g6] 5683418 9932553 2965455 399994 9613124 2549791 6253485 7697881 4282829 7471380 6556332 3175762 7165427"
            },
            {
              "ref": "h",
              "text": "[h1] The register lists site-520277-07. [h2] 9891010: The night staff disagreed with the decision and asked the director to leave the gate open. [h3] 9374876: One director worried that changing the entrance would make the building harder to find. [h4] 5770969: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. [h5] 6002596: Older visitors wanted a bench beside the water so they could rest during the walk. [h6] 4496880 5623788 5343801 4442489 9028832 7742818 1406726"
            },
            {
              "ref": "i",
              "text": "[i1] The register lists site-520277-08. [i2] 2685124: The manager cancelled the appointment and put the newspapers back on their original shelf. [i3] 2919745: One director worried that changing the entrance would make the building harder to find. [i4] 1024541: At first, the application arrived in a sealed envelope that someone left by the main door. [i5] 9301814: People agreed to keep detailed records and come back before the end of the month. [i6] 1761236 3061723 1422109 3277951 8107976 4970329 3254246 53435"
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
          "passage_version": "22ac474df1814b75eb45ffdc598c46d126d58dd51fb941fce365a823e8f2913f"
        }
      ],
      "questions": [
        {
          "id": "unit-bfd347d2d11120ff2b05e63fc7f6c07d",
          "slot": "q-a-1",
          "family": "SHORT_ANSWER",
          "prompt": "What site-520277 detail appears at number 1?",
          "competency": "R02",
          "passage": "passage-a",
          "difficulty": "A1",
          "max_words": 4,
          "contextual_scope": "opening"
        },
        {
          "id": "unit-56fd25d900ec5e80971ce682724855e7",
          "slot": "q-a-2",
          "family": "SHORT_ANSWER",
          "prompt": "What site-520277 detail appears at number 2?",
          "competency": "R02",
          "passage": "passage-a",
          "difficulty": "A1",
          "max_words": 4,
          "contextual_scope": "opening"
        },
        {
          "id": "unit-fe9f2bb060202d2fbeec24ebe6aa5790",
          "slot": "q-a-3",
          "family": "VOCABULARY_IN_CONTEXT",
          "prompt": "What site-520277 detail appears at number 3?",
          "competency": "R03",
          "passage": "passage-a",
          "difficulty": "A2",
          "options": [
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
            },
            {
              "ref": "c",
              "text": "Option c"
            }
          ],
          "contextual_scope": "contextual"
        },
        {
          "id": "unit-d9ba4b902071b053c5c42d581ad07446",
          "slot": "q-a-4",
          "family": "REFERENCE_IDENTIFICATION",
          "prompt": "In paragraph B, what does “It” refer to?",
          "competency": "R06",
          "passage": "passage-a",
          "difficulty": "A2",
          "options": [
            {
              "ref": "c",
              "text": "the ledger"
            },
            {
              "ref": "b",
              "text": "The cabinet"
            },
            {
              "ref": "a",
              "text": "The register"
            },
            {
              "ref": "d",
              "text": "the noticeboard"
            }
          ],
          "expression": {
            "paragraph": "b",
            "text": "It"
          },
          "contextual_scope": "target_and_antecedent"
        },
        {
          "id": "unit-ce213a17a3cea5564babc45c36cdd0db",
          "slot": "q-a-5",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-520277 detail appears at number 5?",
          "competency": "R01",
          "passage": "passage-a",
          "difficulty": "B1",
          "options": [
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
            },
            {
              "ref": "c",
              "text": "Option c"
            }
          ],
          "contextual_scope": "whole_passage"
        },
        {
          "id": "unit-61ea0635590f925130c4b123f3d3826c",
          "slot": "q-a-6",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-520277 detail appears at number 6?",
          "competency": "R04",
          "passage": "passage-a",
          "difficulty": "B1",
          "group": "g-e",
          "contextual_scope": "contextual"
        },
        {
          "id": "unit-18e12f61352bdde73cdba91d883f47a3",
          "slot": "q-a-7",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-520277 detail appears at number 7?",
          "competency": "R08",
          "passage": "passage-a",
          "difficulty": "B2",
          "group": "g-e",
          "contextual_scope": "contextual"
        },
        {
          "id": "unit-bd14440dacfa404de299446f8c6e8517",
          "slot": "q-a-8",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-520277 detail appears at number 8?",
          "competency": "R05",
          "passage": "passage-a",
          "difficulty": "C2",
          "group": "g-e",
          "contextual_scope": "contextual"
        },
        {
          "id": "unit-60cf0a281837b895f714e3830ae7b977",
          "slot": "q-a-9",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-520277 detail appears at number 9?",
          "competency": "R07",
          "passage": "passage-a",
          "difficulty": "C1",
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
              "ref": "b",
              "text": "Option b"
            },
            {
              "ref": "d",
              "text": "Option d"
            }
          ],
          "contextual_scope": "whole_passage_search"
        },
        {
          "id": "unit-b084286e89d19d36338796386f05b75d",
          "slot": "q-a-10",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-520277 detail appears at number 10?",
          "competency": "R09",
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
              "ref": "c",
              "text": "Option c"
            },
            {
              "ref": "b",
              "text": "Option b"
            }
          ],
          "contextual_scope": "cross_paragraph"
        }
      ]
    }
  }
}
```

### 2026-12-28 19:56:05 +0330 · review · decoded-response

[Event 25](events/000025-20261228-195605+0330-review-decoded-response.json)

```
{
  "units": [
    {
      "family": "SHORT_ANSWER",
      "question": "q-a-1",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "site-520277-00",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-520277-00"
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
      "answer": "site-520277-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-520277-01"
          }
        ],
        "sentence_ids": []
      },
      "option_evaluations": []
    },
    {
      "family": "VOCABULARY_IN_CONTEXT",
      "question": "q-a-3",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "c",
            "text": "site-520277-02"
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
      "family": "REFERENCE_IDENTIFICATION",
      "question": "q-a-4",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "b",
            "text": "It"
          },
          {
            "paragraph": "b",
            "text": "The register"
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
      "question": "q-a-5",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "e",
            "text": "site-520277-04"
          },
          {
            "paragraph": "g",
            "text": "The register lists site-520277-06"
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
            "text": "site-520277-05"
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
      "family": "MATCHING_SENTENCE_ENDINGS",
      "question": "q-a-7",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-520277-06"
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
      "family": "MATCHING_SENTENCE_ENDINGS",
      "question": "q-a-8",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-520277-07"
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
            "text": "site-520277-08"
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
      "family": "MULTIPLE_CHOICE",
      "question": "q-a-10",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-520277-09"
          },
          {
            "paragraph": "c",
            "text": "The register lists site-520277-02"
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
            "paragraph": "a",
            "contribution": "Synthetic contribution from a."
          },
          {
            "paragraph": "c",
            "contribution": "Synthetic contribution from c."
          }
        ],
        "explanation": "Synthetic fixture combines the specified contributions."
      }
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
    },
    {
      "dimension": "dependency",
      "severity": "advisory",
      "relationship": "shared_evidence",
      "affected": [
        "q-a-1",
        "q-a-5"
      ],
      "reason": "The questions draw on a shared passage location."
    }
  ]
}
```

### 2026-12-28 19:56:05 +0330 · review · normalized-response

[Event 26](events/000026-20261228-195605+0330-review-normalized-response.json)

```
{
  "units": [
    {
      "family": "SHORT_ANSWER",
      "question": "q-a-1",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "site-520277-00",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-520277-00"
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
      "answer": "site-520277-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-520277-01"
          }
        ],
        "sentence_ids": []
      },
      "option_evaluations": []
    },
    {
      "family": "VOCABULARY_IN_CONTEXT",
      "question": "q-a-3",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "c",
            "text": "site-520277-02"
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
      "family": "REFERENCE_IDENTIFICATION",
      "question": "q-a-4",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "b",
            "text": "It"
          },
          {
            "paragraph": "b",
            "text": "The register"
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
      "question": "q-a-5",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "e",
            "text": "site-520277-04"
          },
          {
            "paragraph": "g",
            "text": "The register lists site-520277-06"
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
            "text": "site-520277-05"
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
      "family": "MATCHING_SENTENCE_ENDINGS",
      "question": "q-a-7",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-520277-06"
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
      "family": "MATCHING_SENTENCE_ENDINGS",
      "question": "q-a-8",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-520277-07"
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
            "text": "site-520277-08"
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
      "family": "MULTIPLE_CHOICE",
      "question": "q-a-10",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-520277-09"
          },
          {
            "paragraph": "c",
            "text": "The register lists site-520277-02"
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
            "paragraph": "a",
            "contribution": "Synthetic contribution from a."
          },
          {
            "paragraph": "c",
            "contribution": "Synthetic contribution from c."
          }
        ],
        "explanation": "Synthetic fixture combines the specified contributions."
      }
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
    },
    {
      "dimension": "dependency",
      "severity": "advisory",
      "relationship": "shared_evidence",
      "affected": [
        "q-a-1",
        "q-a-5"
      ],
      "reason": "The questions draw on a shared passage location."
    }
  ]
}
```

### 2026-12-28 19:56:05 +0330 · review · validated-response

[Event 27](events/000027-20261228-195605+0330-review-validated-response.json)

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
    },
    {
      "dimension": "dependency",
      "severity": "advisory",
      "affected": [
        "q-a-1",
        "q-a-5"
      ],
      "reason": "The questions draw on a shared passage location.",
      "evidence": [],
      "scope": null,
      "intended_difficulty": null,
      "estimated_difficulty": null,
      "reading_operation": null,
      "relationship": "shared_evidence"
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
      "answer": "site-520277-00",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-520277-00"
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
      "answer": "site-520277-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-520277-01"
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
      "question": "q-a-3",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "c",
            "text": "site-520277-02"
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
      "question": "q-a-4",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "b",
            "text": "It"
          },
          {
            "paragraph": "b",
            "text": "The register"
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
      "question": "q-a-5",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "e",
            "text": "site-520277-04"
          },
          {
            "paragraph": "g",
            "text": "The register lists site-520277-06"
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
            "text": "site-520277-05"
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
      "family": "MATCHING_SENTENCE_ENDINGS",
      "question": "q-a-7",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-520277-06"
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
      "family": "MATCHING_SENTENCE_ENDINGS",
      "question": "q-a-8",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-520277-07"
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
      "question": "q-a-9",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "i",
            "text": "site-520277-08"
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
            "paragraph": "a",
            "contribution": "Synthetic contribution from a."
          },
          {
            "paragraph": "c",
            "contribution": "Synthetic contribution from c."
          }
        ],
        "explanation": "Synthetic fixture combines the specified contributions."
      },
      "family": "MULTIPLE_CHOICE",
      "question": "q-a-10",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-520277-09"
          },
          {
            "paragraph": "c",
            "text": "The register lists site-520277-02"
          }
        ],
        "sentence_ids": []
      }
    }
  ]
}
```

### 2026-12-28 19:56:05 +0330 · review · canonical-review

[Event 30](events/000030-20261228-195605+0330-review-canonical-review.json)

```
{
  "contract_id": "reading-module-review",
  "contract_version": "2.6.0",
  "units": [
    {
      "unit_id": "unit-bfd347d2d11120ff2b05e63fc7f6c07d",
      "answer": "site-520277-00",
      "evidence": {
        "anchors": [
          {
            "id": "span-20d1c54cda01e2a0205d77764433a454",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-2e4eb6ef81ceea7d996efeacbdc60a3d",
            "start": 19,
            "end": 33,
            "text": "site-520277-00"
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
      "unit_id": "unit-56fd25d900ec5e80971ce682724855e7",
      "answer": "site-520277-01",
      "evidence": {
        "anchors": [
          {
            "id": "span-2658aa28ca3ee052b7d25acd6fed95d2",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-2e4eb6ef81ceea7d996efeacbdc60a3d",
            "start": 35,
            "end": 49,
            "text": "site-520277-01"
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
      "unit_id": "unit-fe9f2bb060202d2fbeec24ebe6aa5790",
      "answer": "option-de80b7ec559620efdaf1eedd691ea257",
      "evidence": {
        "anchors": [
          {
            "id": "span-e2d380cc8e974014d30a343ea20cc1a1",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-9790e56d8a3f0a25d9e0372f2f795bba",
            "start": 19,
            "end": 33,
            "text": "site-520277-02"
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
          "option": "option-de80b7ec559620efdaf1eedd691ea257",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-6b14c922063fc42fcda792cc88327a19",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-f99af08f738b2f275f35641d2a9ffea9",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-30ad6ca54656ebcc2f8f777e731102ba",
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
      "unit_id": "unit-d9ba4b902071b053c5c42d581ad07446",
      "answer": "option-9d7bcfb44bc898d809b7ddfb54314ff1",
      "evidence": {
        "anchors": [
          {
            "id": "expression-bdfe58c47f970e863745e836f933d94e",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-1e1795d79af09a1223ae888659839794",
            "start": 35,
            "end": 37,
            "text": "It"
          },
          {
            "id": "option-9d7bcfb44bc898d809b7ddfb54314ff1",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-1e1795d79af09a1223ae888659839794",
            "start": 0,
            "end": 12,
            "text": "The register"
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
          "option": "option-9d7bcfb44bc898d809b7ddfb54314ff1",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-8c4df8ec43984d8463e16eb20e85bccd",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-2b78bd042a1d9b232f0e09f727593048",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-e603fc867d2b69a6ff6813177a63dd29",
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
      "unit_id": "unit-ce213a17a3cea5564babc45c36cdd0db",
      "answer": "option-9e7c24b31670ebf57eabad5d8d5b29ed",
      "evidence": {
        "anchors": [
          {
            "id": "span-dcff2509efc77355e6011fc7c65d614e",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-a5c980e69b4b54cff5978dc69e9a9e0c",
            "start": 19,
            "end": 33,
            "text": "site-520277-04"
          },
          {
            "id": "span-619f4a62eef7508267e6eb8e1f3397db",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-14bd65e558d3e7ffac7005d1ad652b0a",
            "start": 0,
            "end": 33,
            "text": "The register lists site-520277-06"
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
          "option": "option-9e7c24b31670ebf57eabad5d8d5b29ed",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-ac9c68a56299e2a1508740b62e65d320",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-af04ef06465a207496d9b2abf75e6fd6",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-a2900415352be7f59b067f77fca51b54",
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
      "unit_id": "unit-61ea0635590f925130c4b123f3d3826c",
      "answer": "option-1dfc67fb087ec60804c07fbb4bb8c2a5",
      "evidence": {
        "anchors": [
          {
            "id": "span-aee5e3c4b90d4fe22ec76174861881bb",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-58c8329db7e0b79311b1f3a580c82f02",
            "start": 19,
            "end": 33,
            "text": "site-520277-05"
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
          "option": "option-19db8f5de82f62769b2067083c54fb58",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-1dfc67fb087ec60804c07fbb4bb8c2a5",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-256df9f7e35f865ab3ec1fdf7e5f2d9f",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-b59dc9b0b7b5750b1a0b12206cb5e68d",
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
      "unit_id": "unit-18e12f61352bdde73cdba91d883f47a3",
      "answer": "option-256df9f7e35f865ab3ec1fdf7e5f2d9f",
      "evidence": {
        "anchors": [
          {
            "id": "span-194c369269636b45050dffad2a926fc5",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-14bd65e558d3e7ffac7005d1ad652b0a",
            "start": 19,
            "end": 33,
            "text": "site-520277-06"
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
          "option": "option-19db8f5de82f62769b2067083c54fb58",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-1dfc67fb087ec60804c07fbb4bb8c2a5",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-256df9f7e35f865ab3ec1fdf7e5f2d9f",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-b59dc9b0b7b5750b1a0b12206cb5e68d",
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
      "unit_id": "unit-bd14440dacfa404de299446f8c6e8517",
      "answer": "option-b59dc9b0b7b5750b1a0b12206cb5e68d",
      "evidence": {
        "anchors": [
          {
            "id": "span-98879a830419d417d808af16fd0b41a0",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-94cb4464f64c6a358b3faf0f4eed85fd",
            "start": 19,
            "end": 33,
            "text": "site-520277-07"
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
          "option": "option-19db8f5de82f62769b2067083c54fb58",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-1dfc67fb087ec60804c07fbb4bb8c2a5",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-256df9f7e35f865ab3ec1fdf7e5f2d9f",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-b59dc9b0b7b5750b1a0b12206cb5e68d",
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
      "unit_id": "unit-60cf0a281837b895f714e3830ae7b977",
      "answer": "option-75c81ed64a2422c4646dea104dc8ad4b",
      "evidence": {
        "anchors": [
          {
            "id": "span-c930717c4bf224f0e6b394584b050907",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-3976da98426ef6cab14c2858e8958cbd",
            "start": 19,
            "end": 33,
            "text": "site-520277-08"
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
          "option": "option-75c81ed64a2422c4646dea104dc8ad4b",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-df12ff7498eab50f4e71fc6674647b05",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-6f4f274e9951f67297233a934bbd58db",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-efe0fd5636447eef3b729974e34e54b2",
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
      "unit_id": "unit-b084286e89d19d36338796386f05b75d",
      "answer": "option-55be04691b8d147141dd547a3adeb226",
      "evidence": {
        "anchors": [
          {
            "id": "span-bcd71fe9b735a68a8cacbbfc2b2f299b",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-2e4eb6ef81ceea7d996efeacbdc60a3d",
            "start": 51,
            "end": 65,
            "text": "site-520277-09"
          },
          {
            "id": "span-3cf471808f346dec47638cf8115289ee",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-9790e56d8a3f0a25d9e0372f2f795bba",
            "start": 0,
            "end": 33,
            "text": "The register lists site-520277-02"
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
          "option": "option-55be04691b8d147141dd547a3adeb226",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-ba38f978d73f72bb58c0e650e8881263",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-a3f4c193262c3a473ba286d45d99d64f",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-2340998f6a2d22885e5e935c5589beeb",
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
            "paragraph": "para-2e4eb6ef81ceea7d996efeacbdc60a3d",
            "contribution": "Synthetic contribution from a."
          },
          {
            "paragraph": "para-9790e56d8a3f0a25d9e0372f2f795bba",
            "contribution": "Synthetic contribution from c."
          }
        ],
        "explanation": "Synthetic fixture combines the specified contributions."
      }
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
        "unit-bfd347d2d11120ff2b05e63fc7f6c07d"
      ],
      "reason": "The prompt needs an explicit criterion.",
      "severity": "major",
      "evidence_ids": [],
      "scope": null,
      "intended_difficulty": null,
      "estimated_difficulty": null,
      "reading_operation": null,
      "relationship": null
    },
    {
      "dimension": "dependency",
      "affected_ids": [
        "unit-bfd347d2d11120ff2b05e63fc7f6c07d",
        "unit-ce213a17a3cea5564babc45c36cdd0db"
      ],
      "reason": "The questions draw on a shared passage location.",
      "severity": "advisory",
      "evidence_ids": [],
      "scope": null,
      "intended_difficulty": null,
      "estimated_difficulty": null,
      "reading_operation": null,
      "relationship": "shared_evidence"
    }
  ],
  "evidence_provenance": [
    {
      "unit_id": "unit-bfd347d2d11120ff2b05e63fc7f6c07d",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-56fd25d900ec5e80971ce682724855e7",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-fe9f2bb060202d2fbeec24ebe6aa5790",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-d9ba4b902071b053c5c42d581ad07446",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-ce213a17a3cea5564babc45c36cdd0db",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-61ea0635590f925130c4b123f3d3826c",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-18e12f61352bdde73cdba91d883f47a3",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-bd14440dacfa404de299446f8c6e8517",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-60cf0a281837b895f714e3830ae7b977",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-b084286e89d19d36338796386f05b75d",
      "source": "reviewer_selected"
    }
  ]
}
```

### 2026-12-28 19:56:05 +0330 · review · question-dependencies

[Event 31](events/000031-20261228-195605+0330-review-question-dependencies.json)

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
        "q-a-10"
      ]
    },
    {
      "relationship": "shared_evidence",
      "slots": [
        "q-a-5",
        "q-a-7"
      ]
    },
    {
      "relationship": "shared_evidence",
      "slots": [
        "q-a-1",
        "q-a-5"
      ]
    }
  ]
}
```

### 2026-12-28 19:56:06 +0330 · review · operation-started

[Event 43](events/000043-20261228-195606+0330-review-operation-started.json)

```
{
  "module_id": "0d4bcc5d-c4ea-48d1-a3bc-22990c72641f",
  "operation": "review",
  "request": {
    "public": {
      "passages": [
        {
          "id": "passage-78544e05ce534f871d7fb30326b4f386",
          "slot": "passage-a",
          "band": "B2",
          "genre": "opinion_article",
          "topic": "public services",
          "purpose": "information_and_argument",
          "title": "site-520277",
          "paragraphs": [
            {
              "id": "para-2e4eb6ef81ceea7d996efeacbdc60a3d",
              "ref": "a",
              "text": "The register lists site-520277-00, site-520277-01, site-520277-09. 5647536: After lunch, visitors could examine the notes next to the window near the staircase. 2086144: The group met without a formal chair, since nobody had offered to lead the discussion. 5945423: The manager cancelled the appointment and put the newspapers back on their original shelf. 6858021: The group met without a formal chair, since nobody had offered to lead the discussion. 5850104 317842 8769187 8543288 4914192 3872488 3747594"
            },
            {
              "id": "para-1e1795d79af09a1223ae888659839794",
              "ref": "b",
              "text": "The register lists site-520277-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 9638324: Before the holidays, the committee asked residents to write one observation on a postcard. 9373224: The manager cancelled the appointment and put the newspapers back on their original shelf. 1856931: Once the shelves were empty, people brought the books down to the tram stop together. 8068254 3456875 2869572 812099 7874936 6769622 4370134 7274091 5938130 9413828"
            },
            {
              "id": "para-9790e56d8a3f0a25d9e0372f2f795bba",
              "ref": "c",
              "text": "The register lists site-520277-02. 195608: The night staff disagreed with the decision and asked the director to leave the gate open. 6628866: The night staff disagreed with the decision and asked the director to leave the gate open. 9675192: Older visitors wanted a bench beside the water so they could rest during the walk. 2883453: Before the holidays, the committee asked residents to write one observation on a postcard. 6314745 9138677 2118450 5394638 8647415 4012841"
            },
            {
              "id": "para-3523dd8d8847774e8054aecfc77f54b3",
              "ref": "d",
              "text": "The register lists site-520277-03. 4210440: The night staff disagreed with the decision and asked the director to leave the gate open. 1517928: The new assistant was patient with callers and always let them explain what had happened. 3247319: A month earlier, these changes would have seemed impossible to everyone in the room. 2932843: At first, the application arrived in a sealed envelope that someone left by the main door. 2750896 7692793 5335084 358134 6548097 7754340"
            },
            {
              "id": "para-a5c980e69b4b54cff5978dc69e9a9e0c",
              "ref": "e",
              "text": "The register lists site-520277-04. 8136304: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 5017877: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 3002368: Before the holidays, the committee asked residents to write one observation on a postcard. 5519424: At first, the application arrived in a sealed envelope that someone left by the main door. 4633406 2243437 2513935 9433404 915393 6671164 941654"
            },
            {
              "id": "para-58c8329db7e0b79311b1f3a580c82f02",
              "ref": "f",
              "text": "The register lists site-520277-05. 9386831: Once the shelves were empty, people brought the books down to the tram stop together. 5891532: People agreed to keep detailed records and come back before the end of the month. 8271674: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9465416: During the second visit, each child received a card with a picture of the garden. 4782633 9561540 4797319 6672983 7370067 7848062 9114713 3904499"
            },
            {
              "id": "para-14bd65e558d3e7ffac7005d1ad652b0a",
              "ref": "g",
              "text": "The register lists site-520277-06. 7239204: The manager cancelled the appointment and put the newspapers back on their original shelf. 4173583: One director worried that changing the entrance would make the building harder to find. 541826: When the rain stopped, the younger volunteers carried every box back inside. 8908450: Before the holidays, the committee asked residents to write one observation on a postcard. 5683418 9932553 2965455 399994 9613124 2549791 6253485 7697881 4282829 7471380 6556332 3175762 7165427"
            },
            {
              "id": "para-94cb4464f64c6a358b3faf0f4eed85fd",
              "ref": "h",
              "text": "The register lists site-520277-07. 9891010: The night staff disagreed with the decision and asked the director to leave the gate open. 9374876: One director worried that changing the entrance would make the building harder to find. 5770969: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 6002596: Older visitors wanted a bench beside the water so they could rest during the walk. 4496880 5623788 5343801 4442489 9028832 7742818 1406726"
            },
            {
              "id": "para-3976da98426ef6cab14c2858e8958cbd",
              "ref": "i",
              "text": "The register lists site-520277-08. 2685124: The manager cancelled the appointment and put the newspapers back on their original shelf. 2919745: One director worried that changing the entrance would make the building harder to find. 1024541: At first, the application arrived in a sealed envelope that someone left by the main door. 9301814: People agreed to keep detailed records and come back before the end of the month. 1761236 3061723 1422109 3277951 8107976 4970329 3254246 53435"
            }
          ],
          "groups": [
            {
              "ref": "g-e",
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
              ],
              "instructions": "Complete the task.",
              "headers": "[redacted]"
            }
          ],
          "sentences": [
            {
              "ref": "a",
              "text": "[a1] The register lists site-520277-00, site-520277-01, site-520277-09. [a2] 5647536: After lunch, visitors could examine the notes next to the window near the staircase. [a3] 2086144: The group met without a formal chair, since nobody had offered to lead the discussion. [a4] 5945423: The manager cancelled the appointment and put the newspapers back on their original shelf. [a5] 6858021: The group met without a formal chair, since nobody had offered to lead the discussion. [a6] 5850104 317842 8769187 8543288 4914192 3872488 3747594"
            },
            {
              "ref": "b",
              "text": "[b1] The register lists site-520277-03. [b2] It is open. [b3] The cabinet and the ledger are locked, and the noticeboard is covered. [b4] 9638324: Before the holidays, the committee asked residents to write one observation on a postcard. [b5] 9373224: The manager cancelled the appointment and put the newspapers back on their original shelf. [b6] 1856931: Once the shelves were empty, people brought the books down to the tram stop together. [b7] 8068254 3456875 2869572 812099 7874936 6769622 4370134 7274091 5938130 9413828"
            },
            {
              "ref": "c",
              "text": "[c1] The register lists site-520277-02. [c2] 195608: The night staff disagreed with the decision and asked the director to leave the gate open. [c3] 6628866: The night staff disagreed with the decision and asked the director to leave the gate open. [c4] 9675192: Older visitors wanted a bench beside the water so they could rest during the walk. [c5] 2883453: Before the holidays, the committee asked residents to write one observation on a postcard. [c6] 6314745 9138677 2118450 5394638 8647415 4012841"
            },
            {
              "ref": "d",
              "text": "[d1] The register lists site-520277-03. [d2] 4210440: The night staff disagreed with the decision and asked the director to leave the gate open. [d3] 1517928: The new assistant was patient with callers and always let them explain what had happened. [d4] 3247319: A month earlier, these changes would have seemed impossible to everyone in the room. [d5] 2932843: At first, the application arrived in a sealed envelope that someone left by the main door. [d6] 2750896 7692793 5335084 358134 6548097 7754340"
            },
            {
              "ref": "e",
              "text": "[e1] The register lists site-520277-04. [e2] 8136304: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. [e3] 5017877: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. [e4] 3002368: Before the holidays, the committee asked residents to write one observation on a postcard. [e5] 5519424: At first, the application arrived in a sealed envelope that someone left by the main door. [e6] 4633406 2243437 2513935 9433404 915393 6671164 941654"
            },
            {
              "ref": "f",
              "text": "[f1] The register lists site-520277-05. [f2] 9386831: Once the shelves were empty, people brought the books down to the tram stop together. [f3] 5891532: People agreed to keep detailed records and come back before the end of the month. [f4] 8271674: Several neighbours hoped to share the equipment, although the old timetable made that hard. [f5] 9465416: During the second visit, each child received a card with a picture of the garden. [f6] 4782633 9561540 4797319 6672983 7370067 7848062 9114713 3904499"
            },
            {
              "ref": "g",
              "text": "[g1] The register lists site-520277-06. [g2] 7239204: The manager cancelled the appointment and put the newspapers back on their original shelf. [g3] 4173583: One director worried that changing the entrance would make the building harder to find. [g4] 541826: When the rain stopped, the younger volunteers carried every box back inside. [g5] 8908450: Before the holidays, the committee asked residents to write one observation on a postcard. [g6] 5683418 9932553 2965455 399994 9613124 2549791 6253485 7697881 4282829 7471380 6556332 3175762 7165427"
            },
            {
              "ref": "h",
              "text": "[h1] The register lists site-520277-07. [h2] 9891010: The night staff disagreed with the decision and asked the director to leave the gate open. [h3] 9374876: One director worried that changing the entrance would make the building harder to find. [h4] 5770969: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. [h5] 6002596: Older visitors wanted a bench beside the water so they could rest during the walk. [h6] 4496880 5623788 5343801 4442489 9028832 7742818 1406726"
            },
            {
              "ref": "i",
              "text": "[i1] The register lists site-520277-08. [i2] 2685124: The manager cancelled the appointment and put the newspapers back on their original shelf. [i3] 2919745: One director worried that changing the entrance would make the building harder to find. [i4] 1024541: At first, the application arrived in a sealed envelope that someone left by the main door. [i5] 9301814: People agreed to keep detailed records and come back before the end of the month. [i6] 1761236 3061723 1422109 3277951 8107976 4970329 3254246 53435"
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
          "passage_version": "22ac474df1814b75eb45ffdc598c46d126d58dd51fb941fce365a823e8f2913f"
        }
      ],
      "questions": [
        {
          "id": "unit-bfd347d2d11120ff2b05e63fc7f6c07d",
          "slot": "q-a-1",
          "family": "SHORT_ANSWER",
          "prompt": "What site-520277 detail appears at number 1? Apply reading criterion 1.",
          "competency": "R02",
          "passage": "passage-a",
          "difficulty": "A1",
          "max_words": 4,
          "contextual_scope": "opening"
        },
        {
          "id": "unit-56fd25d900ec5e80971ce682724855e7",
          "slot": "q-a-2",
          "family": "SHORT_ANSWER",
          "prompt": "What site-520277 detail appears at number 2?",
          "competency": "R02",
          "passage": "passage-a",
          "difficulty": "A1",
          "max_words": 4,
          "contextual_scope": "opening"
        },
        {
          "id": "unit-fe9f2bb060202d2fbeec24ebe6aa5790",
          "slot": "q-a-3",
          "family": "VOCABULARY_IN_CONTEXT",
          "prompt": "What site-520277 detail appears at number 3?",
          "competency": "R03",
          "passage": "passage-a",
          "difficulty": "A2",
          "options": [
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
            },
            {
              "ref": "c",
              "text": "Option c"
            }
          ],
          "contextual_scope": "contextual"
        },
        {
          "id": "unit-d9ba4b902071b053c5c42d581ad07446",
          "slot": "q-a-4",
          "family": "REFERENCE_IDENTIFICATION",
          "prompt": "In paragraph B, what does “It” refer to?",
          "competency": "R06",
          "passage": "passage-a",
          "difficulty": "A2",
          "options": [
            {
              "ref": "c",
              "text": "the ledger"
            },
            {
              "ref": "b",
              "text": "The cabinet"
            },
            {
              "ref": "a",
              "text": "The register"
            },
            {
              "ref": "d",
              "text": "the noticeboard"
            }
          ],
          "expression": {
            "paragraph": "b",
            "text": "It"
          },
          "contextual_scope": "target_and_antecedent"
        },
        {
          "id": "unit-ce213a17a3cea5564babc45c36cdd0db",
          "slot": "q-a-5",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-520277 detail appears at number 5?",
          "competency": "R01",
          "passage": "passage-a",
          "difficulty": "B1",
          "options": [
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
            },
            {
              "ref": "c",
              "text": "Option c"
            }
          ],
          "contextual_scope": "whole_passage"
        },
        {
          "id": "unit-61ea0635590f925130c4b123f3d3826c",
          "slot": "q-a-6",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-520277 detail appears at number 6?",
          "competency": "R04",
          "passage": "passage-a",
          "difficulty": "B1",
          "group": "g-e",
          "contextual_scope": "contextual"
        },
        {
          "id": "unit-18e12f61352bdde73cdba91d883f47a3",
          "slot": "q-a-7",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-520277 detail appears at number 7?",
          "competency": "R08",
          "passage": "passage-a",
          "difficulty": "B2",
          "group": "g-e",
          "contextual_scope": "contextual"
        },
        {
          "id": "unit-bd14440dacfa404de299446f8c6e8517",
          "slot": "q-a-8",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-520277 detail appears at number 8?",
          "competency": "R05",
          "passage": "passage-a",
          "difficulty": "C2",
          "group": "g-e",
          "contextual_scope": "contextual"
        },
        {
          "id": "unit-60cf0a281837b895f714e3830ae7b977",
          "slot": "q-a-9",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-520277 detail appears at number 9?",
          "competency": "R07",
          "passage": "passage-a",
          "difficulty": "C1",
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
              "ref": "b",
              "text": "Option b"
            },
            {
              "ref": "d",
              "text": "Option d"
            }
          ],
          "contextual_scope": "whole_passage_search"
        },
        {
          "id": "unit-b084286e89d19d36338796386f05b75d",
          "slot": "q-a-10",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-520277 detail appears at number 10?",
          "competency": "R09",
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
              "ref": "c",
              "text": "Option c"
            },
            {
              "ref": "b",
              "text": "Option b"
            }
          ],
          "contextual_scope": "cross_paragraph"
        }
      ]
    }
  }
}
```

### 2026-12-28 19:56:06 +0330 · review · decoded-response

[Event 44](events/000044-20261228-195606+0330-review-decoded-response.json)

```
{
  "units": [
    {
      "family": "SHORT_ANSWER",
      "question": "q-a-1",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "site-520277-00",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-520277-00"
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
      "answer": "site-520277-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-520277-01"
          }
        ],
        "sentence_ids": []
      },
      "option_evaluations": []
    },
    {
      "family": "VOCABULARY_IN_CONTEXT",
      "question": "q-a-3",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "c",
            "text": "site-520277-02"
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
      "family": "REFERENCE_IDENTIFICATION",
      "question": "q-a-4",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "b",
            "text": "It"
          },
          {
            "paragraph": "b",
            "text": "The register"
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
      "question": "q-a-5",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "e",
            "text": "site-520277-04"
          },
          {
            "paragraph": "g",
            "text": "The register lists site-520277-06"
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
            "text": "site-520277-05"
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
      "family": "MATCHING_SENTENCE_ENDINGS",
      "question": "q-a-7",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-520277-06"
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
      "family": "MATCHING_SENTENCE_ENDINGS",
      "question": "q-a-8",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-520277-07"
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
            "text": "site-520277-08"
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
      "family": "MULTIPLE_CHOICE",
      "question": "q-a-10",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-520277-09"
          },
          {
            "paragraph": "c",
            "text": "The register lists site-520277-02"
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
            "paragraph": "a",
            "contribution": "Synthetic contribution from a."
          },
          {
            "paragraph": "c",
            "contribution": "Synthetic contribution from c."
          }
        ],
        "explanation": "Synthetic fixture combines the specified contributions."
      }
    }
  ],
  "quality": {
    "cefr_plausible": true,
    "competency_fit": true,
    "distractors_plausible": true,
    "free_of_cross_item_leakage": false,
    "fair_and_accessible": true,
    "topic_and_genre_fit": true,
    "writing_burden_appropriate": true,
    "passages_independent": true
  },
  "findings": [
    {
      "dimension": "leakage",
      "affected": [
        "q-a-1",
        "q-a-5"
      ],
      "severity": "major",
      "reason": "One prompt now supplies the answer to the other.",
      "relationship": "answer_leakage"
    }
  ]
}
```

### 2026-12-28 19:56:06 +0330 · review · normalized-response

[Event 45](events/000045-20261228-195606+0330-review-normalized-response.json)

```
{
  "units": [
    {
      "family": "SHORT_ANSWER",
      "question": "q-a-1",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "site-520277-00",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-520277-00"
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
      "answer": "site-520277-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-520277-01"
          }
        ],
        "sentence_ids": []
      },
      "option_evaluations": []
    },
    {
      "family": "VOCABULARY_IN_CONTEXT",
      "question": "q-a-3",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "c",
            "text": "site-520277-02"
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
      "family": "REFERENCE_IDENTIFICATION",
      "question": "q-a-4",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "b",
            "text": "It"
          },
          {
            "paragraph": "b",
            "text": "The register"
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
      "question": "q-a-5",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "e",
            "text": "site-520277-04"
          },
          {
            "paragraph": "g",
            "text": "The register lists site-520277-06"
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
            "text": "site-520277-05"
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
      "family": "MATCHING_SENTENCE_ENDINGS",
      "question": "q-a-7",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-520277-06"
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
      "family": "MATCHING_SENTENCE_ENDINGS",
      "question": "q-a-8",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-520277-07"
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
            "text": "site-520277-08"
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
      "family": "MULTIPLE_CHOICE",
      "question": "q-a-10",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-520277-09"
          },
          {
            "paragraph": "c",
            "text": "The register lists site-520277-02"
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
            "paragraph": "a",
            "contribution": "Synthetic contribution from a."
          },
          {
            "paragraph": "c",
            "contribution": "Synthetic contribution from c."
          }
        ],
        "explanation": "Synthetic fixture combines the specified contributions."
      }
    }
  ],
  "quality": {
    "cefr_plausible": true,
    "competency_fit": true,
    "distractors_plausible": true,
    "free_of_cross_item_leakage": false,
    "fair_and_accessible": true,
    "topic_and_genre_fit": true,
    "writing_burden_appropriate": true,
    "passages_independent": true
  },
  "findings": [
    {
      "dimension": "leakage",
      "affected": [
        "q-a-1",
        "q-a-5"
      ],
      "severity": "major",
      "reason": "One prompt now supplies the answer to the other.",
      "relationship": "answer_leakage"
    }
  ]
}
```

### 2026-12-28 19:56:06 +0330 · review · validated-response

[Event 46](events/000046-20261228-195606+0330-review-validated-response.json)

```
{
  "quality": {
    "cefr_plausible": true,
    "competency_fit": true,
    "distractors_plausible": true,
    "free_of_cross_item_leakage": false,
    "fair_and_accessible": true,
    "topic_and_genre_fit": true,
    "writing_burden_appropriate": true,
    "passages_independent": true
  },
  "findings": [
    {
      "dimension": "leakage",
      "severity": "major",
      "affected": [
        "q-a-1",
        "q-a-5"
      ],
      "reason": "One prompt now supplies the answer to the other.",
      "evidence": [],
      "scope": null,
      "intended_difficulty": null,
      "estimated_difficulty": null,
      "reading_operation": null,
      "relationship": "answer_leakage"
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
      "answer": "site-520277-00",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-520277-00"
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
      "answer": "site-520277-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-520277-01"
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
      "question": "q-a-3",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "c",
            "text": "site-520277-02"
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
      "question": "q-a-4",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "b",
            "text": "It"
          },
          {
            "paragraph": "b",
            "text": "The register"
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
      "question": "q-a-5",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "e",
            "text": "site-520277-04"
          },
          {
            "paragraph": "g",
            "text": "The register lists site-520277-06"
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
            "text": "site-520277-05"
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
      "family": "MATCHING_SENTENCE_ENDINGS",
      "question": "q-a-7",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-520277-06"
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
      "family": "MATCHING_SENTENCE_ENDINGS",
      "question": "q-a-8",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-520277-07"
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
      "question": "q-a-9",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "i",
            "text": "site-520277-08"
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
            "paragraph": "a",
            "contribution": "Synthetic contribution from a."
          },
          {
            "paragraph": "c",
            "contribution": "Synthetic contribution from c."
          }
        ],
        "explanation": "Synthetic fixture combines the specified contributions."
      },
      "family": "MULTIPLE_CHOICE",
      "question": "q-a-10",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-520277-09"
          },
          {
            "paragraph": "c",
            "text": "The register lists site-520277-02"
          }
        ],
        "sentence_ids": []
      }
    }
  ]
}
```

### 2026-12-28 19:56:06 +0330 · review · canonical-review

[Event 49](events/000049-20261228-195606+0330-review-canonical-review.json)

```
{
  "contract_id": "reading-module-review",
  "contract_version": "2.6.0",
  "units": [
    {
      "unit_id": "unit-bfd347d2d11120ff2b05e63fc7f6c07d",
      "answer": "site-520277-00",
      "evidence": {
        "anchors": [
          {
            "id": "span-05cc85eedd2f7fbca73734ba78c7d8ad",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-2e4eb6ef81ceea7d996efeacbdc60a3d",
            "start": 19,
            "end": 33,
            "text": "site-520277-00"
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
      "unit_id": "unit-56fd25d900ec5e80971ce682724855e7",
      "answer": "site-520277-01",
      "evidence": {
        "anchors": [
          {
            "id": "span-651a7c577a00a1b800723e0cc92867a3",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-2e4eb6ef81ceea7d996efeacbdc60a3d",
            "start": 35,
            "end": 49,
            "text": "site-520277-01"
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
      "unit_id": "unit-fe9f2bb060202d2fbeec24ebe6aa5790",
      "answer": "option-de80b7ec559620efdaf1eedd691ea257",
      "evidence": {
        "anchors": [
          {
            "id": "span-9a1d19fd4777996678684496db48c6e2",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-9790e56d8a3f0a25d9e0372f2f795bba",
            "start": 19,
            "end": 33,
            "text": "site-520277-02"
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
          "option": "option-de80b7ec559620efdaf1eedd691ea257",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-6b14c922063fc42fcda792cc88327a19",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-f99af08f738b2f275f35641d2a9ffea9",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-30ad6ca54656ebcc2f8f777e731102ba",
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
      "unit_id": "unit-d9ba4b902071b053c5c42d581ad07446",
      "answer": "option-9d7bcfb44bc898d809b7ddfb54314ff1",
      "evidence": {
        "anchors": [
          {
            "id": "expression-bdfe58c47f970e863745e836f933d94e",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-1e1795d79af09a1223ae888659839794",
            "start": 35,
            "end": 37,
            "text": "It"
          },
          {
            "id": "option-9d7bcfb44bc898d809b7ddfb54314ff1",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-1e1795d79af09a1223ae888659839794",
            "start": 0,
            "end": 12,
            "text": "The register"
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
          "option": "option-9d7bcfb44bc898d809b7ddfb54314ff1",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-8c4df8ec43984d8463e16eb20e85bccd",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-2b78bd042a1d9b232f0e09f727593048",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-e603fc867d2b69a6ff6813177a63dd29",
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
      "unit_id": "unit-ce213a17a3cea5564babc45c36cdd0db",
      "answer": "option-9e7c24b31670ebf57eabad5d8d5b29ed",
      "evidence": {
        "anchors": [
          {
            "id": "span-7b8b15c8417dff4901d5e29a241a9601",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-a5c980e69b4b54cff5978dc69e9a9e0c",
            "start": 19,
            "end": 33,
            "text": "site-520277-04"
          },
          {
            "id": "span-9b86e2772214234173a5186d8c05861a",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-14bd65e558d3e7ffac7005d1ad652b0a",
            "start": 0,
            "end": 33,
            "text": "The register lists site-520277-06"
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
          "option": "option-9e7c24b31670ebf57eabad5d8d5b29ed",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-ac9c68a56299e2a1508740b62e65d320",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-af04ef06465a207496d9b2abf75e6fd6",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-a2900415352be7f59b067f77fca51b54",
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
      "unit_id": "unit-61ea0635590f925130c4b123f3d3826c",
      "answer": "option-1dfc67fb087ec60804c07fbb4bb8c2a5",
      "evidence": {
        "anchors": [
          {
            "id": "span-87c0e0a6e39b527536c868e649e63571",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-58c8329db7e0b79311b1f3a580c82f02",
            "start": 19,
            "end": 33,
            "text": "site-520277-05"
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
          "option": "option-19db8f5de82f62769b2067083c54fb58",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-1dfc67fb087ec60804c07fbb4bb8c2a5",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-256df9f7e35f865ab3ec1fdf7e5f2d9f",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-b59dc9b0b7b5750b1a0b12206cb5e68d",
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
      "unit_id": "unit-18e12f61352bdde73cdba91d883f47a3",
      "answer": "option-256df9f7e35f865ab3ec1fdf7e5f2d9f",
      "evidence": {
        "anchors": [
          {
            "id": "span-3eb77e6cc77016d61430547e7164010d",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-14bd65e558d3e7ffac7005d1ad652b0a",
            "start": 19,
            "end": 33,
            "text": "site-520277-06"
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
          "option": "option-19db8f5de82f62769b2067083c54fb58",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-1dfc67fb087ec60804c07fbb4bb8c2a5",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-256df9f7e35f865ab3ec1fdf7e5f2d9f",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-b59dc9b0b7b5750b1a0b12206cb5e68d",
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
      "unit_id": "unit-bd14440dacfa404de299446f8c6e8517",
      "answer": "option-b59dc9b0b7b5750b1a0b12206cb5e68d",
      "evidence": {
        "anchors": [
          {
            "id": "span-d07f59ec74721376d2b4471f81cd8bf6",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-94cb4464f64c6a358b3faf0f4eed85fd",
            "start": 19,
            "end": 33,
            "text": "site-520277-07"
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
          "option": "option-19db8f5de82f62769b2067083c54fb58",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-1dfc67fb087ec60804c07fbb4bb8c2a5",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-256df9f7e35f865ab3ec1fdf7e5f2d9f",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-b59dc9b0b7b5750b1a0b12206cb5e68d",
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
      "unit_id": "unit-60cf0a281837b895f714e3830ae7b977",
      "answer": "option-75c81ed64a2422c4646dea104dc8ad4b",
      "evidence": {
        "anchors": [
          {
            "id": "span-6b2884e5d89169cde5deba4a7260c1f7",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-3976da98426ef6cab14c2858e8958cbd",
            "start": 19,
            "end": 33,
            "text": "site-520277-08"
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
          "option": "option-75c81ed64a2422c4646dea104dc8ad4b",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-df12ff7498eab50f4e71fc6674647b05",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-6f4f274e9951f67297233a934bbd58db",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-efe0fd5636447eef3b729974e34e54b2",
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
      "unit_id": "unit-b084286e89d19d36338796386f05b75d",
      "answer": "option-55be04691b8d147141dd547a3adeb226",
      "evidence": {
        "anchors": [
          {
            "id": "span-69beaa2ac9ce4396751573880a0569cd",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-2e4eb6ef81ceea7d996efeacbdc60a3d",
            "start": 51,
            "end": 65,
            "text": "site-520277-09"
          },
          {
            "id": "span-030c90fae5ff5b9e4de075c947f1ec4c",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-9790e56d8a3f0a25d9e0372f2f795bba",
            "start": 0,
            "end": 33,
            "text": "The register lists site-520277-02"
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
          "option": "option-55be04691b8d147141dd547a3adeb226",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-ba38f978d73f72bb58c0e650e8881263",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-a3f4c193262c3a473ba286d45d99d64f",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-2340998f6a2d22885e5e935c5589beeb",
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
            "paragraph": "para-2e4eb6ef81ceea7d996efeacbdc60a3d",
            "contribution": "Synthetic contribution from a."
          },
          {
            "paragraph": "para-9790e56d8a3f0a25d9e0372f2f795bba",
            "contribution": "Synthetic contribution from c."
          }
        ],
        "explanation": "Synthetic fixture combines the specified contributions."
      }
    }
  ],
  "quality": {
    "cefr_plausible": true,
    "competency_fit": true,
    "distractors_plausible": true,
    "free_of_cross_item_leakage": false,
    "fair_and_accessible": true,
    "topic_and_genre_fit": true,
    "writing_burden_appropriate": true,
    "passages_independent": true
  },
  "findings": [
    {
      "dimension": "leakage",
      "affected_ids": [
        "unit-bfd347d2d11120ff2b05e63fc7f6c07d",
        "unit-ce213a17a3cea5564babc45c36cdd0db"
      ],
      "reason": "One prompt now supplies the answer to the other.",
      "severity": "major",
      "evidence_ids": [],
      "scope": null,
      "intended_difficulty": null,
      "estimated_difficulty": null,
      "reading_operation": null,
      "relationship": "answer_leakage"
    }
  ],
  "evidence_provenance": [
    {
      "unit_id": "unit-bfd347d2d11120ff2b05e63fc7f6c07d",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-56fd25d900ec5e80971ce682724855e7",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-fe9f2bb060202d2fbeec24ebe6aa5790",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-d9ba4b902071b053c5c42d581ad07446",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-ce213a17a3cea5564babc45c36cdd0db",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-61ea0635590f925130c4b123f3d3826c",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-18e12f61352bdde73cdba91d883f47a3",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-bd14440dacfa404de299446f8c6e8517",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-60cf0a281837b895f714e3830ae7b977",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-b084286e89d19d36338796386f05b75d",
      "source": "reviewer_selected"
    }
  ]
}
```

### 2026-12-28 19:56:06 +0330 · review · question-dependencies

[Event 50](events/000050-20261228-195606+0330-review-question-dependencies.json)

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
        "q-a-10"
      ]
    },
    {
      "relationship": "shared_evidence",
      "slots": [
        "q-a-5",
        "q-a-7"
      ]
    },
    {
      "relationship": "answer_leakage",
      "slots": [
        "q-a-1",
        "q-a-5"
      ]
    }
  ]
}
```

### 2026-12-28 19:56:07 +0330 · review · operation-started

[Event 63](events/000063-20261228-195607+0330-review-operation-started.json)

```
{
  "module_id": "43197173-05f0-450f-803e-242d4a53e786",
  "operation": "review",
  "request": {
    "public": {
      "passages": [
        {
          "id": "passage-78544e05ce534f871d7fb30326b4f386",
          "slot": "passage-a",
          "band": "B2",
          "genre": "opinion_article",
          "topic": "public services",
          "purpose": "information_and_argument",
          "title": "site-520277",
          "paragraphs": [
            {
              "id": "para-2e4eb6ef81ceea7d996efeacbdc60a3d",
              "ref": "a",
              "text": "The register lists site-520277-00, site-520277-01, site-520277-09. 5647536: After lunch, visitors could examine the notes next to the window near the staircase. 2086144: The group met without a formal chair, since nobody had offered to lead the discussion. 5945423: The manager cancelled the appointment and put the newspapers back on their original shelf. 6858021: The group met without a formal chair, since nobody had offered to lead the discussion. 5850104 317842 8769187 8543288 4914192 3872488 3747594"
            },
            {
              "id": "para-1e1795d79af09a1223ae888659839794",
              "ref": "b",
              "text": "The register lists site-520277-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 9638324: Before the holidays, the committee asked residents to write one observation on a postcard. 9373224: The manager cancelled the appointment and put the newspapers back on their original shelf. 1856931: Once the shelves were empty, people brought the books down to the tram stop together. 8068254 3456875 2869572 812099 7874936 6769622 4370134 7274091 5938130 9413828"
            },
            {
              "id": "para-9790e56d8a3f0a25d9e0372f2f795bba",
              "ref": "c",
              "text": "The register lists site-520277-02. 195608: The night staff disagreed with the decision and asked the director to leave the gate open. 6628866: The night staff disagreed with the decision and asked the director to leave the gate open. 9675192: Older visitors wanted a bench beside the water so they could rest during the walk. 2883453: Before the holidays, the committee asked residents to write one observation on a postcard. 6314745 9138677 2118450 5394638 8647415 4012841"
            },
            {
              "id": "para-3523dd8d8847774e8054aecfc77f54b3",
              "ref": "d",
              "text": "The register lists site-520277-03. 4210440: The night staff disagreed with the decision and asked the director to leave the gate open. 1517928: The new assistant was patient with callers and always let them explain what had happened. 3247319: A month earlier, these changes would have seemed impossible to everyone in the room. 2932843: At first, the application arrived in a sealed envelope that someone left by the main door. 2750896 7692793 5335084 358134 6548097 7754340"
            },
            {
              "id": "para-a5c980e69b4b54cff5978dc69e9a9e0c",
              "ref": "e",
              "text": "The register lists site-520277-04. 8136304: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 5017877: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 3002368: Before the holidays, the committee asked residents to write one observation on a postcard. 5519424: At first, the application arrived in a sealed envelope that someone left by the main door. 4633406 2243437 2513935 9433404 915393 6671164 941654"
            },
            {
              "id": "para-58c8329db7e0b79311b1f3a580c82f02",
              "ref": "f",
              "text": "The register lists site-520277-05. 9386831: Once the shelves were empty, people brought the books down to the tram stop together. 5891532: People agreed to keep detailed records and come back before the end of the month. 8271674: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9465416: During the second visit, each child received a card with a picture of the garden. 4782633 9561540 4797319 6672983 7370067 7848062 9114713 3904499"
            },
            {
              "id": "para-14bd65e558d3e7ffac7005d1ad652b0a",
              "ref": "g",
              "text": "The register lists site-520277-06. 7239204: The manager cancelled the appointment and put the newspapers back on their original shelf. 4173583: One director worried that changing the entrance would make the building harder to find. 541826: When the rain stopped, the younger volunteers carried every box back inside. 8908450: Before the holidays, the committee asked residents to write one observation on a postcard. 5683418 9932553 2965455 399994 9613124 2549791 6253485 7697881 4282829 7471380 6556332 3175762 7165427"
            },
            {
              "id": "para-94cb4464f64c6a358b3faf0f4eed85fd",
              "ref": "h",
              "text": "The register lists site-520277-07. 9891010: The night staff disagreed with the decision and asked the director to leave the gate open. 9374876: One director worried that changing the entrance would make the building harder to find. 5770969: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 6002596: Older visitors wanted a bench beside the water so they could rest during the walk. 4496880 5623788 5343801 4442489 9028832 7742818 1406726"
            },
            {
              "id": "para-3976da98426ef6cab14c2858e8958cbd",
              "ref": "i",
              "text": "The register lists site-520277-08. 2685124: The manager cancelled the appointment and put the newspapers back on their original shelf. 2919745: One director worried that changing the entrance would make the building harder to find. 1024541: At first, the application arrived in a sealed envelope that someone left by the main door. 9301814: People agreed to keep detailed records and come back before the end of the month. 1761236 3061723 1422109 3277951 8107976 4970329 3254246 53435"
            }
          ],
          "groups": [
            {
              "ref": "g-e",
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
              ],
              "instructions": "Complete the task.",
              "headers": "[redacted]"
            }
          ],
          "sentences": [
            {
              "ref": "a",
              "text": "[a1] The register lists site-520277-00, site-520277-01, site-520277-09. [a2] 5647536: After lunch, visitors could examine the notes next to the window near the staircase. [a3] 2086144: The group met without a formal chair, since nobody had offered to lead the discussion. [a4] 5945423: The manager cancelled the appointment and put the newspapers back on their original shelf. [a5] 6858021: The group met without a formal chair, since nobody had offered to lead the discussion. [a6] 5850104 317842 8769187 8543288 4914192 3872488 3747594"
            },
            {
              "ref": "b",
              "text": "[b1] The register lists site-520277-03. [b2] It is open. [b3] The cabinet and the ledger are locked, and the noticeboard is covered. [b4] 9638324: Before the holidays, the committee asked residents to write one observation on a postcard. [b5] 9373224: The manager cancelled the appointment and put the newspapers back on their original shelf. [b6] 1856931: Once the shelves were empty, people brought the books down to the tram stop together. [b7] 8068254 3456875 2869572 812099 7874936 6769622 4370134 7274091 5938130 9413828"
            },
            {
              "ref": "c",
              "text": "[c1] The register lists site-520277-02. [c2] 195608: The night staff disagreed with the decision and asked the director to leave the gate open. [c3] 6628866: The night staff disagreed with the decision and asked the director to leave the gate open. [c4] 9675192: Older visitors wanted a bench beside the water so they could rest during the walk. [c5] 2883453: Before the holidays, the committee asked residents to write one observation on a postcard. [c6] 6314745 9138677 2118450 5394638 8647415 4012841"
            },
            {
              "ref": "d",
              "text": "[d1] The register lists site-520277-03. [d2] 4210440: The night staff disagreed with the decision and asked the director to leave the gate open. [d3] 1517928: The new assistant was patient with callers and always let them explain what had happened. [d4] 3247319: A month earlier, these changes would have seemed impossible to everyone in the room. [d5] 2932843: At first, the application arrived in a sealed envelope that someone left by the main door. [d6] 2750896 7692793 5335084 358134 6548097 7754340"
            },
            {
              "ref": "e",
              "text": "[e1] The register lists site-520277-04. [e2] 8136304: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. [e3] 5017877: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. [e4] 3002368: Before the holidays, the committee asked residents to write one observation on a postcard. [e5] 5519424: At first, the application arrived in a sealed envelope that someone left by the main door. [e6] 4633406 2243437 2513935 9433404 915393 6671164 941654"
            },
            {
              "ref": "f",
              "text": "[f1] The register lists site-520277-05. [f2] 9386831: Once the shelves were empty, people brought the books down to the tram stop together. [f3] 5891532: People agreed to keep detailed records and come back before the end of the month. [f4] 8271674: Several neighbours hoped to share the equipment, although the old timetable made that hard. [f5] 9465416: During the second visit, each child received a card with a picture of the garden. [f6] 4782633 9561540 4797319 6672983 7370067 7848062 9114713 3904499"
            },
            {
              "ref": "g",
              "text": "[g1] The register lists site-520277-06. [g2] 7239204: The manager cancelled the appointment and put the newspapers back on their original shelf. [g3] 4173583: One director worried that changing the entrance would make the building harder to find. [g4] 541826: When the rain stopped, the younger volunteers carried every box back inside. [g5] 8908450: Before the holidays, the committee asked residents to write one observation on a postcard. [g6] 5683418 9932553 2965455 399994 9613124 2549791 6253485 7697881 4282829 7471380 6556332 3175762 7165427"
            },
            {
              "ref": "h",
              "text": "[h1] The register lists site-520277-07. [h2] 9891010: The night staff disagreed with the decision and asked the director to leave the gate open. [h3] 9374876: One director worried that changing the entrance would make the building harder to find. [h4] 5770969: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. [h5] 6002596: Older visitors wanted a bench beside the water so they could rest during the walk. [h6] 4496880 5623788 5343801 4442489 9028832 7742818 1406726"
            },
            {
              "ref": "i",
              "text": "[i1] The register lists site-520277-08. [i2] 2685124: The manager cancelled the appointment and put the newspapers back on their original shelf. [i3] 2919745: One director worried that changing the entrance would make the building harder to find. [i4] 1024541: At first, the application arrived in a sealed envelope that someone left by the main door. [i5] 9301814: People agreed to keep detailed records and come back before the end of the month. [i6] 1761236 3061723 1422109 3277951 8107976 4970329 3254246 53435"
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
          "passage_version": "22ac474df1814b75eb45ffdc598c46d126d58dd51fb941fce365a823e8f2913f"
        }
      ],
      "questions": [
        {
          "id": "unit-bfd347d2d11120ff2b05e63fc7f6c07d",
          "slot": "q-a-1",
          "family": "SHORT_ANSWER",
          "prompt": "What site-520277 detail appears at number 1? Apply reading criterion 1. Apply reading criterion 2.",
          "competency": "R02",
          "passage": "passage-a",
          "difficulty": "A1",
          "max_words": 4,
          "contextual_scope": "opening"
        },
        {
          "id": "unit-56fd25d900ec5e80971ce682724855e7",
          "slot": "q-a-2",
          "family": "SHORT_ANSWER",
          "prompt": "What site-520277 detail appears at number 2?",
          "competency": "R02",
          "passage": "passage-a",
          "difficulty": "A1",
          "max_words": 4,
          "contextual_scope": "opening"
        },
        {
          "id": "unit-fe9f2bb060202d2fbeec24ebe6aa5790",
          "slot": "q-a-3",
          "family": "VOCABULARY_IN_CONTEXT",
          "prompt": "What site-520277 detail appears at number 3?",
          "competency": "R03",
          "passage": "passage-a",
          "difficulty": "A2",
          "options": [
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
            },
            {
              "ref": "c",
              "text": "Option c"
            }
          ],
          "contextual_scope": "contextual"
        },
        {
          "id": "unit-d9ba4b902071b053c5c42d581ad07446",
          "slot": "q-a-4",
          "family": "REFERENCE_IDENTIFICATION",
          "prompt": "In paragraph B, what does “It” refer to?",
          "competency": "R06",
          "passage": "passage-a",
          "difficulty": "A2",
          "options": [
            {
              "ref": "c",
              "text": "the ledger"
            },
            {
              "ref": "b",
              "text": "The cabinet"
            },
            {
              "ref": "a",
              "text": "The register"
            },
            {
              "ref": "d",
              "text": "the noticeboard"
            }
          ],
          "expression": {
            "paragraph": "b",
            "text": "It"
          },
          "contextual_scope": "target_and_antecedent"
        },
        {
          "id": "unit-ce213a17a3cea5564babc45c36cdd0db",
          "slot": "q-a-5",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-520277 detail appears at number 5? Apply reading criterion 2.",
          "competency": "R01",
          "passage": "passage-a",
          "difficulty": "B1",
          "options": [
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
            },
            {
              "ref": "c",
              "text": "Option c"
            }
          ],
          "contextual_scope": "whole_passage"
        },
        {
          "id": "unit-61ea0635590f925130c4b123f3d3826c",
          "slot": "q-a-6",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-520277 detail appears at number 6?",
          "competency": "R04",
          "passage": "passage-a",
          "difficulty": "B1",
          "group": "g-e",
          "contextual_scope": "contextual"
        },
        {
          "id": "unit-18e12f61352bdde73cdba91d883f47a3",
          "slot": "q-a-7",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-520277 detail appears at number 7?",
          "competency": "R08",
          "passage": "passage-a",
          "difficulty": "B2",
          "group": "g-e",
          "contextual_scope": "contextual"
        },
        {
          "id": "unit-bd14440dacfa404de299446f8c6e8517",
          "slot": "q-a-8",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-520277 detail appears at number 8?",
          "competency": "R05",
          "passage": "passage-a",
          "difficulty": "C2",
          "group": "g-e",
          "contextual_scope": "contextual"
        },
        {
          "id": "unit-60cf0a281837b895f714e3830ae7b977",
          "slot": "q-a-9",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-520277 detail appears at number 9?",
          "competency": "R07",
          "passage": "passage-a",
          "difficulty": "C1",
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
              "ref": "b",
              "text": "Option b"
            },
            {
              "ref": "d",
              "text": "Option d"
            }
          ],
          "contextual_scope": "whole_passage_search"
        },
        {
          "id": "unit-b084286e89d19d36338796386f05b75d",
          "slot": "q-a-10",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-520277 detail appears at number 10?",
          "competency": "R09",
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
              "ref": "c",
              "text": "Option c"
            },
            {
              "ref": "b",
              "text": "Option b"
            }
          ],
          "contextual_scope": "cross_paragraph"
        }
      ]
    }
  }
}
```

### 2026-12-28 19:56:07 +0330 · review · decoded-response

[Event 64](events/000064-20261228-195607+0330-review-decoded-response.json)

```
{
  "units": [
    {
      "family": "SHORT_ANSWER",
      "question": "q-a-1",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "site-520277-00",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-520277-00"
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
      "answer": "site-520277-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-520277-01"
          }
        ],
        "sentence_ids": []
      },
      "option_evaluations": []
    },
    {
      "family": "VOCABULARY_IN_CONTEXT",
      "question": "q-a-3",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "c",
            "text": "site-520277-02"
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
      "family": "REFERENCE_IDENTIFICATION",
      "question": "q-a-4",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "b",
            "text": "It"
          },
          {
            "paragraph": "b",
            "text": "The register"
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
      "question": "q-a-5",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "e",
            "text": "site-520277-04"
          },
          {
            "paragraph": "g",
            "text": "The register lists site-520277-06"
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
            "text": "site-520277-05"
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
      "family": "MATCHING_SENTENCE_ENDINGS",
      "question": "q-a-7",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-520277-06"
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
      "family": "MATCHING_SENTENCE_ENDINGS",
      "question": "q-a-8",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-520277-07"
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
            "text": "site-520277-08"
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
      "family": "MULTIPLE_CHOICE",
      "question": "q-a-10",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-520277-09"
          },
          {
            "paragraph": "c",
            "text": "The register lists site-520277-02"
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
            "paragraph": "a",
            "contribution": "Synthetic contribution from a."
          },
          {
            "paragraph": "c",
            "contribution": "Synthetic contribution from c."
          }
        ],
        "explanation": "Synthetic fixture combines the specified contributions."
      }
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

### 2026-12-28 19:56:07 +0330 · review · normalized-response

[Event 65](events/000065-20261228-195607+0330-review-normalized-response.json)

```
{
  "units": [
    {
      "family": "SHORT_ANSWER",
      "question": "q-a-1",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "site-520277-00",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-520277-00"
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
      "answer": "site-520277-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-520277-01"
          }
        ],
        "sentence_ids": []
      },
      "option_evaluations": []
    },
    {
      "family": "VOCABULARY_IN_CONTEXT",
      "question": "q-a-3",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "c",
            "text": "site-520277-02"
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
      "family": "REFERENCE_IDENTIFICATION",
      "question": "q-a-4",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "b",
            "text": "It"
          },
          {
            "paragraph": "b",
            "text": "The register"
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
      "question": "q-a-5",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "e",
            "text": "site-520277-04"
          },
          {
            "paragraph": "g",
            "text": "The register lists site-520277-06"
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
            "text": "site-520277-05"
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
      "family": "MATCHING_SENTENCE_ENDINGS",
      "question": "q-a-7",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-520277-06"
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
      "family": "MATCHING_SENTENCE_ENDINGS",
      "question": "q-a-8",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-520277-07"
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
            "text": "site-520277-08"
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
      "family": "MULTIPLE_CHOICE",
      "question": "q-a-10",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-520277-09"
          },
          {
            "paragraph": "c",
            "text": "The register lists site-520277-02"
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
            "paragraph": "a",
            "contribution": "Synthetic contribution from a."
          },
          {
            "paragraph": "c",
            "contribution": "Synthetic contribution from c."
          }
        ],
        "explanation": "Synthetic fixture combines the specified contributions."
      }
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

### 2026-12-28 19:56:07 +0330 · review · validated-response

[Event 66](events/000066-20261228-195607+0330-review-validated-response.json)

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
      "answer": "site-520277-00",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-520277-00"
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
      "answer": "site-520277-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-520277-01"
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
      "question": "q-a-3",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "c",
            "text": "site-520277-02"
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
      "question": "q-a-4",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "b",
            "text": "It"
          },
          {
            "paragraph": "b",
            "text": "The register"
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
      "question": "q-a-5",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "e",
            "text": "site-520277-04"
          },
          {
            "paragraph": "g",
            "text": "The register lists site-520277-06"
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
            "text": "site-520277-05"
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
      "family": "MATCHING_SENTENCE_ENDINGS",
      "question": "q-a-7",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-520277-06"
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
      "family": "MATCHING_SENTENCE_ENDINGS",
      "question": "q-a-8",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-520277-07"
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
      "question": "q-a-9",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "i",
            "text": "site-520277-08"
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
            "paragraph": "a",
            "contribution": "Synthetic contribution from a."
          },
          {
            "paragraph": "c",
            "contribution": "Synthetic contribution from c."
          }
        ],
        "explanation": "Synthetic fixture combines the specified contributions."
      },
      "family": "MULTIPLE_CHOICE",
      "question": "q-a-10",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-520277-09"
          },
          {
            "paragraph": "c",
            "text": "The register lists site-520277-02"
          }
        ],
        "sentence_ids": []
      }
    }
  ]
}
```

### 2026-12-28 19:56:07 +0330 · review · canonical-review

[Event 69](events/000069-20261228-195607+0330-review-canonical-review.json)

```
{
  "contract_id": "reading-module-review",
  "contract_version": "2.6.0",
  "units": [
    {
      "unit_id": "unit-bfd347d2d11120ff2b05e63fc7f6c07d",
      "answer": "site-520277-00",
      "evidence": {
        "anchors": [
          {
            "id": "span-a9418b98103e21995cff73fdcde34e4c",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-2e4eb6ef81ceea7d996efeacbdc60a3d",
            "start": 19,
            "end": 33,
            "text": "site-520277-00"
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
      "unit_id": "unit-56fd25d900ec5e80971ce682724855e7",
      "answer": "site-520277-01",
      "evidence": {
        "anchors": [
          {
            "id": "span-849936aecfc21e1be29aca2266c2463b",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-2e4eb6ef81ceea7d996efeacbdc60a3d",
            "start": 35,
            "end": 49,
            "text": "site-520277-01"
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
      "unit_id": "unit-fe9f2bb060202d2fbeec24ebe6aa5790",
      "answer": "option-de80b7ec559620efdaf1eedd691ea257",
      "evidence": {
        "anchors": [
          {
            "id": "span-54fb96956b3aea546593cddf97d83c56",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-9790e56d8a3f0a25d9e0372f2f795bba",
            "start": 19,
            "end": 33,
            "text": "site-520277-02"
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
          "option": "option-de80b7ec559620efdaf1eedd691ea257",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-6b14c922063fc42fcda792cc88327a19",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-f99af08f738b2f275f35641d2a9ffea9",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-30ad6ca54656ebcc2f8f777e731102ba",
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
      "unit_id": "unit-d9ba4b902071b053c5c42d581ad07446",
      "answer": "option-9d7bcfb44bc898d809b7ddfb54314ff1",
      "evidence": {
        "anchors": [
          {
            "id": "expression-bdfe58c47f970e863745e836f933d94e",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-1e1795d79af09a1223ae888659839794",
            "start": 35,
            "end": 37,
            "text": "It"
          },
          {
            "id": "option-9d7bcfb44bc898d809b7ddfb54314ff1",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-1e1795d79af09a1223ae888659839794",
            "start": 0,
            "end": 12,
            "text": "The register"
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
          "option": "option-9d7bcfb44bc898d809b7ddfb54314ff1",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-8c4df8ec43984d8463e16eb20e85bccd",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-2b78bd042a1d9b232f0e09f727593048",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-e603fc867d2b69a6ff6813177a63dd29",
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
      "unit_id": "unit-ce213a17a3cea5564babc45c36cdd0db",
      "answer": "option-9e7c24b31670ebf57eabad5d8d5b29ed",
      "evidence": {
        "anchors": [
          {
            "id": "span-8d3fb069155e249cdb0be341390ef413",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-a5c980e69b4b54cff5978dc69e9a9e0c",
            "start": 19,
            "end": 33,
            "text": "site-520277-04"
          },
          {
            "id": "span-3aab359d69b7927420d2e8cd2ae0988f",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-14bd65e558d3e7ffac7005d1ad652b0a",
            "start": 0,
            "end": 33,
            "text": "The register lists site-520277-06"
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
          "option": "option-9e7c24b31670ebf57eabad5d8d5b29ed",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-ac9c68a56299e2a1508740b62e65d320",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-af04ef06465a207496d9b2abf75e6fd6",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-a2900415352be7f59b067f77fca51b54",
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
      "unit_id": "unit-61ea0635590f925130c4b123f3d3826c",
      "answer": "option-1dfc67fb087ec60804c07fbb4bb8c2a5",
      "evidence": {
        "anchors": [
          {
            "id": "span-f2acd976c408ef193aa9ccbc651556d4",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-58c8329db7e0b79311b1f3a580c82f02",
            "start": 19,
            "end": 33,
            "text": "site-520277-05"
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
          "option": "option-19db8f5de82f62769b2067083c54fb58",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-1dfc67fb087ec60804c07fbb4bb8c2a5",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-256df9f7e35f865ab3ec1fdf7e5f2d9f",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-b59dc9b0b7b5750b1a0b12206cb5e68d",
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
      "unit_id": "unit-18e12f61352bdde73cdba91d883f47a3",
      "answer": "option-256df9f7e35f865ab3ec1fdf7e5f2d9f",
      "evidence": {
        "anchors": [
          {
            "id": "span-4e6d0fddacd6689496c0ee8bc1e4c013",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-14bd65e558d3e7ffac7005d1ad652b0a",
            "start": 19,
            "end": 33,
            "text": "site-520277-06"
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
          "option": "option-19db8f5de82f62769b2067083c54fb58",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-1dfc67fb087ec60804c07fbb4bb8c2a5",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-256df9f7e35f865ab3ec1fdf7e5f2d9f",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-b59dc9b0b7b5750b1a0b12206cb5e68d",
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
      "unit_id": "unit-bd14440dacfa404de299446f8c6e8517",
      "answer": "option-b59dc9b0b7b5750b1a0b12206cb5e68d",
      "evidence": {
        "anchors": [
          {
            "id": "span-ce2b94d4cb9b6c541c8ea566acabd056",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-94cb4464f64c6a358b3faf0f4eed85fd",
            "start": 19,
            "end": 33,
            "text": "site-520277-07"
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
          "option": "option-19db8f5de82f62769b2067083c54fb58",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-1dfc67fb087ec60804c07fbb4bb8c2a5",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-256df9f7e35f865ab3ec1fdf7e5f2d9f",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-b59dc9b0b7b5750b1a0b12206cb5e68d",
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
      "unit_id": "unit-60cf0a281837b895f714e3830ae7b977",
      "answer": "option-75c81ed64a2422c4646dea104dc8ad4b",
      "evidence": {
        "anchors": [
          {
            "id": "span-924b3990cf974a2acfdeb134dcf69a93",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-3976da98426ef6cab14c2858e8958cbd",
            "start": 19,
            "end": 33,
            "text": "site-520277-08"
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
          "option": "option-75c81ed64a2422c4646dea104dc8ad4b",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-df12ff7498eab50f4e71fc6674647b05",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-6f4f274e9951f67297233a934bbd58db",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-efe0fd5636447eef3b729974e34e54b2",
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
      "unit_id": "unit-b084286e89d19d36338796386f05b75d",
      "answer": "option-55be04691b8d147141dd547a3adeb226",
      "evidence": {
        "anchors": [
          {
            "id": "span-bb81040490955ebb0c3c6d5316dbbc8f",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-2e4eb6ef81ceea7d996efeacbdc60a3d",
            "start": 51,
            "end": 65,
            "text": "site-520277-09"
          },
          {
            "id": "span-a83a397c7939f689f00bc5e1a422bb68",
            "passage_id": "passage-78544e05ce534f871d7fb30326b4f386",
            "paragraph_id": "para-9790e56d8a3f0a25d9e0372f2f795bba",
            "start": 0,
            "end": 33,
            "text": "The register lists site-520277-02"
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
          "option": "option-55be04691b8d147141dd547a3adeb226",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-ba38f978d73f72bb58c0e650e8881263",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-a3f4c193262c3a473ba286d45d99d64f",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-2340998f6a2d22885e5e935c5589beeb",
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
            "paragraph": "para-2e4eb6ef81ceea7d996efeacbdc60a3d",
            "contribution": "Synthetic contribution from a."
          },
          {
            "paragraph": "para-9790e56d8a3f0a25d9e0372f2f795bba",
            "contribution": "Synthetic contribution from c."
          }
        ],
        "explanation": "Synthetic fixture combines the specified contributions."
      }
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
      "unit_id": "unit-bfd347d2d11120ff2b05e63fc7f6c07d",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-56fd25d900ec5e80971ce682724855e7",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-fe9f2bb060202d2fbeec24ebe6aa5790",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-d9ba4b902071b053c5c42d581ad07446",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-ce213a17a3cea5564babc45c36cdd0db",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-61ea0635590f925130c4b123f3d3826c",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-18e12f61352bdde73cdba91d883f47a3",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-bd14440dacfa404de299446f8c6e8517",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-60cf0a281837b895f714e3830ae7b977",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-b084286e89d19d36338796386f05b75d",
      "source": "reviewer_selected"
    }
  ]
}
```

### 2026-12-28 19:56:07 +0330 · review · question-dependencies

[Event 70](events/000070-20261228-195607+0330-review-question-dependencies.json)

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
        "q-a-10"
      ]
    },
    {
      "relationship": "shared_evidence",
      "slots": [
        "q-a-5",
        "q-a-7"
      ]
    }
  ]
}
```

## Rejection reasons

### 2026-12-28 19:56:06 +0330 · review · validation-rejected

[Event 32](events/000032-20261228-195606+0330-review-validation-rejected.json)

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
          "unit-bfd347d2d11120ff2b05e63fc7f6c07d"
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
        "question_prompt": "What site-520277 detail appears at number 1?",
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

### 2026-12-28 19:56:06 +0330 · review · validation-rejected

[Event 52](events/000052-20261228-195606+0330-review-validation-rejected.json)

```
{
  "defects": [
    {
      "stage": "review",
      "code": "review_leakage",
      "entity": "q-a-1",
      "path": [
        "questions",
        "q-a-1",
        "prompt"
      ],
      "observed": {
        "reason": "One prompt now supplies the answer to the other.",
        "affected_ids": [
          "unit-bfd347d2d11120ff2b05e63fc7f6c07d",
          "unit-ce213a17a3cea5564babc45c36cdd0db"
        ],
        "affected_slots": [
          "q-a-1",
          "q-a-5"
        ],
        "evidence_identifiers": [],
        "relationship": "answer_leakage"
      },
      "category": "educational",
      "severity": "major",
      "expected": "Use independent facts without revealing answers in other prompts.",
      "required_correction": "Use independent facts without revealing answers in other prompts.",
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
        "question_prompt": "What site-520277 detail appears at number 1? Apply reading criterion 1.",
        "paragraphs": [],
        "sentence_ids": [],
        "full_passage_in_packet": true
      },
      "recoverability": "refine_question"
    },
    {
      "stage": "review",
      "code": "review_leakage",
      "entity": "q-a-5",
      "path": [
        "questions",
        "q-a-5",
        "prompt"
      ],
      "observed": {
        "reason": "One prompt now supplies the answer to the other.",
        "affected_ids": [
          "unit-bfd347d2d11120ff2b05e63fc7f6c07d",
          "unit-ce213a17a3cea5564babc45c36cdd0db"
        ],
        "affected_slots": [
          "q-a-1",
          "q-a-5"
        ],
        "evidence_identifiers": [],
        "relationship": "answer_leakage"
      },
      "category": "educational",
      "severity": "major",
      "expected": "Use independent facts without revealing answers in other prompts.",
      "required_correction": "Use independent facts without revealing answers in other prompts.",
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
        "question_prompt": "What site-520277 detail appears at number 5?",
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

### 2026-12-28 19:56:06 +0330 · refine · before-refinement

[Event 36](events/000036-20261228-195606+0330-refine-before-refinement.json)

```
{
  "draft": {
    "passages": [
      {
        "slot": "passage-a",
        "title": "site-520277",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-520277-00, site-520277-01, site-520277-09. 5647536: After lunch, visitors could examine the notes next to the window near the staircase. 2086144: The group met without a formal chair, since nobody had offered to lead the discussion. 5945423: The manager cancelled the appointment and put the newspapers back on their original shelf. 6858021: The group met without a formal chair, since nobody had offered to lead the discussion. 5850104 317842 8769187 8543288 4914192 3872488 3747594"
          },
          {
            "ref": "b",
            "text": "The register lists site-520277-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 9638324: Before the holidays, the committee asked residents to write one observation on a postcard. 9373224: The manager cancelled the appointment and put the newspapers back on their original shelf. 1856931: Once the shelves were empty, people brought the books down to the tram stop together. 8068254 3456875 2869572 812099 7874936 6769622 4370134 7274091 5938130 9413828"
          },
          {
            "ref": "c",
            "text": "The register lists site-520277-02. 195608: The night staff disagreed with the decision and asked the director to leave the gate open. 6628866: The night staff disagreed with the decision and asked the director to leave the gate open. 9675192: Older visitors wanted a bench beside the water so they could rest during the walk. 2883453: Before the holidays, the committee asked residents to write one observation on a postcard. 6314745 9138677 2118450 5394638 8647415 4012841"
          },
          {
            "ref": "d",
            "text": "The register lists site-520277-03. 4210440: The night staff disagreed with the decision and asked the director to leave the gate open. 1517928: The new assistant was patient with callers and always let them explain what had happened. 3247319: A month earlier, these changes would have seemed impossible to everyone in the room. 2932843: At first, the application arrived in a sealed envelope that someone left by the main door. 2750896 7692793 5335084 358134 6548097 7754340"
          },
          {
            "ref": "e",
            "text": "The register lists site-520277-04. 8136304: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 5017877: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 3002368: Before the holidays, the committee asked residents to write one observation on a postcard. 5519424: At first, the application arrived in a sealed envelope that someone left by the main door. 4633406 2243437 2513935 9433404 915393 6671164 941654"
          },
          {
            "ref": "f",
            "text": "The register lists site-520277-05. 9386831: Once the shelves were empty, people brought the books down to the tram stop together. 5891532: People agreed to keep detailed records and come back before the end of the month. 8271674: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9465416: During the second visit, each child received a card with a picture of the garden. 4782633 9561540 4797319 6672983 7370067 7848062 9114713 3904499"
          },
          {
            "ref": "g",
            "text": "The register lists site-520277-06. 7239204: The manager cancelled the appointment and put the newspapers back on their original shelf. 4173583: One director worried that changing the entrance would make the building harder to find. 541826: When the rain stopped, the younger volunteers carried every box back inside. 8908450: Before the holidays, the committee asked residents to write one observation on a postcard. 5683418 9932553 2965455 399994 9613124 2549791 6253485 7697881 4282829 7471380 6556332 3175762 7165427"
          },
          {
            "ref": "h",
            "text": "The register lists site-520277-07. 9891010: The night staff disagreed with the decision and asked the director to leave the gate open. 9374876: One director worried that changing the entrance would make the building harder to find. 5770969: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 6002596: Older visitors wanted a bench beside the water so they could rest during the walk. 4496880 5623788 5343801 4442489 9028832 7742818 1406726"
          },
          {
            "ref": "i",
            "text": "The register lists site-520277-08. 2685124: The manager cancelled the appointment and put the newspapers back on their original shelf. 2919745: One director worried that changing the entrance would make the building harder to find. 1024541: At first, the application arrived in a sealed envelope that someone left by the main door. 9301814: People agreed to keep detailed records and come back before the end of the month. 1761236 3061723 1422109 3277951 8107976 4970329 3254246 53435"
          }
        ],
        "groups": [
          {
            "ref": "g-e",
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
          }
        ]
      }
    ],
    "questions": [
      {
        "slot": "q-a-1",
        "prompt": "What site-520277 detail appears at number 1?",
        "justification": "Fixture",
        "family": "SHORT_ANSWER",
        "answer": [
          "site-520277-00"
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
              "text": "site-520277-00"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-2",
        "prompt": "What site-520277 detail appears at number 2?",
        "justification": "Fixture",
        "family": "SHORT_ANSWER",
        "answer": [
          "site-520277-01"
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
              "text": "site-520277-01"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-3",
        "prompt": "What site-520277 detail appears at number 3?",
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
              "paragraph": "c",
              "text": "site-520277-02"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-4",
        "prompt": "What site-520277 detail appears at number 4?",
        "justification": "Fixture",
        "family": "REFERENCE_IDENTIFICATION",
        "options": [
          {
            "ref": "a",
            "text": "The register"
          },
          {
            "ref": "b",
            "text": "The cabinet"
          },
          {
            "ref": "c",
            "text": "the ledger"
          },
          {
            "ref": "d",
            "text": "the noticeboard"
          }
        ],
        "answer": "a",
        "expression": {
          "paragraph": "b",
          "text": "It"
        },
        "referent": {
          "paragraph": "b",
          "text": "The register"
        },
        "additional_anchors": []
      },
      {
        "slot": "q-a-5",
        "prompt": "What site-520277 detail appears at number 5?",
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
              "paragraph": "e",
              "text": "site-520277-04"
            },
            {
              "paragraph": "g",
              "text": "The register lists site-520277-06"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-6",
        "prompt": "What site-520277 detail appears at number 6?",
        "justification": "Fixture",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "group": "g-e",
        "answer": "b",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "f",
              "text": "site-520277-05"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-7",
        "prompt": "What site-520277 detail appears at number 7?",
        "justification": "Fixture",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "group": "g-e",
        "answer": "c",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "g",
              "text": "site-520277-06"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-8",
        "prompt": "What site-520277 detail appears at number 8?",
        "justification": "Fixture",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "group": "g-e",
        "answer": "d",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "h",
              "text": "site-520277-07"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-9",
        "prompt": "What site-520277 detail appears at number 9?",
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
              "text": "site-520277-08"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-10",
        "prompt": "What site-520277 detail appears at number 10?",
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
              "paragraph": "a",
              "text": "site-520277-09"
            },
            {
              "paragraph": "c",
              "text": "The register lists site-520277-02"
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
          "unit-bfd347d2d11120ff2b05e63fc7f6c07d"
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
        "question_prompt": "What site-520277 detail appears at number 1?",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-520277-00, site-520277-01, site-520277-09. 5647536: After lunch, visitors could examine the notes next to the window near the staircase. 2086144: The group met without a formal chair, since nobody had offered to lead the discussion. 5945423: The manager cancelled the appointment and put the newspapers back on their original shelf. 6858021: The group met without a formal chair, since nobody had offered to lead the discussion. 5850104 317842 8769187 8543288 4914192 3872488 3747594"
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
      "question_id": "unit-bfd347d2d11120ff2b05e63fc7f6c07d",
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
              "text": "site-520277-00"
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
  "frozen_passage_fingerprint": "0f935ccefe7f294863a96ed720b181b58d8f9710f191ed027294731184d50b39"
}
```

### 2026-12-28 19:56:06 +0330 · refine · operation-started

[Event 37](events/000037-20261228-195606+0330-refine-operation-started.json)

```
{
  "module_id": "0d4bcc5d-c4ea-48d1-a3bc-22990c72641f",
  "operation": "refine",
  "request": {
    "_candidate_id": "0d4bcc5d-c4ea-48d1-a3bc-22990c72641f",
    "slots": [
      {
        "slot": "passage-a",
        "band": "B2",
        "genre": "opinion_article",
        "topic": "public services",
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
            "unit-bfd347d2d11120ff2b05e63fc7f6c07d"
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
          "question_prompt": "What site-520277 detail appears at number 1?",
          "paragraphs": [
            {
              "ref": "a",
              "text": "The register lists site-520277-00, site-520277-01, site-520277-09. 5647536: After lunch, visitors could examine the notes next to the window near the staircase. 2086144: The group met without a formal chair, since nobody had offered to lead the discussion. 5945423: The manager cancelled the appointment and put the newspapers back on their original shelf. 6858021: The group met without a formal chair, since nobody had offered to lead the discussion. 5850104 317842 8769187 8543288 4914192 3872488 3747594"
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
        "question_id": "unit-bfd347d2d11120ff2b05e63fc7f6c07d",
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
                "text": "site-520277-00"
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
          "title": "site-520277",
          "paragraphs": [
            {
              "ref": "a",
              "text": "The register lists site-520277-00, site-520277-01, site-520277-09. 5647536: After lunch, visitors could examine the notes next to the window near the staircase. 2086144: The group met without a formal chair, since nobody had offered to lead the discussion. 5945423: The manager cancelled the appointment and put the newspapers back on their original shelf. 6858021: The group met without a formal chair, since nobody had offered to lead the discussion. 5850104 317842 8769187 8543288 4914192 3872488 3747594"
            },
            {
              "ref": "b",
              "text": "The register lists site-520277-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 9638324: Before the holidays, the committee asked residents to write one observation on a postcard. 9373224: The manager cancelled the appointment and put the newspapers back on their original shelf. 1856931: Once the shelves were empty, people brought the books down to the tram stop together. 8068254 3456875 2869572 812099 7874936 6769622 4370134 7274091 5938130 9413828"
            },
            {
              "ref": "c",
              "text": "The register lists site-520277-02. 195608: The night staff disagreed with the decision and asked the director to leave the gate open. 6628866: The night staff disagreed with the decision and asked the director to leave the gate open. 9675192: Older visitors wanted a bench beside the water so they could rest during the walk. 2883453: Before the holidays, the committee asked residents to write one observation on a postcard. 6314745 9138677 2118450 5394638 8647415 4012841"
            },
            {
              "ref": "d",
              "text": "The register lists site-520277-03. 4210440: The night staff disagreed with the decision and asked the director to leave the gate open. 1517928: The new assistant was patient with callers and always let them explain what had happened. 3247319: A month earlier, these changes would have seemed impossible to everyone in the room. 2932843: At first, the application arrived in a sealed envelope that someone left by the main door. 2750896 7692793 5335084 358134 6548097 7754340"
            },
            {
              "ref": "e",
              "text": "The register lists site-520277-04. 8136304: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 5017877: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 3002368: Before the holidays, the committee asked residents to write one observation on a postcard. 5519424: At first, the application arrived in a sealed envelope that someone left by the main door. 4633406 2243437 2513935 9433404 915393 6671164 941654"
            },
            {
              "ref": "f",
              "text": "The register lists site-520277-05. 9386831: Once the shelves were empty, people brought the books down to the tram stop together. 5891532: People agreed to keep detailed records and come back before the end of the month. 8271674: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9465416: During the second visit, each child received a card with a picture of the garden. 4782633 9561540 4797319 6672983 7370067 7848062 9114713 3904499"
            },
            {
              "ref": "g",
              "text": "The register lists site-520277-06. 7239204: The manager cancelled the appointment and put the newspapers back on their original shelf. 4173583: One director worried that changing the entrance would make the building harder to find. 541826: When the rain stopped, the younger volunteers carried every box back inside. 8908450: Before the holidays, the committee asked residents to write one observation on a postcard. 5683418 9932553 2965455 399994 9613124 2549791 6253485 7697881 4282829 7471380 6556332 3175762 7165427"
            },
            {
              "ref": "h",
              "text": "The register lists site-520277-07. 9891010: The night staff disagreed with the decision and asked the director to leave the gate open. 9374876: One director worried that changing the entrance would make the building harder to find. 5770969: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 6002596: Older visitors wanted a bench beside the water so they could rest during the walk. 4496880 5623788 5343801 4442489 9028832 7742818 1406726"
            },
            {
              "ref": "i",
              "text": "The register lists site-520277-08. 2685124: The manager cancelled the appointment and put the newspapers back on their original shelf. 2919745: One director worried that changing the entrance would make the building harder to find. 1024541: At first, the application arrived in a sealed envelope that someone left by the main door. 9301814: People agreed to keep detailed records and come back before the end of the month. 1761236 3061723 1422109 3277951 8107976 4970329 3254246 53435"
            }
          ],
          "groups": []
        }
      ],
      "questions": [
        {
          "slot": "q-a-1",
          "prompt": "What site-520277 detail appears at number 1?",
          "justification": "Fixture",
          "family": "SHORT_ANSWER",
          "answer": [
            "site-520277-00"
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
                "text": "site-520277-00"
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
        "text": "[a1] The register lists site-520277-00, site-520277-01, site-520277-09. [a2] 5647536: After lunch, visitors could examine the notes next to the window near the staircase. [a3] 2086144: The group met without a formal chair, since nobody had offered to lead the discussion. [a4] 5945423: The manager cancelled the appointment and put the newspapers back on their original shelf. [a5] 6858021: The group met without a formal chair, since nobody had offered to lead the discussion. [a6] 5850104 317842 8769187 8543288 4914192 3872488 3747594"
      },
      {
        "ref": "b",
        "text": "[b1] The register lists site-520277-03. [b2] It is open. [b3] The cabinet and the ledger are locked, and the noticeboard is covered. [b4] 9638324: Before the holidays, the committee asked residents to write one observation on a postcard. [b5] 9373224: The manager cancelled the appointment and put the newspapers back on their original shelf. [b6] 1856931: Once the shelves were empty, people brought the books down to the tram stop together. [b7] 8068254 3456875 2869572 812099 7874936 6769622 4370134 7274091 5938130 9413828"
      },
      {
        "ref": "c",
        "text": "[c1] The register lists site-520277-02. [c2] 195608: The night staff disagreed with the decision and asked the director to leave the gate open. [c3] 6628866: The night staff disagreed with the decision and asked the director to leave the gate open. [c4] 9675192: Older visitors wanted a bench beside the water so they could rest during the walk. [c5] 2883453: Before the holidays, the committee asked residents to write one observation on a postcard. [c6] 6314745 9138677 2118450 5394638 8647415 4012841"
      },
      {
        "ref": "d",
        "text": "[d1] The register lists site-520277-03. [d2] 4210440: The night staff disagreed with the decision and asked the director to leave the gate open. [d3] 1517928: The new assistant was patient with callers and always let them explain what had happened. [d4] 3247319: A month earlier, these changes would have seemed impossible to everyone in the room. [d5] 2932843: At first, the application arrived in a sealed envelope that someone left by the main door. [d6] 2750896 7692793 5335084 358134 6548097 7754340"
      },
      {
        "ref": "e",
        "text": "[e1] The register lists site-520277-04. [e2] 8136304: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. [e3] 5017877: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. [e4] 3002368: Before the holidays, the committee asked residents to write one observation on a postcard. [e5] 5519424: At first, the application arrived in a sealed envelope that someone left by the main door. [e6] 4633406 2243437 2513935 9433404 915393 6671164 941654"
      },
      {
        "ref": "f",
        "text": "[f1] The register lists site-520277-05. [f2] 9386831: Once the shelves were empty, people brought the books down to the tram stop together. [f3] 5891532: People agreed to keep detailed records and come back before the end of the month. [f4] 8271674: Several neighbours hoped to share the equipment, although the old timetable made that hard. [f5] 9465416: During the second visit, each child received a card with a picture of the garden. [f6] 4782633 9561540 4797319 6672983 7370067 7848062 9114713 3904499"
      },
      {
        "ref": "g",
        "text": "[g1] The register lists site-520277-06. [g2] 7239204: The manager cancelled the appointment and put the newspapers back on their original shelf. [g3] 4173583: One director worried that changing the entrance would make the building harder to find. [g4] 541826: When the rain stopped, the younger volunteers carried every box back inside. [g5] 8908450: Before the holidays, the committee asked residents to write one observation on a postcard. [g6] 5683418 9932553 2965455 399994 9613124 2549791 6253485 7697881 4282829 7471380 6556332 3175762 7165427"
      },
      {
        "ref": "h",
        "text": "[h1] The register lists site-520277-07. [h2] 9891010: The night staff disagreed with the decision and asked the director to leave the gate open. [h3] 9374876: One director worried that changing the entrance would make the building harder to find. [h4] 5770969: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. [h5] 6002596: Older visitors wanted a bench beside the water so they could rest during the walk. [h6] 4496880 5623788 5343801 4442489 9028832 7742818 1406726"
      },
      {
        "ref": "i",
        "text": "[i1] The register lists site-520277-08. [i2] 2685124: The manager cancelled the appointment and put the newspapers back on their original shelf. [i3] 2919745: One director worried that changing the entrance would make the building harder to find. [i4] 1024541: At first, the application arrived in a sealed envelope that someone left by the main door. [i5] 9301814: People agreed to keep detailed records and come back before the end of the month. [i6] 1761236 3061723 1422109 3277951 8107976 4970329 3254246 53435"
      }
    ],
    "passage_version": "22ac474df1814b75eb45ffdc598c46d126d58dd51fb941fce365a823e8f2913f",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 66,
        "text": "The register lists site-520277-00, site-520277-01, site-520277-09."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 67,
        "end": 160,
        "text": "5647536: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 161,
        "end": 256,
        "text": "2086144: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 257,
        "end": 356,
        "text": "5945423: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 357,
        "end": 452,
        "text": "6858021: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "a6",
        "paragraph": "a",
        "start": 453,
        "end": 507,
        "text": "5850104 317842 8769187 8543288 4914192 3872488 3747594"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 34,
        "text": "The register lists site-520277-03."
      },
      {
        "id": "b2",
        "paragraph": "b",
        "start": 35,
        "end": 46,
        "text": "It is open."
      },
      {
        "id": "b3",
        "paragraph": "b",
        "start": 47,
        "end": 117,
        "text": "The cabinet and the ledger are locked, and the noticeboard is covered."
      },
      {
        "id": "b4",
        "paragraph": "b",
        "start": 118,
        "end": 217,
        "text": "9638324: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 218,
        "end": 317,
        "text": "9373224: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 318,
        "end": 412,
        "text": "1856931: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 413,
        "end": 491,
        "text": "8068254 3456875 2869572 812099 7874936 6769622 4370134 7274091 5938130 9413828"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 34,
        "text": "The register lists site-520277-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 35,
        "end": 133,
        "text": "195608: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 134,
        "end": 233,
        "text": "6628866: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 234,
        "end": 325,
        "text": "9675192: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 326,
        "end": 425,
        "text": "2883453: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 426,
        "end": 473,
        "text": "6314745 9138677 2118450 5394638 8647415 4012841"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 34,
        "text": "The register lists site-520277-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 35,
        "end": 134,
        "text": "4210440: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 135,
        "end": 233,
        "text": "1517928: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 234,
        "end": 327,
        "text": "3247319: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 328,
        "end": 427,
        "text": "2932843: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "d6",
        "paragraph": "d",
        "start": 428,
        "end": 474,
        "text": "2750896 7692793 5335084 358134 6548097 7754340"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 34,
        "text": "The register lists site-520277-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 35,
        "end": 133,
        "text": "8136304: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 134,
        "end": 232,
        "text": "5017877: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 233,
        "end": 332,
        "text": "3002368: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 333,
        "end": 432,
        "text": "5519424: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "e6",
        "paragraph": "e",
        "start": 433,
        "end": 486,
        "text": "4633406 2243437 2513935 9433404 915393 6671164 941654"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 34,
        "text": "The register lists site-520277-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 35,
        "end": 129,
        "text": "9386831: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 130,
        "end": 220,
        "text": "5891532: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 221,
        "end": 321,
        "text": "8271674: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 322,
        "end": 412,
        "text": "9465416: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "f6",
        "paragraph": "f",
        "start": 413,
        "end": 476,
        "text": "4782633 9561540 4797319 6672983 7370067 7848062 9114713 3904499"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 34,
        "text": "The register lists site-520277-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 35,
        "end": 134,
        "text": "7239204: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 135,
        "end": 231,
        "text": "4173583: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 232,
        "end": 316,
        "text": "541826: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 317,
        "end": 416,
        "text": "8908450: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "start": 417,
        "end": 519,
        "text": "5683418 9932553 2965455 399994 9613124 2549791 6253485 7697881 4282829 7471380 6556332 3175762 7165427"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 34,
        "text": "The register lists site-520277-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 35,
        "end": 134,
        "text": "9891010: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 135,
        "end": 231,
        "text": "9374876: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 232,
        "end": 330,
        "text": "5770969: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 331,
        "end": 422,
        "text": "6002596: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "start": 423,
        "end": 478,
        "text": "4496880 5623788 5343801 4442489 9028832 7742818 1406726"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 34,
        "text": "The register lists site-520277-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 35,
        "end": 134,
        "text": "2685124: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 135,
        "end": 231,
        "text": "2919745: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 232,
        "end": 331,
        "text": "1024541: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 332,
        "end": 422,
        "text": "9301814: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "start": 423,
        "end": 484,
        "text": "1761236 3061723 1422109 3277951 8107976 4970329 3254246 53435"
      }
    ],
    "fixed_visible_text": [
      "What site-520277 detail appears at number 2?",
      "What site-520277 detail appears at number 3?",
      "What site-520277 detail appears at number 4?",
      "What site-520277 detail appears at number 5?",
      "What site-520277 detail appears at number 6?",
      "What site-520277 detail appears at number 7?",
      "What site-520277 detail appears at number 8?",
      "What site-520277 detail appears at number 9?",
      "What site-520277 detail appears at number 10?",
      "Option a",
      "Option b",
      "Option c",
      "Option d",
      "The register",
      "The cabinet",
      "the ledger",
      "the noticeboard",
      "Complete the task."
    ]
  }
}
```

### 2026-12-28 19:56:06 +0330 · refine · decoded-response

[Event 38](events/000038-20261228-195606+0330-refine-decoded-response.json)

```
{
  "questions": {
    "q-a-1": {
      "slot": "q-a-1",
      "prompt": "What site-520277 detail appears at number 1? Apply reading criterion 1.",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-520277-00"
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
            "text": "site-520277-00"
          }
        ],
        "sentence_ids": []
      }
    }
  }
}
```

### 2026-12-28 19:56:06 +0330 · refine · validated-response

[Event 39](events/000039-20261228-195606+0330-refine-validated-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "site-520277",
      "paragraphs": [
        {
          "ref": "a",
          "text": "The register lists site-520277-00, site-520277-01, site-520277-09. 5647536: After lunch, visitors could examine the notes next to the window near the staircase. 2086144: The group met without a formal chair, since nobody had offered to lead the discussion. 5945423: The manager cancelled the appointment and put the newspapers back on their original shelf. 6858021: The group met without a formal chair, since nobody had offered to lead the discussion. 5850104 317842 8769187 8543288 4914192 3872488 3747594"
        },
        {
          "ref": "b",
          "text": "The register lists site-520277-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 9638324: Before the holidays, the committee asked residents to write one observation on a postcard. 9373224: The manager cancelled the appointment and put the newspapers back on their original shelf. 1856931: Once the shelves were empty, people brought the books down to the tram stop together. 8068254 3456875 2869572 812099 7874936 6769622 4370134 7274091 5938130 9413828"
        },
        {
          "ref": "c",
          "text": "The register lists site-520277-02. 195608: The night staff disagreed with the decision and asked the director to leave the gate open. 6628866: The night staff disagreed with the decision and asked the director to leave the gate open. 9675192: Older visitors wanted a bench beside the water so they could rest during the walk. 2883453: Before the holidays, the committee asked residents to write one observation on a postcard. 6314745 9138677 2118450 5394638 8647415 4012841"
        },
        {
          "ref": "d",
          "text": "The register lists site-520277-03. 4210440: The night staff disagreed with the decision and asked the director to leave the gate open. 1517928: The new assistant was patient with callers and always let them explain what had happened. 3247319: A month earlier, these changes would have seemed impossible to everyone in the room. 2932843: At first, the application arrived in a sealed envelope that someone left by the main door. 2750896 7692793 5335084 358134 6548097 7754340"
        },
        {
          "ref": "e",
          "text": "The register lists site-520277-04. 8136304: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 5017877: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 3002368: Before the holidays, the committee asked residents to write one observation on a postcard. 5519424: At first, the application arrived in a sealed envelope that someone left by the main door. 4633406 2243437 2513935 9433404 915393 6671164 941654"
        },
        {
          "ref": "f",
          "text": "The register lists site-520277-05. 9386831: Once the shelves were empty, people brought the books down to the tram stop together. 5891532: People agreed to keep detailed records and come back before the end of the month. 8271674: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9465416: During the second visit, each child received a card with a picture of the garden. 4782633 9561540 4797319 6672983 7370067 7848062 9114713 3904499"
        },
        {
          "ref": "g",
          "text": "The register lists site-520277-06. 7239204: The manager cancelled the appointment and put the newspapers back on their original shelf. 4173583: One director worried that changing the entrance would make the building harder to find. 541826: When the rain stopped, the younger volunteers carried every box back inside. 8908450: Before the holidays, the committee asked residents to write one observation on a postcard. 5683418 9932553 2965455 399994 9613124 2549791 6253485 7697881 4282829 7471380 6556332 3175762 7165427"
        },
        {
          "ref": "h",
          "text": "The register lists site-520277-07. 9891010: The night staff disagreed with the decision and asked the director to leave the gate open. 9374876: One director worried that changing the entrance would make the building harder to find. 5770969: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 6002596: Older visitors wanted a bench beside the water so they could rest during the walk. 4496880 5623788 5343801 4442489 9028832 7742818 1406726"
        },
        {
          "ref": "i",
          "text": "The register lists site-520277-08. 2685124: The manager cancelled the appointment and put the newspapers back on their original shelf. 2919745: One director worried that changing the entrance would make the building harder to find. 1024541: At first, the application arrived in a sealed envelope that someone left by the main door. 9301814: People agreed to keep detailed records and come back before the end of the month. 1761236 3061723 1422109 3277951 8107976 4970329 3254246 53435"
        }
      ],
      "groups": [
        {
          "ref": "g-e",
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
        }
      ]
    }
  ],
  "questions": [
    {
      "slot": "q-a-1",
      "prompt": "What site-520277 detail appears at number 1? Apply reading criterion 1.",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-520277-00"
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
            "text": "site-520277-00"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-2",
      "prompt": "What site-520277 detail appears at number 2?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-520277-01"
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
            "text": "site-520277-01"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-3",
      "prompt": "What site-520277 detail appears at number 3?",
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
            "paragraph": "c",
            "text": "site-520277-02"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-4",
      "prompt": "What site-520277 detail appears at number 4?",
      "justification": "Fixture",
      "family": "REFERENCE_IDENTIFICATION",
      "options": [
        {
          "ref": "a",
          "text": "The register"
        },
        {
          "ref": "b",
          "text": "The cabinet"
        },
        {
          "ref": "c",
          "text": "the ledger"
        },
        {
          "ref": "d",
          "text": "the noticeboard"
        }
      ],
      "answer": "a",
      "expression": {
        "paragraph": "b",
        "text": "It"
      },
      "referent": {
        "paragraph": "b",
        "text": "The register"
      },
      "additional_anchors": []
    },
    {
      "slot": "q-a-5",
      "prompt": "What site-520277 detail appears at number 5?",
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
            "paragraph": "e",
            "text": "site-520277-04"
          },
          {
            "paragraph": "g",
            "text": "The register lists site-520277-06"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-6",
      "prompt": "What site-520277 detail appears at number 6?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-e",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "site-520277-05"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-7",
      "prompt": "What site-520277 detail appears at number 7?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-e",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-520277-06"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-8",
      "prompt": "What site-520277 detail appears at number 8?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-e",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-520277-07"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-9",
      "prompt": "What site-520277 detail appears at number 9?",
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
            "text": "site-520277-08"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-10",
      "prompt": "What site-520277 detail appears at number 10?",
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
            "paragraph": "a",
            "text": "site-520277-09"
          },
          {
            "paragraph": "c",
            "text": "The register lists site-520277-02"
          }
        ],
        "sentence_ids": []
      }
    }
  ],
  "rationale": "Offline fixture"
}
```

### 2026-12-28 19:56:06 +0330 · refine · refinement-validated

[Event 42](events/000042-20261228-195606+0330-refine-refinement-validated.json)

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
        "prompt": "What site-520277 detail appears at number 1?",
        "justification": "Fixture",
        "family": "SHORT_ANSWER",
        "answer": [
          "site-520277-00"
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
              "text": "site-520277-00"
            }
          ],
          "sentence_ids": []
        }
      },
      "after": {
        "slot": "q-a-1",
        "prompt": "What site-520277 detail appears at number 1? Apply reading criterion 1.",
        "justification": "Fixture",
        "family": "SHORT_ANSWER",
        "answer": [
          "site-520277-00"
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
              "text": "site-520277-00"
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
  "frozen_passage_fingerprint": "46d58228ca3c3fa6138112ae88ccf07cde72ab06da9f7908703b5928495a8e18",
  "requires_fresh_review": true
}
```

### 2026-12-28 19:56:06 +0330 · refine · fresh-review-decision

[Event 51](events/000051-20261228-195606+0330-refine-fresh-review-decision.json)

```
{
  "original_defects_resolved": true,
  "remaining_original_defects": [],
  "new_blocking_defects": [
    {
      "stage": "review",
      "code": "review_leakage",
      "entity": "q-a-1",
      "path": [
        "questions",
        "q-a-1",
        "prompt"
      ],
      "observed": {
        "reason": "One prompt now supplies the answer to the other.",
        "affected_ids": [
          "unit-bfd347d2d11120ff2b05e63fc7f6c07d",
          "unit-ce213a17a3cea5564babc45c36cdd0db"
        ],
        "affected_slots": [
          "q-a-1",
          "q-a-5"
        ],
        "evidence_identifiers": [],
        "relationship": "answer_leakage"
      },
      "category": "educational",
      "severity": "major",
      "expected": "Use independent facts without revealing answers in other prompts.",
      "required_correction": "Use independent facts without revealing answers in other prompts.",
      "immutable_fields": [
        "passage",
        "paragraph_ids",
        "sentence_ids",
        "group_banks",
        "question_ids",
        "allocation",
        "unaffected_slots"
      ],
      "available_identifiers": [],
      "passage_context": {
        "paragraphs": [],
        "sentence_ids": []
      },
      "recoverability": "refine_question"
    },
    {
      "stage": "review",
      "code": "review_leakage",
      "entity": "q-a-5",
      "path": [
        "questions",
        "q-a-5",
        "prompt"
      ],
      "observed": {
        "reason": "One prompt now supplies the answer to the other.",
        "affected_ids": [
          "unit-bfd347d2d11120ff2b05e63fc7f6c07d",
          "unit-ce213a17a3cea5564babc45c36cdd0db"
        ],
        "affected_slots": [
          "q-a-1",
          "q-a-5"
        ],
        "evidence_identifiers": [],
        "relationship": "answer_leakage"
      },
      "category": "educational",
      "severity": "major",
      "expected": "Use independent facts without revealing answers in other prompts.",
      "required_correction": "Use independent facts without revealing answers in other prompts.",
      "immutable_fields": [
        "passage",
        "paragraph_ids",
        "sentence_ids",
        "group_banks",
        "question_ids",
        "allocation",
        "unaffected_slots"
      ],
      "available_identifiers": [],
      "passage_context": {
        "paragraphs": [],
        "sentence_ids": []
      },
      "recoverability": "refine_question"
    }
  ]
}
```

### 2026-12-28 19:56:06 +0330 · refine · before-refinement

[Event 56](events/000056-20261228-195606+0330-refine-before-refinement.json)

```
{
  "draft": {
    "passages": [
      {
        "slot": "passage-a",
        "title": "site-520277",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-520277-00, site-520277-01, site-520277-09. 5647536: After lunch, visitors could examine the notes next to the window near the staircase. 2086144: The group met without a formal chair, since nobody had offered to lead the discussion. 5945423: The manager cancelled the appointment and put the newspapers back on their original shelf. 6858021: The group met without a formal chair, since nobody had offered to lead the discussion. 5850104 317842 8769187 8543288 4914192 3872488 3747594"
          },
          {
            "ref": "b",
            "text": "The register lists site-520277-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 9638324: Before the holidays, the committee asked residents to write one observation on a postcard. 9373224: The manager cancelled the appointment and put the newspapers back on their original shelf. 1856931: Once the shelves were empty, people brought the books down to the tram stop together. 8068254 3456875 2869572 812099 7874936 6769622 4370134 7274091 5938130 9413828"
          },
          {
            "ref": "c",
            "text": "The register lists site-520277-02. 195608: The night staff disagreed with the decision and asked the director to leave the gate open. 6628866: The night staff disagreed with the decision and asked the director to leave the gate open. 9675192: Older visitors wanted a bench beside the water so they could rest during the walk. 2883453: Before the holidays, the committee asked residents to write one observation on a postcard. 6314745 9138677 2118450 5394638 8647415 4012841"
          },
          {
            "ref": "d",
            "text": "The register lists site-520277-03. 4210440: The night staff disagreed with the decision and asked the director to leave the gate open. 1517928: The new assistant was patient with callers and always let them explain what had happened. 3247319: A month earlier, these changes would have seemed impossible to everyone in the room. 2932843: At first, the application arrived in a sealed envelope that someone left by the main door. 2750896 7692793 5335084 358134 6548097 7754340"
          },
          {
            "ref": "e",
            "text": "The register lists site-520277-04. 8136304: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 5017877: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 3002368: Before the holidays, the committee asked residents to write one observation on a postcard. 5519424: At first, the application arrived in a sealed envelope that someone left by the main door. 4633406 2243437 2513935 9433404 915393 6671164 941654"
          },
          {
            "ref": "f",
            "text": "The register lists site-520277-05. 9386831: Once the shelves were empty, people brought the books down to the tram stop together. 5891532: People agreed to keep detailed records and come back before the end of the month. 8271674: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9465416: During the second visit, each child received a card with a picture of the garden. 4782633 9561540 4797319 6672983 7370067 7848062 9114713 3904499"
          },
          {
            "ref": "g",
            "text": "The register lists site-520277-06. 7239204: The manager cancelled the appointment and put the newspapers back on their original shelf. 4173583: One director worried that changing the entrance would make the building harder to find. 541826: When the rain stopped, the younger volunteers carried every box back inside. 8908450: Before the holidays, the committee asked residents to write one observation on a postcard. 5683418 9932553 2965455 399994 9613124 2549791 6253485 7697881 4282829 7471380 6556332 3175762 7165427"
          },
          {
            "ref": "h",
            "text": "The register lists site-520277-07. 9891010: The night staff disagreed with the decision and asked the director to leave the gate open. 9374876: One director worried that changing the entrance would make the building harder to find. 5770969: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 6002596: Older visitors wanted a bench beside the water so they could rest during the walk. 4496880 5623788 5343801 4442489 9028832 7742818 1406726"
          },
          {
            "ref": "i",
            "text": "The register lists site-520277-08. 2685124: The manager cancelled the appointment and put the newspapers back on their original shelf. 2919745: One director worried that changing the entrance would make the building harder to find. 1024541: At first, the application arrived in a sealed envelope that someone left by the main door. 9301814: People agreed to keep detailed records and come back before the end of the month. 1761236 3061723 1422109 3277951 8107976 4970329 3254246 53435"
          }
        ],
        "groups": [
          {
            "ref": "g-e",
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
          }
        ]
      }
    ],
    "questions": [
      {
        "slot": "q-a-1",
        "prompt": "What site-520277 detail appears at number 1? Apply reading criterion 1.",
        "justification": "Fixture",
        "family": "SHORT_ANSWER",
        "answer": [
          "site-520277-00"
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
              "text": "site-520277-00"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-2",
        "prompt": "What site-520277 detail appears at number 2?",
        "justification": "Fixture",
        "family": "SHORT_ANSWER",
        "answer": [
          "site-520277-01"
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
              "text": "site-520277-01"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-3",
        "prompt": "What site-520277 detail appears at number 3?",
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
              "paragraph": "c",
              "text": "site-520277-02"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-4",
        "prompt": "What site-520277 detail appears at number 4?",
        "justification": "Fixture",
        "family": "REFERENCE_IDENTIFICATION",
        "options": [
          {
            "ref": "a",
            "text": "The register"
          },
          {
            "ref": "b",
            "text": "The cabinet"
          },
          {
            "ref": "c",
            "text": "the ledger"
          },
          {
            "ref": "d",
            "text": "the noticeboard"
          }
        ],
        "answer": "a",
        "expression": {
          "paragraph": "b",
          "text": "It"
        },
        "referent": {
          "paragraph": "b",
          "text": "The register"
        },
        "additional_anchors": []
      },
      {
        "slot": "q-a-5",
        "prompt": "What site-520277 detail appears at number 5?",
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
              "paragraph": "e",
              "text": "site-520277-04"
            },
            {
              "paragraph": "g",
              "text": "The register lists site-520277-06"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-6",
        "prompt": "What site-520277 detail appears at number 6?",
        "justification": "Fixture",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "group": "g-e",
        "answer": "b",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "f",
              "text": "site-520277-05"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-7",
        "prompt": "What site-520277 detail appears at number 7?",
        "justification": "Fixture",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "group": "g-e",
        "answer": "c",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "g",
              "text": "site-520277-06"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-8",
        "prompt": "What site-520277 detail appears at number 8?",
        "justification": "Fixture",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "group": "g-e",
        "answer": "d",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "h",
              "text": "site-520277-07"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-9",
        "prompt": "What site-520277 detail appears at number 9?",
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
              "text": "site-520277-08"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-10",
        "prompt": "What site-520277 detail appears at number 10?",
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
              "paragraph": "a",
              "text": "site-520277-09"
            },
            {
              "paragraph": "c",
              "text": "The register lists site-520277-02"
            }
          ],
          "sentence_ids": []
        }
      }
    ],
    "rationale": "Offline fixture"
  },
  "scope": [
    "q-a-1",
    "q-a-5"
  ],
  "defects": [
    {
      "stage": "review",
      "code": "review_leakage",
      "entity": "q-a-1",
      "path": [
        "questions",
        "q-a-1",
        "prompt"
      ],
      "observed": {
        "reason": "One prompt now supplies the answer to the other.",
        "affected_ids": [
          "unit-bfd347d2d11120ff2b05e63fc7f6c07d",
          "unit-ce213a17a3cea5564babc45c36cdd0db"
        ],
        "affected_slots": [
          "q-a-1",
          "q-a-5"
        ],
        "evidence_identifiers": [],
        "relationship": "answer_leakage"
      },
      "category": "educational",
      "severity": "major",
      "expected": "Use independent facts without revealing answers in other prompts.",
      "required_correction": "Use independent facts without revealing answers in other prompts.",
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
        "question_prompt": "What site-520277 detail appears at number 1? Apply reading criterion 1.",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-520277-00, site-520277-01, site-520277-09. 5647536: After lunch, visitors could examine the notes next to the window near the staircase. 2086144: The group met without a formal chair, since nobody had offered to lead the discussion. 5945423: The manager cancelled the appointment and put the newspapers back on their original shelf. 6858021: The group met without a formal chair, since nobody had offered to lead the discussion. 5850104 317842 8769187 8543288 4914192 3872488 3747594"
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
      "question_id": "unit-bfd347d2d11120ff2b05e63fc7f6c07d",
      "slot_id": "q-a-1",
      "family": "SHORT_ANSWER",
      "competency": "R02",
      "difficulty": "A1",
      "defective_field": [
        "prompt"
      ],
      "reviewer_explanation": "One prompt now supplies the answer to the other.",
      "supporting_evidence": {
        "author": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "a",
              "text": "site-520277-00"
            }
          ],
          "sentence_ids": []
        },
        "independent": []
      },
      "repair_action": "resolve_question_dependency",
      "editable_fields": null,
      "repair_scope": [
        "q-a-1",
        "q-a-5"
      ]
    },
    {
      "stage": "review",
      "code": "review_leakage",
      "entity": "q-a-5",
      "path": [
        "questions",
        "q-a-5",
        "prompt"
      ],
      "observed": {
        "reason": "One prompt now supplies the answer to the other.",
        "affected_ids": [
          "unit-bfd347d2d11120ff2b05e63fc7f6c07d",
          "unit-ce213a17a3cea5564babc45c36cdd0db"
        ],
        "affected_slots": [
          "q-a-1",
          "q-a-5"
        ],
        "evidence_identifiers": [],
        "relationship": "answer_leakage"
      },
      "category": "educational",
      "severity": "major",
      "expected": "Use independent facts without revealing answers in other prompts.",
      "required_correction": "Use independent facts without revealing answers in other prompts.",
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
        "question_prompt": "What site-520277 detail appears at number 5?",
        "paragraphs": [
          {
            "ref": "e",
            "text": "The register lists site-520277-04. 8136304: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 5017877: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 3002368: Before the holidays, the committee asked residents to write one observation on a postcard. 5519424: At first, the application arrived in a sealed envelope that someone left by the main door. 4633406 2243437 2513935 9433404 915393 6671164 941654"
          },
          {
            "ref": "g",
            "text": "The register lists site-520277-06. 7239204: The manager cancelled the appointment and put the newspapers back on their original shelf. 4173583: One director worried that changing the entrance would make the building harder to find. 541826: When the rain stopped, the younger volunteers carried every box back inside. 8908450: Before the holidays, the committee asked residents to write one observation on a postcard. 5683418 9932553 2965455 399994 9613124 2549791 6253485 7697881 4282829 7471380 6556332 3175762 7165427"
          }
        ],
        "sentence_ids": [
          "e1",
          "e2",
          "e3",
          "e4",
          "e5",
          "e6",
          "g1",
          "g2",
          "g3",
          "g4",
          "g5",
          "g6"
        ],
        "full_passage_in_packet": true
      },
      "recoverability": "refine_question",
      "question_id": "unit-ce213a17a3cea5564babc45c36cdd0db",
      "slot_id": "q-a-5",
      "family": "MULTIPLE_CHOICE",
      "competency": "R01",
      "difficulty": "B1",
      "defective_field": [
        "prompt"
      ],
      "reviewer_explanation": "One prompt now supplies the answer to the other.",
      "supporting_evidence": {
        "author": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "e",
              "text": "site-520277-04"
            },
            {
              "paragraph": "g",
              "text": "The register lists site-520277-06"
            }
          ],
          "sentence_ids": []
        },
        "independent": []
      },
      "repair_action": "resolve_question_dependency",
      "editable_fields": null,
      "repair_scope": [
        "q-a-1",
        "q-a-5"
      ]
    }
  ],
  "frozen_passage_fingerprint": "0f935ccefe7f294863a96ed720b181b58d8f9710f191ed027294731184d50b39"
}
```

### 2026-12-28 19:56:06 +0330 · refine · operation-started

[Event 57](events/000057-20261228-195606+0330-refine-operation-started.json)

```
{
  "module_id": "43197173-05f0-450f-803e-242d4a53e786",
  "operation": "refine",
  "request": {
    "_candidate_id": "43197173-05f0-450f-803e-242d4a53e786",
    "slots": [
      {
        "slot": "passage-a",
        "band": "B2",
        "genre": "opinion_article",
        "topic": "public services",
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
            "slot": "q-a-5",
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
        "code": "review_leakage",
        "entity": "q-a-1",
        "path": [
          "questions",
          "q-a-1",
          "prompt"
        ],
        "observed": {
          "reason": "One prompt now supplies the answer to the other.",
          "affected_ids": [
            "unit-bfd347d2d11120ff2b05e63fc7f6c07d",
            "unit-ce213a17a3cea5564babc45c36cdd0db"
          ],
          "affected_slots": [
            "q-a-1",
            "q-a-5"
          ],
          "evidence_identifiers": [],
          "relationship": "answer_leakage"
        },
        "category": "educational",
        "severity": "major",
        "expected": "Use independent facts without revealing answers in other prompts.",
        "required_correction": "Use independent facts without revealing answers in other prompts.",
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
          "question_prompt": "What site-520277 detail appears at number 1? Apply reading criterion 1.",
          "paragraphs": [
            {
              "ref": "a",
              "text": "The register lists site-520277-00, site-520277-01, site-520277-09. 5647536: After lunch, visitors could examine the notes next to the window near the staircase. 2086144: The group met without a formal chair, since nobody had offered to lead the discussion. 5945423: The manager cancelled the appointment and put the newspapers back on their original shelf. 6858021: The group met without a formal chair, since nobody had offered to lead the discussion. 5850104 317842 8769187 8543288 4914192 3872488 3747594"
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
        "question_id": "unit-bfd347d2d11120ff2b05e63fc7f6c07d",
        "slot_id": "q-a-1",
        "family": "SHORT_ANSWER",
        "competency": "R02",
        "difficulty": "A1",
        "defective_field": [
          "prompt"
        ],
        "reviewer_explanation": "One prompt now supplies the answer to the other.",
        "supporting_evidence": {
          "author": {
            "kind": "text",
            "anchors": [
              {
                "paragraph": "a",
                "text": "site-520277-00"
              }
            ],
            "sentence_ids": []
          },
          "independent": []
        },
        "repair_action": "resolve_question_dependency",
        "editable_fields": null,
        "repair_scope": [
          "q-a-1",
          "q-a-5"
        ]
      },
      {
        "stage": "review",
        "code": "review_leakage",
        "entity": "q-a-5",
        "path": [
          "questions",
          "q-a-5",
          "prompt"
        ],
        "observed": {
          "reason": "One prompt now supplies the answer to the other.",
          "affected_ids": [
            "unit-bfd347d2d11120ff2b05e63fc7f6c07d",
            "unit-ce213a17a3cea5564babc45c36cdd0db"
          ],
          "affected_slots": [
            "q-a-1",
            "q-a-5"
          ],
          "evidence_identifiers": [],
          "relationship": "answer_leakage"
        },
        "category": "educational",
        "severity": "major",
        "expected": "Use independent facts without revealing answers in other prompts.",
        "required_correction": "Use independent facts without revealing answers in other prompts.",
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
          "question_prompt": "What site-520277 detail appears at number 5?",
          "paragraphs": [
            {
              "ref": "e",
              "text": "The register lists site-520277-04. 8136304: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 5017877: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 3002368: Before the holidays, the committee asked residents to write one observation on a postcard. 5519424: At first, the application arrived in a sealed envelope that someone left by the main door. 4633406 2243437 2513935 9433404 915393 6671164 941654"
            },
            {
              "ref": "g",
              "text": "The register lists site-520277-06. 7239204: The manager cancelled the appointment and put the newspapers back on their original shelf. 4173583: One director worried that changing the entrance would make the building harder to find. 541826: When the rain stopped, the younger volunteers carried every box back inside. 8908450: Before the holidays, the committee asked residents to write one observation on a postcard. 5683418 9932553 2965455 399994 9613124 2549791 6253485 7697881 4282829 7471380 6556332 3175762 7165427"
            }
          ],
          "sentence_ids": [
            "e1",
            "e2",
            "e3",
            "e4",
            "e5",
            "e6",
            "g1",
            "g2",
            "g3",
            "g4",
            "g5",
            "g6"
          ],
          "full_passage_in_packet": true
        },
        "recoverability": "refine_question",
        "question_id": "unit-ce213a17a3cea5564babc45c36cdd0db",
        "slot_id": "q-a-5",
        "family": "MULTIPLE_CHOICE",
        "competency": "R01",
        "difficulty": "B1",
        "defective_field": [
          "prompt"
        ],
        "reviewer_explanation": "One prompt now supplies the answer to the other.",
        "supporting_evidence": {
          "author": {
            "kind": "text",
            "anchors": [
              {
                "paragraph": "e",
                "text": "site-520277-04"
              },
              {
                "paragraph": "g",
                "text": "The register lists site-520277-06"
              }
            ],
            "sentence_ids": []
          },
          "independent": []
        },
        "repair_action": "resolve_question_dependency",
        "editable_fields": null,
        "repair_scope": [
          "q-a-1",
          "q-a-5"
        ]
      }
    ],
    "previous_draft": {
      "passages": [
        {
          "slot": "passage-a",
          "title": "site-520277",
          "paragraphs": [
            {
              "ref": "a",
              "text": "The register lists site-520277-00, site-520277-01, site-520277-09. 5647536: After lunch, visitors could examine the notes next to the window near the staircase. 2086144: The group met without a formal chair, since nobody had offered to lead the discussion. 5945423: The manager cancelled the appointment and put the newspapers back on their original shelf. 6858021: The group met without a formal chair, since nobody had offered to lead the discussion. 5850104 317842 8769187 8543288 4914192 3872488 3747594"
            },
            {
              "ref": "b",
              "text": "The register lists site-520277-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 9638324: Before the holidays, the committee asked residents to write one observation on a postcard. 9373224: The manager cancelled the appointment and put the newspapers back on their original shelf. 1856931: Once the shelves were empty, people brought the books down to the tram stop together. 8068254 3456875 2869572 812099 7874936 6769622 4370134 7274091 5938130 9413828"
            },
            {
              "ref": "c",
              "text": "The register lists site-520277-02. 195608: The night staff disagreed with the decision and asked the director to leave the gate open. 6628866: The night staff disagreed with the decision and asked the director to leave the gate open. 9675192: Older visitors wanted a bench beside the water so they could rest during the walk. 2883453: Before the holidays, the committee asked residents to write one observation on a postcard. 6314745 9138677 2118450 5394638 8647415 4012841"
            },
            {
              "ref": "d",
              "text": "The register lists site-520277-03. 4210440: The night staff disagreed with the decision and asked the director to leave the gate open. 1517928: The new assistant was patient with callers and always let them explain what had happened. 3247319: A month earlier, these changes would have seemed impossible to everyone in the room. 2932843: At first, the application arrived in a sealed envelope that someone left by the main door. 2750896 7692793 5335084 358134 6548097 7754340"
            },
            {
              "ref": "e",
              "text": "The register lists site-520277-04. 8136304: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 5017877: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 3002368: Before the holidays, the committee asked residents to write one observation on a postcard. 5519424: At first, the application arrived in a sealed envelope that someone left by the main door. 4633406 2243437 2513935 9433404 915393 6671164 941654"
            },
            {
              "ref": "f",
              "text": "The register lists site-520277-05. 9386831: Once the shelves were empty, people brought the books down to the tram stop together. 5891532: People agreed to keep detailed records and come back before the end of the month. 8271674: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9465416: During the second visit, each child received a card with a picture of the garden. 4782633 9561540 4797319 6672983 7370067 7848062 9114713 3904499"
            },
            {
              "ref": "g",
              "text": "The register lists site-520277-06. 7239204: The manager cancelled the appointment and put the newspapers back on their original shelf. 4173583: One director worried that changing the entrance would make the building harder to find. 541826: When the rain stopped, the younger volunteers carried every box back inside. 8908450: Before the holidays, the committee asked residents to write one observation on a postcard. 5683418 9932553 2965455 399994 9613124 2549791 6253485 7697881 4282829 7471380 6556332 3175762 7165427"
            },
            {
              "ref": "h",
              "text": "The register lists site-520277-07. 9891010: The night staff disagreed with the decision and asked the director to leave the gate open. 9374876: One director worried that changing the entrance would make the building harder to find. 5770969: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 6002596: Older visitors wanted a bench beside the water so they could rest during the walk. 4496880 5623788 5343801 4442489 9028832 7742818 1406726"
            },
            {
              "ref": "i",
              "text": "The register lists site-520277-08. 2685124: The manager cancelled the appointment and put the newspapers back on their original shelf. 2919745: One director worried that changing the entrance would make the building harder to find. 1024541: At first, the application arrived in a sealed envelope that someone left by the main door. 9301814: People agreed to keep detailed records and come back before the end of the month. 1761236 3061723 1422109 3277951 8107976 4970329 3254246 53435"
            }
          ],
          "groups": []
        }
      ],
      "questions": [
        {
          "slot": "q-a-1",
          "prompt": "What site-520277 detail appears at number 1? Apply reading criterion 1.",
          "justification": "Fixture",
          "family": "SHORT_ANSWER",
          "answer": [
            "site-520277-00"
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
                "text": "site-520277-00"
              }
            ],
            "sentence_ids": []
          }
        },
        {
          "slot": "q-a-5",
          "prompt": "What site-520277 detail appears at number 5?",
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
                "paragraph": "e",
                "text": "site-520277-04"
              },
              {
                "paragraph": "g",
                "text": "The register lists site-520277-06"
              }
            ],
            "sentence_ids": []
          }
        }
      ]
    },
    "repair_scope": [
      "q-a-1",
      "q-a-5"
    ],
    "question_dependencies": [
      {
        "relationship": "answer_leakage",
        "slots": [
          "q-a-1",
          "q-a-5"
        ]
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
        "slot": "q-a-5",
        "feasible": true,
        "evidence_sentence_ids": [
          "e1",
          "g1"
        ],
        "rationale": "Synthetic fixture has evidence for the assigned operation.",
        "repair": null
      }
    ],
    "approved_references": [],
    "sentences": [
      {
        "ref": "a",
        "text": "[a1] The register lists site-520277-00, site-520277-01, site-520277-09. [a2] 5647536: After lunch, visitors could examine the notes next to the window near the staircase. [a3] 2086144: The group met without a formal chair, since nobody had offered to lead the discussion. [a4] 5945423: The manager cancelled the appointment and put the newspapers back on their original shelf. [a5] 6858021: The group met without a formal chair, since nobody had offered to lead the discussion. [a6] 5850104 317842 8769187 8543288 4914192 3872488 3747594"
      },
      {
        "ref": "b",
        "text": "[b1] The register lists site-520277-03. [b2] It is open. [b3] The cabinet and the ledger are locked, and the noticeboard is covered. [b4] 9638324: Before the holidays, the committee asked residents to write one observation on a postcard. [b5] 9373224: The manager cancelled the appointment and put the newspapers back on their original shelf. [b6] 1856931: Once the shelves were empty, people brought the books down to the tram stop together. [b7] 8068254 3456875 2869572 812099 7874936 6769622 4370134 7274091 5938130 9413828"
      },
      {
        "ref": "c",
        "text": "[c1] The register lists site-520277-02. [c2] 195608: The night staff disagreed with the decision and asked the director to leave the gate open. [c3] 6628866: The night staff disagreed with the decision and asked the director to leave the gate open. [c4] 9675192: Older visitors wanted a bench beside the water so they could rest during the walk. [c5] 2883453: Before the holidays, the committee asked residents to write one observation on a postcard. [c6] 6314745 9138677 2118450 5394638 8647415 4012841"
      },
      {
        "ref": "d",
        "text": "[d1] The register lists site-520277-03. [d2] 4210440: The night staff disagreed with the decision and asked the director to leave the gate open. [d3] 1517928: The new assistant was patient with callers and always let them explain what had happened. [d4] 3247319: A month earlier, these changes would have seemed impossible to everyone in the room. [d5] 2932843: At first, the application arrived in a sealed envelope that someone left by the main door. [d6] 2750896 7692793 5335084 358134 6548097 7754340"
      },
      {
        "ref": "e",
        "text": "[e1] The register lists site-520277-04. [e2] 8136304: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. [e3] 5017877: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. [e4] 3002368: Before the holidays, the committee asked residents to write one observation on a postcard. [e5] 5519424: At first, the application arrived in a sealed envelope that someone left by the main door. [e6] 4633406 2243437 2513935 9433404 915393 6671164 941654"
      },
      {
        "ref": "f",
        "text": "[f1] The register lists site-520277-05. [f2] 9386831: Once the shelves were empty, people brought the books down to the tram stop together. [f3] 5891532: People agreed to keep detailed records and come back before the end of the month. [f4] 8271674: Several neighbours hoped to share the equipment, although the old timetable made that hard. [f5] 9465416: During the second visit, each child received a card with a picture of the garden. [f6] 4782633 9561540 4797319 6672983 7370067 7848062 9114713 3904499"
      },
      {
        "ref": "g",
        "text": "[g1] The register lists site-520277-06. [g2] 7239204: The manager cancelled the appointment and put the newspapers back on their original shelf. [g3] 4173583: One director worried that changing the entrance would make the building harder to find. [g4] 541826: When the rain stopped, the younger volunteers carried every box back inside. [g5] 8908450: Before the holidays, the committee asked residents to write one observation on a postcard. [g6] 5683418 9932553 2965455 399994 9613124 2549791 6253485 7697881 4282829 7471380 6556332 3175762 7165427"
      },
      {
        "ref": "h",
        "text": "[h1] The register lists site-520277-07. [h2] 9891010: The night staff disagreed with the decision and asked the director to leave the gate open. [h3] 9374876: One director worried that changing the entrance would make the building harder to find. [h4] 5770969: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. [h5] 6002596: Older visitors wanted a bench beside the water so they could rest during the walk. [h6] 4496880 5623788 5343801 4442489 9028832 7742818 1406726"
      },
      {
        "ref": "i",
        "text": "[i1] The register lists site-520277-08. [i2] 2685124: The manager cancelled the appointment and put the newspapers back on their original shelf. [i3] 2919745: One director worried that changing the entrance would make the building harder to find. [i4] 1024541: At first, the application arrived in a sealed envelope that someone left by the main door. [i5] 9301814: People agreed to keep detailed records and come back before the end of the month. [i6] 1761236 3061723 1422109 3277951 8107976 4970329 3254246 53435"
      }
    ],
    "passage_version": "22ac474df1814b75eb45ffdc598c46d126d58dd51fb941fce365a823e8f2913f",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 66,
        "text": "The register lists site-520277-00, site-520277-01, site-520277-09."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 67,
        "end": 160,
        "text": "5647536: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 161,
        "end": 256,
        "text": "2086144: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 257,
        "end": 356,
        "text": "5945423: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 357,
        "end": 452,
        "text": "6858021: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "a6",
        "paragraph": "a",
        "start": 453,
        "end": 507,
        "text": "5850104 317842 8769187 8543288 4914192 3872488 3747594"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 34,
        "text": "The register lists site-520277-03."
      },
      {
        "id": "b2",
        "paragraph": "b",
        "start": 35,
        "end": 46,
        "text": "It is open."
      },
      {
        "id": "b3",
        "paragraph": "b",
        "start": 47,
        "end": 117,
        "text": "The cabinet and the ledger are locked, and the noticeboard is covered."
      },
      {
        "id": "b4",
        "paragraph": "b",
        "start": 118,
        "end": 217,
        "text": "9638324: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 218,
        "end": 317,
        "text": "9373224: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 318,
        "end": 412,
        "text": "1856931: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 413,
        "end": 491,
        "text": "8068254 3456875 2869572 812099 7874936 6769622 4370134 7274091 5938130 9413828"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 34,
        "text": "The register lists site-520277-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 35,
        "end": 133,
        "text": "195608: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 134,
        "end": 233,
        "text": "6628866: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 234,
        "end": 325,
        "text": "9675192: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 326,
        "end": 425,
        "text": "2883453: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 426,
        "end": 473,
        "text": "6314745 9138677 2118450 5394638 8647415 4012841"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 34,
        "text": "The register lists site-520277-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 35,
        "end": 134,
        "text": "4210440: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 135,
        "end": 233,
        "text": "1517928: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 234,
        "end": 327,
        "text": "3247319: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 328,
        "end": 427,
        "text": "2932843: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "d6",
        "paragraph": "d",
        "start": 428,
        "end": 474,
        "text": "2750896 7692793 5335084 358134 6548097 7754340"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 34,
        "text": "The register lists site-520277-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 35,
        "end": 133,
        "text": "8136304: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 134,
        "end": 232,
        "text": "5017877: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 233,
        "end": 332,
        "text": "3002368: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 333,
        "end": 432,
        "text": "5519424: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "e6",
        "paragraph": "e",
        "start": 433,
        "end": 486,
        "text": "4633406 2243437 2513935 9433404 915393 6671164 941654"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 34,
        "text": "The register lists site-520277-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 35,
        "end": 129,
        "text": "9386831: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 130,
        "end": 220,
        "text": "5891532: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 221,
        "end": 321,
        "text": "8271674: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 322,
        "end": 412,
        "text": "9465416: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "f6",
        "paragraph": "f",
        "start": 413,
        "end": 476,
        "text": "4782633 9561540 4797319 6672983 7370067 7848062 9114713 3904499"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 34,
        "text": "The register lists site-520277-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 35,
        "end": 134,
        "text": "7239204: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 135,
        "end": 231,
        "text": "4173583: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 232,
        "end": 316,
        "text": "541826: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 317,
        "end": 416,
        "text": "8908450: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "start": 417,
        "end": 519,
        "text": "5683418 9932553 2965455 399994 9613124 2549791 6253485 7697881 4282829 7471380 6556332 3175762 7165427"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 34,
        "text": "The register lists site-520277-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 35,
        "end": 134,
        "text": "9891010: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 135,
        "end": 231,
        "text": "9374876: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 232,
        "end": 330,
        "text": "5770969: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 331,
        "end": 422,
        "text": "6002596: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "start": 423,
        "end": 478,
        "text": "4496880 5623788 5343801 4442489 9028832 7742818 1406726"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 34,
        "text": "The register lists site-520277-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 35,
        "end": 134,
        "text": "2685124: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 135,
        "end": 231,
        "text": "2919745: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 232,
        "end": 331,
        "text": "1024541: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 332,
        "end": 422,
        "text": "9301814: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "start": 423,
        "end": 484,
        "text": "1761236 3061723 1422109 3277951 8107976 4970329 3254246 53435"
      }
    ],
    "fixed_visible_text": [
      "What site-520277 detail appears at number 2?",
      "What site-520277 detail appears at number 3?",
      "What site-520277 detail appears at number 4?",
      "What site-520277 detail appears at number 6?",
      "What site-520277 detail appears at number 7?",
      "What site-520277 detail appears at number 8?",
      "What site-520277 detail appears at number 9?",
      "What site-520277 detail appears at number 10?",
      "Option a",
      "Option b",
      "Option c",
      "Option d",
      "The register",
      "The cabinet",
      "the ledger",
      "the noticeboard",
      "Complete the task."
    ]
  }
}
```

### 2026-12-28 19:56:06 +0330 · refine · decoded-response

[Event 58](events/000058-20261228-195606+0330-refine-decoded-response.json)

```
{
  "questions": {
    "q-a-1": {
      "slot": "q-a-1",
      "prompt": "What site-520277 detail appears at number 1? Apply reading criterion 1. Apply reading criterion 2.",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-520277-00"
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
            "text": "site-520277-00"
          }
        ],
        "sentence_ids": []
      }
    },
    "q-a-5": {
      "slot": "q-a-5",
      "prompt": "What site-520277 detail appears at number 5? Apply reading criterion 2.",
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
            "paragraph": "e",
            "text": "site-520277-04"
          },
          {
            "paragraph": "g",
            "text": "The register lists site-520277-06"
          }
        ],
        "sentence_ids": []
      }
    }
  }
}
```

### 2026-12-28 19:56:06 +0330 · refine · validated-response

[Event 59](events/000059-20261228-195606+0330-refine-validated-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "site-520277",
      "paragraphs": [
        {
          "ref": "a",
          "text": "The register lists site-520277-00, site-520277-01, site-520277-09. 5647536: After lunch, visitors could examine the notes next to the window near the staircase. 2086144: The group met without a formal chair, since nobody had offered to lead the discussion. 5945423: The manager cancelled the appointment and put the newspapers back on their original shelf. 6858021: The group met without a formal chair, since nobody had offered to lead the discussion. 5850104 317842 8769187 8543288 4914192 3872488 3747594"
        },
        {
          "ref": "b",
          "text": "The register lists site-520277-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 9638324: Before the holidays, the committee asked residents to write one observation on a postcard. 9373224: The manager cancelled the appointment and put the newspapers back on their original shelf. 1856931: Once the shelves were empty, people brought the books down to the tram stop together. 8068254 3456875 2869572 812099 7874936 6769622 4370134 7274091 5938130 9413828"
        },
        {
          "ref": "c",
          "text": "The register lists site-520277-02. 195608: The night staff disagreed with the decision and asked the director to leave the gate open. 6628866: The night staff disagreed with the decision and asked the director to leave the gate open. 9675192: Older visitors wanted a bench beside the water so they could rest during the walk. 2883453: Before the holidays, the committee asked residents to write one observation on a postcard. 6314745 9138677 2118450 5394638 8647415 4012841"
        },
        {
          "ref": "d",
          "text": "The register lists site-520277-03. 4210440: The night staff disagreed with the decision and asked the director to leave the gate open. 1517928: The new assistant was patient with callers and always let them explain what had happened. 3247319: A month earlier, these changes would have seemed impossible to everyone in the room. 2932843: At first, the application arrived in a sealed envelope that someone left by the main door. 2750896 7692793 5335084 358134 6548097 7754340"
        },
        {
          "ref": "e",
          "text": "The register lists site-520277-04. 8136304: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 5017877: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 3002368: Before the holidays, the committee asked residents to write one observation on a postcard. 5519424: At first, the application arrived in a sealed envelope that someone left by the main door. 4633406 2243437 2513935 9433404 915393 6671164 941654"
        },
        {
          "ref": "f",
          "text": "The register lists site-520277-05. 9386831: Once the shelves were empty, people brought the books down to the tram stop together. 5891532: People agreed to keep detailed records and come back before the end of the month. 8271674: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9465416: During the second visit, each child received a card with a picture of the garden. 4782633 9561540 4797319 6672983 7370067 7848062 9114713 3904499"
        },
        {
          "ref": "g",
          "text": "The register lists site-520277-06. 7239204: The manager cancelled the appointment and put the newspapers back on their original shelf. 4173583: One director worried that changing the entrance would make the building harder to find. 541826: When the rain stopped, the younger volunteers carried every box back inside. 8908450: Before the holidays, the committee asked residents to write one observation on a postcard. 5683418 9932553 2965455 399994 9613124 2549791 6253485 7697881 4282829 7471380 6556332 3175762 7165427"
        },
        {
          "ref": "h",
          "text": "The register lists site-520277-07. 9891010: The night staff disagreed with the decision and asked the director to leave the gate open. 9374876: One director worried that changing the entrance would make the building harder to find. 5770969: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 6002596: Older visitors wanted a bench beside the water so they could rest during the walk. 4496880 5623788 5343801 4442489 9028832 7742818 1406726"
        },
        {
          "ref": "i",
          "text": "The register lists site-520277-08. 2685124: The manager cancelled the appointment and put the newspapers back on their original shelf. 2919745: One director worried that changing the entrance would make the building harder to find. 1024541: At first, the application arrived in a sealed envelope that someone left by the main door. 9301814: People agreed to keep detailed records and come back before the end of the month. 1761236 3061723 1422109 3277951 8107976 4970329 3254246 53435"
        }
      ],
      "groups": [
        {
          "ref": "g-e",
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
        }
      ]
    }
  ],
  "questions": [
    {
      "slot": "q-a-1",
      "prompt": "What site-520277 detail appears at number 1? Apply reading criterion 1. Apply reading criterion 2.",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-520277-00"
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
            "text": "site-520277-00"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-2",
      "prompt": "What site-520277 detail appears at number 2?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-520277-01"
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
            "text": "site-520277-01"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-3",
      "prompt": "What site-520277 detail appears at number 3?",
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
            "paragraph": "c",
            "text": "site-520277-02"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-4",
      "prompt": "What site-520277 detail appears at number 4?",
      "justification": "Fixture",
      "family": "REFERENCE_IDENTIFICATION",
      "options": [
        {
          "ref": "a",
          "text": "The register"
        },
        {
          "ref": "b",
          "text": "The cabinet"
        },
        {
          "ref": "c",
          "text": "the ledger"
        },
        {
          "ref": "d",
          "text": "the noticeboard"
        }
      ],
      "answer": "a",
      "expression": {
        "paragraph": "b",
        "text": "It"
      },
      "referent": {
        "paragraph": "b",
        "text": "The register"
      },
      "additional_anchors": []
    },
    {
      "slot": "q-a-5",
      "prompt": "What site-520277 detail appears at number 5? Apply reading criterion 2.",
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
            "paragraph": "e",
            "text": "site-520277-04"
          },
          {
            "paragraph": "g",
            "text": "The register lists site-520277-06"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-6",
      "prompt": "What site-520277 detail appears at number 6?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-e",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "site-520277-05"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-7",
      "prompt": "What site-520277 detail appears at number 7?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-e",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-520277-06"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-8",
      "prompt": "What site-520277 detail appears at number 8?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-e",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-520277-07"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-9",
      "prompt": "What site-520277 detail appears at number 9?",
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
            "text": "site-520277-08"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-10",
      "prompt": "What site-520277 detail appears at number 10?",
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
            "paragraph": "a",
            "text": "site-520277-09"
          },
          {
            "paragraph": "c",
            "text": "The register lists site-520277-02"
          }
        ],
        "sentence_ids": []
      }
    }
  ],
  "rationale": "Offline fixture"
}
```

### 2026-12-28 19:56:07 +0330 · refine · refinement-validated

[Event 62](events/000062-20261228-195607+0330-refine-refinement-validated.json)

```
{
  "scope": [
    "q-a-1",
    "q-a-5"
  ],
  "changes": [
    {
      "slot": "q-a-1",
      "before": {
        "slot": "q-a-1",
        "prompt": "What site-520277 detail appears at number 1? Apply reading criterion 1.",
        "justification": "Fixture",
        "family": "SHORT_ANSWER",
        "answer": [
          "site-520277-00"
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
              "text": "site-520277-00"
            }
          ],
          "sentence_ids": []
        }
      },
      "after": {
        "slot": "q-a-1",
        "prompt": "What site-520277 detail appears at number 1? Apply reading criterion 1. Apply reading criterion 2.",
        "justification": "Fixture",
        "family": "SHORT_ANSWER",
        "answer": [
          "site-520277-00"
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
              "text": "site-520277-00"
            }
          ],
          "sentence_ids": []
        }
      }
    },
    {
      "slot": "q-a-5",
      "before": {
        "slot": "q-a-5",
        "prompt": "What site-520277 detail appears at number 5?",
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
              "paragraph": "e",
              "text": "site-520277-04"
            },
            {
              "paragraph": "g",
              "text": "The register lists site-520277-06"
            }
          ],
          "sentence_ids": []
        }
      },
      "after": {
        "slot": "q-a-5",
        "prompt": "What site-520277 detail appears at number 5? Apply reading criterion 2.",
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
              "paragraph": "e",
              "text": "site-520277-04"
            },
            {
              "paragraph": "g",
              "text": "The register lists site-520277-06"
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
    "q-a-6",
    "q-a-7",
    "q-a-8",
    "q-a-9"
  ],
  "frozen_passage_fingerprint": "46d58228ca3c3fa6138112ae88ccf07cde72ab06da9f7908703b5928495a8e18",
  "requires_fresh_review": true
}
```

### 2026-12-28 19:56:07 +0330 · refine · fresh-review-decision

[Event 71](events/000071-20261228-195607+0330-refine-fresh-review-decision.json)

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
  "completed": "2026-12-28 19:56:07 +0330",
  "last_completed_stage": "approval",
  "final_rejection_reason": "Not available",
  "retry_number": 0,
  "recovery_count": 0,
  "inference_operations_started": 9,
  "reason": null,
  "chain_operations": 9,
  "elapsed_ms": 2761,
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
    "review": "passed",
    "duplicate_check": "passed",
    "bank_acceptance": "passed"
  },
  "reported_cost": "Not available"
}
```
