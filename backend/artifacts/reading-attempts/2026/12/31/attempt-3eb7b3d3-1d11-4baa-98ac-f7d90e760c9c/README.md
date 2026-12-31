# Reading attempt

## Attempt overview

Created 2026-12-31 04:29:21 +0330 (Asia/Tehran). Noted status: approved.

```
{
  "logging_schema_version": 1,
  "attempt_id": "3eb7b3d3-1d11-4baa-98ac-f7d90e760c9c",
  "parent_attempt_id": null,
  "retry_number": 0,
  "timezone": "Asia/Tehran",
  "source_host": "AryanDesktop",
  "reading_skill_version": "2.6.0",
  "blueprint_id": "B2",
  "blueprint_version": "2.6.0",
  "blueprint_hash": "7355364d3fe282d93ba874f03faed3a4609faf53d79d7d90201bf5fbf2890aa7",
  "cefr_level": "B2",
  "language": "en",
  "session_id": "7b3f870f-0a93-413f-a100-63a1c36d761f",
  "provider_and_model": {
    "provider": "injected"
  }
}
```

[Timeline](timeline.md) · [Attempt metadata](attempt.json)

## Generation configuration

### 2026-12-31 04:29:21 +0330 · configuration · assessment-contract

[Event 2](events/000002-20261231-042921+0330-configuration-assessment-contract.json)

```
{
  "module_id": "5ca447cc-fcbf-46e5-bc07-ce0b6dd654cb",
  "blueprint": {
    "id": "B2",
    "version": "2.6.0",
    "competency_version": "1.0.0",
    "intended_use": "full module",
    "target_band": "B2",
    "passage_count": 1,
    "scoring_unit_count": 10,
    "min_scoring_unit_count": 8,
    "require_independent_passages": true,
    "passage_specs": [
      {
        "difficulty_ranges": {
          "A2": {
            "min": 2,
            "max": 4
          },
          "B1": {
            "min": 1,
            "max": 3
          },
          "B2": {
            "min": 1,
            "max": 3
          },
          "C1": {
            "min": 1,
            "max": 2
          },
          "C2": {
            "min": 1,
            "max": 3
          }
        },
        "paragraphs": {
          "min": 7,
          "max": 11
        },
        "band": "B2",
        "count": 1,
        "scoring_units_per_passage": 10,
        "words": {
          "min": 600,
          "max": 950,
          "target": 750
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
        "complexity": "Include accessible explicit details throughout the passage alongside nuanced claims, qualifications and perspectives that support C1 and C2 reading demands.",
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
        "allowed_families": [
          "SHORT_ANSWER",
          "SENTENCE_COMPLETION",
          "VOCABULARY_IN_CONTEXT",
          "REFERENCE_IDENTIFICATION",
          "MULTIPLE_CHOICE",
          "TRUE_FALSE_NOT_GIVEN",
          "YES_NO_NOT_GIVEN",
          "MATCHING_SENTENCE_ENDINGS"
        ],
        "extractive_max_words": {
          "SHORT_ANSWER": 12,
          "SENTENCE_COMPLETION": 12
        }
      }
    ],
    "min_distinct_competencies": 6,
    "min_distinct_families": 2,
    "max_multiple_choice_units": 6,
    "extractive_units": {
      "min": 0,
      "max": 4
    },
    "evidence_minimum": {
      "anchored_spans_per_answer": 1,
      "separated_spans_for_R09": 2,
      "not_given_scope": "all_paragraphs"
    }
  },
  "slots": [
    {
      "slot": "passage-a",
      "band": "B2",
      "genre": "opinion_article",
      "topic": "technology in daily life",
      "purpose": "information_and_argument",
      "words": {
        "min": 600,
        "max": 950,
        "target": 750
      },
      "questions": [],
      "word_budget": [
        55,
        86
      ],
      "groups": [],
      "paragraphs": {
        "min": 7,
        "max": 11
      },
      "complexity": "Include accessible explicit details throughout the passage alongside nuanced claims, qualifications and perspectives that support C1 and C2 reading demands."
    }
  ],
  "blueprint_version": "2.6.0",
  "blueprint_hash": "7355364d3fe282d93ba874f03faed3a4609faf53d79d7d90201bf5fbf2890aa7",
  "stage_configuration": {
    "provider": "injected"
  },
  "budgets": {
    "operations": 14,
    "http": 16,
    "recovery_attempts": 3,
    "candidate_attempts": 4,
    "length_repairs_per_candidate": 2,
    "transport_retries_per_operation": 2,
    "stage_attempt_limits": {
      "passage": 2,
      "passage_suitability": 3,
      "question_feasibility": 3,
      "opportunity_review": 3,
      "questions": 2,
      "review": 3
    },
    "question_refinements_per_candidate": 2,
    "independent_review_attempts": 3,
    "deadline_at": "2026-12-31T01:14:21.950323+00:00"
  }
}
```

### 2026-12-31 04:29:24 +0330 · configuration · assessment-contract

[Event 62](events/000062-20261231-042924+0330-configuration-assessment-contract.json)

```
{
  "module_id": "b9f56c2d-6664-44eb-ab8f-53d7b21ff7b9",
  "blueprint": {
    "id": "B2",
    "version": "2.6.0",
    "competency_version": "1.0.0",
    "intended_use": "full module",
    "target_band": "B2",
    "passage_count": 1,
    "scoring_unit_count": 10,
    "min_scoring_unit_count": 8,
    "require_independent_passages": true,
    "passage_specs": [
      {
        "difficulty_ranges": {
          "A2": {
            "min": 2,
            "max": 4
          },
          "B1": {
            "min": 1,
            "max": 3
          },
          "B2": {
            "min": 1,
            "max": 3
          },
          "C1": {
            "min": 1,
            "max": 2
          },
          "C2": {
            "min": 1,
            "max": 3
          }
        },
        "paragraphs": {
          "min": 7,
          "max": 11
        },
        "band": "B2",
        "count": 1,
        "scoring_units_per_passage": 10,
        "words": {
          "min": 600,
          "max": 950,
          "target": 750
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
        "complexity": "Include accessible explicit details throughout the passage alongside nuanced claims, qualifications and perspectives that support C1 and C2 reading demands.",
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
        "allowed_families": [
          "SHORT_ANSWER",
          "SENTENCE_COMPLETION",
          "VOCABULARY_IN_CONTEXT",
          "REFERENCE_IDENTIFICATION",
          "MULTIPLE_CHOICE",
          "TRUE_FALSE_NOT_GIVEN",
          "YES_NO_NOT_GIVEN",
          "MATCHING_SENTENCE_ENDINGS"
        ],
        "extractive_max_words": {
          "SHORT_ANSWER": 12,
          "SENTENCE_COMPLETION": 12
        }
      }
    ],
    "min_distinct_competencies": 6,
    "min_distinct_families": 2,
    "max_multiple_choice_units": 6,
    "extractive_units": {
      "min": 0,
      "max": 4
    },
    "evidence_minimum": {
      "anchored_spans_per_answer": 1,
      "separated_spans_for_R09": 2,
      "not_given_scope": "all_paragraphs"
    }
  },
  "slots": [
    {
      "slot": "passage-a",
      "band": "B2",
      "genre": "opinion_article",
      "topic": "technology in daily life",
      "purpose": "information_and_argument",
      "words": {
        "min": 600,
        "max": 950,
        "target": 750
      },
      "questions": [
        {
          "slot": "q-a-1",
          "family": "SHORT_ANSWER",
          "competency": "R02",
          "difficulty": "A2",
          "opportunity_id": "o-01",
          "max_words": 12
        },
        {
          "slot": "q-a-2",
          "family": "SHORT_ANSWER",
          "competency": "R02",
          "difficulty": "B2",
          "opportunity_id": "o-02",
          "max_words": 12
        },
        {
          "slot": "q-a-3",
          "family": "VOCABULARY_IN_CONTEXT",
          "competency": "R03",
          "difficulty": "A2",
          "opportunity_id": "o-03"
        },
        {
          "slot": "q-a-4",
          "family": "REFERENCE_IDENTIFICATION",
          "competency": "R06",
          "difficulty": "A2",
          "opportunity_id": "o-04"
        },
        {
          "slot": "q-a-5",
          "family": "MULTIPLE_CHOICE",
          "competency": "R01",
          "difficulty": "B1",
          "opportunity_id": "o-05"
        },
        {
          "slot": "q-a-6",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "competency": "R04",
          "difficulty": "B1",
          "opportunity_id": "o-06",
          "group": "g-a"
        },
        {
          "slot": "q-a-7",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "competency": "R08",
          "difficulty": "B2",
          "opportunity_id": "o-07",
          "group": "g-a"
        },
        {
          "slot": "q-a-8",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "competency": "R05",
          "difficulty": "C2",
          "opportunity_id": "o-08",
          "group": "g-a"
        },
        {
          "slot": "q-a-9",
          "family": "MULTIPLE_CHOICE",
          "competency": "R07",
          "difficulty": "C1",
          "opportunity_id": "o-09"
        },
        {
          "slot": "q-a-10",
          "family": "MULTIPLE_CHOICE",
          "competency": "R09",
          "difficulty": "C2",
          "opportunity_id": "o-10"
        }
      ],
      "word_budget": [
        55,
        86
      ],
      "groups": [
        {
          "ref": "g-a",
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
        "max": 11
      },
      "complexity": "Include accessible explicit details throughout the passage alongside nuanced claims, qualifications and perspectives that support C1 and C2 reading demands."
    }
  ],
  "blueprint_version": "2.6.0",
  "blueprint_hash": "7355364d3fe282d93ba874f03faed3a4609faf53d79d7d90201bf5fbf2890aa7",
  "stage_configuration": {
    "provider": "injected"
  },
  "budgets": {
    "operations": 14,
    "http": 16,
    "recovery_attempts": 3,
    "candidate_attempts": 4,
    "length_repairs_per_candidate": 2,
    "transport_retries_per_operation": 2,
    "stage_attempt_limits": {
      "passage": 2,
      "passage_suitability": 3,
      "question_feasibility": 3,
      "opportunity_review": 3,
      "questions": 2,
      "review": 3
    },
    "question_refinements_per_candidate": 2,
    "independent_review_attempts": 3,
    "deadline_at": "2026-12-31T01:14:21.950323+00:00"
  }
}
```

### 2026-12-31 04:29:25 +0330 · configuration · assessment-contract

[Event 92](events/000092-20261231-042925+0330-configuration-assessment-contract.json)

```
{
  "module_id": "2872438f-9f6d-4401-9a23-1474582fe335",
  "blueprint": {
    "id": "B2",
    "version": "2.6.0",
    "competency_version": "1.0.0",
    "intended_use": "full module",
    "target_band": "B2",
    "passage_count": 1,
    "scoring_unit_count": 10,
    "min_scoring_unit_count": 8,
    "require_independent_passages": true,
    "passage_specs": [
      {
        "difficulty_ranges": {
          "A2": {
            "min": 2,
            "max": 4
          },
          "B1": {
            "min": 1,
            "max": 3
          },
          "B2": {
            "min": 1,
            "max": 3
          },
          "C1": {
            "min": 1,
            "max": 2
          },
          "C2": {
            "min": 1,
            "max": 3
          }
        },
        "paragraphs": {
          "min": 7,
          "max": 11
        },
        "band": "B2",
        "count": 1,
        "scoring_units_per_passage": 10,
        "words": {
          "min": 600,
          "max": 950,
          "target": 750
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
        "complexity": "Include accessible explicit details throughout the passage alongside nuanced claims, qualifications and perspectives that support C1 and C2 reading demands.",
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
        "allowed_families": [
          "SHORT_ANSWER",
          "SENTENCE_COMPLETION",
          "VOCABULARY_IN_CONTEXT",
          "REFERENCE_IDENTIFICATION",
          "MULTIPLE_CHOICE",
          "TRUE_FALSE_NOT_GIVEN",
          "YES_NO_NOT_GIVEN",
          "MATCHING_SENTENCE_ENDINGS"
        ],
        "extractive_max_words": {
          "SHORT_ANSWER": 12,
          "SENTENCE_COMPLETION": 12
        }
      }
    ],
    "min_distinct_competencies": 6,
    "min_distinct_families": 2,
    "max_multiple_choice_units": 6,
    "extractive_units": {
      "min": 0,
      "max": 4
    },
    "evidence_minimum": {
      "anchored_spans_per_answer": 1,
      "separated_spans_for_R09": 2,
      "not_given_scope": "all_paragraphs"
    }
  },
  "slots": [
    {
      "slot": "passage-a",
      "band": "B2",
      "genre": "opinion_article",
      "topic": "technology in daily life",
      "purpose": "information_and_argument",
      "words": {
        "min": 600,
        "max": 950,
        "target": 750
      },
      "questions": [
        {
          "slot": "q-a-1",
          "family": "SHORT_ANSWER",
          "competency": "R02",
          "difficulty": "A2",
          "opportunity_id": "o-01",
          "max_words": 12
        },
        {
          "slot": "q-a-2",
          "family": "SHORT_ANSWER",
          "competency": "R02",
          "difficulty": "B2",
          "opportunity_id": "o-02",
          "max_words": 12
        },
        {
          "slot": "q-a-3",
          "family": "VOCABULARY_IN_CONTEXT",
          "competency": "R03",
          "difficulty": "A2",
          "opportunity_id": "o-03"
        },
        {
          "slot": "q-a-4",
          "family": "REFERENCE_IDENTIFICATION",
          "competency": "R06",
          "difficulty": "A2",
          "opportunity_id": "o-04"
        },
        {
          "slot": "q-a-5",
          "family": "MULTIPLE_CHOICE",
          "competency": "R01",
          "difficulty": "B1",
          "opportunity_id": "o-05"
        },
        {
          "slot": "q-a-6",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "competency": "R04",
          "difficulty": "B1",
          "opportunity_id": "o-06",
          "group": "g-a"
        },
        {
          "slot": "q-a-7",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "competency": "R08",
          "difficulty": "B2",
          "opportunity_id": "o-07",
          "group": "g-a"
        },
        {
          "slot": "q-a-8",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "competency": "R05",
          "difficulty": "C2",
          "opportunity_id": "o-08",
          "group": "g-a"
        },
        {
          "slot": "q-a-9",
          "family": "MULTIPLE_CHOICE",
          "competency": "R07",
          "difficulty": "C1",
          "opportunity_id": "o-09"
        },
        {
          "slot": "q-a-10",
          "family": "MULTIPLE_CHOICE",
          "competency": "R09",
          "difficulty": "C2",
          "opportunity_id": "o-10"
        }
      ],
      "word_budget": [
        55,
        86
      ],
      "groups": [
        {
          "ref": "g-a",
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
        "max": 11
      },
      "complexity": "Include accessible explicit details throughout the passage alongside nuanced claims, qualifications and perspectives that support C1 and C2 reading demands."
    }
  ],
  "blueprint_version": "2.6.0",
  "blueprint_hash": "7355364d3fe282d93ba874f03faed3a4609faf53d79d7d90201bf5fbf2890aa7",
  "stage_configuration": {
    "provider": "injected"
  },
  "budgets": {
    "operations": 14,
    "http": 16,
    "recovery_attempts": 3,
    "candidate_attempts": 4,
    "length_repairs_per_candidate": 2,
    "transport_retries_per_operation": 2,
    "stage_attempt_limits": {
      "passage": 2,
      "passage_suitability": 3,
      "question_feasibility": 3,
      "opportunity_review": 3,
      "questions": 2,
      "review": 3
    },
    "question_refinements_per_candidate": 2,
    "independent_review_attempts": 3,
    "deadline_at": "2026-12-31T01:14:21.950323+00:00"
  }
}
```

## Passage generation

### 2026-12-31 04:29:22 +0330 · passage · operation-started

[Event 5](events/000005-20261231-042922+0330-passage-operation-started.json)

```
{
  "module_id": "5ca447cc-fcbf-46e5-bc07-ce0b6dd654cb",
  "operation": "generate",
  "request": {
    "_candidate_id": "5ca447cc-fcbf-46e5-bc07-ce0b6dd654cb",
    "slots": [
      {
        "slot": "passage-a",
        "band": "B2",
        "genre": "opinion_article",
        "topic": "technology in daily life",
        "purpose": "information_and_argument",
        "words": {
          "min": 600,
          "max": 950,
          "target": 750
        },
        "questions": [],
        "word_budget": [
          55,
          86
        ],
        "groups": [],
        "paragraphs": {
          "min": 7,
          "max": 11
        },
        "complexity": "Include accessible explicit details throughout the passage alongside nuanced claims, qualifications and perspectives that support C1 and C2 reading demands."
      }
    ],
    "skill_version": "2.6.0",
    "previous_content": [],
    "_transport_retries": 2,
    "assessment_contract": {
      "scoring_units": 10,
      "minimum_scoring_units": 8,
      "difficulty_ranges": {
        "A2": {
          "min": 2,
          "max": 4
        },
        "B1": {
          "min": 1,
          "max": 3
        },
        "B2": {
          "min": 1,
          "max": 3
        },
        "C1": {
          "min": 1,
          "max": 2
        },
        "C2": {
          "min": 1,
          "max": 3
        }
      },
      "minimum_distinct_competencies": 6,
      "competencies": {
        "R02": {
          "operation": "Locate or paraphrase information expressly stated in the passage.",
          "families": [
            "SHORT_ANSWER",
            "SENTENCE_COMPLETION",
            "MULTIPLE_CHOICE",
            "TRUE_FALSE_NOT_GIVEN"
          ]
        },
        "R03": {
          "operation": "Use surrounding language to determine the intended sense of a word or phrase.",
          "families": [
            "SHORT_ANSWER",
            "SENTENCE_COMPLETION",
            "VOCABULARY_IN_CONTEXT",
            "MULTIPLE_CHOICE"
          ]
        },
        "R06": {
          "operation": "Resolve a referring expression or interpret a cohesive link.",
          "families": [
            "REFERENCE_IDENTIFICATION",
            "MATCHING_SENTENCE_ENDINGS"
          ]
        },
        "R01": {
          "operation": "Identify the main message or summarize the text as a whole.",
          "families": [
            "MULTIPLE_CHOICE"
          ]
        },
        "R04": {
          "operation": "Derive a warranted implication from textual clues.",
          "families": [
            "MULTIPLE_CHOICE",
            "MATCHING_SENTENCE_ENDINGS"
          ]
        },
        "R08": {
          "operation": "Explain the relationship between a claim, reason, and evidence using the text.",
          "families": [
            "SHORT_ANSWER",
            "SENTENCE_COMPLETION",
            "MULTIPLE_CHOICE",
            "TRUE_FALSE_NOT_GIVEN",
            "YES_NO_NOT_GIVEN",
            "MATCHING_SENTENCE_ENDINGS"
          ]
        },
        "R07": {
          "operation": "Identify the author's position or communicative intent from textual evidence.",
          "families": [
            "MULTIPLE_CHOICE",
            "TRUE_FALSE_NOT_GIVEN",
            "YES_NO_NOT_GIVEN"
          ]
        },
        "R09": {
          "operation": "Integrate information from separated parts of the same passage into a single supported interpretation.",
          "families": [
            "MULTIPLE_CHOICE"
          ]
        },
        "R05": {
          "operation": "Identify the function, order, or relationship of parts of the discourse.",
          "families": [
            "MULTIPLE_CHOICE",
            "MATCHING_SENTENCE_ENDINGS"
          ]
        }
      },
      "max_multiple_choice": 6,
      "minimum_families": 2,
      "family_answers": {
        "SHORT_ANSWER": "One uniquely supported contiguous extract answering a single request. A count question must accept the exact count alone. For a count and a separate time or other detail, ask for one coherent passage description or use a compatible selection family.",
        "SENTENCE_COMPLETION": "One contiguous passage extract containing only the words in the gap.",
        "VOCABULARY_IN_CONTEXT": "One concise keyed sense in the same grammatical role as the expression. Plan three plausible competing senses.",
        "REFERENCE_IDENTIFICATION": "Use null answer. Supply the reference kind, exact target and exact, complete antecedent of up to 8 words, each with its actual sentence ID. Where a phrase repeats in its sentence, give an exact enclosing excerpt that singles out the occurrence. Give the grammatical or discourse link and check three distinct, eliminable alternatives.",
        "MULTIPLE_CHOICE": "One passage-supported keyed option text. Plan three plausible alternatives.",
        "TRUE_FALSE_NOT_GIVEN": "TRUE for explicit support of a factual proposition, FALSE for contradiction of the same proposition, or NOT_GIVEN when neither holds anywhere in the passage.",
        "YES_NO_NOT_GIVEN": "YES for the writer's endorsement, NO for an incompatible writer position, or NOT_GIVEN when the passage establishes neither. Distinguish reported views.",
        "MATCHING_SENTENCE_ENDINGS": "One keyed ending per stem in a shared bank. Check that the entire completed sentence is grammatical and supported."
      },
      "grouped_families": [
        "MATCHING_SENTENCE_ENDINGS"
      ],
      "standalone_judgment_families": [
        "TRUE_FALSE_NOT_GIVEN",
        "YES_NO_NOT_GIVEN"
      ],
      "extractive_units": {
        "min": 0,
        "max": 4
      },
      "preferences": {
        "multiple_choice": 3,
        "minimum_families": 3,
        "extractive_units": {
          "min": 1,
          "max": 3
        }
      },
      "extractive_word_limits": {
        "SHORT_ANSWER": 12,
        "SENTENCE_COMPLETION": 12
      },
      "evidence_minimum": {
        "anchored_spans_per_answer": 1,
        "separated_spans_for_R09": 2,
        "not_given_scope": "all_paragraphs"
      }
    },
    "passage_plan": {
      "level": "B2",
      "target_words": 750,
      "paragraphs": [
        {
          "ref": "a",
          "objective": "Frame the question and establish the writer's position",
          "advisory_words": 84
        },
        {
          "ref": "b",
          "objective": "Explain the background and competing interests",
          "advisory_words": 84
        },
        {
          "ref": "c",
          "objective": "Develop the first reason and its basis",
          "advisory_words": 84
        },
        {
          "ref": "d",
          "objective": "Show how a concrete example supports the reason",
          "advisory_words": 83
        },
        {
          "ref": "e",
          "objective": "Develop an alternative view fairly",
          "advisory_words": 83
        },
        {
          "ref": "f",
          "objective": "Qualify the claim in light of a limitation",
          "advisory_words": 83
        },
        {
          "ref": "g",
          "objective": "Compare the implications of the two views",
          "advisory_words": 83
        },
        {
          "ref": "h",
          "objective": "Develop a distinct, relevant implication or contrasting example",
          "advisory_words": 83
        },
        {
          "ref": "i",
          "objective": "Draw a qualified conclusion from the preceding reasons",
          "advisory_words": 83
        }
      ],
      "assessment_contract": {
        "scoring_units": 10,
        "minimum_scoring_units": 8,
        "difficulty_ranges": {
          "A2": {
            "min": 2,
            "max": 4
          },
          "B1": {
            "min": 1,
            "max": 3
          },
          "B2": {
            "min": 1,
            "max": 3
          },
          "C1": {
            "min": 1,
            "max": 2
          },
          "C2": {
            "min": 1,
            "max": 3
          }
        },
        "minimum_distinct_competencies": 6,
        "competencies": {
          "R02": {
            "operation": "Locate or paraphrase information expressly stated in the passage.",
            "families": [
              "SHORT_ANSWER",
              "SENTENCE_COMPLETION",
              "MULTIPLE_CHOICE",
              "TRUE_FALSE_NOT_GIVEN"
            ]
          },
          "R03": {
            "operation": "Use surrounding language to determine the intended sense of a word or phrase.",
            "families": [
              "SHORT_ANSWER",
              "SENTENCE_COMPLETION",
              "VOCABULARY_IN_CONTEXT",
              "MULTIPLE_CHOICE"
            ]
          },
          "R06": {
            "operation": "Resolve a referring expression or interpret a cohesive link.",
            "families": [
              "REFERENCE_IDENTIFICATION",
              "MATCHING_SENTENCE_ENDINGS"
            ]
          },
          "R01": {
            "operation": "Identify the main message or summarize the text as a whole.",
            "families": [
              "MULTIPLE_CHOICE"
            ]
          },
          "R04": {
            "operation": "Derive a warranted implication from textual clues.",
            "families": [
              "MULTIPLE_CHOICE",
              "MATCHING_SENTENCE_ENDINGS"
            ]
          },
          "R08": {
            "operation": "Explain the relationship between a claim, reason, and evidence using the text.",
            "families": [
              "SHORT_ANSWER",
              "SENTENCE_COMPLETION",
              "MULTIPLE_CHOICE",
              "TRUE_FALSE_NOT_GIVEN",
              "YES_NO_NOT_GIVEN",
              "MATCHING_SENTENCE_ENDINGS"
            ]
          },
          "R07": {
            "operation": "Identify the author's position or communicative intent from textual evidence.",
            "families": [
              "MULTIPLE_CHOICE",
              "TRUE_FALSE_NOT_GIVEN",
              "YES_NO_NOT_GIVEN"
            ]
          },
          "R09": {
            "operation": "Integrate information from separated parts of the same passage into a single supported interpretation.",
            "families": [
              "MULTIPLE_CHOICE"
            ]
          },
          "R05": {
            "operation": "Identify the function, order, or relationship of parts of the discourse.",
            "families": [
              "MULTIPLE_CHOICE",
              "MATCHING_SENTENCE_ENDINGS"
            ]
          }
        },
        "max_multiple_choice": 6,
        "minimum_families": 2,
        "family_answers": {
          "SHORT_ANSWER": "One uniquely supported contiguous extract answering a single request. A count question must accept the exact count alone. For a count and a separate time or other detail, ask for one coherent passage description or use a compatible selection family.",
          "SENTENCE_COMPLETION": "One contiguous passage extract containing only the words in the gap.",
          "VOCABULARY_IN_CONTEXT": "One concise keyed sense in the same grammatical role as the expression. Plan three plausible competing senses.",
          "REFERENCE_IDENTIFICATION": "Use null answer. Supply the reference kind, exact target and exact, complete antecedent of up to 8 words, each with its actual sentence ID. Where a phrase repeats in its sentence, give an exact enclosing excerpt that singles out the occurrence. Give the grammatical or discourse link and check three distinct, eliminable alternatives.",
          "MULTIPLE_CHOICE": "One passage-supported keyed option text. Plan three plausible alternatives.",
          "TRUE_FALSE_NOT_GIVEN": "TRUE for explicit support of a factual proposition, FALSE for contradiction of the same proposition, or NOT_GIVEN when neither holds anywhere in the passage.",
          "YES_NO_NOT_GIVEN": "YES for the writer's endorsement, NO for an incompatible writer position, or NOT_GIVEN when the passage establishes neither. Distinguish reported views.",
          "MATCHING_SENTENCE_ENDINGS": "One keyed ending per stem in a shared bank. Check that the entire completed sentence is grammatical and supported."
        },
        "grouped_families": [
          "MATCHING_SENTENCE_ENDINGS"
        ],
        "standalone_judgment_families": [
          "TRUE_FALSE_NOT_GIVEN",
          "YES_NO_NOT_GIVEN"
        ],
        "extractive_units": {
          "min": 0,
          "max": 4
        },
        "preferences": {
          "multiple_choice": 3,
          "minimum_families": 3,
          "extractive_units": {
            "min": 1,
            "max": 3
          }
        },
        "extractive_word_limits": {
          "SHORT_ANSWER": 12,
          "SENTENCE_COMPLETION": 12
        },
        "evidence_minimum": {
          "anchored_spans_per_answer": 1,
          "separated_spans_for_R09": 2,
          "not_given_scope": "all_paragraphs"
        }
      },
      "competency_content_plan": {
        "minimum_distinct_competencies": 6,
        "content_options": {
          "R02": "Distinct, explicitly stated information with a clear subject and context.",
          "R03": "A word or phrase whose intended sense is recoverable from surrounding language.",
          "R06": "Natural links between referring expressions and clear antecedents in context.",
          "R01": "A coherent central message developed across the passage.",
          "R04": "Complementary textual clues that jointly warrant a conclusion left unstated.",
          "R08": "An identifiable claim and the reason or evidence the writer uses to support it.",
          "R07": "A discernible authorial attitude, stance, purpose or claim distinct from other views.",
          "R09": "Complementary information in separate paragraphs that must be combined.",
          "R05": "A discernible function, contrast, qualification or progression in the discourse."
        },
        "direction": "Develop the topics and relationships that serve the genre and argument. Use the alternatives flexibly and leave room for distinct reading demands."
      }
    },
    "segment": "passage",
    "_http_reserve": 4
  }
}
```

### 2026-12-31 04:29:22 +0330 · passage · decoded-response

[Event 6](events/000006-20261231-042922+0330-passage-decoded-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "site-2091174",
      "paragraphs": [
        {
          "ref": "a",
          "text": "The register lists site-2091174-00, site-2091174-01, site-2091174-alternate. 737168: One director worried that changing the entrance would make the building harder to find. 7970196: Older visitors wanted a bench beside the water so they could rest during the walk. 8637732: The new assistant was patient with callers and always let them explain what had happened. 2875501 3803298 6136698 1223997 6568454 3477864 8309618 5421271 3521166 407465 3759172 3433465 2057505 328949 1364812"
        },
        {
          "ref": "b",
          "text": "The register lists site-2091174-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 1515900: One director worried that changing the entrance would make the building harder to find. 9135288: When the rain stopped, the younger volunteers carried every box back inside. 9139341: One director worried that changing the entrance would make the building harder to find. 3582096 1431594 4084525 9814601 4553680 8289524"
        },
        {
          "ref": "c",
          "text": "The register lists site-2091174-02. 1684606: The manager cancelled the appointment and put the newspapers back on their original shelf. 59804: A month earlier, these changes would have seemed impossible to everyone in the room. 9014323: The new assistant was patient with callers and always let them explain what had happened. 7590165: The new assistant was patient with callers and always let them explain what had happened. 7458552 7863060"
        },
        {
          "ref": "d",
          "text": "The register lists site-2091174-03. 2877511: Older visitors wanted a bench beside the water so they could rest during the walk. 5638187: At first, the application arrived in a sealed envelope that someone left by the main door. 4926944: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 8820540 5214118 7749007 6570648 1398631 8150832 1443610 9099080 4653944 99189 8879581 3833929 9425853 4394406 6800373"
        },
        {
          "ref": "e",
          "text": "The register lists site-2091174-04. 6628351: A month earlier, these changes would have seemed impossible to everyone in the room. 3369549: A month earlier, these changes would have seemed impossible to everyone in the room. 2042370: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 7698059: People agreed to keep detailed records and come back before the end of the month. 9642127 7521527"
        },
        {
          "ref": "f",
          "text": "The register lists site-2091174-05. 5350099: Older visitors wanted a bench beside the water so they could rest during the walk. 5574053: The new assistant was patient with callers and always let them explain what had happened. 1793761: The night staff disagreed with the decision and asked the director to leave the gate open. 9033623 3983970 9104006 2451269 3211721 9569410 4511983 6084657 4019185 592981 9842310 5150966 1733376 6744291 2011816"
        },
        {
          "ref": "g",
          "text": "The register lists site-2091174-06. 9001087: When the rain stopped, the younger volunteers carried every box back inside. 5410927: People agreed to keep detailed records and come back before the end of the month. 7250752: Several neighbours hoped to share the equipment, although the old timetable made that hard. 968062: At first, the application arrived in a sealed envelope that someone left by the main door. 8165111 838588 937200"
        },
        {
          "ref": "h",
          "text": "The register lists site-2091174-07. 8607846: During the second visit, each child received a card with a picture of the garden. 2999970: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 9631156: During the second visit, each child received a card with a picture of the garden. 2181198 9716769 2346178 7935191 2122454 5804361 4732723 521025 5094031 8076901 5753385 4268708 1710619 5170186 6647832 4245842"
        },
        {
          "ref": "i",
          "text": "The register lists site-2091174-08. 4294199: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9554008: One director worried that changing the entrance would make the building harder to find. 5211494: The night staff disagreed with the decision and asked the director to leave the gate open. 5426174 379184 3214229 6232054 1386374 1079898 4185845 3240322 5199168 2969995 9562470 2374671 2297594 9487501 4150992 4793873 3992584"
        },
        {
          "ref": "j",
          "text": "The register lists site-2091174-09. 1741336: After lunch, visitors could examine the notes next to the window near the staircase. 4281875: Before the holidays, the committee asked residents to write one observation on a postcard. 8441156: Several neighbours hoped to share the equipment, although the old timetable made that hard. 6869352: One director worried that changing the entrance would make the building harder to find. 9624963 7423690 2756370 7882514"
        },
        {
          "ref": "k",
          "text": "The register lists site-2091174-10. 8461227: At first, the application arrived in a sealed envelope that someone left by the main door. 6090982: A month earlier, these changes would have seemed impossible to everyone in the room. 9635889: During the second visit, each child received a card with a picture of the garden. 8525837 2174551 4338787 3826931 921355 7858551 8107112 6221757 3539275 2630569 349220 8484466 9052088 2411844 1856718 6972286"
        }
      ]
    }
  ]
}
```

### 2026-12-31 04:29:22 +0330 · passage · validated-response

[Event 7](events/000007-20261231-042922+0330-passage-validated-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "site-2091174",
      "paragraphs": [
        {
          "ref": "a",
          "text": "The register lists site-2091174-00, site-2091174-01, site-2091174-alternate. 737168: One director worried that changing the entrance would make the building harder to find. 7970196: Older visitors wanted a bench beside the water so they could rest during the walk. 8637732: The new assistant was patient with callers and always let them explain what had happened. 2875501 3803298 6136698 1223997 6568454 3477864 8309618 5421271 3521166 407465 3759172 3433465 2057505 328949 1364812"
        },
        {
          "ref": "b",
          "text": "The register lists site-2091174-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 1515900: One director worried that changing the entrance would make the building harder to find. 9135288: When the rain stopped, the younger volunteers carried every box back inside. 9139341: One director worried that changing the entrance would make the building harder to find. 3582096 1431594 4084525 9814601 4553680 8289524"
        },
        {
          "ref": "c",
          "text": "The register lists site-2091174-02. 1684606: The manager cancelled the appointment and put the newspapers back on their original shelf. 59804: A month earlier, these changes would have seemed impossible to everyone in the room. 9014323: The new assistant was patient with callers and always let them explain what had happened. 7590165: The new assistant was patient with callers and always let them explain what had happened. 7458552 7863060"
        },
        {
          "ref": "d",
          "text": "The register lists site-2091174-03. 2877511: Older visitors wanted a bench beside the water so they could rest during the walk. 5638187: At first, the application arrived in a sealed envelope that someone left by the main door. 4926944: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 8820540 5214118 7749007 6570648 1398631 8150832 1443610 9099080 4653944 99189 8879581 3833929 9425853 4394406 6800373"
        },
        {
          "ref": "e",
          "text": "The register lists site-2091174-04. 6628351: A month earlier, these changes would have seemed impossible to everyone in the room. 3369549: A month earlier, these changes would have seemed impossible to everyone in the room. 2042370: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 7698059: People agreed to keep detailed records and come back before the end of the month. 9642127 7521527"
        },
        {
          "ref": "f",
          "text": "The register lists site-2091174-05. 5350099: Older visitors wanted a bench beside the water so they could rest during the walk. 5574053: The new assistant was patient with callers and always let them explain what had happened. 1793761: The night staff disagreed with the decision and asked the director to leave the gate open. 9033623 3983970 9104006 2451269 3211721 9569410 4511983 6084657 4019185 592981 9842310 5150966 1733376 6744291 2011816"
        },
        {
          "ref": "g",
          "text": "The register lists site-2091174-06. 9001087: When the rain stopped, the younger volunteers carried every box back inside. 5410927: People agreed to keep detailed records and come back before the end of the month. 7250752: Several neighbours hoped to share the equipment, although the old timetable made that hard. 968062: At first, the application arrived in a sealed envelope that someone left by the main door. 8165111 838588 937200"
        },
        {
          "ref": "h",
          "text": "The register lists site-2091174-07. 8607846: During the second visit, each child received a card with a picture of the garden. 2999970: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 9631156: During the second visit, each child received a card with a picture of the garden. 2181198 9716769 2346178 7935191 2122454 5804361 4732723 521025 5094031 8076901 5753385 4268708 1710619 5170186 6647832 4245842"
        },
        {
          "ref": "i",
          "text": "The register lists site-2091174-08. 4294199: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9554008: One director worried that changing the entrance would make the building harder to find. 5211494: The night staff disagreed with the decision and asked the director to leave the gate open. 5426174 379184 3214229 6232054 1386374 1079898 4185845 3240322 5199168 2969995 9562470 2374671 2297594 9487501 4150992 4793873 3992584"
        },
        {
          "ref": "j",
          "text": "The register lists site-2091174-09. 1741336: After lunch, visitors could examine the notes next to the window near the staircase. 4281875: Before the holidays, the committee asked residents to write one observation on a postcard. 8441156: Several neighbours hoped to share the equipment, although the old timetable made that hard. 6869352: One director worried that changing the entrance would make the building harder to find. 9624963 7423690 2756370 7882514"
        },
        {
          "ref": "k",
          "text": "The register lists site-2091174-10. 8461227: At first, the application arrived in a sealed envelope that someone left by the main door. 6090982: A month earlier, these changes would have seemed impossible to everyone in the room. 9635889: During the second visit, each child received a card with a picture of the garden. 8525837 2174551 4338787 3826931 921355 7858551 8107112 6221757 3539275 2630569 349220 8484466 9052088 2411844 1856718 6972286"
        }
      ]
    }
  ]
}
```

### 2026-12-31 04:29:22 +0330 · passage · passage-validation

[Event 9](events/000009-20261231-042922+0330-passage-passage-validation.json)

```
{
  "paragraph_words": [
    68,
    68,
    68,
    68,
    68,
    68,
    68,
    68,
    68,
    68,
    68
  ],
  "passage_words": 748,
  "paragraph_count": 11,
  "requirements": {
    "words": {
      "min": 600,
      "max": 950,
      "target": 750
    },
    "paragraphs": {
      "min": 7,
      "max": 11
    }
  }
}
```

### 2026-12-31 04:29:22 +0330 · passage_suitability · operation-started

[Event 11](events/000011-20261231-042922+0330-passage_suitability-operation-started.json)

```
{
  "module_id": "5ca447cc-fcbf-46e5-bc07-ce0b6dd654cb",
  "operation": "generate",
  "request": {
    "passage_version": "fb44b6333baf3df6a5baa933b71f0cbfea589139bfb7eabe8f367044797aa6ec",
    "title": "site-2091174",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "text": "The register lists site-2091174-00, site-2091174-01, site-2091174-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "text": "737168: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "text": "7970196: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "text": "8637732: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "text": "2875501 3803298 6136698 1223997 6568454 3477864 8309618 5421271 3521166 407465 3759172 3433465 2057505 328949 1364812"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "text": "The register lists site-2091174-03."
      },
      {
        "id": "b2",
        "paragraph": "b",
        "text": "It is open."
      },
      {
        "id": "b3",
        "paragraph": "b",
        "text": "The cabinet and the ledger are locked, and the noticeboard is covered."
      },
      {
        "id": "b4",
        "paragraph": "b",
        "text": "1515900: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "text": "9135288: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "text": "9139341: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "text": "3582096 1431594 4084525 9814601 4553680 8289524"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "text": "The register lists site-2091174-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "text": "1684606: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "text": "59804: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "text": "9014323: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "text": "7590165: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "text": "7458552 7863060"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "text": "The register lists site-2091174-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "text": "2877511: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "text": "5638187: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "text": "4926944: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "text": "8820540 5214118 7749007 6570648 1398631 8150832 1443610 9099080 4653944 99189 8879581 3833929 9425853 4394406 6800373"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "text": "The register lists site-2091174-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "text": "6628351: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "text": "3369549: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "text": "2042370: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "text": "7698059: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "e6",
        "paragraph": "e",
        "text": "9642127 7521527"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "text": "The register lists site-2091174-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "text": "5350099: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "text": "5574053: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "text": "1793761: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "text": "9033623 3983970 9104006 2451269 3211721 9569410 4511983 6084657 4019185 592981 9842310 5150966 1733376 6744291 2011816"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "text": "The register lists site-2091174-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "text": "9001087: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "text": "5410927: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "text": "7250752: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "text": "968062: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "text": "8165111 838588 937200"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "text": "The register lists site-2091174-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "text": "8607846: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "text": "2999970: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "text": "9631156: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "text": "2181198 9716769 2346178 7935191 2122454 5804361 4732723 521025 5094031 8076901 5753385 4268708 1710619 5170186 6647832 4245842"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "text": "The register lists site-2091174-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "text": "4294199: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "text": "9554008: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "text": "5211494: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "text": "5426174 379184 3214229 6232054 1386374 1079898 4185845 3240322 5199168 2969995 9562470 2374671 2297594 9487501 4150992 4793873 3992584"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "text": "The register lists site-2091174-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "text": "1741336: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "text": "4281875: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "text": "8441156: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "text": "6869352: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "j6",
        "paragraph": "j",
        "text": "9624963 7423690 2756370 7882514"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "text": "The register lists site-2091174-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "text": "8461227: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "text": "6090982: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "text": "9635889: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "text": "8525837 2174551 4338787 3826931 921355 7858551 8107112 6221757 3539275 2630569 349220 8484466 9052088 2411844 1856718 6972286"
      }
    ],
    "assessment_contract": {
      "scoring_units": 10,
      "minimum_scoring_units": 8,
      "difficulty_ranges": {
        "A2": {
          "min": 2,
          "max": 4
        },
        "B1": {
          "min": 1,
          "max": 3
        },
        "B2": {
          "min": 1,
          "max": 3
        },
        "C1": {
          "min": 1,
          "max": 2
        },
        "C2": {
          "min": 1,
          "max": 3
        }
      },
      "minimum_distinct_competencies": 6,
      "competencies": {
        "R02": {
          "operation": "Locate or paraphrase information expressly stated in the passage.",
          "families": [
            "SHORT_ANSWER",
            "SENTENCE_COMPLETION",
            "MULTIPLE_CHOICE",
            "TRUE_FALSE_NOT_GIVEN"
          ]
        },
        "R03": {
          "operation": "Use surrounding language to determine the intended sense of a word or phrase.",
          "families": [
            "SHORT_ANSWER",
            "SENTENCE_COMPLETION",
            "VOCABULARY_IN_CONTEXT",
            "MULTIPLE_CHOICE"
          ]
        },
        "R06": {
          "operation": "Resolve a referring expression or interpret a cohesive link.",
          "families": [
            "REFERENCE_IDENTIFICATION",
            "MATCHING_SENTENCE_ENDINGS"
          ]
        },
        "R01": {
          "operation": "Identify the main message or summarize the text as a whole.",
          "families": [
            "MULTIPLE_CHOICE"
          ]
        },
        "R04": {
          "operation": "Derive a warranted implication from textual clues.",
          "families": [
            "MULTIPLE_CHOICE",
            "MATCHING_SENTENCE_ENDINGS"
          ]
        },
        "R08": {
          "operation": "Explain the relationship between a claim, reason, and evidence using the text.",
          "families": [
            "SHORT_ANSWER",
            "SENTENCE_COMPLETION",
            "MULTIPLE_CHOICE",
            "TRUE_FALSE_NOT_GIVEN",
            "YES_NO_NOT_GIVEN",
            "MATCHING_SENTENCE_ENDINGS"
          ]
        },
        "R07": {
          "operation": "Identify the author's position or communicative intent from textual evidence.",
          "families": [
            "MULTIPLE_CHOICE",
            "TRUE_FALSE_NOT_GIVEN",
            "YES_NO_NOT_GIVEN"
          ]
        },
        "R09": {
          "operation": "Integrate information from separated parts of the same passage into a single supported interpretation.",
          "families": [
            "MULTIPLE_CHOICE"
          ]
        },
        "R05": {
          "operation": "Identify the function, order, or relationship of parts of the discourse.",
          "families": [
            "MULTIPLE_CHOICE",
            "MATCHING_SENTENCE_ENDINGS"
          ]
        }
      },
      "max_multiple_choice": 6,
      "minimum_families": 2,
      "family_answers": {
        "SHORT_ANSWER": "One uniquely supported contiguous extract answering a single request. A count question must accept the exact count alone. For a count and a separate time or other detail, ask for one coherent passage description or use a compatible selection family.",
        "SENTENCE_COMPLETION": "One contiguous passage extract containing only the words in the gap.",
        "VOCABULARY_IN_CONTEXT": "One concise keyed sense in the same grammatical role as the expression. Plan three plausible competing senses.",
        "REFERENCE_IDENTIFICATION": "Use null answer. Supply the reference kind, exact target and exact, complete antecedent of up to 8 words, each with its actual sentence ID. Where a phrase repeats in its sentence, give an exact enclosing excerpt that singles out the occurrence. Give the grammatical or discourse link and check three distinct, eliminable alternatives.",
        "MULTIPLE_CHOICE": "One passage-supported keyed option text. Plan three plausible alternatives.",
        "TRUE_FALSE_NOT_GIVEN": "TRUE for explicit support of a factual proposition, FALSE for contradiction of the same proposition, or NOT_GIVEN when neither holds anywhere in the passage.",
        "YES_NO_NOT_GIVEN": "YES for the writer's endorsement, NO for an incompatible writer position, or NOT_GIVEN when the passage establishes neither. Distinguish reported views.",
        "MATCHING_SENTENCE_ENDINGS": "One keyed ending per stem in a shared bank. Check that the entire completed sentence is grammatical and supported."
      },
      "grouped_families": [
        "MATCHING_SENTENCE_ENDINGS"
      ],
      "standalone_judgment_families": [
        "TRUE_FALSE_NOT_GIVEN",
        "YES_NO_NOT_GIVEN"
      ],
      "extractive_units": {
        "min": 0,
        "max": 4
      },
      "preferences": {
        "multiple_choice": 3,
        "minimum_families": 3,
        "extractive_units": {
          "min": 1,
          "max": 3
        }
      },
      "extractive_word_limits": {
        "SHORT_ANSWER": 12,
        "SENTENCE_COMPLETION": 12
      },
      "evidence_minimum": {
        "anchored_spans_per_answer": 1,
        "separated_spans_for_R09": 2,
        "not_given_scope": "all_paragraphs"
      }
    },
    "_frozen_passages": [
      {
        "slot": "passage-a",
        "title": "site-2091174",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-2091174-00, site-2091174-01, site-2091174-alternate. 737168: One director worried that changing the entrance would make the building harder to find. 7970196: Older visitors wanted a bench beside the water so they could rest during the walk. 8637732: The new assistant was patient with callers and always let them explain what had happened. 2875501 3803298 6136698 1223997 6568454 3477864 8309618 5421271 3521166 407465 3759172 3433465 2057505 328949 1364812"
          },
          {
            "ref": "b",
            "text": "The register lists site-2091174-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 1515900: One director worried that changing the entrance would make the building harder to find. 9135288: When the rain stopped, the younger volunteers carried every box back inside. 9139341: One director worried that changing the entrance would make the building harder to find. 3582096 1431594 4084525 9814601 4553680 8289524"
          },
          {
            "ref": "c",
            "text": "The register lists site-2091174-02. 1684606: The manager cancelled the appointment and put the newspapers back on their original shelf. 59804: A month earlier, these changes would have seemed impossible to everyone in the room. 9014323: The new assistant was patient with callers and always let them explain what had happened. 7590165: The new assistant was patient with callers and always let them explain what had happened. 7458552 7863060"
          },
          {
            "ref": "d",
            "text": "The register lists site-2091174-03. 2877511: Older visitors wanted a bench beside the water so they could rest during the walk. 5638187: At first, the application arrived in a sealed envelope that someone left by the main door. 4926944: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 8820540 5214118 7749007 6570648 1398631 8150832 1443610 9099080 4653944 99189 8879581 3833929 9425853 4394406 6800373"
          },
          {
            "ref": "e",
            "text": "The register lists site-2091174-04. 6628351: A month earlier, these changes would have seemed impossible to everyone in the room. 3369549: A month earlier, these changes would have seemed impossible to everyone in the room. 2042370: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 7698059: People agreed to keep detailed records and come back before the end of the month. 9642127 7521527"
          },
          {
            "ref": "f",
            "text": "The register lists site-2091174-05. 5350099: Older visitors wanted a bench beside the water so they could rest during the walk. 5574053: The new assistant was patient with callers and always let them explain what had happened. 1793761: The night staff disagreed with the decision and asked the director to leave the gate open. 9033623 3983970 9104006 2451269 3211721 9569410 4511983 6084657 4019185 592981 9842310 5150966 1733376 6744291 2011816"
          },
          {
            "ref": "g",
            "text": "The register lists site-2091174-06. 9001087: When the rain stopped, the younger volunteers carried every box back inside. 5410927: People agreed to keep detailed records and come back before the end of the month. 7250752: Several neighbours hoped to share the equipment, although the old timetable made that hard. 968062: At first, the application arrived in a sealed envelope that someone left by the main door. 8165111 838588 937200"
          },
          {
            "ref": "h",
            "text": "The register lists site-2091174-07. 8607846: During the second visit, each child received a card with a picture of the garden. 2999970: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 9631156: During the second visit, each child received a card with a picture of the garden. 2181198 9716769 2346178 7935191 2122454 5804361 4732723 521025 5094031 8076901 5753385 4268708 1710619 5170186 6647832 4245842"
          },
          {
            "ref": "i",
            "text": "The register lists site-2091174-08. 4294199: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9554008: One director worried that changing the entrance would make the building harder to find. 5211494: The night staff disagreed with the decision and asked the director to leave the gate open. 5426174 379184 3214229 6232054 1386374 1079898 4185845 3240322 5199168 2969995 9562470 2374671 2297594 9487501 4150992 4793873 3992584"
          },
          {
            "ref": "j",
            "text": "The register lists site-2091174-09. 1741336: After lunch, visitors could examine the notes next to the window near the staircase. 4281875: Before the holidays, the committee asked residents to write one observation on a postcard. 8441156: Several neighbours hoped to share the equipment, although the old timetable made that hard. 6869352: One director worried that changing the entrance would make the building harder to find. 9624963 7423690 2756370 7882514"
          },
          {
            "ref": "k",
            "text": "The register lists site-2091174-10. 8461227: At first, the application arrived in a sealed envelope that someone left by the main door. 6090982: A month earlier, these changes would have seemed impossible to everyone in the room. 9635889: During the second visit, each child received a card with a picture of the garden. 8525837 2174551 4338787 3826931 921355 7858551 8107112 6221757 3539275 2630569 349220 8484466 9052088 2411844 1856718 6972286"
          }
        ]
      }
    ],
    "target_competencies": [
      "R01",
      "R02",
      "R03",
      "R04",
      "R05",
      "R06",
      "R07",
      "R08",
      "R09"
    ],
    "segment": "passage_suitability",
    "_http_reserve": 4
  }
}
```

### 2026-12-31 04:29:22 +0330 · passage_suitability · decoded-response

[Event 12](events/000012-20261231-042922+0330-passage_suitability-decoded-response.json)

```
{
  "passage_version": "fb44b6333baf3df6a5baa933b71f0cbfea589139bfb7eabe8f367044797aa6ec",
  "competencies": [
    {
      "competency": "R01",
      "suitability": "strong",
      "sentence_ids": [
        "a1"
      ],
      "potential_concepts": [
        "Fixture content for R01"
      ],
      "justification": "Fixture passages supply the requisite material.",
      "viable_families": [
        "MULTIPLE_CHOICE"
      ]
    },
    {
      "competency": "R02",
      "suitability": "strong",
      "sentence_ids": [
        "a1"
      ],
      "potential_concepts": [
        "Fixture content for R02"
      ],
      "justification": "Fixture passages supply the requisite material.",
      "viable_families": [
        "SHORT_ANSWER",
        "SENTENCE_COMPLETION",
        "MULTIPLE_CHOICE",
        "TRUE_FALSE_NOT_GIVEN"
      ]
    },
    {
      "competency": "R03",
      "suitability": "strong",
      "sentence_ids": [
        "a1"
      ],
      "potential_concepts": [
        "Fixture content for R03"
      ],
      "justification": "Fixture passages supply the requisite material.",
      "viable_families": [
        "SHORT_ANSWER",
        "SENTENCE_COMPLETION",
        "VOCABULARY_IN_CONTEXT",
        "MULTIPLE_CHOICE"
      ]
    },
    {
      "competency": "R04",
      "suitability": "strong",
      "sentence_ids": [
        "a1"
      ],
      "potential_concepts": [
        "Fixture content for R04"
      ],
      "justification": "Fixture passages supply the requisite material.",
      "viable_families": [
        "MULTIPLE_CHOICE",
        "MATCHING_SENTENCE_ENDINGS"
      ]
    },
    {
      "competency": "R05",
      "suitability": "strong",
      "sentence_ids": [
        "a1"
      ],
      "potential_concepts": [
        "Fixture content for R05"
      ],
      "justification": "Fixture passages supply the requisite material.",
      "viable_families": [
        "MULTIPLE_CHOICE",
        "MATCHING_SENTENCE_ENDINGS"
      ]
    },
    {
      "competency": "R06",
      "suitability": "strong",
      "sentence_ids": [
        "a1"
      ],
      "potential_concepts": [
        "Fixture content for R06"
      ],
      "justification": "Fixture passages supply the requisite material.",
      "viable_families": [
        "REFERENCE_IDENTIFICATION",
        "MATCHING_SENTENCE_ENDINGS"
      ]
    },
    {
      "competency": "R07",
      "suitability": "strong",
      "sentence_ids": [
        "a1"
      ],
      "potential_concepts": [
        "Fixture content for R07"
      ],
      "justification": "Fixture passages supply the requisite material.",
      "viable_families": [
        "MULTIPLE_CHOICE",
        "TRUE_FALSE_NOT_GIVEN",
        "YES_NO_NOT_GIVEN"
      ]
    },
    {
      "competency": "R08",
      "suitability": "strong",
      "sentence_ids": [
        "a1"
      ],
      "potential_concepts": [
        "Fixture content for R08"
      ],
      "justification": "Fixture passages supply the requisite material.",
      "viable_families": [
        "SHORT_ANSWER",
        "SENTENCE_COMPLETION",
        "MULTIPLE_CHOICE",
        "TRUE_FALSE_NOT_GIVEN",
        "YES_NO_NOT_GIVEN",
        "MATCHING_SENTENCE_ENDINGS"
      ]
    },
    {
      "competency": "R09",
      "suitability": "strong",
      "sentence_ids": [
        "a1",
        "k5"
      ],
      "potential_concepts": [
        "Fixture content for R09"
      ],
      "justification": "Fixture passages supply the requisite material.",
      "viable_families": [
        "MULTIPLE_CHOICE"
      ]
    }
  ]
}
```

### 2026-12-31 04:29:22 +0330 · passage_suitability · validated-response

[Event 13](events/000013-20261231-042922+0330-passage_suitability-validated-response.json)

```
{
  "passage_version": "fb44b6333baf3df6a5baa933b71f0cbfea589139bfb7eabe8f367044797aa6ec",
  "opportunities": [],
  "verdicts": [],
  "conflicts": [],
  "passage_repairs": [],
  "passage_issue": null,
  "metadata_errors": [],
  "competencies": [
    {
      "competency": "R01",
      "suitability": "strong",
      "sentence_ids": [
        "a1"
      ],
      "potential_concepts": [
        "Fixture content for R01"
      ],
      "justification": "Fixture passages supply the requisite material.",
      "viable_families": [
        "MULTIPLE_CHOICE"
      ]
    },
    {
      "competency": "R02",
      "suitability": "strong",
      "sentence_ids": [
        "a1"
      ],
      "potential_concepts": [
        "Fixture content for R02"
      ],
      "justification": "Fixture passages supply the requisite material.",
      "viable_families": [
        "SHORT_ANSWER",
        "SENTENCE_COMPLETION",
        "MULTIPLE_CHOICE",
        "TRUE_FALSE_NOT_GIVEN"
      ]
    },
    {
      "competency": "R03",
      "suitability": "strong",
      "sentence_ids": [
        "a1"
      ],
      "potential_concepts": [
        "Fixture content for R03"
      ],
      "justification": "Fixture passages supply the requisite material.",
      "viable_families": [
        "SHORT_ANSWER",
        "SENTENCE_COMPLETION",
        "VOCABULARY_IN_CONTEXT",
        "MULTIPLE_CHOICE"
      ]
    },
    {
      "competency": "R04",
      "suitability": "strong",
      "sentence_ids": [
        "a1"
      ],
      "potential_concepts": [
        "Fixture content for R04"
      ],
      "justification": "Fixture passages supply the requisite material.",
      "viable_families": [
        "MULTIPLE_CHOICE",
        "MATCHING_SENTENCE_ENDINGS"
      ]
    },
    {
      "competency": "R05",
      "suitability": "strong",
      "sentence_ids": [
        "a1"
      ],
      "potential_concepts": [
        "Fixture content for R05"
      ],
      "justification": "Fixture passages supply the requisite material.",
      "viable_families": [
        "MULTIPLE_CHOICE",
        "MATCHING_SENTENCE_ENDINGS"
      ]
    },
    {
      "competency": "R06",
      "suitability": "strong",
      "sentence_ids": [
        "a1"
      ],
      "potential_concepts": [
        "Fixture content for R06"
      ],
      "justification": "Fixture passages supply the requisite material.",
      "viable_families": [
        "REFERENCE_IDENTIFICATION",
        "MATCHING_SENTENCE_ENDINGS"
      ]
    },
    {
      "competency": "R07",
      "suitability": "strong",
      "sentence_ids": [
        "a1"
      ],
      "potential_concepts": [
        "Fixture content for R07"
      ],
      "justification": "Fixture passages supply the requisite material.",
      "viable_families": [
        "MULTIPLE_CHOICE",
        "TRUE_FALSE_NOT_GIVEN",
        "YES_NO_NOT_GIVEN"
      ]
    },
    {
      "competency": "R08",
      "suitability": "strong",
      "sentence_ids": [
        "a1"
      ],
      "potential_concepts": [
        "Fixture content for R08"
      ],
      "justification": "Fixture passages supply the requisite material.",
      "viable_families": [
        "SHORT_ANSWER",
        "SENTENCE_COMPLETION",
        "MULTIPLE_CHOICE",
        "TRUE_FALSE_NOT_GIVEN",
        "YES_NO_NOT_GIVEN",
        "MATCHING_SENTENCE_ENDINGS"
      ]
    },
    {
      "competency": "R09",
      "suitability": "strong",
      "sentence_ids": [
        "a1",
        "k5"
      ],
      "potential_concepts": [
        "Fixture content for R09"
      ],
      "justification": "Fixture passages supply the requisite material.",
      "viable_families": [
        "MULTIPLE_CHOICE"
      ]
    }
  ]
}
```

### 2026-12-31 04:29:22 +0330 · passage_suitability · suitability-record-validation

[Event 15](events/000015-20261231-042922+0330-passage_suitability-suitability-record-validation.json)

```
{
  "attempt": 1,
  "passage_version": "fb44b6333baf3df6a5baa933b71f0cbfea589139bfb7eabe8f367044797aa6ec",
  "valid": {
    "R01": {
      "competency": "R01",
      "suitability": "strong",
      "sentence_ids": [
        "a1"
      ],
      "potential_concepts": [
        "Fixture content for R01"
      ],
      "justification": "Fixture passages supply the requisite material.",
      "viable_families": [
        "MULTIPLE_CHOICE"
      ]
    },
    "R02": {
      "competency": "R02",
      "suitability": "strong",
      "sentence_ids": [
        "a1"
      ],
      "potential_concepts": [
        "Fixture content for R02"
      ],
      "justification": "Fixture passages supply the requisite material.",
      "viable_families": [
        "SHORT_ANSWER",
        "SENTENCE_COMPLETION",
        "MULTIPLE_CHOICE",
        "TRUE_FALSE_NOT_GIVEN"
      ]
    },
    "R03": {
      "competency": "R03",
      "suitability": "strong",
      "sentence_ids": [
        "a1"
      ],
      "potential_concepts": [
        "Fixture content for R03"
      ],
      "justification": "Fixture passages supply the requisite material.",
      "viable_families": [
        "SHORT_ANSWER",
        "SENTENCE_COMPLETION",
        "VOCABULARY_IN_CONTEXT",
        "MULTIPLE_CHOICE"
      ]
    },
    "R04": {
      "competency": "R04",
      "suitability": "strong",
      "sentence_ids": [
        "a1"
      ],
      "potential_concepts": [
        "Fixture content for R04"
      ],
      "justification": "Fixture passages supply the requisite material.",
      "viable_families": [
        "MULTIPLE_CHOICE",
        "MATCHING_SENTENCE_ENDINGS"
      ]
    },
    "R05": {
      "competency": "R05",
      "suitability": "strong",
      "sentence_ids": [
        "a1"
      ],
      "potential_concepts": [
        "Fixture content for R05"
      ],
      "justification": "Fixture passages supply the requisite material.",
      "viable_families": [
        "MULTIPLE_CHOICE",
        "MATCHING_SENTENCE_ENDINGS"
      ]
    },
    "R06": {
      "competency": "R06",
      "suitability": "strong",
      "sentence_ids": [
        "a1"
      ],
      "potential_concepts": [
        "Fixture content for R06"
      ],
      "justification": "Fixture passages supply the requisite material.",
      "viable_families": [
        "REFERENCE_IDENTIFICATION",
        "MATCHING_SENTENCE_ENDINGS"
      ]
    },
    "R07": {
      "competency": "R07",
      "suitability": "strong",
      "sentence_ids": [
        "a1"
      ],
      "potential_concepts": [
        "Fixture content for R07"
      ],
      "justification": "Fixture passages supply the requisite material.",
      "viable_families": [
        "MULTIPLE_CHOICE",
        "TRUE_FALSE_NOT_GIVEN",
        "YES_NO_NOT_GIVEN"
      ]
    },
    "R08": {
      "competency": "R08",
      "suitability": "strong",
      "sentence_ids": [
        "a1"
      ],
      "potential_concepts": [
        "Fixture content for R08"
      ],
      "justification": "Fixture passages supply the requisite material.",
      "viable_families": [
        "SHORT_ANSWER",
        "SENTENCE_COMPLETION",
        "MULTIPLE_CHOICE",
        "TRUE_FALSE_NOT_GIVEN",
        "YES_NO_NOT_GIVEN",
        "MATCHING_SENTENCE_ENDINGS"
      ]
    },
    "R09": {
      "competency": "R09",
      "suitability": "strong",
      "sentence_ids": [
        "a1",
        "k5"
      ],
      "potential_concepts": [
        "Fixture content for R09"
      ],
      "justification": "Fixture passages supply the requisite material.",
      "viable_families": [
        "MULTIPLE_CHOICE"
      ]
    }
  },
  "defects": [],
  "automatic_corrections": [],
  "retained": [
    "R01",
    "R02",
    "R03",
    "R04",
    "R05",
    "R06",
    "R07",
    "R08",
    "R09"
  ],
  "unknown": []
}
```

### 2026-12-31 04:29:22 +0330 · passage_suitability · suitability-disposition

[Event 16](events/000016-20261231-042922+0330-passage_suitability-suitability-disposition.json)

```
{
  "passage_version": "fb44b6333baf3df6a5baa933b71f0cbfea589139bfb7eabe8f367044797aa6ec",
  "findings": [
    {
      "competency": "R02",
      "suitability": "strong",
      "sentence_ids": [
        "a1"
      ],
      "potential_concepts": [
        "Fixture content for R02"
      ],
      "justification": "Fixture passages supply the requisite material.",
      "viable_families": [
        "SHORT_ANSWER",
        "SENTENCE_COMPLETION",
        "MULTIPLE_CHOICE",
        "TRUE_FALSE_NOT_GIVEN"
      ],
      "compatible_families": [
        "SHORT_ANSWER",
        "SENTENCE_COMPLETION",
        "MULTIPLE_CHOICE",
        "TRUE_FALSE_NOT_GIVEN"
      ],
      "evidence_paragraph_refs": [
        "a"
      ]
    },
    {
      "competency": "R03",
      "suitability": "strong",
      "sentence_ids": [
        "a1"
      ],
      "potential_concepts": [
        "Fixture content for R03"
      ],
      "justification": "Fixture passages supply the requisite material.",
      "viable_families": [
        "SHORT_ANSWER",
        "SENTENCE_COMPLETION",
        "VOCABULARY_IN_CONTEXT",
        "MULTIPLE_CHOICE"
      ],
      "compatible_families": [
        "SHORT_ANSWER",
        "SENTENCE_COMPLETION",
        "VOCABULARY_IN_CONTEXT",
        "MULTIPLE_CHOICE"
      ],
      "evidence_paragraph_refs": [
        "a"
      ]
    },
    {
      "competency": "R06",
      "suitability": "strong",
      "sentence_ids": [
        "a1"
      ],
      "potential_concepts": [
        "Fixture content for R06"
      ],
      "justification": "Fixture passages supply the requisite material.",
      "viable_families": [
        "REFERENCE_IDENTIFICATION",
        "MATCHING_SENTENCE_ENDINGS"
      ],
      "compatible_families": [
        "REFERENCE_IDENTIFICATION",
        "MATCHING_SENTENCE_ENDINGS"
      ],
      "evidence_paragraph_refs": [
        "a"
      ]
    },
    {
      "competency": "R01",
      "suitability": "strong",
      "sentence_ids": [
        "a1"
      ],
      "potential_concepts": [
        "Fixture content for R01"
      ],
      "justification": "Fixture passages supply the requisite material.",
      "viable_families": [
        "MULTIPLE_CHOICE"
      ],
      "compatible_families": [
        "MULTIPLE_CHOICE"
      ],
      "evidence_paragraph_refs": [
        "a"
      ]
    },
    {
      "competency": "R04",
      "suitability": "strong",
      "sentence_ids": [
        "a1"
      ],
      "potential_concepts": [
        "Fixture content for R04"
      ],
      "justification": "Fixture passages supply the requisite material.",
      "viable_families": [
        "MULTIPLE_CHOICE",
        "MATCHING_SENTENCE_ENDINGS"
      ],
      "compatible_families": [
        "MULTIPLE_CHOICE",
        "MATCHING_SENTENCE_ENDINGS"
      ],
      "evidence_paragraph_refs": [
        "a"
      ]
    },
    {
      "competency": "R08",
      "suitability": "strong",
      "sentence_ids": [
        "a1"
      ],
      "potential_concepts": [
        "Fixture content for R08"
      ],
      "justification": "Fixture passages supply the requisite material.",
      "viable_families": [
        "SHORT_ANSWER",
        "SENTENCE_COMPLETION",
        "MULTIPLE_CHOICE",
        "TRUE_FALSE_NOT_GIVEN",
        "YES_NO_NOT_GIVEN",
        "MATCHING_SENTENCE_ENDINGS"
      ],
      "compatible_families": [
        "SHORT_ANSWER",
        "SENTENCE_COMPLETION",
        "MULTIPLE_CHOICE",
        "TRUE_FALSE_NOT_GIVEN",
        "YES_NO_NOT_GIVEN",
        "MATCHING_SENTENCE_ENDINGS"
      ],
      "evidence_paragraph_refs": [
        "a"
      ]
    },
    {
      "competency": "R07",
      "suitability": "strong",
      "sentence_ids": [
        "a1"
      ],
      "potential_concepts": [
        "Fixture content for R07"
      ],
      "justification": "Fixture passages supply the requisite material.",
      "viable_families": [
        "MULTIPLE_CHOICE",
        "TRUE_FALSE_NOT_GIVEN",
        "YES_NO_NOT_GIVEN"
      ],
      "compatible_families": [
        "MULTIPLE_CHOICE",
        "TRUE_FALSE_NOT_GIVEN",
        "YES_NO_NOT_GIVEN"
      ],
      "evidence_paragraph_refs": [
        "a"
      ]
    },
    {
      "competency": "R09",
      "suitability": "strong",
      "sentence_ids": [
        "a1",
        "k5"
      ],
      "potential_concepts": [
        "Fixture content for R09"
      ],
      "justification": "Fixture passages supply the requisite material.",
      "viable_families": [
        "MULTIPLE_CHOICE"
      ],
      "compatible_families": [
        "MULTIPLE_CHOICE"
      ],
      "evidence_paragraph_refs": [
        "a",
        "k"
      ]
    },
    {
      "competency": "R05",
      "suitability": "strong",
      "sentence_ids": [
        "a1"
      ],
      "potential_concepts": [
        "Fixture content for R05"
      ],
      "justification": "Fixture passages supply the requisite material.",
      "viable_families": [
        "MULTIPLE_CHOICE",
        "MATCHING_SENTENCE_ENDINGS"
      ],
      "compatible_families": [
        "MULTIPLE_CHOICE",
        "MATCHING_SENTENCE_ENDINGS"
      ],
      "evidence_paragraph_refs": [
        "a"
      ]
    }
  ],
  "retained": [
    "R01",
    "R02",
    "R03",
    "R04",
    "R05",
    "R06",
    "R07",
    "R08",
    "R09"
  ],
  "unknown": [],
  "reason": "complete",
  "discovery": "guided",
  "remaining_stage_attempts": {
    "passage_suitability": 2,
    "question_feasibility": 3,
    "opportunity_review": 3
  },
  "reserved_downstream_calls": 6,
  "global_operations_remaining": 12,
  "global_http_requests_remaining": 14
}
```

### 2026-12-31 04:29:23 +0330 · passage · passage-retained

[Event 31](events/000031-20261231-042923+0330-passage-passage-retained.json)

```
{
  "passage_version": "fb44b6333baf3df6a5baa933b71f0cbfea589139bfb7eabe8f367044797aa6ec",
  "reason": "approved_opportunities_satisfy_blueprint"
}
```

### 2026-12-31 04:29:23 +0330 · passage · passage-frozen

[Event 33](events/000033-20261231-042923+0330-passage-passage-frozen.json)

```
[
  {
    "slot": "passage-a",
    "title": "site-2091174",
    "paragraphs": [
      {
        "ref": "a",
        "text": "The register lists site-2091174-00, site-2091174-01, site-2091174-alternate. 737168: One director worried that changing the entrance would make the building harder to find. 7970196: Older visitors wanted a bench beside the water so they could rest during the walk. 8637732: The new assistant was patient with callers and always let them explain what had happened. 2875501 3803298 6136698 1223997 6568454 3477864 8309618 5421271 3521166 407465 3759172 3433465 2057505 328949 1364812"
      },
      {
        "ref": "b",
        "text": "The register lists site-2091174-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 1515900: One director worried that changing the entrance would make the building harder to find. 9135288: When the rain stopped, the younger volunteers carried every box back inside. 9139341: One director worried that changing the entrance would make the building harder to find. 3582096 1431594 4084525 9814601 4553680 8289524"
      },
      {
        "ref": "c",
        "text": "The register lists site-2091174-02. 1684606: The manager cancelled the appointment and put the newspapers back on their original shelf. 59804: A month earlier, these changes would have seemed impossible to everyone in the room. 9014323: The new assistant was patient with callers and always let them explain what had happened. 7590165: The new assistant was patient with callers and always let them explain what had happened. 7458552 7863060"
      },
      {
        "ref": "d",
        "text": "The register lists site-2091174-03. 2877511: Older visitors wanted a bench beside the water so they could rest during the walk. 5638187: At first, the application arrived in a sealed envelope that someone left by the main door. 4926944: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 8820540 5214118 7749007 6570648 1398631 8150832 1443610 9099080 4653944 99189 8879581 3833929 9425853 4394406 6800373"
      },
      {
        "ref": "e",
        "text": "The register lists site-2091174-04. 6628351: A month earlier, these changes would have seemed impossible to everyone in the room. 3369549: A month earlier, these changes would have seemed impossible to everyone in the room. 2042370: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 7698059: People agreed to keep detailed records and come back before the end of the month. 9642127 7521527"
      },
      {
        "ref": "f",
        "text": "The register lists site-2091174-05. 5350099: Older visitors wanted a bench beside the water so they could rest during the walk. 5574053: The new assistant was patient with callers and always let them explain what had happened. 1793761: The night staff disagreed with the decision and asked the director to leave the gate open. 9033623 3983970 9104006 2451269 3211721 9569410 4511983 6084657 4019185 592981 9842310 5150966 1733376 6744291 2011816"
      },
      {
        "ref": "g",
        "text": "The register lists site-2091174-06. 9001087: When the rain stopped, the younger volunteers carried every box back inside. 5410927: People agreed to keep detailed records and come back before the end of the month. 7250752: Several neighbours hoped to share the equipment, although the old timetable made that hard. 968062: At first, the application arrived in a sealed envelope that someone left by the main door. 8165111 838588 937200"
      },
      {
        "ref": "h",
        "text": "The register lists site-2091174-07. 8607846: During the second visit, each child received a card with a picture of the garden. 2999970: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 9631156: During the second visit, each child received a card with a picture of the garden. 2181198 9716769 2346178 7935191 2122454 5804361 4732723 521025 5094031 8076901 5753385 4268708 1710619 5170186 6647832 4245842"
      },
      {
        "ref": "i",
        "text": "The register lists site-2091174-08. 4294199: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9554008: One director worried that changing the entrance would make the building harder to find. 5211494: The night staff disagreed with the decision and asked the director to leave the gate open. 5426174 379184 3214229 6232054 1386374 1079898 4185845 3240322 5199168 2969995 9562470 2374671 2297594 9487501 4150992 4793873 3992584"
      },
      {
        "ref": "j",
        "text": "The register lists site-2091174-09. 1741336: After lunch, visitors could examine the notes next to the window near the staircase. 4281875: Before the holidays, the committee asked residents to write one observation on a postcard. 8441156: Several neighbours hoped to share the equipment, although the old timetable made that hard. 6869352: One director worried that changing the entrance would make the building harder to find. 9624963 7423690 2756370 7882514"
      },
      {
        "ref": "k",
        "text": "The register lists site-2091174-10. 8461227: At first, the application arrived in a sealed envelope that someone left by the main door. 6090982: A month earlier, these changes would have seemed impossible to everyone in the room. 9635889: During the second visit, each child received a card with a picture of the garden. 8525837 2174551 4338787 3826931 921355 7858551 8107112 6221757 3539275 2630569 349220 8484466 9052088 2411844 1856718 6972286"
      }
    ]
  }
]
```

## Question generation

### 2026-12-31 04:29:22 +0330 · question_feasibility · operation-started

[Event 18](events/000018-20261231-042922+0330-question_feasibility-operation-started.json)

```
{
  "module_id": "5ca447cc-fcbf-46e5-bc07-ce0b6dd654cb",
  "operation": "generate",
  "request": {
    "passage_version": "fb44b6333baf3df6a5baa933b71f0cbfea589139bfb7eabe8f367044797aa6ec",
    "title": "site-2091174",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "text": "The register lists site-2091174-00, site-2091174-01, site-2091174-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "text": "737168: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "text": "7970196: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "text": "8637732: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "text": "2875501 3803298 6136698 1223997 6568454 3477864 8309618 5421271 3521166 407465 3759172 3433465 2057505 328949 1364812"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "text": "The register lists site-2091174-03."
      },
      {
        "id": "b2",
        "paragraph": "b",
        "text": "It is open."
      },
      {
        "id": "b3",
        "paragraph": "b",
        "text": "The cabinet and the ledger are locked, and the noticeboard is covered."
      },
      {
        "id": "b4",
        "paragraph": "b",
        "text": "1515900: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "text": "9135288: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "text": "9139341: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "text": "3582096 1431594 4084525 9814601 4553680 8289524"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "text": "The register lists site-2091174-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "text": "1684606: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "text": "59804: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "text": "9014323: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "text": "7590165: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "text": "7458552 7863060"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "text": "The register lists site-2091174-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "text": "2877511: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "text": "5638187: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "text": "4926944: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "text": "8820540 5214118 7749007 6570648 1398631 8150832 1443610 9099080 4653944 99189 8879581 3833929 9425853 4394406 6800373"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "text": "The register lists site-2091174-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "text": "6628351: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "text": "3369549: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "text": "2042370: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "text": "7698059: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "e6",
        "paragraph": "e",
        "text": "9642127 7521527"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "text": "The register lists site-2091174-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "text": "5350099: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "text": "5574053: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "text": "1793761: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "text": "9033623 3983970 9104006 2451269 3211721 9569410 4511983 6084657 4019185 592981 9842310 5150966 1733376 6744291 2011816"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "text": "The register lists site-2091174-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "text": "9001087: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "text": "5410927: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "text": "7250752: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "text": "968062: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "text": "8165111 838588 937200"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "text": "The register lists site-2091174-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "text": "8607846: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "text": "2999970: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "text": "9631156: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "text": "2181198 9716769 2346178 7935191 2122454 5804361 4732723 521025 5094031 8076901 5753385 4268708 1710619 5170186 6647832 4245842"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "text": "The register lists site-2091174-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "text": "4294199: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "text": "9554008: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "text": "5211494: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "text": "5426174 379184 3214229 6232054 1386374 1079898 4185845 3240322 5199168 2969995 9562470 2374671 2297594 9487501 4150992 4793873 3992584"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "text": "The register lists site-2091174-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "text": "1741336: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "text": "4281875: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "text": "8441156: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "text": "6869352: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "j6",
        "paragraph": "j",
        "text": "9624963 7423690 2756370 7882514"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "text": "The register lists site-2091174-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "text": "8461227: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "text": "6090982: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "text": "9635889: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "text": "8525837 2174551 4338787 3826931 921355 7858551 8107112 6221757 3539275 2630569 349220 8484466 9052088 2411844 1856718 6972286"
      }
    ],
    "blueprint": {
      "id": "B2",
      "version": "2.6.0",
      "competency_version": "1.0.0",
      "intended_use": "full module",
      "target_band": "B2",
      "passage_count": 1,
      "scoring_unit_count": 10,
      "min_scoring_unit_count": 8,
      "require_independent_passages": true,
      "passage_specs": [
        {
          "difficulty_ranges": {
            "A2": {
              "min": 2,
              "max": 4
            },
            "B1": {
              "min": 1,
              "max": 3
            },
            "B2": {
              "min": 1,
              "max": 3
            },
            "C1": {
              "min": 1,
              "max": 2
            },
            "C2": {
              "min": 1,
              "max": 3
            }
          },
          "paragraphs": {
            "min": 7,
            "max": 11
          },
          "band": "B2",
          "count": 1,
          "scoring_units_per_passage": 10,
          "words": {
            "min": 600,
            "max": 950,
            "target": 750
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
          "complexity": "Include accessible explicit details throughout the passage alongside nuanced claims, qualifications and perspectives that support C1 and C2 reading demands.",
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
          "allowed_families": [
            "SHORT_ANSWER",
            "SENTENCE_COMPLETION",
            "VOCABULARY_IN_CONTEXT",
            "REFERENCE_IDENTIFICATION",
            "MULTIPLE_CHOICE",
            "TRUE_FALSE_NOT_GIVEN",
            "YES_NO_NOT_GIVEN",
            "MATCHING_SENTENCE_ENDINGS"
          ],
          "extractive_max_words": {
            "SHORT_ANSWER": 12,
            "SENTENCE_COMPLETION": 12
          }
        }
      ],
      "min_distinct_competencies": 6,
      "min_distinct_families": 2,
      "max_multiple_choice_units": 6,
      "extractive_units": {
        "min": 0,
        "max": 4
      },
      "evidence_minimum": {
        "anchored_spans_per_answer": 1,
        "separated_spans_for_R09": 2,
        "not_given_scope": "all_paragraphs"
      }
    },
    "assessment_contract": {
      "scoring_units": 10,
      "minimum_scoring_units": 8,
      "difficulty_ranges": {
        "A2": {
          "min": 2,
          "max": 4
        },
        "B1": {
          "min": 1,
          "max": 3
        },
        "B2": {
          "min": 1,
          "max": 3
        },
        "C1": {
          "min": 1,
          "max": 2
        },
        "C2": {
          "min": 1,
          "max": 3
        }
      },
      "minimum_distinct_competencies": 6,
      "competencies": {
        "R02": {
          "operation": "Locate or paraphrase information expressly stated in the passage.",
          "families": [
            "SHORT_ANSWER",
            "SENTENCE_COMPLETION",
            "MULTIPLE_CHOICE",
            "TRUE_FALSE_NOT_GIVEN"
          ]
        },
        "R03": {
          "operation": "Use surrounding language to determine the intended sense of a word or phrase.",
          "families": [
            "SHORT_ANSWER",
            "SENTENCE_COMPLETION",
            "VOCABULARY_IN_CONTEXT",
            "MULTIPLE_CHOICE"
          ]
        },
        "R06": {
          "operation": "Resolve a referring expression or interpret a cohesive link.",
          "families": [
            "REFERENCE_IDENTIFICATION",
            "MATCHING_SENTENCE_ENDINGS"
          ]
        },
        "R01": {
          "operation": "Identify the main message or summarize the text as a whole.",
          "families": [
            "MULTIPLE_CHOICE"
          ]
        },
        "R04": {
          "operation": "Derive a warranted implication from textual clues.",
          "families": [
            "MULTIPLE_CHOICE",
            "MATCHING_SENTENCE_ENDINGS"
          ]
        },
        "R08": {
          "operation": "Explain the relationship between a claim, reason, and evidence using the text.",
          "families": [
            "SHORT_ANSWER",
            "SENTENCE_COMPLETION",
            "MULTIPLE_CHOICE",
            "TRUE_FALSE_NOT_GIVEN",
            "YES_NO_NOT_GIVEN",
            "MATCHING_SENTENCE_ENDINGS"
          ]
        },
        "R07": {
          "operation": "Identify the author's position or communicative intent from textual evidence.",
          "families": [
            "MULTIPLE_CHOICE",
            "TRUE_FALSE_NOT_GIVEN",
            "YES_NO_NOT_GIVEN"
          ]
        },
        "R09": {
          "operation": "Integrate information from separated parts of the same passage into a single supported interpretation.",
          "families": [
            "MULTIPLE_CHOICE"
          ]
        },
        "R05": {
          "operation": "Identify the function, order, or relationship of parts of the discourse.",
          "families": [
            "MULTIPLE_CHOICE",
            "MATCHING_SENTENCE_ENDINGS"
          ]
        }
      },
      "max_multiple_choice": 6,
      "minimum_families": 2,
      "family_answers": {
        "SHORT_ANSWER": "One uniquely supported contiguous extract answering a single request. A count question must accept the exact count alone. For a count and a separate time or other detail, ask for one coherent passage description or use a compatible selection family.",
        "SENTENCE_COMPLETION": "One contiguous passage extract containing only the words in the gap.",
        "VOCABULARY_IN_CONTEXT": "One concise keyed sense in the same grammatical role as the expression. Plan three plausible competing senses.",
        "REFERENCE_IDENTIFICATION": "Use null answer. Supply the reference kind, exact target and exact, complete antecedent of up to 8 words, each with its actual sentence ID. Where a phrase repeats in its sentence, give an exact enclosing excerpt that singles out the occurrence. Give the grammatical or discourse link and check three distinct, eliminable alternatives.",
        "MULTIPLE_CHOICE": "One passage-supported keyed option text. Plan three plausible alternatives.",
        "TRUE_FALSE_NOT_GIVEN": "TRUE for explicit support of a factual proposition, FALSE for contradiction of the same proposition, or NOT_GIVEN when neither holds anywhere in the passage.",
        "YES_NO_NOT_GIVEN": "YES for the writer's endorsement, NO for an incompatible writer position, or NOT_GIVEN when the passage establishes neither. Distinguish reported views.",
        "MATCHING_SENTENCE_ENDINGS": "One keyed ending per stem in a shared bank. Check that the entire completed sentence is grammatical and supported."
      },
      "grouped_families": [
        "MATCHING_SENTENCE_ENDINGS"
      ],
      "standalone_judgment_families": [
        "TRUE_FALSE_NOT_GIVEN",
        "YES_NO_NOT_GIVEN"
      ],
      "extractive_units": {
        "min": 0,
        "max": 4
      },
      "preferences": {
        "multiple_choice": 3,
        "minimum_families": 3,
        "extractive_units": {
          "min": 1,
          "max": 3
        }
      },
      "extractive_word_limits": {
        "SHORT_ANSWER": 12,
        "SENTENCE_COMPLETION": 12
      },
      "evidence_minimum": {
        "anchored_spans_per_answer": 1,
        "separated_spans_for_R09": 2,
        "not_given_scope": "all_paragraphs"
      }
    },
    "competency_suitability": [
      {
        "competency": "R02",
        "suitability": "strong",
        "sentence_ids": [
          "a1"
        ],
        "potential_concepts": [
          "Fixture content for R02"
        ],
        "justification": "Fixture passages supply the requisite material.",
        "viable_families": [
          "SHORT_ANSWER",
          "SENTENCE_COMPLETION",
          "MULTIPLE_CHOICE",
          "TRUE_FALSE_NOT_GIVEN"
        ],
        "compatible_families": [
          "SHORT_ANSWER",
          "SENTENCE_COMPLETION",
          "MULTIPLE_CHOICE",
          "TRUE_FALSE_NOT_GIVEN"
        ],
        "evidence_paragraph_refs": [
          "a"
        ]
      },
      {
        "competency": "R03",
        "suitability": "strong",
        "sentence_ids": [
          "a1"
        ],
        "potential_concepts": [
          "Fixture content for R03"
        ],
        "justification": "Fixture passages supply the requisite material.",
        "viable_families": [
          "SHORT_ANSWER",
          "SENTENCE_COMPLETION",
          "VOCABULARY_IN_CONTEXT",
          "MULTIPLE_CHOICE"
        ],
        "compatible_families": [
          "SHORT_ANSWER",
          "SENTENCE_COMPLETION",
          "VOCABULARY_IN_CONTEXT",
          "MULTIPLE_CHOICE"
        ],
        "evidence_paragraph_refs": [
          "a"
        ]
      },
      {
        "competency": "R06",
        "suitability": "strong",
        "sentence_ids": [
          "a1"
        ],
        "potential_concepts": [
          "Fixture content for R06"
        ],
        "justification": "Fixture passages supply the requisite material.",
        "viable_families": [
          "REFERENCE_IDENTIFICATION",
          "MATCHING_SENTENCE_ENDINGS"
        ],
        "compatible_families": [
          "REFERENCE_IDENTIFICATION",
          "MATCHING_SENTENCE_ENDINGS"
        ],
        "evidence_paragraph_refs": [
          "a"
        ]
      },
      {
        "competency": "R01",
        "suitability": "strong",
        "sentence_ids": [
          "a1"
        ],
        "potential_concepts": [
          "Fixture content for R01"
        ],
        "justification": "Fixture passages supply the requisite material.",
        "viable_families": [
          "MULTIPLE_CHOICE"
        ],
        "compatible_families": [
          "MULTIPLE_CHOICE"
        ],
        "evidence_paragraph_refs": [
          "a"
        ]
      },
      {
        "competency": "R04",
        "suitability": "strong",
        "sentence_ids": [
          "a1"
        ],
        "potential_concepts": [
          "Fixture content for R04"
        ],
        "justification": "Fixture passages supply the requisite material.",
        "viable_families": [
          "MULTIPLE_CHOICE",
          "MATCHING_SENTENCE_ENDINGS"
        ],
        "compatible_families": [
          "MULTIPLE_CHOICE",
          "MATCHING_SENTENCE_ENDINGS"
        ],
        "evidence_paragraph_refs": [
          "a"
        ]
      },
      {
        "competency": "R08",
        "suitability": "strong",
        "sentence_ids": [
          "a1"
        ],
        "potential_concepts": [
          "Fixture content for R08"
        ],
        "justification": "Fixture passages supply the requisite material.",
        "viable_families": [
          "SHORT_ANSWER",
          "SENTENCE_COMPLETION",
          "MULTIPLE_CHOICE",
          "TRUE_FALSE_NOT_GIVEN",
          "YES_NO_NOT_GIVEN",
          "MATCHING_SENTENCE_ENDINGS"
        ],
        "compatible_families": [
          "SHORT_ANSWER",
          "SENTENCE_COMPLETION",
          "MULTIPLE_CHOICE",
          "TRUE_FALSE_NOT_GIVEN",
          "YES_NO_NOT_GIVEN",
          "MATCHING_SENTENCE_ENDINGS"
        ],
        "evidence_paragraph_refs": [
          "a"
        ]
      },
      {
        "competency": "R07",
        "suitability": "strong",
        "sentence_ids": [
          "a1"
        ],
        "potential_concepts": [
          "Fixture content for R07"
        ],
        "justification": "Fixture passages supply the requisite material.",
        "viable_families": [
          "MULTIPLE_CHOICE",
          "TRUE_FALSE_NOT_GIVEN",
          "YES_NO_NOT_GIVEN"
        ],
        "compatible_families": [
          "MULTIPLE_CHOICE",
          "TRUE_FALSE_NOT_GIVEN",
          "YES_NO_NOT_GIVEN"
        ],
        "evidence_paragraph_refs": [
          "a"
        ]
      },
      {
        "competency": "R09",
        "suitability": "strong",
        "sentence_ids": [
          "a1",
          "k5"
        ],
        "potential_concepts": [
          "Fixture content for R09"
        ],
        "justification": "Fixture passages supply the requisite material.",
        "viable_families": [
          "MULTIPLE_CHOICE"
        ],
        "compatible_families": [
          "MULTIPLE_CHOICE"
        ],
        "evidence_paragraph_refs": [
          "a",
          "k"
        ]
      },
      {
        "competency": "R05",
        "suitability": "strong",
        "sentence_ids": [
          "a1"
        ],
        "potential_concepts": [
          "Fixture content for R05"
        ],
        "justification": "Fixture passages supply the requisite material.",
        "viable_families": [
          "MULTIPLE_CHOICE",
          "MATCHING_SENTENCE_ENDINGS"
        ],
        "compatible_families": [
          "MULTIPLE_CHOICE",
          "MATCHING_SENTENCE_ENDINGS"
        ],
        "evidence_paragraph_refs": [
          "a"
        ]
      }
    ],
    "_frozen_passages": [
      {
        "slot": "passage-a",
        "title": "site-2091174",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-2091174-00, site-2091174-01, site-2091174-alternate. 737168: One director worried that changing the entrance would make the building harder to find. 7970196: Older visitors wanted a bench beside the water so they could rest during the walk. 8637732: The new assistant was patient with callers and always let them explain what had happened. 2875501 3803298 6136698 1223997 6568454 3477864 8309618 5421271 3521166 407465 3759172 3433465 2057505 328949 1364812"
          },
          {
            "ref": "b",
            "text": "The register lists site-2091174-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 1515900: One director worried that changing the entrance would make the building harder to find. 9135288: When the rain stopped, the younger volunteers carried every box back inside. 9139341: One director worried that changing the entrance would make the building harder to find. 3582096 1431594 4084525 9814601 4553680 8289524"
          },
          {
            "ref": "c",
            "text": "The register lists site-2091174-02. 1684606: The manager cancelled the appointment and put the newspapers back on their original shelf. 59804: A month earlier, these changes would have seemed impossible to everyone in the room. 9014323: The new assistant was patient with callers and always let them explain what had happened. 7590165: The new assistant was patient with callers and always let them explain what had happened. 7458552 7863060"
          },
          {
            "ref": "d",
            "text": "The register lists site-2091174-03. 2877511: Older visitors wanted a bench beside the water so they could rest during the walk. 5638187: At first, the application arrived in a sealed envelope that someone left by the main door. 4926944: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 8820540 5214118 7749007 6570648 1398631 8150832 1443610 9099080 4653944 99189 8879581 3833929 9425853 4394406 6800373"
          },
          {
            "ref": "e",
            "text": "The register lists site-2091174-04. 6628351: A month earlier, these changes would have seemed impossible to everyone in the room. 3369549: A month earlier, these changes would have seemed impossible to everyone in the room. 2042370: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 7698059: People agreed to keep detailed records and come back before the end of the month. 9642127 7521527"
          },
          {
            "ref": "f",
            "text": "The register lists site-2091174-05. 5350099: Older visitors wanted a bench beside the water so they could rest during the walk. 5574053: The new assistant was patient with callers and always let them explain what had happened. 1793761: The night staff disagreed with the decision and asked the director to leave the gate open. 9033623 3983970 9104006 2451269 3211721 9569410 4511983 6084657 4019185 592981 9842310 5150966 1733376 6744291 2011816"
          },
          {
            "ref": "g",
            "text": "The register lists site-2091174-06. 9001087: When the rain stopped, the younger volunteers carried every box back inside. 5410927: People agreed to keep detailed records and come back before the end of the month. 7250752: Several neighbours hoped to share the equipment, although the old timetable made that hard. 968062: At first, the application arrived in a sealed envelope that someone left by the main door. 8165111 838588 937200"
          },
          {
            "ref": "h",
            "text": "The register lists site-2091174-07. 8607846: During the second visit, each child received a card with a picture of the garden. 2999970: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 9631156: During the second visit, each child received a card with a picture of the garden. 2181198 9716769 2346178 7935191 2122454 5804361 4732723 521025 5094031 8076901 5753385 4268708 1710619 5170186 6647832 4245842"
          },
          {
            "ref": "i",
            "text": "The register lists site-2091174-08. 4294199: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9554008: One director worried that changing the entrance would make the building harder to find. 5211494: The night staff disagreed with the decision and asked the director to leave the gate open. 5426174 379184 3214229 6232054 1386374 1079898 4185845 3240322 5199168 2969995 9562470 2374671 2297594 9487501 4150992 4793873 3992584"
          },
          {
            "ref": "j",
            "text": "The register lists site-2091174-09. 1741336: After lunch, visitors could examine the notes next to the window near the staircase. 4281875: Before the holidays, the committee asked residents to write one observation on a postcard. 8441156: Several neighbours hoped to share the equipment, although the old timetable made that hard. 6869352: One director worried that changing the entrance would make the building harder to find. 9624963 7423690 2756370 7882514"
          },
          {
            "ref": "k",
            "text": "The register lists site-2091174-10. 8461227: At first, the application arrived in a sealed envelope that someone left by the main door. 6090982: A month earlier, these changes would have seemed impossible to everyone in the room. 9635889: During the second visit, each child received a card with a picture of the garden. 8525837 2174551 4338787 3826931 921355 7858551 8107112 6221757 3539275 2630569 349220 8484466 9052088 2411844 1856718 6972286"
          }
        ]
      }
    ],
    "candidate_limit": 24,
    "segment": "question_feasibility",
    "_http_reserve": 3
  }
}
```

### 2026-12-31 04:29:22 +0330 · question_feasibility · decoded-response

[Event 19](events/000019-20261231-042922+0330-question_feasibility-decoded-response.json)

```
{
  "passage_version": "fb44b6333baf3df6a5baa933b71f0cbfea589139bfb7eabe8f367044797aa6ec",
  "opportunities": [
    {
      "id": "o-01",
      "family": "SHORT_ANSWER",
      "competency": "R02",
      "difficulty": "A2",
      "concept": "Fixture concept for o-01",
      "reasoning": "Fixture reading operation for o-01",
      "evidence_sentence_ids": [
        "a1"
      ],
      "explanation": "Fixture evidence is available.",
      "feasibility": "promising",
      "task_id": null
    },
    {
      "id": "o-02",
      "family": "SHORT_ANSWER",
      "competency": "R02",
      "difficulty": "B2",
      "concept": "Fixture concept for o-02",
      "reasoning": "Fixture reading operation for o-02",
      "evidence_sentence_ids": [
        "a1"
      ],
      "explanation": "Fixture evidence is available.",
      "feasibility": "promising",
      "task_id": null
    },
    {
      "id": "o-03",
      "family": "VOCABULARY_IN_CONTEXT",
      "competency": "R03",
      "difficulty": "A2",
      "concept": "Fixture concept for o-03",
      "reasoning": "Fixture reading operation for o-03",
      "evidence_sentence_ids": [
        "c1"
      ],
      "explanation": "Fixture evidence is available.",
      "feasibility": "promising",
      "task_id": null
    },
    {
      "id": "o-04",
      "family": "REFERENCE_IDENTIFICATION",
      "competency": "R06",
      "difficulty": "A2",
      "concept": "Fixture concept for o-04",
      "reasoning": "Fixture reading operation for o-04",
      "evidence_sentence_ids": [
        "b1",
        "b2"
      ],
      "explanation": "Fixture evidence is available.",
      "feasibility": "promising",
      "task_id": null
    },
    {
      "id": "o-05",
      "family": "MULTIPLE_CHOICE",
      "competency": "R01",
      "difficulty": "B1",
      "concept": "Fixture concept for o-05",
      "reasoning": "Fixture reading operation for o-05",
      "evidence_sentence_ids": [
        "e1",
        "g1"
      ],
      "explanation": "Fixture evidence is available.",
      "feasibility": "promising",
      "task_id": null
    },
    {
      "id": "o-06",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "competency": "R04",
      "difficulty": "B1",
      "concept": "Fixture concept for o-06",
      "reasoning": "Fixture reading operation for o-06",
      "evidence_sentence_ids": [
        "f1"
      ],
      "explanation": "Fixture evidence is available.",
      "feasibility": "promising",
      "task_id": "g-a"
    },
    {
      "id": "o-07",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "competency": "R08",
      "difficulty": "B2",
      "concept": "Fixture concept for o-07",
      "reasoning": "Fixture reading operation for o-07",
      "evidence_sentence_ids": [
        "g1"
      ],
      "explanation": "Fixture evidence is available.",
      "feasibility": "promising",
      "task_id": "g-a"
    },
    {
      "id": "o-08",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "competency": "R05",
      "difficulty": "C2",
      "concept": "Fixture concept for o-08",
      "reasoning": "Fixture reading operation for o-08",
      "evidence_sentence_ids": [
        "h1"
      ],
      "explanation": "Fixture evidence is available.",
      "feasibility": "promising",
      "task_id": "g-a"
    },
    {
      "id": "o-09",
      "family": "MULTIPLE_CHOICE",
      "competency": "R07",
      "difficulty": "C1",
      "concept": "Fixture concept for o-09",
      "reasoning": "Fixture reading operation for o-09",
      "evidence_sentence_ids": [
        "i1"
      ],
      "explanation": "Fixture evidence is available.",
      "feasibility": "promising",
      "task_id": null
    },
    {
      "id": "o-10",
      "family": "MULTIPLE_CHOICE",
      "competency": "R09",
      "difficulty": "C2",
      "concept": "Fixture concept for o-10",
      "reasoning": "Fixture reading operation for o-10",
      "evidence_sentence_ids": [
        "j1",
        "a1"
      ],
      "explanation": "Fixture evidence is available.",
      "feasibility": "promising",
      "task_id": null
    },
    {
      "id": "o-11",
      "family": "SHORT_ANSWER",
      "competency": "R02",
      "difficulty": "A2",
      "concept": "Alternate opening detail",
      "reasoning": "Fixture reading operation for o-01",
      "evidence_sentence_ids": [
        "a1"
      ],
      "explanation": "Fixture evidence is available.",
      "feasibility": "promising",
      "task_id": null
    }
  ]
}
```

### 2026-12-31 04:29:22 +0330 · question_feasibility · validated-response

[Event 20](events/000020-20261231-042922+0330-question_feasibility-validated-response.json)

```
{
  "passage_version": "fb44b6333baf3df6a5baa933b71f0cbfea589139bfb7eabe8f367044797aa6ec",
  "opportunities": [
    {
      "id": "o-01",
      "family": "SHORT_ANSWER",
      "competency": "R02",
      "difficulty": "A2",
      "concept": "Fixture concept for o-01",
      "reasoning": "Fixture reading operation for o-01",
      "evidence_sentence_ids": [
        "a1"
      ],
      "explanation": "Fixture evidence is available.",
      "feasibility": "promising",
      "task_id": null
    },
    {
      "id": "o-02",
      "family": "SHORT_ANSWER",
      "competency": "R02",
      "difficulty": "B2",
      "concept": "Fixture concept for o-02",
      "reasoning": "Fixture reading operation for o-02",
      "evidence_sentence_ids": [
        "a1"
      ],
      "explanation": "Fixture evidence is available.",
      "feasibility": "promising",
      "task_id": null
    },
    {
      "id": "o-03",
      "family": "VOCABULARY_IN_CONTEXT",
      "competency": "R03",
      "difficulty": "A2",
      "concept": "Fixture concept for o-03",
      "reasoning": "Fixture reading operation for o-03",
      "evidence_sentence_ids": [
        "c1"
      ],
      "explanation": "Fixture evidence is available.",
      "feasibility": "promising",
      "task_id": null
    },
    {
      "id": "o-04",
      "family": "REFERENCE_IDENTIFICATION",
      "competency": "R06",
      "difficulty": "A2",
      "concept": "Fixture concept for o-04",
      "reasoning": "Fixture reading operation for o-04",
      "evidence_sentence_ids": [
        "b1",
        "b2"
      ],
      "explanation": "Fixture evidence is available.",
      "feasibility": "promising",
      "task_id": null
    },
    {
      "id": "o-05",
      "family": "MULTIPLE_CHOICE",
      "competency": "R01",
      "difficulty": "B1",
      "concept": "Fixture concept for o-05",
      "reasoning": "Fixture reading operation for o-05",
      "evidence_sentence_ids": [
        "e1",
        "g1"
      ],
      "explanation": "Fixture evidence is available.",
      "feasibility": "promising",
      "task_id": null
    },
    {
      "id": "o-06",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "competency": "R04",
      "difficulty": "B1",
      "concept": "Fixture concept for o-06",
      "reasoning": "Fixture reading operation for o-06",
      "evidence_sentence_ids": [
        "f1"
      ],
      "explanation": "Fixture evidence is available.",
      "feasibility": "promising",
      "task_id": "g-a"
    },
    {
      "id": "o-07",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "competency": "R08",
      "difficulty": "B2",
      "concept": "Fixture concept for o-07",
      "reasoning": "Fixture reading operation for o-07",
      "evidence_sentence_ids": [
        "g1"
      ],
      "explanation": "Fixture evidence is available.",
      "feasibility": "promising",
      "task_id": "g-a"
    },
    {
      "id": "o-08",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "competency": "R05",
      "difficulty": "C2",
      "concept": "Fixture concept for o-08",
      "reasoning": "Fixture reading operation for o-08",
      "evidence_sentence_ids": [
        "h1"
      ],
      "explanation": "Fixture evidence is available.",
      "feasibility": "promising",
      "task_id": "g-a"
    },
    {
      "id": "o-09",
      "family": "MULTIPLE_CHOICE",
      "competency": "R07",
      "difficulty": "C1",
      "concept": "Fixture concept for o-09",
      "reasoning": "Fixture reading operation for o-09",
      "evidence_sentence_ids": [
        "i1"
      ],
      "explanation": "Fixture evidence is available.",
      "feasibility": "promising",
      "task_id": null
    },
    {
      "id": "o-10",
      "family": "MULTIPLE_CHOICE",
      "competency": "R09",
      "difficulty": "C2",
      "concept": "Fixture concept for o-10",
      "reasoning": "Fixture reading operation for o-10",
      "evidence_sentence_ids": [
        "j1",
        "a1"
      ],
      "explanation": "Fixture evidence is available.",
      "feasibility": "promising",
      "task_id": null
    },
    {
      "id": "o-11",
      "family": "SHORT_ANSWER",
      "competency": "R02",
      "difficulty": "A2",
      "concept": "Alternate opening detail",
      "reasoning": "Fixture reading operation for o-01",
      "evidence_sentence_ids": [
        "a1"
      ],
      "explanation": "Fixture evidence is available.",
      "feasibility": "promising",
      "task_id": null
    }
  ],
  "verdicts": [],
  "conflicts": [],
  "passage_repairs": [],
  "passage_issue": null,
  "metadata_errors": [],
  "competencies": []
}
```

### 2026-12-31 04:29:22 +0330 · questions · opportunities-discovered

[Event 22](events/000022-20261231-042922+0330-questions-opportunities-discovered.json)

```
{
  "passage_version": "fb44b6333baf3df6a5baa933b71f0cbfea589139bfb7eabe8f367044797aa6ec",
  "operation": "initial",
  "opportunities": [
    {
      "id": "o-01",
      "family": "SHORT_ANSWER",
      "competency": "R02",
      "difficulty": "A2",
      "concept": "Fixture concept for o-01",
      "reasoning": "Fixture reading operation for o-01",
      "evidence_sentence_ids": [
        "a1"
      ],
      "explanation": "Fixture evidence is available.",
      "feasibility": "promising",
      "task_id": null
    },
    {
      "id": "o-02",
      "family": "SHORT_ANSWER",
      "competency": "R02",
      "difficulty": "B2",
      "concept": "Fixture concept for o-02",
      "reasoning": "Fixture reading operation for o-02",
      "evidence_sentence_ids": [
        "a1"
      ],
      "explanation": "Fixture evidence is available.",
      "feasibility": "promising",
      "task_id": null
    },
    {
      "id": "o-03",
      "family": "VOCABULARY_IN_CONTEXT",
      "competency": "R03",
      "difficulty": "A2",
      "concept": "Fixture concept for o-03",
      "reasoning": "Fixture reading operation for o-03",
      "evidence_sentence_ids": [
        "c1"
      ],
      "explanation": "Fixture evidence is available.",
      "feasibility": "promising",
      "task_id": null
    },
    {
      "id": "o-04",
      "family": "REFERENCE_IDENTIFICATION",
      "competency": "R06",
      "difficulty": "A2",
      "concept": "Fixture concept for o-04",
      "reasoning": "Fixture reading operation for o-04",
      "evidence_sentence_ids": [
        "b1",
        "b2"
      ],
      "explanation": "Fixture evidence is available.",
      "feasibility": "promising",
      "task_id": null
    },
    {
      "id": "o-05",
      "family": "MULTIPLE_CHOICE",
      "competency": "R01",
      "difficulty": "B1",
      "concept": "Fixture concept for o-05",
      "reasoning": "Fixture reading operation for o-05",
      "evidence_sentence_ids": [
        "e1",
        "g1"
      ],
      "explanation": "Fixture evidence is available.",
      "feasibility": "promising",
      "task_id": null
    },
    {
      "id": "o-06",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "competency": "R04",
      "difficulty": "B1",
      "concept": "Fixture concept for o-06",
      "reasoning": "Fixture reading operation for o-06",
      "evidence_sentence_ids": [
        "f1"
      ],
      "explanation": "Fixture evidence is available.",
      "feasibility": "promising",
      "task_id": "g-a"
    },
    {
      "id": "o-07",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "competency": "R08",
      "difficulty": "B2",
      "concept": "Fixture concept for o-07",
      "reasoning": "Fixture reading operation for o-07",
      "evidence_sentence_ids": [
        "g1"
      ],
      "explanation": "Fixture evidence is available.",
      "feasibility": "promising",
      "task_id": "g-a"
    },
    {
      "id": "o-08",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "competency": "R05",
      "difficulty": "C2",
      "concept": "Fixture concept for o-08",
      "reasoning": "Fixture reading operation for o-08",
      "evidence_sentence_ids": [
        "h1"
      ],
      "explanation": "Fixture evidence is available.",
      "feasibility": "promising",
      "task_id": "g-a"
    },
    {
      "id": "o-09",
      "family": "MULTIPLE_CHOICE",
      "competency": "R07",
      "difficulty": "C1",
      "concept": "Fixture concept for o-09",
      "reasoning": "Fixture reading operation for o-09",
      "evidence_sentence_ids": [
        "i1"
      ],
      "explanation": "Fixture evidence is available.",
      "feasibility": "promising",
      "task_id": null
    },
    {
      "id": "o-10",
      "family": "MULTIPLE_CHOICE",
      "competency": "R09",
      "difficulty": "C2",
      "concept": "Fixture concept for o-10",
      "reasoning": "Fixture reading operation for o-10",
      "evidence_sentence_ids": [
        "j1",
        "a1"
      ],
      "explanation": "Fixture evidence is available.",
      "feasibility": "promising",
      "task_id": null
    },
    {
      "id": "o-11",
      "family": "SHORT_ANSWER",
      "competency": "R02",
      "difficulty": "A2",
      "concept": "Alternate opening detail",
      "reasoning": "Fixture reading operation for o-01",
      "evidence_sentence_ids": [
        "a1"
      ],
      "explanation": "Fixture evidence is available.",
      "feasibility": "promising",
      "task_id": null
    }
  ],
  "valid": [
    {
      "id": "o-01",
      "family": "SHORT_ANSWER",
      "competency": "R02",
      "difficulty": "A2",
      "concept": "Fixture concept for o-01",
      "reasoning": "Fixture reading operation for o-01",
      "evidence_sentence_ids": [
        "a1"
      ],
      "explanation": "Fixture evidence is available.",
      "feasibility": "promising",
      "task_id": null,
      "judgment_proposition": null
    },
    {
      "id": "o-02",
      "family": "SHORT_ANSWER",
      "competency": "R02",
      "difficulty": "B2",
      "concept": "Fixture concept for o-02",
      "reasoning": "Fixture reading operation for o-02",
      "evidence_sentence_ids": [
        "a1"
      ],
      "explanation": "Fixture evidence is available.",
      "feasibility": "promising",
      "task_id": null,
      "judgment_proposition": null
    },
    {
      "id": "o-03",
      "family": "VOCABULARY_IN_CONTEXT",
      "competency": "R03",
      "difficulty": "A2",
      "concept": "Fixture concept for o-03",
      "reasoning": "Fixture reading operation for o-03",
      "evidence_sentence_ids": [
        "c1"
      ],
      "explanation": "Fixture evidence is available.",
      "feasibility": "promising",
      "task_id": null,
      "judgment_proposition": null
    },
    {
      "id": "o-04",
      "family": "REFERENCE_IDENTIFICATION",
      "competency": "R06",
      "difficulty": "A2",
      "concept": "Fixture concept for o-04",
      "reasoning": "Fixture reading operation for o-04",
      "evidence_sentence_ids": [
        "b1",
        "b2"
      ],
      "explanation": "Fixture evidence is available.",
      "feasibility": "promising",
      "task_id": null,
      "judgment_proposition": null
    },
    {
      "id": "o-05",
      "family": "MULTIPLE_CHOICE",
      "competency": "R01",
      "difficulty": "B1",
      "concept": "Fixture concept for o-05",
      "reasoning": "Fixture reading operation for o-05",
      "evidence_sentence_ids": [
        "e1",
        "g1"
      ],
      "explanation": "Fixture evidence is available.",
      "feasibility": "promising",
      "task_id": null,
      "judgment_proposition": null
    },
    {
      "id": "o-06",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "competency": "R04",
      "difficulty": "B1",
      "concept": "Fixture concept for o-06",
      "reasoning": "Fixture reading operation for o-06",
      "evidence_sentence_ids": [
        "f1"
      ],
      "explanation": "Fixture evidence is available.",
      "feasibility": "promising",
      "task_id": "g-a",
      "judgment_proposition": null
    },
    {
      "id": "o-07",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "competency": "R08",
      "difficulty": "B2",
      "concept": "Fixture concept for o-07",
      "reasoning": "Fixture reading operation for o-07",
      "evidence_sentence_ids": [
        "g1"
      ],
      "explanation": "Fixture evidence is available.",
      "feasibility": "promising",
      "task_id": "g-a",
      "judgment_proposition": null
    },
    {
      "id": "o-08",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "competency": "R05",
      "difficulty": "C2",
      "concept": "Fixture concept for o-08",
      "reasoning": "Fixture reading operation for o-08",
      "evidence_sentence_ids": [
        "h1"
      ],
      "explanation": "Fixture evidence is available.",
      "feasibility": "promising",
      "task_id": "g-a",
      "judgment_proposition": null
    },
    {
      "id": "o-09",
      "family": "MULTIPLE_CHOICE",
      "competency": "R07",
      "difficulty": "C1",
      "concept": "Fixture concept for o-09",
      "reasoning": "Fixture reading operation for o-09",
      "evidence_sentence_ids": [
        "i1"
      ],
      "explanation": "Fixture evidence is available.",
      "feasibility": "promising",
      "task_id": null,
      "judgment_proposition": null
    },
    {
      "id": "o-10",
      "family": "MULTIPLE_CHOICE",
      "competency": "R09",
      "difficulty": "C2",
      "concept": "Fixture concept for o-10",
      "reasoning": "Fixture reading operation for o-10",
      "evidence_sentence_ids": [
        "j1",
        "a1"
      ],
      "explanation": "Fixture evidence is available.",
      "feasibility": "promising",
      "task_id": null,
      "judgment_proposition": null
    },
    {
      "id": "o-11",
      "family": "SHORT_ANSWER",
      "competency": "R02",
      "difficulty": "A2",
      "concept": "Alternate opening detail",
      "reasoning": "Fixture reading operation for o-01",
      "evidence_sentence_ids": [
        "a1"
      ],
      "explanation": "Fixture evidence is available.",
      "feasibility": "promising",
      "task_id": null,
      "judgment_proposition": null
    }
  ],
  "rejected": [],
  "retained_proposals": []
}
```

### 2026-12-31 04:29:22 +0330 · opportunity_review · operation-started

[Event 24](events/000024-20261231-042922+0330-opportunity_review-operation-started.json)

```
{
  "module_id": "5ca447cc-fcbf-46e5-bc07-ce0b6dd654cb",
  "operation": "generate",
  "request": {
    "passage_version": "fb44b6333baf3df6a5baa933b71f0cbfea589139bfb7eabe8f367044797aa6ec",
    "title": "site-2091174",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "text": "The register lists site-2091174-00, site-2091174-01, site-2091174-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "text": "737168: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "text": "7970196: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "text": "8637732: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "text": "2875501 3803298 6136698 1223997 6568454 3477864 8309618 5421271 3521166 407465 3759172 3433465 2057505 328949 1364812"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "text": "The register lists site-2091174-03."
      },
      {
        "id": "b2",
        "paragraph": "b",
        "text": "It is open."
      },
      {
        "id": "b3",
        "paragraph": "b",
        "text": "The cabinet and the ledger are locked, and the noticeboard is covered."
      },
      {
        "id": "b4",
        "paragraph": "b",
        "text": "1515900: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "text": "9135288: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "text": "9139341: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "text": "3582096 1431594 4084525 9814601 4553680 8289524"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "text": "The register lists site-2091174-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "text": "1684606: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "text": "59804: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "text": "9014323: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "text": "7590165: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "text": "7458552 7863060"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "text": "The register lists site-2091174-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "text": "2877511: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "text": "5638187: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "text": "4926944: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "text": "8820540 5214118 7749007 6570648 1398631 8150832 1443610 9099080 4653944 99189 8879581 3833929 9425853 4394406 6800373"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "text": "The register lists site-2091174-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "text": "6628351: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "text": "3369549: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "text": "2042370: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "text": "7698059: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "e6",
        "paragraph": "e",
        "text": "9642127 7521527"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "text": "The register lists site-2091174-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "text": "5350099: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "text": "5574053: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "text": "1793761: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "text": "9033623 3983970 9104006 2451269 3211721 9569410 4511983 6084657 4019185 592981 9842310 5150966 1733376 6744291 2011816"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "text": "The register lists site-2091174-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "text": "9001087: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "text": "5410927: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "text": "7250752: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "text": "968062: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "text": "8165111 838588 937200"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "text": "The register lists site-2091174-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "text": "8607846: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "text": "2999970: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "text": "9631156: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "text": "2181198 9716769 2346178 7935191 2122454 5804361 4732723 521025 5094031 8076901 5753385 4268708 1710619 5170186 6647832 4245842"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "text": "The register lists site-2091174-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "text": "4294199: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "text": "9554008: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "text": "5211494: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "text": "5426174 379184 3214229 6232054 1386374 1079898 4185845 3240322 5199168 2969995 9562470 2374671 2297594 9487501 4150992 4793873 3992584"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "text": "The register lists site-2091174-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "text": "1741336: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "text": "4281875: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "text": "8441156: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "text": "6869352: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "j6",
        "paragraph": "j",
        "text": "9624963 7423690 2756370 7882514"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "text": "The register lists site-2091174-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "text": "8461227: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "text": "6090982: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "text": "9635889: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "text": "8525837 2174551 4338787 3826931 921355 7858551 8107112 6221757 3539275 2630569 349220 8484466 9052088 2411844 1856718 6972286"
      }
    ],
    "assessment_contract": {
      "scoring_units": 10,
      "minimum_scoring_units": 8,
      "difficulty_ranges": {
        "A2": {
          "min": 2,
          "max": 4
        },
        "B1": {
          "min": 1,
          "max": 3
        },
        "B2": {
          "min": 1,
          "max": 3
        },
        "C1": {
          "min": 1,
          "max": 2
        },
        "C2": {
          "min": 1,
          "max": 3
        }
      },
      "minimum_distinct_competencies": 6,
      "competencies": {
        "R02": {
          "operation": "Locate or paraphrase information expressly stated in the passage.",
          "families": [
            "SHORT_ANSWER",
            "SENTENCE_COMPLETION",
            "MULTIPLE_CHOICE",
            "TRUE_FALSE_NOT_GIVEN"
          ]
        },
        "R03": {
          "operation": "Use surrounding language to determine the intended sense of a word or phrase.",
          "families": [
            "SHORT_ANSWER",
            "SENTENCE_COMPLETION",
            "VOCABULARY_IN_CONTEXT",
            "MULTIPLE_CHOICE"
          ]
        },
        "R06": {
          "operation": "Resolve a referring expression or interpret a cohesive link.",
          "families": [
            "REFERENCE_IDENTIFICATION",
            "MATCHING_SENTENCE_ENDINGS"
          ]
        },
        "R01": {
          "operation": "Identify the main message or summarize the text as a whole.",
          "families": [
            "MULTIPLE_CHOICE"
          ]
        },
        "R04": {
          "operation": "Derive a warranted implication from textual clues.",
          "families": [
            "MULTIPLE_CHOICE",
            "MATCHING_SENTENCE_ENDINGS"
          ]
        },
        "R08": {
          "operation": "Explain the relationship between a claim, reason, and evidence using the text.",
          "families": [
            "SHORT_ANSWER",
            "SENTENCE_COMPLETION",
            "MULTIPLE_CHOICE",
            "TRUE_FALSE_NOT_GIVEN",
            "YES_NO_NOT_GIVEN",
            "MATCHING_SENTENCE_ENDINGS"
          ]
        },
        "R07": {
          "operation": "Identify the author's position or communicative intent from textual evidence.",
          "families": [
            "MULTIPLE_CHOICE",
            "TRUE_FALSE_NOT_GIVEN",
            "YES_NO_NOT_GIVEN"
          ]
        },
        "R09": {
          "operation": "Integrate information from separated parts of the same passage into a single supported interpretation.",
          "families": [
            "MULTIPLE_CHOICE"
          ]
        },
        "R05": {
          "operation": "Identify the function, order, or relationship of parts of the discourse.",
          "families": [
            "MULTIPLE_CHOICE",
            "MATCHING_SENTENCE_ENDINGS"
          ]
        }
      },
      "max_multiple_choice": 6,
      "minimum_families": 2,
      "family_answers": {
        "SHORT_ANSWER": "One uniquely supported contiguous extract answering a single request. A count question must accept the exact count alone. For a count and a separate time or other detail, ask for one coherent passage description or use a compatible selection family.",
        "SENTENCE_COMPLETION": "One contiguous passage extract containing only the words in the gap.",
        "VOCABULARY_IN_CONTEXT": "One concise keyed sense in the same grammatical role as the expression. Plan three plausible competing senses.",
        "REFERENCE_IDENTIFICATION": "Use null answer. Supply the reference kind, exact target and exact, complete antecedent of up to 8 words, each with its actual sentence ID. Where a phrase repeats in its sentence, give an exact enclosing excerpt that singles out the occurrence. Give the grammatical or discourse link and check three distinct, eliminable alternatives.",
        "MULTIPLE_CHOICE": "One passage-supported keyed option text. Plan three plausible alternatives.",
        "TRUE_FALSE_NOT_GIVEN": "TRUE for explicit support of a factual proposition, FALSE for contradiction of the same proposition, or NOT_GIVEN when neither holds anywhere in the passage.",
        "YES_NO_NOT_GIVEN": "YES for the writer's endorsement, NO for an incompatible writer position, or NOT_GIVEN when the passage establishes neither. Distinguish reported views.",
        "MATCHING_SENTENCE_ENDINGS": "One keyed ending per stem in a shared bank. Check that the entire completed sentence is grammatical and supported."
      },
      "grouped_families": [
        "MATCHING_SENTENCE_ENDINGS"
      ],
      "standalone_judgment_families": [
        "TRUE_FALSE_NOT_GIVEN",
        "YES_NO_NOT_GIVEN"
      ],
      "extractive_units": {
        "min": 0,
        "max": 4
      },
      "preferences": {
        "multiple_choice": 3,
        "minimum_families": 3,
        "extractive_units": {
          "min": 1,
          "max": 3
        }
      },
      "extractive_word_limits": {
        "SHORT_ANSWER": 12,
        "SENTENCE_COMPLETION": 12
      },
      "evidence_minimum": {
        "anchored_spans_per_answer": 1,
        "separated_spans_for_R09": 2,
        "not_given_scope": "all_paragraphs"
      }
    },
    "opportunities": [
      {
        "id": "o-01",
        "family": "SHORT_ANSWER",
        "competency": "R02",
        "difficulty": "A2",
        "concept": "Fixture concept for o-01",
        "reasoning": "Fixture reading operation for o-01",
        "evidence_sentence_ids": [
          "a1"
        ],
        "reading_scope": {
          "mode": "explicit_detail",
          "paragraph_refs": [
            "a"
          ]
        }
      },
      {
        "id": "o-02",
        "family": "SHORT_ANSWER",
        "competency": "R02",
        "difficulty": "B2",
        "concept": "Fixture concept for o-02",
        "reasoning": "Fixture reading operation for o-02",
        "evidence_sentence_ids": [
          "a1"
        ],
        "reading_scope": {
          "mode": "explicit_detail",
          "paragraph_refs": [
            "a"
          ]
        }
      },
      {
        "id": "o-03",
        "family": "VOCABULARY_IN_CONTEXT",
        "competency": "R03",
        "difficulty": "A2",
        "concept": "Fixture concept for o-03",
        "reasoning": "Fixture reading operation for o-03",
        "evidence_sentence_ids": [
          "c1"
        ],
        "reading_scope": {
          "mode": "contextual",
          "paragraph_refs": [
            "c"
          ]
        }
      },
      {
        "id": "o-04",
        "family": "REFERENCE_IDENTIFICATION",
        "competency": "R06",
        "difficulty": "A2",
        "concept": "Fixture concept for o-04",
        "reasoning": "Fixture reading operation for o-04",
        "evidence_sentence_ids": [
          "b1",
          "b2"
        ],
        "reading_scope": {
          "mode": "target_and_antecedent",
          "paragraph_refs": [
            "b"
          ]
        }
      },
      {
        "id": "o-05",
        "family": "MULTIPLE_CHOICE",
        "competency": "R01",
        "difficulty": "B1",
        "concept": "Fixture concept for o-05",
        "reasoning": "Fixture reading operation for o-05",
        "evidence_sentence_ids": [
          "e1",
          "g1"
        ],
        "reading_scope": {
          "mode": "whole_passage",
          "paragraph_refs": [
            "a",
            "b",
            "c",
            "d",
            "e",
            "f",
            "g",
            "h",
            "i",
            "j",
            "k"
          ]
        }
      },
      {
        "id": "o-06",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "competency": "R04",
        "difficulty": "B1",
        "concept": "Fixture concept for o-06",
        "reasoning": "Fixture reading operation for o-06",
        "evidence_sentence_ids": [
          "f1"
        ],
        "task_id": "g-a",
        "reading_scope": {
          "mode": "contextual",
          "paragraph_refs": [
            "f"
          ]
        }
      },
      {
        "id": "o-07",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "competency": "R08",
        "difficulty": "B2",
        "concept": "Fixture concept for o-07",
        "reasoning": "Fixture reading operation for o-07",
        "evidence_sentence_ids": [
          "g1"
        ],
        "task_id": "g-a",
        "reading_scope": {
          "mode": "contextual",
          "paragraph_refs": [
            "g"
          ]
        }
      },
      {
        "id": "o-08",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "competency": "R05",
        "difficulty": "C2",
        "concept": "Fixture concept for o-08",
        "reasoning": "Fixture reading operation for o-08",
        "evidence_sentence_ids": [
          "h1"
        ],
        "task_id": "g-a",
        "reading_scope": {
          "mode": "contextual",
          "paragraph_refs": [
            "h"
          ]
        }
      },
      {
        "id": "o-09",
        "family": "MULTIPLE_CHOICE",
        "competency": "R07",
        "difficulty": "C1",
        "concept": "Fixture concept for o-09",
        "reasoning": "Fixture reading operation for o-09",
        "evidence_sentence_ids": [
          "i1"
        ],
        "reading_scope": {
          "mode": "whole_passage",
          "paragraph_refs": [
            "a",
            "b",
            "c",
            "d",
            "e",
            "f",
            "g",
            "h",
            "i",
            "j",
            "k"
          ]
        }
      },
      {
        "id": "o-10",
        "family": "MULTIPLE_CHOICE",
        "competency": "R09",
        "difficulty": "C2",
        "concept": "Fixture concept for o-10",
        "reasoning": "Fixture reading operation for o-10",
        "evidence_sentence_ids": [
          "j1",
          "a1"
        ],
        "reading_scope": {
          "mode": "whole_passage",
          "paragraph_refs": [
            "a",
            "b",
            "c",
            "d",
            "e",
            "f",
            "g",
            "h",
            "i",
            "j",
            "k"
          ]
        }
      },
      {
        "id": "o-11",
        "family": "SHORT_ANSWER",
        "competency": "R02",
        "difficulty": "A2",
        "concept": "Alternate opening detail",
        "reasoning": "Fixture reading operation for o-01",
        "evidence_sentence_ids": [
          "a1"
        ],
        "reading_scope": {
          "mode": "explicit_detail",
          "paragraph_refs": [
            "a"
          ]
        }
      }
    ],
    "compare_to": [],
    "segment": "opportunity_review",
    "_http_reserve": 2
  }
}
```

### 2026-12-31 04:29:22 +0330 · opportunity_review · decoded-response

[Event 25](events/000025-20261231-042922+0330-opportunity_review-decoded-response.json)

```
{
  "passage_version": "fb44b6333baf3df6a5baa933b71f0cbfea589139bfb7eabe8f367044797aa6ec",
  "verdicts": [
    {
      "id": "o-01",
      "answer": "site-2091174-00",
      "reference": null,
      "evidence_sentence_ids": [
        "a1"
      ],
      "estimated_difficulty": "A2",
      "rejection_code": null,
      "distractors_feasible": true,
      "quality": "strong",
      "reason": "Fixture opportunity evaluation."
    },
    {
      "id": "o-02",
      "answer": "site-2091174-01",
      "reference": null,
      "evidence_sentence_ids": [
        "a1"
      ],
      "estimated_difficulty": "B2",
      "rejection_code": null,
      "distractors_feasible": true,
      "quality": "strong",
      "reason": "Fixture opportunity evaluation."
    },
    {
      "id": "o-03",
      "answer": "Detail 3 choice a",
      "reference": null,
      "evidence_sentence_ids": [
        "c1"
      ],
      "estimated_difficulty": "A2",
      "rejection_code": null,
      "distractors_feasible": true,
      "quality": "strong",
      "reason": "Fixture opportunity evaluation."
    },
    {
      "id": "o-04",
      "answer": "The register",
      "reference": {
        "kind": "pronoun",
        "target": {
          "sentence_id": "b2",
          "text": "It"
        },
        "antecedent": {
          "sentence_id": "b1",
          "text": "The register"
        },
        "relationship": "The pronoun continues the subject from the preceding sentence."
      },
      "evidence_sentence_ids": [
        "b1",
        "b2"
      ],
      "estimated_difficulty": "A2",
      "rejection_code": null,
      "distractors_feasible": true,
      "quality": "strong",
      "reason": "Fixture opportunity evaluation."
    },
    {
      "id": "o-05",
      "answer": "Detail 5 choice a",
      "reference": null,
      "evidence_sentence_ids": [
        "e1",
        "g1"
      ],
      "estimated_difficulty": "B1",
      "rejection_code": null,
      "distractors_feasible": true,
      "quality": "strong",
      "reason": "Fixture opportunity evaluation."
    },
    {
      "id": "o-06",
      "answer": "Endings option b",
      "reference": null,
      "evidence_sentence_ids": [
        "f1"
      ],
      "estimated_difficulty": "B1",
      "rejection_code": null,
      "distractors_feasible": true,
      "quality": "strong",
      "reason": "Fixture opportunity evaluation."
    },
    {
      "id": "o-07",
      "answer": "Endings option c",
      "reference": null,
      "evidence_sentence_ids": [
        "g1"
      ],
      "estimated_difficulty": "B2",
      "rejection_code": null,
      "distractors_feasible": true,
      "quality": "strong",
      "reason": "Fixture opportunity evaluation."
    },
    {
      "id": "o-08",
      "answer": "Endings option d",
      "reference": null,
      "evidence_sentence_ids": [
        "h1"
      ],
      "estimated_difficulty": "C2",
      "rejection_code": null,
      "distractors_feasible": true,
      "quality": "strong",
      "reason": "Fixture opportunity evaluation."
    },
    {
      "id": "o-09",
      "answer": "Detail 9 choice a",
      "reference": null,
      "evidence_sentence_ids": [
        "i1"
      ],
      "estimated_difficulty": "C1",
      "rejection_code": null,
      "distractors_feasible": true,
      "quality": "strong",
      "reason": "Fixture opportunity evaluation."
    },
    {
      "id": "o-10",
      "answer": "Detail 10 choice a",
      "reference": null,
      "evidence_sentence_ids": [
        "j1",
        "a1"
      ],
      "estimated_difficulty": "C2",
      "rejection_code": null,
      "distractors_feasible": true,
      "quality": "strong",
      "reason": "Fixture opportunity evaluation."
    },
    {
      "id": "o-11",
      "answer": "site-2091174-alternate",
      "reference": null,
      "evidence_sentence_ids": [
        "a1"
      ],
      "estimated_difficulty": "A2",
      "rejection_code": null,
      "distractors_feasible": true,
      "quality": "adequate",
      "reason": "Fixture opportunity evaluation."
    }
  ],
  "conflicts": [],
  "passage_repairs": [],
  "passage_issue": null
}
```

### 2026-12-31 04:29:22 +0330 · opportunity_review · validated-response

[Event 26](events/000026-20261231-042922+0330-opportunity_review-validated-response.json)

```
{
  "passage_version": "fb44b6333baf3df6a5baa933b71f0cbfea589139bfb7eabe8f367044797aa6ec",
  "opportunities": [],
  "verdicts": [
    {
      "id": "o-01",
      "answer": "site-2091174-00",
      "reference": null,
      "evidence_sentence_ids": [
        "a1"
      ],
      "estimated_difficulty": "A2",
      "rejection_code": null,
      "distractors_feasible": true,
      "quality": "strong",
      "reason": "Fixture opportunity evaluation."
    },
    {
      "id": "o-02",
      "answer": "site-2091174-01",
      "reference": null,
      "evidence_sentence_ids": [
        "a1"
      ],
      "estimated_difficulty": "B2",
      "rejection_code": null,
      "distractors_feasible": true,
      "quality": "strong",
      "reason": "Fixture opportunity evaluation."
    },
    {
      "id": "o-03",
      "answer": "Detail 3 choice a",
      "reference": null,
      "evidence_sentence_ids": [
        "c1"
      ],
      "estimated_difficulty": "A2",
      "rejection_code": null,
      "distractors_feasible": true,
      "quality": "strong",
      "reason": "Fixture opportunity evaluation."
    },
    {
      "id": "o-04",
      "answer": "The register",
      "reference": {
        "kind": "pronoun",
        "target": {
          "sentence_id": "b2",
          "text": "It"
        },
        "antecedent": {
          "sentence_id": "b1",
          "text": "The register"
        },
        "relationship": "The pronoun continues the subject from the preceding sentence."
      },
      "evidence_sentence_ids": [
        "b1",
        "b2"
      ],
      "estimated_difficulty": "A2",
      "rejection_code": null,
      "distractors_feasible": true,
      "quality": "strong",
      "reason": "Fixture opportunity evaluation."
    },
    {
      "id": "o-05",
      "answer": "Detail 5 choice a",
      "reference": null,
      "evidence_sentence_ids": [
        "e1",
        "g1"
      ],
      "estimated_difficulty": "B1",
      "rejection_code": null,
      "distractors_feasible": true,
      "quality": "strong",
      "reason": "Fixture opportunity evaluation."
    },
    {
      "id": "o-06",
      "answer": "Endings option b",
      "reference": null,
      "evidence_sentence_ids": [
        "f1"
      ],
      "estimated_difficulty": "B1",
      "rejection_code": null,
      "distractors_feasible": true,
      "quality": "strong",
      "reason": "Fixture opportunity evaluation."
    },
    {
      "id": "o-07",
      "answer": "Endings option c",
      "reference": null,
      "evidence_sentence_ids": [
        "g1"
      ],
      "estimated_difficulty": "B2",
      "rejection_code": null,
      "distractors_feasible": true,
      "quality": "strong",
      "reason": "Fixture opportunity evaluation."
    },
    {
      "id": "o-08",
      "answer": "Endings option d",
      "reference": null,
      "evidence_sentence_ids": [
        "h1"
      ],
      "estimated_difficulty": "C2",
      "rejection_code": null,
      "distractors_feasible": true,
      "quality": "strong",
      "reason": "Fixture opportunity evaluation."
    },
    {
      "id": "o-09",
      "answer": "Detail 9 choice a",
      "reference": null,
      "evidence_sentence_ids": [
        "i1"
      ],
      "estimated_difficulty": "C1",
      "rejection_code": null,
      "distractors_feasible": true,
      "quality": "strong",
      "reason": "Fixture opportunity evaluation."
    },
    {
      "id": "o-10",
      "answer": "Detail 10 choice a",
      "reference": null,
      "evidence_sentence_ids": [
        "j1",
        "a1"
      ],
      "estimated_difficulty": "C2",
      "rejection_code": null,
      "distractors_feasible": true,
      "quality": "strong",
      "reason": "Fixture opportunity evaluation."
    },
    {
      "id": "o-11",
      "answer": "site-2091174-alternate",
      "reference": null,
      "evidence_sentence_ids": [
        "a1"
      ],
      "estimated_difficulty": "A2",
      "rejection_code": null,
      "distractors_feasible": true,
      "quality": "adequate",
      "reason": "Fixture opportunity evaluation."
    }
  ],
  "conflicts": [],
  "passage_repairs": [],
  "passage_issue": null,
  "metadata_errors": [],
  "competencies": []
}
```

### 2026-12-31 04:29:22 +0330 · questions · opportunity-review

[Event 28](events/000028-20261231-042922+0330-questions-opportunity-review.json)

```
{
  "passage_version": "fb44b6333baf3df6a5baa933b71f0cbfea589139bfb7eabe8f367044797aa6ec",
  "verdicts": [
    {
      "id": "o-01",
      "answer": "site-2091174-00",
      "reference": null,
      "evidence_sentence_ids": [
        "a1"
      ],
      "estimated_difficulty": "A2",
      "rejection_code": null,
      "distractors_feasible": true,
      "quality": "strong",
      "reason": "Fixture opportunity evaluation."
    },
    {
      "id": "o-02",
      "answer": "site-2091174-01",
      "reference": null,
      "evidence_sentence_ids": [
        "a1"
      ],
      "estimated_difficulty": "B2",
      "rejection_code": null,
      "distractors_feasible": true,
      "quality": "strong",
      "reason": "Fixture opportunity evaluation."
    },
    {
      "id": "o-03",
      "answer": "Detail 3 choice a",
      "reference": null,
      "evidence_sentence_ids": [
        "c1"
      ],
      "estimated_difficulty": "A2",
      "rejection_code": null,
      "distractors_feasible": true,
      "quality": "strong",
      "reason": "Fixture opportunity evaluation."
    },
    {
      "id": "o-04",
      "answer": "The register",
      "reference": {
        "kind": "pronoun",
        "target": {
          "sentence_id": "b2",
          "text": "It"
        },
        "antecedent": {
          "sentence_id": "b1",
          "text": "The register"
        },
        "relationship": "The pronoun continues the subject from the preceding sentence."
      },
      "evidence_sentence_ids": [
        "b1",
        "b2"
      ],
      "estimated_difficulty": "A2",
      "rejection_code": null,
      "distractors_feasible": true,
      "quality": "strong",
      "reason": "Fixture opportunity evaluation."
    },
    {
      "id": "o-05",
      "answer": "Detail 5 choice a",
      "reference": null,
      "evidence_sentence_ids": [
        "e1",
        "g1"
      ],
      "estimated_difficulty": "B1",
      "rejection_code": null,
      "distractors_feasible": true,
      "quality": "strong",
      "reason": "Fixture opportunity evaluation."
    },
    {
      "id": "o-06",
      "answer": "Endings option b",
      "reference": null,
      "evidence_sentence_ids": [
        "f1"
      ],
      "estimated_difficulty": "B1",
      "rejection_code": null,
      "distractors_feasible": true,
      "quality": "strong",
      "reason": "Fixture opportunity evaluation."
    },
    {
      "id": "o-07",
      "answer": "Endings option c",
      "reference": null,
      "evidence_sentence_ids": [
        "g1"
      ],
      "estimated_difficulty": "B2",
      "rejection_code": null,
      "distractors_feasible": true,
      "quality": "strong",
      "reason": "Fixture opportunity evaluation."
    },
    {
      "id": "o-08",
      "answer": "Endings option d",
      "reference": null,
      "evidence_sentence_ids": [
        "h1"
      ],
      "estimated_difficulty": "C2",
      "rejection_code": null,
      "distractors_feasible": true,
      "quality": "strong",
      "reason": "Fixture opportunity evaluation."
    },
    {
      "id": "o-09",
      "answer": "Detail 9 choice a",
      "reference": null,
      "evidence_sentence_ids": [
        "i1"
      ],
      "estimated_difficulty": "C1",
      "rejection_code": null,
      "distractors_feasible": true,
      "quality": "strong",
      "reason": "Fixture opportunity evaluation."
    },
    {
      "id": "o-10",
      "answer": "Detail 10 choice a",
      "reference": null,
      "evidence_sentence_ids": [
        "j1",
        "a1"
      ],
      "estimated_difficulty": "C2",
      "rejection_code": null,
      "distractors_feasible": true,
      "quality": "strong",
      "reason": "Fixture opportunity evaluation."
    },
    {
      "id": "o-11",
      "answer": "site-2091174-alternate",
      "reference": null,
      "evidence_sentence_ids": [
        "a1"
      ],
      "estimated_difficulty": "A2",
      "rejection_code": null,
      "distractors_feasible": true,
      "quality": "adequate",
      "reason": "Fixture opportunity evaluation."
    }
  ],
  "malformed": [],
  "conflicts": [],
  "hints": [],
  "invalid_metadata": [],
  "passage_issue": null,
  "budget": {
    "remaining_stage_attempts": {
      "passage_suitability": 2,
      "question_feasibility": 2,
      "opportunity_review": 2
    },
    "reserved_downstream_calls": 2,
    "global_operations_remaining": 10,
    "global_http_requests_remaining": 12
  }
}
```

### 2026-12-31 04:29:22 +0330 · questions · opportunities-qualified

[Event 29](events/000029-20261231-042922+0330-questions-opportunities-qualified.json)

```
{
  "passage_version": "fb44b6333baf3df6a5baa933b71f0cbfea589139bfb7eabe8f367044797aa6ec",
  "approved": [
    {
      "proposal": {
        "id": "o-01",
        "family": "SHORT_ANSWER",
        "competency": "R02",
        "difficulty": "A2",
        "concept": "Fixture concept for o-01",
        "reasoning": "Fixture reading operation for o-01",
        "evidence_sentence_ids": [
          "a1"
        ],
        "explanation": "Fixture evidence is available.",
        "feasibility": "promising",
        "task_id": null,
        "judgment_proposition": null
      },
      "verdict": {
        "id": "o-01",
        "reason": "Fixture opportunity evaluation.",
        "answer": "site-2091174-00",
        "judgment_relation": null,
        "searched_full_passage": false,
        "evidence_sentence_ids": [
          "a1"
        ],
        "estimated_difficulty": "A2",
        "quality": "strong",
        "rejection_code": null,
        "distractors_feasible": true,
        "reference": null
      },
      "conflicts": []
    },
    {
      "proposal": {
        "id": "o-02",
        "family": "SHORT_ANSWER",
        "competency": "R02",
        "difficulty": "B2",
        "concept": "Fixture concept for o-02",
        "reasoning": "Fixture reading operation for o-02",
        "evidence_sentence_ids": [
          "a1"
        ],
        "explanation": "Fixture evidence is available.",
        "feasibility": "promising",
        "task_id": null,
        "judgment_proposition": null
      },
      "verdict": {
        "id": "o-02",
        "reason": "Fixture opportunity evaluation.",
        "answer": "site-2091174-01",
        "judgment_relation": null,
        "searched_full_passage": false,
        "evidence_sentence_ids": [
          "a1"
        ],
        "estimated_difficulty": "B2",
        "quality": "strong",
        "rejection_code": null,
        "distractors_feasible": true,
        "reference": null
      },
      "conflicts": []
    },
    {
      "proposal": {
        "id": "o-03",
        "family": "VOCABULARY_IN_CONTEXT",
        "competency": "R03",
        "difficulty": "A2",
        "concept": "Fixture concept for o-03",
        "reasoning": "Fixture reading operation for o-03",
        "evidence_sentence_ids": [
          "c1"
        ],
        "explanation": "Fixture evidence is available.",
        "feasibility": "promising",
        "task_id": null,
        "judgment_proposition": null
      },
      "verdict": {
        "id": "o-03",
        "reason": "Fixture opportunity evaluation.",
        "answer": "Detail 3 choice a",
        "judgment_relation": null,
        "searched_full_passage": false,
        "evidence_sentence_ids": [
          "c1"
        ],
        "estimated_difficulty": "A2",
        "quality": "strong",
        "rejection_code": null,
        "distractors_feasible": true,
        "reference": null
      },
      "conflicts": []
    },
    {
      "proposal": {
        "id": "o-04",
        "family": "REFERENCE_IDENTIFICATION",
        "competency": "R06",
        "difficulty": "A2",
        "concept": "Fixture concept for o-04",
        "reasoning": "Fixture reading operation for o-04",
        "evidence_sentence_ids": [
          "b1",
          "b2"
        ],
        "explanation": "Fixture evidence is available.",
        "feasibility": "promising",
        "task_id": null,
        "judgment_proposition": null
      },
      "verdict": {
        "id": "o-04",
        "reason": "Fixture opportunity evaluation.",
        "answer": "The register",
        "judgment_relation": null,
        "searched_full_passage": false,
        "evidence_sentence_ids": [
          "b2",
          "b1"
        ],
        "estimated_difficulty": "A2",
        "quality": "strong",
        "rejection_code": null,
        "distractors_feasible": true,
        "reference": {
          "kind": "pronoun",
          "target": {
            "sentence_id": "b2",
            "text": "It",
            "context": null
          },
          "antecedent": {
            "sentence_id": "b1",
            "text": "The register",
            "context": null
          },
          "relationship": "The pronoun continues the subject from the preceding sentence."
        }
      },
      "conflicts": []
    },
    {
      "proposal": {
        "id": "o-05",
        "family": "MULTIPLE_CHOICE",
        "competency": "R01",
        "difficulty": "B1",
        "concept": "Fixture concept for o-05",
        "reasoning": "Fixture reading operation for o-05",
        "evidence_sentence_ids": [
          "e1",
          "g1"
        ],
        "explanation": "Fixture evidence is available.",
        "feasibility": "promising",
        "task_id": null,
        "judgment_proposition": null
      },
      "verdict": {
        "id": "o-05",
        "reason": "Fixture opportunity evaluation.",
        "answer": "Detail 5 choice a",
        "judgment_relation": null,
        "searched_full_passage": false,
        "evidence_sentence_ids": [
          "e1",
          "g1"
        ],
        "estimated_difficulty": "B1",
        "quality": "strong",
        "rejection_code": null,
        "distractors_feasible": true,
        "reference": null
      },
      "conflicts": []
    },
    {
      "proposal": {
        "id": "o-06",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "competency": "R04",
        "difficulty": "B1",
        "concept": "Fixture concept for o-06",
        "reasoning": "Fixture reading operation for o-06",
        "evidence_sentence_ids": [
          "f1"
        ],
        "explanation": "Fixture evidence is available.",
        "feasibility": "promising",
        "task_id": "g-a",
        "judgment_proposition": null
      },
      "verdict": {
        "id": "o-06",
        "reason": "Fixture opportunity evaluation.",
        "answer": "Endings option b",
        "judgment_relation": null,
        "searched_full_passage": false,
        "evidence_sentence_ids": [
          "f1"
        ],
        "estimated_difficulty": "B1",
        "quality": "strong",
        "rejection_code": null,
        "distractors_feasible": true,
        "reference": null
      },
      "conflicts": []
    },
    {
      "proposal": {
        "id": "o-07",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "competency": "R08",
        "difficulty": "B2",
        "concept": "Fixture concept for o-07",
        "reasoning": "Fixture reading operation for o-07",
        "evidence_sentence_ids": [
          "g1"
        ],
        "explanation": "Fixture evidence is available.",
        "feasibility": "promising",
        "task_id": "g-a",
        "judgment_proposition": null
      },
      "verdict": {
        "id": "o-07",
        "reason": "Fixture opportunity evaluation.",
        "answer": "Endings option c",
        "judgment_relation": null,
        "searched_full_passage": false,
        "evidence_sentence_ids": [
          "g1"
        ],
        "estimated_difficulty": "B2",
        "quality": "strong",
        "rejection_code": null,
        "distractors_feasible": true,
        "reference": null
      },
      "conflicts": []
    },
    {
      "proposal": {
        "id": "o-08",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "competency": "R05",
        "difficulty": "C2",
        "concept": "Fixture concept for o-08",
        "reasoning": "Fixture reading operation for o-08",
        "evidence_sentence_ids": [
          "h1"
        ],
        "explanation": "Fixture evidence is available.",
        "feasibility": "promising",
        "task_id": "g-a",
        "judgment_proposition": null
      },
      "verdict": {
        "id": "o-08",
        "reason": "Fixture opportunity evaluation.",
        "answer": "Endings option d",
        "judgment_relation": null,
        "searched_full_passage": false,
        "evidence_sentence_ids": [
          "h1"
        ],
        "estimated_difficulty": "C2",
        "quality": "strong",
        "rejection_code": null,
        "distractors_feasible": true,
        "reference": null
      },
      "conflicts": []
    },
    {
      "proposal": {
        "id": "o-09",
        "family": "MULTIPLE_CHOICE",
        "competency": "R07",
        "difficulty": "C1",
        "concept": "Fixture concept for o-09",
        "reasoning": "Fixture reading operation for o-09",
        "evidence_sentence_ids": [
          "i1"
        ],
        "explanation": "Fixture evidence is available.",
        "feasibility": "promising",
        "task_id": null,
        "judgment_proposition": null
      },
      "verdict": {
        "id": "o-09",
        "reason": "Fixture opportunity evaluation.",
        "answer": "Detail 9 choice a",
        "judgment_relation": null,
        "searched_full_passage": false,
        "evidence_sentence_ids": [
          "i1"
        ],
        "estimated_difficulty": "C1",
        "quality": "strong",
        "rejection_code": null,
        "distractors_feasible": true,
        "reference": null
      },
      "conflicts": []
    },
    {
      "proposal": {
        "id": "o-10",
        "family": "MULTIPLE_CHOICE",
        "competency": "R09",
        "difficulty": "C2",
        "concept": "Fixture concept for o-10",
        "reasoning": "Fixture reading operation for o-10",
        "evidence_sentence_ids": [
          "j1",
          "a1"
        ],
        "explanation": "Fixture evidence is available.",
        "feasibility": "promising",
        "task_id": null,
        "judgment_proposition": null
      },
      "verdict": {
        "id": "o-10",
        "reason": "Fixture opportunity evaluation.",
        "answer": "Detail 10 choice a",
        "judgment_relation": null,
        "searched_full_passage": false,
        "evidence_sentence_ids": [
          "j1",
          "a1"
        ],
        "estimated_difficulty": "C2",
        "quality": "strong",
        "rejection_code": null,
        "distractors_feasible": true,
        "reference": null
      },
      "conflicts": []
    },
    {
      "proposal": {
        "id": "o-11",
        "family": "SHORT_ANSWER",
        "competency": "R02",
        "difficulty": "A2",
        "concept": "Alternate opening detail",
        "reasoning": "Fixture reading operation for o-01",
        "evidence_sentence_ids": [
          "a1"
        ],
        "explanation": "Fixture evidence is available.",
        "feasibility": "promising",
        "task_id": null,
        "judgment_proposition": null
      },
      "verdict": {
        "id": "o-11",
        "reason": "Fixture opportunity evaluation.",
        "answer": "site-2091174-alternate",
        "judgment_relation": null,
        "searched_full_passage": false,
        "evidence_sentence_ids": [
          "a1"
        ],
        "estimated_difficulty": "A2",
        "quality": "adequate",
        "rejection_code": null,
        "distractors_feasible": true,
        "reference": null
      },
      "conflicts": []
    }
  ],
  "discarded": [],
  "newly_approved": [
    "o-01",
    "o-02",
    "o-03",
    "o-04",
    "o-05",
    "o-06",
    "o-07",
    "o-08",
    "o-09",
    "o-10",
    "o-11"
  ],
  "repaired": {},
  "retained": []
}
```

### 2026-12-31 04:29:23 +0330 · questions · allocation-succeeded

[Event 30](events/000030-20261231-042923+0330-questions-allocation-succeeded.json)

```
{
  "passage_version": "fb44b6333baf3df6a5baa933b71f0cbfea589139bfb7eabe8f367044797aa6ec",
  "selected_count": 10,
  "preferred_count": 10,
  "minimum_count": 8,
  "fallback_reason": null,
  "opportunities": [
    {
      "id": "o-09",
      "family": "MULTIPLE_CHOICE"
    },
    {
      "id": "o-05",
      "family": "MULTIPLE_CHOICE"
    },
    {
      "id": "o-02",
      "family": "SHORT_ANSWER"
    },
    {
      "id": "o-06",
      "family": "MATCHING_SENTENCE_ENDINGS"
    },
    {
      "id": "o-07",
      "family": "MATCHING_SENTENCE_ENDINGS"
    },
    {
      "id": "o-08",
      "family": "MATCHING_SENTENCE_ENDINGS"
    },
    {
      "id": "o-01",
      "family": "SHORT_ANSWER"
    },
    {
      "id": "o-03",
      "family": "VOCABULARY_IN_CONTEXT"
    },
    {
      "id": "o-04",
      "family": "REFERENCE_IDENTIFICATION"
    },
    {
      "id": "o-10",
      "family": "MULTIPLE_CHOICE"
    }
  ],
  "competencies": [
    "R01",
    "R02",
    "R03",
    "R04",
    "R05",
    "R06",
    "R07",
    "R08",
    "R09"
  ],
  "difficulty": {
    "C1": 1,
    "B1": 2,
    "B2": 2,
    "C2": 2,
    "A2": 3
  }
}
```

### 2026-12-31 04:29:23 +0330 · questions · operation-started

[Event 35](events/000035-20261231-042923+0330-questions-operation-started.json)

```
{
  "module_id": "5ca447cc-fcbf-46e5-bc07-ce0b6dd654cb",
  "operation": "generate",
  "request": {
    "_candidate_id": "5ca447cc-fcbf-46e5-bc07-ce0b6dd654cb",
    "slots": [
      {
        "slot": "passage-a",
        "band": "B2",
        "genre": "opinion_article",
        "topic": "technology in daily life",
        "purpose": "information_and_argument",
        "words": {
          "min": 600,
          "max": 950,
          "target": 750
        },
        "questions": [
          {
            "slot": "q-a-1",
            "family": "SHORT_ANSWER",
            "competency": "R02",
            "difficulty": "A2",
            "opportunity_id": "o-01",
            "max_words": 12
          },
          {
            "slot": "q-a-2",
            "family": "SHORT_ANSWER",
            "competency": "R02",
            "difficulty": "B2",
            "opportunity_id": "o-02",
            "max_words": 12
          },
          {
            "slot": "q-a-3",
            "family": "VOCABULARY_IN_CONTEXT",
            "competency": "R03",
            "difficulty": "A2",
            "opportunity_id": "o-03"
          },
          {
            "slot": "q-a-4",
            "family": "REFERENCE_IDENTIFICATION",
            "competency": "R06",
            "difficulty": "A2",
            "opportunity_id": "o-04"
          },
          {
            "slot": "q-a-5",
            "family": "MULTIPLE_CHOICE",
            "competency": "R01",
            "difficulty": "B1",
            "opportunity_id": "o-05"
          },
          {
            "slot": "q-a-6",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "competency": "R04",
            "difficulty": "B1",
            "opportunity_id": "o-06",
            "group": "g-a"
          },
          {
            "slot": "q-a-7",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "competency": "R08",
            "difficulty": "B2",
            "opportunity_id": "o-07",
            "group": "g-a"
          },
          {
            "slot": "q-a-8",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "competency": "R05",
            "difficulty": "C2",
            "opportunity_id": "o-08",
            "group": "g-a"
          },
          {
            "slot": "q-a-9",
            "family": "MULTIPLE_CHOICE",
            "competency": "R07",
            "difficulty": "C1",
            "opportunity_id": "o-09"
          },
          {
            "slot": "q-a-10",
            "family": "MULTIPLE_CHOICE",
            "competency": "R09",
            "difficulty": "C2",
            "opportunity_id": "o-10"
          }
        ],
        "word_budget": [
          55,
          86
        ],
        "groups": [
          {
            "ref": "g-a",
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
          "max": 11
        },
        "complexity": "Include accessible explicit details throughout the passage alongside nuanced claims, qualifications and perspectives that support C1 and C2 reading demands."
      }
    ],
    "skill_version": "2.6.0",
    "previous_content": [],
    "_transport_retries": 2,
    "assessment_contract": {
      "scoring_units": 10,
      "minimum_scoring_units": 8,
      "difficulty_ranges": {
        "A2": {
          "min": 2,
          "max": 4
        },
        "B1": {
          "min": 1,
          "max": 3
        },
        "B2": {
          "min": 1,
          "max": 3
        },
        "C1": {
          "min": 1,
          "max": 2
        },
        "C2": {
          "min": 1,
          "max": 3
        }
      },
      "minimum_distinct_competencies": 6,
      "competencies": {
        "R02": {
          "operation": "Locate or paraphrase information expressly stated in the passage.",
          "families": [
            "SHORT_ANSWER",
            "SENTENCE_COMPLETION",
            "MULTIPLE_CHOICE",
            "TRUE_FALSE_NOT_GIVEN"
          ]
        },
        "R03": {
          "operation": "Use surrounding language to determine the intended sense of a word or phrase.",
          "families": [
            "SHORT_ANSWER",
            "SENTENCE_COMPLETION",
            "VOCABULARY_IN_CONTEXT",
            "MULTIPLE_CHOICE"
          ]
        },
        "R06": {
          "operation": "Resolve a referring expression or interpret a cohesive link.",
          "families": [
            "REFERENCE_IDENTIFICATION",
            "MATCHING_SENTENCE_ENDINGS"
          ]
        },
        "R01": {
          "operation": "Identify the main message or summarize the text as a whole.",
          "families": [
            "MULTIPLE_CHOICE"
          ]
        },
        "R04": {
          "operation": "Derive a warranted implication from textual clues.",
          "families": [
            "MULTIPLE_CHOICE",
            "MATCHING_SENTENCE_ENDINGS"
          ]
        },
        "R08": {
          "operation": "Explain the relationship between a claim, reason, and evidence using the text.",
          "families": [
            "SHORT_ANSWER",
            "SENTENCE_COMPLETION",
            "MULTIPLE_CHOICE",
            "TRUE_FALSE_NOT_GIVEN",
            "YES_NO_NOT_GIVEN",
            "MATCHING_SENTENCE_ENDINGS"
          ]
        },
        "R07": {
          "operation": "Identify the author's position or communicative intent from textual evidence.",
          "families": [
            "MULTIPLE_CHOICE",
            "TRUE_FALSE_NOT_GIVEN",
            "YES_NO_NOT_GIVEN"
          ]
        },
        "R09": {
          "operation": "Integrate information from separated parts of the same passage into a single supported interpretation.",
          "families": [
            "MULTIPLE_CHOICE"
          ]
        },
        "R05": {
          "operation": "Identify the function, order, or relationship of parts of the discourse.",
          "families": [
            "MULTIPLE_CHOICE",
            "MATCHING_SENTENCE_ENDINGS"
          ]
        }
      },
      "max_multiple_choice": 6,
      "minimum_families": 2,
      "family_answers": {
        "SHORT_ANSWER": "One uniquely supported contiguous extract answering a single request. A count question must accept the exact count alone. For a count and a separate time or other detail, ask for one coherent passage description or use a compatible selection family.",
        "SENTENCE_COMPLETION": "One contiguous passage extract containing only the words in the gap.",
        "VOCABULARY_IN_CONTEXT": "One concise keyed sense in the same grammatical role as the expression. Plan three plausible competing senses.",
        "REFERENCE_IDENTIFICATION": "Use null answer. Supply the reference kind, exact target and exact, complete antecedent of up to 8 words, each with its actual sentence ID. Where a phrase repeats in its sentence, give an exact enclosing excerpt that singles out the occurrence. Give the grammatical or discourse link and check three distinct, eliminable alternatives.",
        "MULTIPLE_CHOICE": "One passage-supported keyed option text. Plan three plausible alternatives.",
        "TRUE_FALSE_NOT_GIVEN": "TRUE for explicit support of a factual proposition, FALSE for contradiction of the same proposition, or NOT_GIVEN when neither holds anywhere in the passage.",
        "YES_NO_NOT_GIVEN": "YES for the writer's endorsement, NO for an incompatible writer position, or NOT_GIVEN when the passage establishes neither. Distinguish reported views.",
        "MATCHING_SENTENCE_ENDINGS": "One keyed ending per stem in a shared bank. Check that the entire completed sentence is grammatical and supported."
      },
      "grouped_families": [
        "MATCHING_SENTENCE_ENDINGS"
      ],
      "standalone_judgment_families": [
        "TRUE_FALSE_NOT_GIVEN",
        "YES_NO_NOT_GIVEN"
      ],
      "extractive_units": {
        "min": 0,
        "max": 4
      },
      "preferences": {
        "multiple_choice": 3,
        "minimum_families": 3,
        "extractive_units": {
          "min": 1,
          "max": 3
        }
      },
      "extractive_word_limits": {
        "SHORT_ANSWER": 12,
        "SENTENCE_COMPLETION": 12
      },
      "evidence_minimum": {
        "anchored_spans_per_answer": 1,
        "separated_spans_for_R09": 2,
        "not_given_scope": "all_paragraphs"
      }
    },
    "frozen_passages": [
      {
        "slot": "passage-a",
        "title": "site-2091174",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-2091174-00, site-2091174-01, site-2091174-alternate. 737168: One director worried that changing the entrance would make the building harder to find. 7970196: Older visitors wanted a bench beside the water so they could rest during the walk. 8637732: The new assistant was patient with callers and always let them explain what had happened. 2875501 3803298 6136698 1223997 6568454 3477864 8309618 5421271 3521166 407465 3759172 3433465 2057505 328949 1364812"
          },
          {
            "ref": "b",
            "text": "The register lists site-2091174-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 1515900: One director worried that changing the entrance would make the building harder to find. 9135288: When the rain stopped, the younger volunteers carried every box back inside. 9139341: One director worried that changing the entrance would make the building harder to find. 3582096 1431594 4084525 9814601 4553680 8289524"
          },
          {
            "ref": "c",
            "text": "The register lists site-2091174-02. 1684606: The manager cancelled the appointment and put the newspapers back on their original shelf. 59804: A month earlier, these changes would have seemed impossible to everyone in the room. 9014323: The new assistant was patient with callers and always let them explain what had happened. 7590165: The new assistant was patient with callers and always let them explain what had happened. 7458552 7863060"
          },
          {
            "ref": "d",
            "text": "The register lists site-2091174-03. 2877511: Older visitors wanted a bench beside the water so they could rest during the walk. 5638187: At first, the application arrived in a sealed envelope that someone left by the main door. 4926944: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 8820540 5214118 7749007 6570648 1398631 8150832 1443610 9099080 4653944 99189 8879581 3833929 9425853 4394406 6800373"
          },
          {
            "ref": "e",
            "text": "The register lists site-2091174-04. 6628351: A month earlier, these changes would have seemed impossible to everyone in the room. 3369549: A month earlier, these changes would have seemed impossible to everyone in the room. 2042370: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 7698059: People agreed to keep detailed records and come back before the end of the month. 9642127 7521527"
          },
          {
            "ref": "f",
            "text": "The register lists site-2091174-05. 5350099: Older visitors wanted a bench beside the water so they could rest during the walk. 5574053: The new assistant was patient with callers and always let them explain what had happened. 1793761: The night staff disagreed with the decision and asked the director to leave the gate open. 9033623 3983970 9104006 2451269 3211721 9569410 4511983 6084657 4019185 592981 9842310 5150966 1733376 6744291 2011816"
          },
          {
            "ref": "g",
            "text": "The register lists site-2091174-06. 9001087: When the rain stopped, the younger volunteers carried every box back inside. 5410927: People agreed to keep detailed records and come back before the end of the month. 7250752: Several neighbours hoped to share the equipment, although the old timetable made that hard. 968062: At first, the application arrived in a sealed envelope that someone left by the main door. 8165111 838588 937200"
          },
          {
            "ref": "h",
            "text": "The register lists site-2091174-07. 8607846: During the second visit, each child received a card with a picture of the garden. 2999970: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 9631156: During the second visit, each child received a card with a picture of the garden. 2181198 9716769 2346178 7935191 2122454 5804361 4732723 521025 5094031 8076901 5753385 4268708 1710619 5170186 6647832 4245842"
          },
          {
            "ref": "i",
            "text": "The register lists site-2091174-08. 4294199: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9554008: One director worried that changing the entrance would make the building harder to find. 5211494: The night staff disagreed with the decision and asked the director to leave the gate open. 5426174 379184 3214229 6232054 1386374 1079898 4185845 3240322 5199168 2969995 9562470 2374671 2297594 9487501 4150992 4793873 3992584"
          },
          {
            "ref": "j",
            "text": "The register lists site-2091174-09. 1741336: After lunch, visitors could examine the notes next to the window near the staircase. 4281875: Before the holidays, the committee asked residents to write one observation on a postcard. 8441156: Several neighbours hoped to share the equipment, although the old timetable made that hard. 6869352: One director worried that changing the entrance would make the building harder to find. 9624963 7423690 2756370 7882514"
          },
          {
            "ref": "k",
            "text": "The register lists site-2091174-10. 8461227: At first, the application arrived in a sealed envelope that someone left by the main door. 6090982: A month earlier, these changes would have seemed impossible to everyone in the room. 9635889: During the second visit, each child received a card with a picture of the garden. 8525837 2174551 4338787 3826931 921355 7858551 8107112 6221757 3539275 2630569 349220 8484466 9052088 2411844 1856718 6972286"
          }
        ]
      }
    ],
    "passage_version": "fb44b6333baf3df6a5baa933b71f0cbfea589139bfb7eabe8f367044797aa6ec",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 76,
        "text": "The register lists site-2091174-00, site-2091174-01, site-2091174-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 77,
        "end": 172,
        "text": "737168: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 173,
        "end": 264,
        "text": "7970196: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 265,
        "end": 363,
        "text": "8637732: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 364,
        "end": 481,
        "text": "2875501 3803298 6136698 1223997 6568454 3477864 8309618 5421271 3521166 407465 3759172 3433465 2057505 328949 1364812"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-03."
      },
      {
        "id": "b2",
        "paragraph": "b",
        "start": 36,
        "end": 47,
        "text": "It is open."
      },
      {
        "id": "b3",
        "paragraph": "b",
        "start": 48,
        "end": 118,
        "text": "The cabinet and the ledger are locked, and the noticeboard is covered."
      },
      {
        "id": "b4",
        "paragraph": "b",
        "start": 119,
        "end": 215,
        "text": "1515900: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 216,
        "end": 301,
        "text": "9135288: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 302,
        "end": 398,
        "text": "9139341: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 399,
        "end": 446,
        "text": "3582096 1431594 4084525 9814601 4553680 8289524"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 36,
        "end": 135,
        "text": "1684606: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 136,
        "end": 227,
        "text": "59804: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 228,
        "end": 326,
        "text": "9014323: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 327,
        "end": 425,
        "text": "7590165: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 426,
        "end": 441,
        "text": "7458552 7863060"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 36,
        "end": 127,
        "text": "2877511: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 128,
        "end": 227,
        "text": "5638187: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 228,
        "end": 326,
        "text": "4926944: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 327,
        "end": 444,
        "text": "8820540 5214118 7749007 6570648 1398631 8150832 1443610 9099080 4653944 99189 8879581 3833929 9425853 4394406 6800373"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 36,
        "end": 129,
        "text": "6628351: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 130,
        "end": 223,
        "text": "3369549: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 224,
        "end": 322,
        "text": "2042370: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 323,
        "end": 413,
        "text": "7698059: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "e6",
        "paragraph": "e",
        "start": 414,
        "end": 429,
        "text": "9642127 7521527"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 36,
        "end": 127,
        "text": "5350099: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 128,
        "end": 226,
        "text": "5574053: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 227,
        "end": 326,
        "text": "1793761: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 327,
        "end": 445,
        "text": "9033623 3983970 9104006 2451269 3211721 9569410 4511983 6084657 4019185 592981 9842310 5150966 1733376 6744291 2011816"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 36,
        "end": 121,
        "text": "9001087: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 122,
        "end": 212,
        "text": "5410927: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 213,
        "end": 313,
        "text": "7250752: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 314,
        "end": 412,
        "text": "968062: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "start": 413,
        "end": 434,
        "text": "8165111 838588 937200"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 36,
        "end": 126,
        "text": "8607846: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 127,
        "end": 225,
        "text": "2999970: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 226,
        "end": 316,
        "text": "9631156: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 317,
        "end": 443,
        "text": "2181198 9716769 2346178 7935191 2122454 5804361 4732723 521025 5094031 8076901 5753385 4268708 1710619 5170186 6647832 4245842"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 36,
        "end": 136,
        "text": "4294199: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 137,
        "end": 233,
        "text": "9554008: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 234,
        "end": 333,
        "text": "5211494: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 334,
        "end": 468,
        "text": "5426174 379184 3214229 6232054 1386374 1079898 4185845 3240322 5199168 2969995 9562470 2374671 2297594 9487501 4150992 4793873 3992584"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "start": 36,
        "end": 129,
        "text": "1741336: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "start": 130,
        "end": 229,
        "text": "4281875: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "start": 230,
        "end": 330,
        "text": "8441156: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "start": 331,
        "end": 427,
        "text": "6869352: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "j6",
        "paragraph": "j",
        "start": 428,
        "end": 459,
        "text": "9624963 7423690 2756370 7882514"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "start": 36,
        "end": 135,
        "text": "8461227: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "start": 136,
        "end": 229,
        "text": "6090982: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "start": 230,
        "end": 320,
        "text": "9635889: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "start": 321,
        "end": 446,
        "text": "8525837 2174551 4338787 3826931 921355 7858551 8107112 6221757 3539275 2630569 349220 8484466 9052088 2411844 1856718 6972286"
      }
    ],
    "question_blueprints": [
      {
        "slot": "q-a-1",
        "opportunity_id": "o-01",
        "family": "SHORT_ANSWER",
        "competency": "R02",
        "difficulty": "A2",
        "tested_concept": "Fixture concept for o-01",
        "required_reasoning": "Fixture reading operation for o-01",
        "correct_answer": "site-2091174-00",
        "supporting_sentence_ids": [
          "a1"
        ],
        "reading_scope": {
          "mode": "explicit_detail",
          "paragraph_refs": [
            "a"
          ]
        },
        "distractor_difficulty": "Simple, understandable alternatives with clear contextual elimination."
      },
      {
        "slot": "q-a-2",
        "opportunity_id": "o-02",
        "family": "SHORT_ANSWER",
        "competency": "R02",
        "difficulty": "B2",
        "tested_concept": "Fixture concept for o-02",
        "required_reasoning": "Fixture reading operation for o-02",
        "correct_answer": "site-2091174-01",
        "supporting_sentence_ids": [
          "a1"
        ],
        "reading_scope": {
          "mode": "explicit_detail",
          "paragraph_refs": [
            "a"
          ]
        },
        "distractor_difficulty": "Semantically plausible alternatives requiring careful interpretation."
      },
      {
        "slot": "q-a-3",
        "opportunity_id": "o-03",
        "family": "VOCABULARY_IN_CONTEXT",
        "competency": "R03",
        "difficulty": "A2",
        "tested_concept": "Fixture concept for o-03",
        "required_reasoning": "Fixture reading operation for o-03",
        "correct_answer": "Detail 3 choice a",
        "supporting_sentence_ids": [
          "c1"
        ],
        "reading_scope": {
          "mode": "contextual",
          "paragraph_refs": [
            "c"
          ]
        },
        "distractor_difficulty": "Simple, understandable alternatives with clear contextual elimination."
      },
      {
        "slot": "q-a-4",
        "opportunity_id": "o-04",
        "family": "REFERENCE_IDENTIFICATION",
        "competency": "R06",
        "difficulty": "A2",
        "tested_concept": "Fixture concept for o-04",
        "required_reasoning": "Fixture reading operation for o-04",
        "correct_answer": "The register",
        "supporting_sentence_ids": [
          "b2",
          "b1"
        ],
        "reading_scope": {
          "mode": "target_and_antecedent",
          "paragraph_refs": [
            "b"
          ]
        },
        "distractor_difficulty": "Simple, understandable alternatives with clear contextual elimination."
      },
      {
        "slot": "q-a-5",
        "opportunity_id": "o-05",
        "family": "MULTIPLE_CHOICE",
        "competency": "R01",
        "difficulty": "B1",
        "tested_concept": "Fixture concept for o-05",
        "required_reasoning": "Fixture reading operation for o-05",
        "correct_answer": "Detail 5 choice a",
        "supporting_sentence_ids": [
          "e1",
          "g1"
        ],
        "reading_scope": {
          "mode": "whole_passage",
          "paragraph_refs": [
            "a",
            "b",
            "c",
            "d",
            "e",
            "f",
            "g",
            "h",
            "i",
            "j",
            "k"
          ]
        },
        "distractor_difficulty": "Reasonable alternatives requiring attention to nearby context."
      },
      {
        "slot": "q-a-6",
        "opportunity_id": "o-06",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "competency": "R04",
        "difficulty": "B1",
        "tested_concept": "Fixture concept for o-06",
        "required_reasoning": "Fixture reading operation for o-06",
        "correct_answer": "Endings option b",
        "supporting_sentence_ids": [
          "f1"
        ],
        "reading_scope": {
          "mode": "contextual",
          "paragraph_refs": [
            "f"
          ]
        },
        "distractor_difficulty": "Reasonable alternatives requiring attention to nearby context."
      },
      {
        "slot": "q-a-7",
        "opportunity_id": "o-07",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "competency": "R08",
        "difficulty": "B2",
        "tested_concept": "Fixture concept for o-07",
        "required_reasoning": "Fixture reading operation for o-07",
        "correct_answer": "Endings option c",
        "supporting_sentence_ids": [
          "g1"
        ],
        "reading_scope": {
          "mode": "contextual",
          "paragraph_refs": [
            "g"
          ]
        },
        "distractor_difficulty": "Semantically plausible alternatives requiring careful interpretation."
      },
      {
        "slot": "q-a-8",
        "opportunity_id": "o-08",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "competency": "R05",
        "difficulty": "C2",
        "tested_concept": "Fixture concept for o-08",
        "required_reasoning": "Fixture reading operation for o-08",
        "correct_answer": "Endings option d",
        "supporting_sentence_ids": [
          "h1"
        ],
        "reading_scope": {
          "mode": "contextual",
          "paragraph_refs": [
            "h"
          ]
        },
        "distractor_difficulty": "Subtle alternatives requiring precise linguistic and contextual discrimination."
      },
      {
        "slot": "q-a-9",
        "opportunity_id": "o-09",
        "family": "MULTIPLE_CHOICE",
        "competency": "R07",
        "difficulty": "C1",
        "tested_concept": "Fixture concept for o-09",
        "required_reasoning": "Fixture reading operation for o-09",
        "correct_answer": "Detail 9 choice a",
        "supporting_sentence_ids": [
          "i1"
        ],
        "reading_scope": {
          "mode": "whole_passage",
          "paragraph_refs": [
            "a",
            "b",
            "c",
            "d",
            "e",
            "f",
            "g",
            "h",
            "i",
            "j",
            "k"
          ]
        },
        "distractor_difficulty": "Strong competing interpretations requiring discourse-level reasoning."
      },
      {
        "slot": "q-a-10",
        "opportunity_id": "o-10",
        "family": "MULTIPLE_CHOICE",
        "competency": "R09",
        "difficulty": "C2",
        "tested_concept": "Fixture concept for o-10",
        "required_reasoning": "Fixture reading operation for o-10",
        "correct_answer": "Detail 10 choice a",
        "supporting_sentence_ids": [
          "j1",
          "a1"
        ],
        "reading_scope": {
          "mode": "whole_passage",
          "paragraph_refs": [
            "a",
            "b",
            "c",
            "d",
            "e",
            "f",
            "g",
            "h",
            "i",
            "j",
            "k"
          ]
        },
        "distractor_difficulty": "Subtle alternatives requiring precise linguistic and contextual discrimination."
      }
    ],
    "approved_references": [
      {
        "id": "s-498a4549c12425ddce56a3dfe04761",
        "slot": "q-a-4",
        "target": {
          "paragraph": "b",
          "text": "It",
          "sentence_id": "b2",
          "context": null
        },
        "antecedent": {
          "paragraph": "b",
          "text": "The register",
          "sentence_id": "b1",
          "context": null
        }
      }
    ],
    "segment": "questions",
    "_http_reserve": 1
  }
}
```

### 2026-12-31 04:29:23 +0330 · questions · decoded-response

[Event 36](events/000036-20261231-042923+0330-questions-decoded-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "groups": [
        {
          "ref": "g-a",
          "instructions": "Complete the task.",
          "headers": "[redacted]",
          "reuse": false,
          "options": [
            {
              "ref": "a",
              "text": "Endings option a"
            },
            {
              "ref": "b",
              "text": "Endings option b"
            },
            {
              "ref": "c",
              "text": "Endings option c"
            },
            {
              "ref": "d",
              "text": "Endings option d"
            }
          ]
        }
      ]
    }
  ],
  "questions": [
    {
      "slot": "q-a-1",
      "prompt": "What site-2091174 detail appears at number 1?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-2091174-00"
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
            "text": "site-2091174-00",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-2",
      "prompt": "What site-2091174 detail appears at number 2?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-2091174-01"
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
            "text": "site-2091174-01",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-3",
      "prompt": "What site-2091174 detail appears at number 3?",
      "justification": "Fixture",
      "family": "VOCABULARY_IN_CONTEXT",
      "options": [
        {
          "ref": "a",
          "text": "Detail 3 choice a"
        },
        {
          "ref": "b",
          "text": "Detail 3 choice b"
        },
        {
          "ref": "c",
          "text": "Detail 3 choice c"
        },
        {
          "ref": "d",
          "text": "Detail 3 choice d"
        }
      ],
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "c",
            "text": "site-2091174-02",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-4",
      "prompt": "What site-2091174 detail appears at number 4?",
      "justification": "Fixture",
      "family": "REFERENCE_IDENTIFICATION",
      "candidate_id": "s-498a4549c12425ddce56a3dfe04761",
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
        "text": "It",
        "sentence_id": null,
        "context": null
      },
      "referent": {
        "paragraph": "b",
        "text": "The register",
        "sentence_id": null,
        "context": null
      },
      "additional_anchors": []
    },
    {
      "slot": "q-a-5",
      "prompt": "What site-2091174 detail appears at number 5?",
      "justification": "Fixture",
      "family": "MULTIPLE_CHOICE",
      "options": [
        {
          "ref": "a",
          "text": "Detail 5 choice a with different wording"
        },
        {
          "ref": "b",
          "text": "Detail 5 choice b"
        },
        {
          "ref": "c",
          "text": "Detail 5 choice c"
        },
        {
          "ref": "d",
          "text": "Detail 5 choice d"
        }
      ],
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "e",
            "text": "site-2091174-04",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "g",
            "text": "The register lists site-2091174-06",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-6",
      "prompt": "What site-2091174 detail appears at number 6?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "site-2091174-05",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-7",
      "prompt": "What site-2091174 detail appears at number 7?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-2091174-06",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-8",
      "prompt": "What site-2091174 detail appears at number 8?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-2091174-07",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-9",
      "prompt": "What site-2091174 detail appears at number 9?",
      "justification": "Fixture",
      "family": "MULTIPLE_CHOICE",
      "options": [
        {
          "ref": "a",
          "text": "Detail 9 choice a"
        },
        {
          "ref": "b",
          "text": "Detail 9 choice b"
        },
        {
          "ref": "c",
          "text": "Detail 9 choice c"
        },
        {
          "ref": "d",
          "text": "Detail 9 choice d"
        }
      ],
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "i",
            "text": "site-2091174-08",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-10",
      "prompt": "What site-2091174 detail appears at number 10?",
      "justification": "Fixture",
      "family": "MULTIPLE_CHOICE",
      "options": [
        {
          "ref": "a",
          "text": "Detail 10 choice a"
        },
        {
          "ref": "b",
          "text": "Detail 10 choice b"
        },
        {
          "ref": "c",
          "text": "Detail 10 choice c"
        },
        {
          "ref": "d",
          "text": "Detail 10 choice d"
        }
      ],
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "j",
            "text": "site-2091174-09",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "a",
            "text": "The register lists site-2091174-00, site-2091174-01, site-2091174-alternate",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    }
  ],
  "rationale": "Offline fixture"
}
```

### 2026-12-31 04:29:23 +0330 · questions · validated-response

[Event 37](events/000037-20261231-042923+0330-questions-validated-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "groups": [
        {
          "ref": "g-a",
          "instructions": "Complete the task.",
          "headers": "[redacted]",
          "reuse": false,
          "options": [
            {
              "ref": "a",
              "text": "Endings option a"
            },
            {
              "ref": "b",
              "text": "Endings option b"
            },
            {
              "ref": "c",
              "text": "Endings option c"
            },
            {
              "ref": "d",
              "text": "Endings option d"
            }
          ]
        }
      ]
    }
  ],
  "questions": [
    {
      "slot": "q-a-1",
      "prompt": "What site-2091174 detail appears at number 1?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-2091174-00"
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
            "text": "site-2091174-00",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-2",
      "prompt": "What site-2091174 detail appears at number 2?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-2091174-01"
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
            "text": "site-2091174-01",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-3",
      "prompt": "What site-2091174 detail appears at number 3?",
      "justification": "Fixture",
      "family": "VOCABULARY_IN_CONTEXT",
      "options": [
        {
          "ref": "a",
          "text": "Detail 3 choice a"
        },
        {
          "ref": "b",
          "text": "Detail 3 choice b"
        },
        {
          "ref": "c",
          "text": "Detail 3 choice c"
        },
        {
          "ref": "d",
          "text": "Detail 3 choice d"
        }
      ],
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "c",
            "text": "site-2091174-02",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-4",
      "prompt": "What site-2091174 detail appears at number 4?",
      "justification": "Fixture",
      "family": "REFERENCE_IDENTIFICATION",
      "candidate_id": "s-498a4549c12425ddce56a3dfe04761",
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
        "text": "It",
        "sentence_id": null,
        "context": null
      },
      "referent": {
        "paragraph": "b",
        "text": "The register",
        "sentence_id": null,
        "context": null
      },
      "additional_anchors": []
    },
    {
      "slot": "q-a-5",
      "prompt": "What site-2091174 detail appears at number 5?",
      "justification": "Fixture",
      "family": "MULTIPLE_CHOICE",
      "options": [
        {
          "ref": "a",
          "text": "Detail 5 choice a with different wording"
        },
        {
          "ref": "b",
          "text": "Detail 5 choice b"
        },
        {
          "ref": "c",
          "text": "Detail 5 choice c"
        },
        {
          "ref": "d",
          "text": "Detail 5 choice d"
        }
      ],
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "e",
            "text": "site-2091174-04",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "g",
            "text": "The register lists site-2091174-06",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-6",
      "prompt": "What site-2091174 detail appears at number 6?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "site-2091174-05",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-7",
      "prompt": "What site-2091174 detail appears at number 7?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-2091174-06",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-8",
      "prompt": "What site-2091174 detail appears at number 8?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-2091174-07",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-9",
      "prompt": "What site-2091174 detail appears at number 9?",
      "justification": "Fixture",
      "family": "MULTIPLE_CHOICE",
      "options": [
        {
          "ref": "a",
          "text": "Detail 9 choice a"
        },
        {
          "ref": "b",
          "text": "Detail 9 choice b"
        },
        {
          "ref": "c",
          "text": "Detail 9 choice c"
        },
        {
          "ref": "d",
          "text": "Detail 9 choice d"
        }
      ],
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "i",
            "text": "site-2091174-08",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-10",
      "prompt": "What site-2091174 detail appears at number 10?",
      "justification": "Fixture",
      "family": "MULTIPLE_CHOICE",
      "options": [
        {
          "ref": "a",
          "text": "Detail 10 choice a"
        },
        {
          "ref": "b",
          "text": "Detail 10 choice b"
        },
        {
          "ref": "c",
          "text": "Detail 10 choice c"
        },
        {
          "ref": "d",
          "text": "Detail 10 choice d"
        }
      ],
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "j",
            "text": "site-2091174-09",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "a",
            "text": "The register lists site-2091174-00, site-2091174-01, site-2091174-alternate",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    }
  ],
  "rationale": "Offline fixture"
}
```

### 2026-12-31 04:29:23 +0330 · reference_resolution · reference-spans

[Event 39](events/000039-20261231-042923+0330-reference_resolution-reference-spans.json)

```
{
  "slot": "q-a-4",
  "opportunity_id": "o-04",
  "target_span_id": "s-498a4549c12425ddce56a3dfe04761",
  "options": {
    "a": {
      "span_id": "s-d568bdc0259b2f39b6713b12bb99d8",
      "paragraph": "b",
      "text": "The register",
      "sentence_id": "b1",
      "context": null,
      "start": 0,
      "end": 12
    },
    "b": {
      "span_id": "s-4c435994a8e89215c94eab60fcdf76",
      "paragraph": "b",
      "text": "The cabinet",
      "sentence_id": "b3",
      "context": null,
      "start": 48,
      "end": 59
    },
    "c": {
      "span_id": "s-24b585e7f3ba59a7934640ef8196b8",
      "paragraph": "b",
      "text": "the ledger",
      "sentence_id": "b3",
      "context": null,
      "start": 64,
      "end": 74
    },
    "d": {
      "span_id": "s-14d737170d0eb5f07274bb61d616dd",
      "paragraph": "b",
      "text": "the noticeboard",
      "sentence_id": "b3",
      "context": null,
      "start": 91,
      "end": 106
    }
  }
}
```

### 2026-12-31 04:29:23 +0330 · questions · candidate-validated

[Event 40](events/000040-20261231-042923+0330-questions-candidate-validated.json)

```
{
  "questions": [
    {
      "difficulty": "A2",
      "id": "unit-567c378e163a757f6e76096d73bcc3a9",
      "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
      "target_band": "B2",
      "competency": "R02",
      "prompt": "What site-2091174 detail appears at number 1?",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 12
      }
    },
    {
      "difficulty": "B2",
      "id": "unit-37be2745d31757c5ac94492c617b44d5",
      "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
      "target_band": "B2",
      "competency": "R02",
      "prompt": "What site-2091174 detail appears at number 2?",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 12
      }
    },
    {
      "difficulty": "A2",
      "id": "unit-48496e79d67092f8f9641e72586c5b5e",
      "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
      "target_band": "B2",
      "competency": "R03",
      "prompt": "What site-2091174 detail appears at number 3?",
      "family": "VOCABULARY_IN_CONTEXT",
      "response": {
        "options": [
          {
            "id": "option-0d46b2b3d491c9068360d457a3da5685",
            "text": "Detail 3 choice b"
          },
          {
            "id": "option-afef2aa997e7a94f726cd91709794d54",
            "text": "Detail 3 choice a"
          },
          {
            "id": "option-b7b5e6b0b69b3cf818fee05e49cb6ca2",
            "text": "Detail 3 choice d"
          },
          {
            "id": "option-bd08c5c8500feb588971c40c9196ecdd",
            "text": "Detail 3 choice c"
          }
        ]
      }
    },
    {
      "difficulty": "A2",
      "id": "unit-76f615ee71fc64f9bb0ee9f93dc35822",
      "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
      "target_band": "B2",
      "competency": "R06",
      "prompt": "In paragraph B, what does “It” refer to?",
      "family": "REFERENCE_IDENTIFICATION",
      "response": {
        "options": [
          {
            "id": "option-56f262d5d51bc2ca88117a16dd2cb882",
            "text": "The register"
          },
          {
            "id": "option-ab608793dd39be34d158779d569a3286",
            "text": "The cabinet"
          },
          {
            "id": "option-bb3df6d21e006b800a8ac05fd788187e",
            "text": "the ledger"
          },
          {
            "id": "option-f38c56d2d76427a819dbe6c955e45e95",
            "text": "the noticeboard"
          }
        ],
        "expression": {
          "id": "expression-5918cb58e4b5d54ea08ca840264bff85",
          "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
          "paragraph_id": "para-b45e9e6fcd7ee1ff954846e66508d4be",
          "start": 36,
          "end": 38,
          "text": "It"
        }
      }
    },
    {
      "difficulty": "B1",
      "id": "unit-d83f6ee974652c515661b0d63bf1e424",
      "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
      "target_band": "B2",
      "competency": "R01",
      "prompt": "What site-2091174 detail appears at number 5?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-0c83743eed204ab4efd2c8b07a14b7a9",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
            "text": "Detail 5 choice a with different wording"
          },
          {
            "id": "option-93d2beddc87a26144396a69e894f9da3",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-b96d2265a96fd39dc1c4f5dad5f80c1e",
            "text": "Detail 5 choice d"
          }
        ]
      }
    },
    {
      "difficulty": "B1",
      "task_id": "group-23b0cebb430326526cbe3a4aaae7fe07",
      "id": "unit-f318c09c90b163dae38e046f9b7710fd",
      "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
      "target_band": "B2",
      "competency": "R04",
      "prompt": "What site-2091174 detail appears at number 6?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-23b0cebb430326526cbe3a4aaae7fe07"
      }
    },
    {
      "difficulty": "B2",
      "task_id": "group-23b0cebb430326526cbe3a4aaae7fe07",
      "id": "unit-c709c4fe76ba3cbac32b8be245b6ac7c",
      "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
      "target_band": "B2",
      "competency": "R08",
      "prompt": "What site-2091174 detail appears at number 7?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-23b0cebb430326526cbe3a4aaae7fe07"
      }
    },
    {
      "difficulty": "C2",
      "task_id": "group-23b0cebb430326526cbe3a4aaae7fe07",
      "id": "unit-f1df688219774055e5fdb33cba2ce898",
      "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
      "target_band": "B2",
      "competency": "R05",
      "prompt": "What site-2091174 detail appears at number 8?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-23b0cebb430326526cbe3a4aaae7fe07"
      }
    },
    {
      "difficulty": "C1",
      "id": "unit-fb96680b5d9d0f659ff12c9138b938d6",
      "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
      "target_band": "B2",
      "competency": "R07",
      "prompt": "What site-2091174 detail appears at number 9?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-32c8b5c2c928dcd816b3eb5a3ecc57ee",
            "text": "Detail 9 choice d"
          },
          {
            "id": "option-6b71205df2f50aeda1bbd04bb1216dab",
            "text": "Detail 9 choice c"
          },
          {
            "id": "option-7cb9465945007130c2f8acf99ddb8644",
            "text": "Detail 9 choice b"
          },
          {
            "id": "option-bacf415d111c7ed8d5bf8412c2561218",
            "text": "Detail 9 choice a"
          }
        ]
      }
    },
    {
      "difficulty": "C2",
      "id": "unit-6e6b065da0b799afaa7c9ba8af10f7db",
      "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
      "target_band": "B2",
      "competency": "R09",
      "prompt": "What site-2091174 detail appears at number 10?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-07db9d15ec7bd0f3be62baebf085d80e",
            "text": "Detail 10 choice a"
          },
          {
            "id": "option-2c1695d9c04d252d761e4bc9beb06d4e",
            "text": "Detail 10 choice b"
          },
          {
            "id": "option-74dd9bd6137b059713bfe5a3fef3e36f",
            "text": "Detail 10 choice c"
          },
          {
            "id": "option-aabc53a0e31de8ac31d7fbd381207738",
            "text": "Detail 10 choice d"
          }
        ]
      }
    }
  ],
  "author_answers": [
    {
      "unit_id": "unit-567c378e163a757f6e76096d73bcc3a9",
      "answer": [
        "site-2091174-00"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-d27729d90ce2a3a83b61ce8c6f914e3a",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-cf85153453820428b063a78b4f358a62",
            "start": 19,
            "end": 34,
            "text": "site-2091174-00"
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
      "unit_id": "unit-37be2745d31757c5ac94492c617b44d5",
      "answer": [
        "site-2091174-01"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-fef88754ce59f622681eaa96377fba1e",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-cf85153453820428b063a78b4f358a62",
            "start": 36,
            "end": 51,
            "text": "site-2091174-01"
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
      "unit_id": "unit-48496e79d67092f8f9641e72586c5b5e",
      "answer": "option-afef2aa997e7a94f726cd91709794d54",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-67826fafa67f90c2fda976f923756eec",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-c2dc0f544f52233064d718de481d7a18",
            "start": 19,
            "end": 34,
            "text": "site-2091174-02"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-76f615ee71fc64f9bb0ee9f93dc35822",
      "answer": "option-56f262d5d51bc2ca88117a16dd2cb882",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "expression-5918cb58e4b5d54ea08ca840264bff85",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-b45e9e6fcd7ee1ff954846e66508d4be",
            "start": 36,
            "end": 38,
            "text": "It"
          },
          {
            "id": "option-56f262d5d51bc2ca88117a16dd2cb882",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-b45e9e6fcd7ee1ff954846e66508d4be",
            "start": 0,
            "end": 12,
            "text": "The register"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-d83f6ee974652c515661b0d63bf1e424",
      "answer": "option-62b9b398cc04c3774f927b9aef4a1cdf",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-515c3bf9596e9b75186a62a92125721b",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-46a2b5f7f016d965abbfe22feda3f08e",
            "start": 19,
            "end": 34,
            "text": "site-2091174-04"
          },
          {
            "id": "span-b5f6d7e217a64c5d9a0bed76fb799366",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-dbfdc06ed1503422ba15edbee3ae8794",
            "start": 0,
            "end": 34,
            "text": "The register lists site-2091174-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-f318c09c90b163dae38e046f9b7710fd",
      "answer": "option-220663047f019459ee49faea8d3d442d",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-dfb603a3cb9ca9f7c8644bd97a88c869",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-9c89db638064d8d3b1584204f8145cd6",
            "start": 19,
            "end": 34,
            "text": "site-2091174-05"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-c709c4fe76ba3cbac32b8be245b6ac7c",
      "answer": "option-b0ea3777a13a30b7a3deb8b39d001d01",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-c3102458c232288f3a97c46858f9d6aa",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-dbfdc06ed1503422ba15edbee3ae8794",
            "start": 19,
            "end": 34,
            "text": "site-2091174-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-f1df688219774055e5fdb33cba2ce898",
      "answer": "option-50aee7edab9001ea39dce46ea26548af",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-2316c246f5f8020ea1d3bddfa316627a",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-ff731a503153079c607ff0fd291c46fe",
            "start": 19,
            "end": 34,
            "text": "site-2091174-07"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-fb96680b5d9d0f659ff12c9138b938d6",
      "answer": "option-bacf415d111c7ed8d5bf8412c2561218",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-22134327967c58a38b8b55482dd99a8b",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-e0272fbb97adde517cd6c0226af8cf15",
            "start": 19,
            "end": 34,
            "text": "site-2091174-08"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-6e6b065da0b799afaa7c9ba8af10f7db",
      "answer": "option-07db9d15ec7bd0f3be62baebf085d80e",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-32c7c4894393badfc47c4674472afb3f",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-936a6e1136ce15f058b0c11eef256681",
            "start": 19,
            "end": 34,
            "text": "site-2091174-09"
          },
          {
            "id": "span-65b94e9ef515432821446b9b3508b2d7",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-cf85153453820428b063a78b4f358a62",
            "start": 0,
            "end": 75,
            "text": "The register lists site-2091174-00, site-2091174-01, site-2091174-alternate"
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
      "id": "passage-4f69a6dfb675befbe967ce402ae056cd",
      "ordinal": 1,
      "target_band": "B2",
      "genre": "opinion_article",
      "topic": "technology in daily life",
      "reading_purpose": "information_and_argument",
      "title": "site-2091174",
      "word_count": 748,
      "paragraphs": [
        {
          "id": "para-cf85153453820428b063a78b4f358a62",
          "text": "The register lists site-2091174-00, site-2091174-01, site-2091174-alternate. 737168: One director worried that changing the entrance would make the building harder to find. 7970196: Older visitors wanted a bench beside the water so they could rest during the walk. 8637732: The new assistant was patient with callers and always let them explain what had happened. 2875501 3803298 6136698 1223997 6568454 3477864 8309618 5421271 3521166 407465 3759172 3433465 2057505 328949 1364812"
        },
        {
          "id": "para-b45e9e6fcd7ee1ff954846e66508d4be",
          "text": "The register lists site-2091174-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 1515900: One director worried that changing the entrance would make the building harder to find. 9135288: When the rain stopped, the younger volunteers carried every box back inside. 9139341: One director worried that changing the entrance would make the building harder to find. 3582096 1431594 4084525 9814601 4553680 8289524"
        },
        {
          "id": "para-c2dc0f544f52233064d718de481d7a18",
          "text": "The register lists site-2091174-02. 1684606: The manager cancelled the appointment and put the newspapers back on their original shelf. 59804: A month earlier, these changes would have seemed impossible to everyone in the room. 9014323: The new assistant was patient with callers and always let them explain what had happened. 7590165: The new assistant was patient with callers and always let them explain what had happened. 7458552 7863060"
        },
        {
          "id": "para-c61b5b81087b8f577f7d4efdb8808774",
          "text": "The register lists site-2091174-03. 2877511: Older visitors wanted a bench beside the water so they could rest during the walk. 5638187: At first, the application arrived in a sealed envelope that someone left by the main door. 4926944: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 8820540 5214118 7749007 6570648 1398631 8150832 1443610 9099080 4653944 99189 8879581 3833929 9425853 4394406 6800373"
        },
        {
          "id": "para-46a2b5f7f016d965abbfe22feda3f08e",
          "text": "The register lists site-2091174-04. 6628351: A month earlier, these changes would have seemed impossible to everyone in the room. 3369549: A month earlier, these changes would have seemed impossible to everyone in the room. 2042370: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 7698059: People agreed to keep detailed records and come back before the end of the month. 9642127 7521527"
        },
        {
          "id": "para-9c89db638064d8d3b1584204f8145cd6",
          "text": "The register lists site-2091174-05. 5350099: Older visitors wanted a bench beside the water so they could rest during the walk. 5574053: The new assistant was patient with callers and always let them explain what had happened. 1793761: The night staff disagreed with the decision and asked the director to leave the gate open. 9033623 3983970 9104006 2451269 3211721 9569410 4511983 6084657 4019185 592981 9842310 5150966 1733376 6744291 2011816"
        },
        {
          "id": "para-dbfdc06ed1503422ba15edbee3ae8794",
          "text": "The register lists site-2091174-06. 9001087: When the rain stopped, the younger volunteers carried every box back inside. 5410927: People agreed to keep detailed records and come back before the end of the month. 7250752: Several neighbours hoped to share the equipment, although the old timetable made that hard. 968062: At first, the application arrived in a sealed envelope that someone left by the main door. 8165111 838588 937200"
        },
        {
          "id": "para-ff731a503153079c607ff0fd291c46fe",
          "text": "The register lists site-2091174-07. 8607846: During the second visit, each child received a card with a picture of the garden. 2999970: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 9631156: During the second visit, each child received a card with a picture of the garden. 2181198 9716769 2346178 7935191 2122454 5804361 4732723 521025 5094031 8076901 5753385 4268708 1710619 5170186 6647832 4245842"
        },
        {
          "id": "para-e0272fbb97adde517cd6c0226af8cf15",
          "text": "The register lists site-2091174-08. 4294199: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9554008: One director worried that changing the entrance would make the building harder to find. 5211494: The night staff disagreed with the decision and asked the director to leave the gate open. 5426174 379184 3214229 6232054 1386374 1079898 4185845 3240322 5199168 2969995 9562470 2374671 2297594 9487501 4150992 4793873 3992584"
        },
        {
          "id": "para-936a6e1136ce15f058b0c11eef256681",
          "text": "The register lists site-2091174-09. 1741336: After lunch, visitors could examine the notes next to the window near the staircase. 4281875: Before the holidays, the committee asked residents to write one observation on a postcard. 8441156: Several neighbours hoped to share the equipment, although the old timetable made that hard. 6869352: One director worried that changing the entrance would make the building harder to find. 9624963 7423690 2756370 7882514"
        },
        {
          "id": "para-c2978ae1a4b07a8e5b505577c0433498",
          "text": "The register lists site-2091174-10. 8461227: At first, the application arrived in a sealed envelope that someone left by the main door. 6090982: A month earlier, these changes would have seemed impossible to everyone in the room. 9635889: During the second visit, each child received a card with a picture of the garden. 8525837 2174551 4338787 3826931 921355 7858551 8107112 6221757 3539275 2630569 349220 8484466 9052088 2411844 1856718 6972286"
        }
      ]
    }
  ],
  "allocation_slots": {
    "q-a-1": {
      "question_id": "unit-567c378e163a757f6e76096d73bcc3a9",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-2": {
      "question_id": "unit-37be2745d31757c5ac94492c617b44d5",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-3": {
      "question_id": "unit-48496e79d67092f8f9641e72586c5b5e",
      "reading_operation": "Use surrounding language to determine the intended sense of a word or phrase."
    },
    "q-a-4": {
      "question_id": "unit-76f615ee71fc64f9bb0ee9f93dc35822",
      "reading_operation": "Resolve a referring expression or interpret a cohesive link."
    },
    "q-a-5": {
      "question_id": "unit-d83f6ee974652c515661b0d63bf1e424",
      "reading_operation": "Identify the main message or summarize the text as a whole."
    },
    "q-a-6": {
      "question_id": "unit-f318c09c90b163dae38e046f9b7710fd",
      "reading_operation": "Derive a warranted implication from textual clues."
    },
    "q-a-7": {
      "question_id": "unit-c709c4fe76ba3cbac32b8be245b6ac7c",
      "reading_operation": "Explain the relationship between a claim, reason, and evidence using the text."
    },
    "q-a-8": {
      "question_id": "unit-f1df688219774055e5fdb33cba2ce898",
      "reading_operation": "Identify the function, order, or relationship of parts of the discourse."
    },
    "q-a-9": {
      "question_id": "unit-fb96680b5d9d0f659ff12c9138b938d6",
      "reading_operation": "Identify the author's position or communicative intent from textual evidence."
    },
    "q-a-10": {
      "question_id": "unit-6e6b065da0b799afaa7c9ba8af10f7db",
      "reading_operation": "Integrate information from separated parts of the same passage into a single supported interpretation."
    }
  }
}
```

### 2026-12-31 04:29:24 +0330 · reference_resolution · reference-spans

[Event 68](events/000068-20261231-042924+0330-reference_resolution-reference-spans.json)

```
{
  "slot": "q-a-4",
  "opportunity_id": "o-04",
  "target_span_id": "s-498a4549c12425ddce56a3dfe04761",
  "options": {
    "a": {
      "span_id": "s-d568bdc0259b2f39b6713b12bb99d8",
      "paragraph": "b",
      "text": "The register",
      "sentence_id": "b1",
      "context": null,
      "start": 0,
      "end": 12
    },
    "b": {
      "span_id": "s-4c435994a8e89215c94eab60fcdf76",
      "paragraph": "b",
      "text": "The cabinet",
      "sentence_id": "b3",
      "context": null,
      "start": 48,
      "end": 59
    },
    "c": {
      "span_id": "s-24b585e7f3ba59a7934640ef8196b8",
      "paragraph": "b",
      "text": "the ledger",
      "sentence_id": "b3",
      "context": null,
      "start": 64,
      "end": 74
    },
    "d": {
      "span_id": "s-14d737170d0eb5f07274bb61d616dd",
      "paragraph": "b",
      "text": "the noticeboard",
      "sentence_id": "b3",
      "context": null,
      "start": 91,
      "end": 106
    }
  }
}
```

### 2026-12-31 04:29:24 +0330 · questions · candidate-validated

[Event 69](events/000069-20261231-042924+0330-questions-candidate-validated.json)

```
{
  "questions": [
    {
      "difficulty": "A2",
      "id": "unit-567c378e163a757f6e76096d73bcc3a9",
      "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
      "target_band": "B2",
      "competency": "R02",
      "prompt": "What site-2091174 detail appears at number 1?",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 12
      }
    },
    {
      "difficulty": "B2",
      "id": "unit-37be2745d31757c5ac94492c617b44d5",
      "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
      "target_band": "B2",
      "competency": "R02",
      "prompt": "What site-2091174 detail appears at number 2?",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 12
      }
    },
    {
      "difficulty": "A2",
      "id": "unit-48496e79d67092f8f9641e72586c5b5e",
      "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
      "target_band": "B2",
      "competency": "R03",
      "prompt": "What site-2091174 detail appears at number 3?",
      "family": "VOCABULARY_IN_CONTEXT",
      "response": {
        "options": [
          {
            "id": "option-0d46b2b3d491c9068360d457a3da5685",
            "text": "Detail 3 choice b"
          },
          {
            "id": "option-afef2aa997e7a94f726cd91709794d54",
            "text": "Detail 3 choice a"
          },
          {
            "id": "option-b7b5e6b0b69b3cf818fee05e49cb6ca2",
            "text": "Detail 3 choice d"
          },
          {
            "id": "option-bd08c5c8500feb588971c40c9196ecdd",
            "text": "Detail 3 choice c"
          }
        ]
      }
    },
    {
      "difficulty": "A2",
      "id": "unit-76f615ee71fc64f9bb0ee9f93dc35822",
      "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
      "target_band": "B2",
      "competency": "R06",
      "prompt": "In paragraph B, what does “It” refer to?",
      "family": "REFERENCE_IDENTIFICATION",
      "response": {
        "options": [
          {
            "id": "option-56f262d5d51bc2ca88117a16dd2cb882",
            "text": "The register"
          },
          {
            "id": "option-ab608793dd39be34d158779d569a3286",
            "text": "The cabinet"
          },
          {
            "id": "option-bb3df6d21e006b800a8ac05fd788187e",
            "text": "the ledger"
          },
          {
            "id": "option-f38c56d2d76427a819dbe6c955e45e95",
            "text": "the noticeboard"
          }
        ],
        "expression": {
          "id": "expression-5918cb58e4b5d54ea08ca840264bff85",
          "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
          "paragraph_id": "para-b45e9e6fcd7ee1ff954846e66508d4be",
          "start": 36,
          "end": 38,
          "text": "It"
        }
      }
    },
    {
      "difficulty": "B1",
      "id": "unit-d83f6ee974652c515661b0d63bf1e424",
      "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
      "target_band": "B2",
      "competency": "R01",
      "prompt": "What site-2091174 detail appears at number 5?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-0c83743eed204ab4efd2c8b07a14b7a9",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
            "text": "Detail 5 choice a with different wording again"
          },
          {
            "id": "option-93d2beddc87a26144396a69e894f9da3",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-b96d2265a96fd39dc1c4f5dad5f80c1e",
            "text": "Detail 5 choice d"
          }
        ]
      }
    },
    {
      "difficulty": "B1",
      "task_id": "group-23b0cebb430326526cbe3a4aaae7fe07",
      "id": "unit-f318c09c90b163dae38e046f9b7710fd",
      "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
      "target_band": "B2",
      "competency": "R04",
      "prompt": "What site-2091174 detail appears at number 6?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-23b0cebb430326526cbe3a4aaae7fe07"
      }
    },
    {
      "difficulty": "B2",
      "task_id": "group-23b0cebb430326526cbe3a4aaae7fe07",
      "id": "unit-c709c4fe76ba3cbac32b8be245b6ac7c",
      "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
      "target_band": "B2",
      "competency": "R08",
      "prompt": "What site-2091174 detail appears at number 7?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-23b0cebb430326526cbe3a4aaae7fe07"
      }
    },
    {
      "difficulty": "C2",
      "task_id": "group-23b0cebb430326526cbe3a4aaae7fe07",
      "id": "unit-f1df688219774055e5fdb33cba2ce898",
      "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
      "target_band": "B2",
      "competency": "R05",
      "prompt": "What site-2091174 detail appears at number 8?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-23b0cebb430326526cbe3a4aaae7fe07"
      }
    },
    {
      "difficulty": "C1",
      "id": "unit-fb96680b5d9d0f659ff12c9138b938d6",
      "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
      "target_band": "B2",
      "competency": "R07",
      "prompt": "What site-2091174 detail appears at number 9?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-32c8b5c2c928dcd816b3eb5a3ecc57ee",
            "text": "Detail 9 choice d"
          },
          {
            "id": "option-6b71205df2f50aeda1bbd04bb1216dab",
            "text": "Detail 9 choice c"
          },
          {
            "id": "option-7cb9465945007130c2f8acf99ddb8644",
            "text": "Detail 9 choice b"
          },
          {
            "id": "option-bacf415d111c7ed8d5bf8412c2561218",
            "text": "Detail 9 choice a"
          }
        ]
      }
    },
    {
      "difficulty": "C2",
      "id": "unit-6e6b065da0b799afaa7c9ba8af10f7db",
      "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
      "target_band": "B2",
      "competency": "R09",
      "prompt": "What site-2091174 detail appears at number 10?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-07db9d15ec7bd0f3be62baebf085d80e",
            "text": "Detail 10 choice a"
          },
          {
            "id": "option-2c1695d9c04d252d761e4bc9beb06d4e",
            "text": "Detail 10 choice b"
          },
          {
            "id": "option-74dd9bd6137b059713bfe5a3fef3e36f",
            "text": "Detail 10 choice c"
          },
          {
            "id": "option-aabc53a0e31de8ac31d7fbd381207738",
            "text": "Detail 10 choice d"
          }
        ]
      }
    }
  ],
  "author_answers": [
    {
      "unit_id": "unit-567c378e163a757f6e76096d73bcc3a9",
      "answer": [
        "site-2091174-00"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-d27729d90ce2a3a83b61ce8c6f914e3a",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-cf85153453820428b063a78b4f358a62",
            "start": 19,
            "end": 34,
            "text": "site-2091174-00"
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
      "unit_id": "unit-37be2745d31757c5ac94492c617b44d5",
      "answer": [
        "site-2091174-01"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-fef88754ce59f622681eaa96377fba1e",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-cf85153453820428b063a78b4f358a62",
            "start": 36,
            "end": 51,
            "text": "site-2091174-01"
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
      "unit_id": "unit-48496e79d67092f8f9641e72586c5b5e",
      "answer": "option-afef2aa997e7a94f726cd91709794d54",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-67826fafa67f90c2fda976f923756eec",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-c2dc0f544f52233064d718de481d7a18",
            "start": 19,
            "end": 34,
            "text": "site-2091174-02"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-76f615ee71fc64f9bb0ee9f93dc35822",
      "answer": "option-56f262d5d51bc2ca88117a16dd2cb882",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "expression-5918cb58e4b5d54ea08ca840264bff85",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-b45e9e6fcd7ee1ff954846e66508d4be",
            "start": 36,
            "end": 38,
            "text": "It"
          },
          {
            "id": "option-56f262d5d51bc2ca88117a16dd2cb882",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-b45e9e6fcd7ee1ff954846e66508d4be",
            "start": 0,
            "end": 12,
            "text": "The register"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-d83f6ee974652c515661b0d63bf1e424",
      "answer": "option-62b9b398cc04c3774f927b9aef4a1cdf",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-515c3bf9596e9b75186a62a92125721b",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-46a2b5f7f016d965abbfe22feda3f08e",
            "start": 19,
            "end": 34,
            "text": "site-2091174-04"
          },
          {
            "id": "span-b5f6d7e217a64c5d9a0bed76fb799366",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-dbfdc06ed1503422ba15edbee3ae8794",
            "start": 0,
            "end": 34,
            "text": "The register lists site-2091174-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-f318c09c90b163dae38e046f9b7710fd",
      "answer": "option-220663047f019459ee49faea8d3d442d",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-dfb603a3cb9ca9f7c8644bd97a88c869",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-9c89db638064d8d3b1584204f8145cd6",
            "start": 19,
            "end": 34,
            "text": "site-2091174-05"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-c709c4fe76ba3cbac32b8be245b6ac7c",
      "answer": "option-b0ea3777a13a30b7a3deb8b39d001d01",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-c3102458c232288f3a97c46858f9d6aa",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-dbfdc06ed1503422ba15edbee3ae8794",
            "start": 19,
            "end": 34,
            "text": "site-2091174-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-f1df688219774055e5fdb33cba2ce898",
      "answer": "option-50aee7edab9001ea39dce46ea26548af",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-2316c246f5f8020ea1d3bddfa316627a",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-ff731a503153079c607ff0fd291c46fe",
            "start": 19,
            "end": 34,
            "text": "site-2091174-07"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-fb96680b5d9d0f659ff12c9138b938d6",
      "answer": "option-bacf415d111c7ed8d5bf8412c2561218",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-22134327967c58a38b8b55482dd99a8b",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-e0272fbb97adde517cd6c0226af8cf15",
            "start": 19,
            "end": 34,
            "text": "site-2091174-08"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-6e6b065da0b799afaa7c9ba8af10f7db",
      "answer": "option-07db9d15ec7bd0f3be62baebf085d80e",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-32c7c4894393badfc47c4674472afb3f",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-936a6e1136ce15f058b0c11eef256681",
            "start": 19,
            "end": 34,
            "text": "site-2091174-09"
          },
          {
            "id": "span-65b94e9ef515432821446b9b3508b2d7",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-cf85153453820428b063a78b4f358a62",
            "start": 0,
            "end": 75,
            "text": "The register lists site-2091174-00, site-2091174-01, site-2091174-alternate"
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
      "id": "passage-4f69a6dfb675befbe967ce402ae056cd",
      "ordinal": 1,
      "target_band": "B2",
      "genre": "opinion_article",
      "topic": "technology in daily life",
      "reading_purpose": "information_and_argument",
      "title": "site-2091174",
      "word_count": 748,
      "paragraphs": [
        {
          "id": "para-cf85153453820428b063a78b4f358a62",
          "text": "The register lists site-2091174-00, site-2091174-01, site-2091174-alternate. 737168: One director worried that changing the entrance would make the building harder to find. 7970196: Older visitors wanted a bench beside the water so they could rest during the walk. 8637732: The new assistant was patient with callers and always let them explain what had happened. 2875501 3803298 6136698 1223997 6568454 3477864 8309618 5421271 3521166 407465 3759172 3433465 2057505 328949 1364812"
        },
        {
          "id": "para-b45e9e6fcd7ee1ff954846e66508d4be",
          "text": "The register lists site-2091174-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 1515900: One director worried that changing the entrance would make the building harder to find. 9135288: When the rain stopped, the younger volunteers carried every box back inside. 9139341: One director worried that changing the entrance would make the building harder to find. 3582096 1431594 4084525 9814601 4553680 8289524"
        },
        {
          "id": "para-c2dc0f544f52233064d718de481d7a18",
          "text": "The register lists site-2091174-02. 1684606: The manager cancelled the appointment and put the newspapers back on their original shelf. 59804: A month earlier, these changes would have seemed impossible to everyone in the room. 9014323: The new assistant was patient with callers and always let them explain what had happened. 7590165: The new assistant was patient with callers and always let them explain what had happened. 7458552 7863060"
        },
        {
          "id": "para-c61b5b81087b8f577f7d4efdb8808774",
          "text": "The register lists site-2091174-03. 2877511: Older visitors wanted a bench beside the water so they could rest during the walk. 5638187: At first, the application arrived in a sealed envelope that someone left by the main door. 4926944: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 8820540 5214118 7749007 6570648 1398631 8150832 1443610 9099080 4653944 99189 8879581 3833929 9425853 4394406 6800373"
        },
        {
          "id": "para-46a2b5f7f016d965abbfe22feda3f08e",
          "text": "The register lists site-2091174-04. 6628351: A month earlier, these changes would have seemed impossible to everyone in the room. 3369549: A month earlier, these changes would have seemed impossible to everyone in the room. 2042370: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 7698059: People agreed to keep detailed records and come back before the end of the month. 9642127 7521527"
        },
        {
          "id": "para-9c89db638064d8d3b1584204f8145cd6",
          "text": "The register lists site-2091174-05. 5350099: Older visitors wanted a bench beside the water so they could rest during the walk. 5574053: The new assistant was patient with callers and always let them explain what had happened. 1793761: The night staff disagreed with the decision and asked the director to leave the gate open. 9033623 3983970 9104006 2451269 3211721 9569410 4511983 6084657 4019185 592981 9842310 5150966 1733376 6744291 2011816"
        },
        {
          "id": "para-dbfdc06ed1503422ba15edbee3ae8794",
          "text": "The register lists site-2091174-06. 9001087: When the rain stopped, the younger volunteers carried every box back inside. 5410927: People agreed to keep detailed records and come back before the end of the month. 7250752: Several neighbours hoped to share the equipment, although the old timetable made that hard. 968062: At first, the application arrived in a sealed envelope that someone left by the main door. 8165111 838588 937200"
        },
        {
          "id": "para-ff731a503153079c607ff0fd291c46fe",
          "text": "The register lists site-2091174-07. 8607846: During the second visit, each child received a card with a picture of the garden. 2999970: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 9631156: During the second visit, each child received a card with a picture of the garden. 2181198 9716769 2346178 7935191 2122454 5804361 4732723 521025 5094031 8076901 5753385 4268708 1710619 5170186 6647832 4245842"
        },
        {
          "id": "para-e0272fbb97adde517cd6c0226af8cf15",
          "text": "The register lists site-2091174-08. 4294199: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9554008: One director worried that changing the entrance would make the building harder to find. 5211494: The night staff disagreed with the decision and asked the director to leave the gate open. 5426174 379184 3214229 6232054 1386374 1079898 4185845 3240322 5199168 2969995 9562470 2374671 2297594 9487501 4150992 4793873 3992584"
        },
        {
          "id": "para-936a6e1136ce15f058b0c11eef256681",
          "text": "The register lists site-2091174-09. 1741336: After lunch, visitors could examine the notes next to the window near the staircase. 4281875: Before the holidays, the committee asked residents to write one observation on a postcard. 8441156: Several neighbours hoped to share the equipment, although the old timetable made that hard. 6869352: One director worried that changing the entrance would make the building harder to find. 9624963 7423690 2756370 7882514"
        },
        {
          "id": "para-c2978ae1a4b07a8e5b505577c0433498",
          "text": "The register lists site-2091174-10. 8461227: At first, the application arrived in a sealed envelope that someone left by the main door. 6090982: A month earlier, these changes would have seemed impossible to everyone in the room. 9635889: During the second visit, each child received a card with a picture of the garden. 8525837 2174551 4338787 3826931 921355 7858551 8107112 6221757 3539275 2630569 349220 8484466 9052088 2411844 1856718 6972286"
        }
      ]
    }
  ],
  "allocation_slots": {
    "q-a-1": {
      "question_id": "unit-567c378e163a757f6e76096d73bcc3a9",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-2": {
      "question_id": "unit-37be2745d31757c5ac94492c617b44d5",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-3": {
      "question_id": "unit-48496e79d67092f8f9641e72586c5b5e",
      "reading_operation": "Use surrounding language to determine the intended sense of a word or phrase."
    },
    "q-a-4": {
      "question_id": "unit-76f615ee71fc64f9bb0ee9f93dc35822",
      "reading_operation": "Resolve a referring expression or interpret a cohesive link."
    },
    "q-a-5": {
      "question_id": "unit-d83f6ee974652c515661b0d63bf1e424",
      "reading_operation": "Identify the main message or summarize the text as a whole."
    },
    "q-a-6": {
      "question_id": "unit-f318c09c90b163dae38e046f9b7710fd",
      "reading_operation": "Derive a warranted implication from textual clues."
    },
    "q-a-7": {
      "question_id": "unit-c709c4fe76ba3cbac32b8be245b6ac7c",
      "reading_operation": "Explain the relationship between a claim, reason, and evidence using the text."
    },
    "q-a-8": {
      "question_id": "unit-f1df688219774055e5fdb33cba2ce898",
      "reading_operation": "Identify the function, order, or relationship of parts of the discourse."
    },
    "q-a-9": {
      "question_id": "unit-fb96680b5d9d0f659ff12c9138b938d6",
      "reading_operation": "Identify the author's position or communicative intent from textual evidence."
    },
    "q-a-10": {
      "question_id": "unit-6e6b065da0b799afaa7c9ba8af10f7db",
      "reading_operation": "Integrate information from separated parts of the same passage into a single supported interpretation."
    }
  }
}
```

### 2026-12-31 04:29:25 +0330 · reference_resolution · reference-spans

[Event 98](events/000098-20261231-042925+0330-reference_resolution-reference-spans.json)

```
{
  "slot": "q-a-4",
  "opportunity_id": "o-04",
  "target_span_id": "s-498a4549c12425ddce56a3dfe04761",
  "options": {
    "a": {
      "span_id": "s-d568bdc0259b2f39b6713b12bb99d8",
      "paragraph": "b",
      "text": "The register",
      "sentence_id": "b1",
      "context": null,
      "start": 0,
      "end": 12
    },
    "b": {
      "span_id": "s-4c435994a8e89215c94eab60fcdf76",
      "paragraph": "b",
      "text": "The cabinet",
      "sentence_id": "b3",
      "context": null,
      "start": 48,
      "end": 59
    },
    "c": {
      "span_id": "s-24b585e7f3ba59a7934640ef8196b8",
      "paragraph": "b",
      "text": "the ledger",
      "sentence_id": "b3",
      "context": null,
      "start": 64,
      "end": 74
    },
    "d": {
      "span_id": "s-14d737170d0eb5f07274bb61d616dd",
      "paragraph": "b",
      "text": "the noticeboard",
      "sentence_id": "b3",
      "context": null,
      "start": 91,
      "end": 106
    }
  }
}
```

### 2026-12-31 04:29:25 +0330 · questions · candidate-validated

[Event 99](events/000099-20261231-042925+0330-questions-candidate-validated.json)

```
{
  "questions": [
    {
      "difficulty": "A2",
      "id": "unit-567c378e163a757f6e76096d73bcc3a9",
      "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
      "target_band": "B2",
      "competency": "R02",
      "prompt": "What site-2091174 detail appears at number 1?",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 12
      }
    },
    {
      "difficulty": "B2",
      "id": "unit-37be2745d31757c5ac94492c617b44d5",
      "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
      "target_band": "B2",
      "competency": "R02",
      "prompt": "What site-2091174 detail appears at number 2?",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 12
      }
    },
    {
      "difficulty": "A2",
      "id": "unit-48496e79d67092f8f9641e72586c5b5e",
      "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
      "target_band": "B2",
      "competency": "R03",
      "prompt": "What site-2091174 detail appears at number 3?",
      "family": "VOCABULARY_IN_CONTEXT",
      "response": {
        "options": [
          {
            "id": "option-0d46b2b3d491c9068360d457a3da5685",
            "text": "Detail 3 choice b"
          },
          {
            "id": "option-afef2aa997e7a94f726cd91709794d54",
            "text": "Detail 3 choice a"
          },
          {
            "id": "option-b7b5e6b0b69b3cf818fee05e49cb6ca2",
            "text": "Detail 3 choice d"
          },
          {
            "id": "option-bd08c5c8500feb588971c40c9196ecdd",
            "text": "Detail 3 choice c"
          }
        ]
      }
    },
    {
      "difficulty": "A2",
      "id": "unit-76f615ee71fc64f9bb0ee9f93dc35822",
      "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
      "target_band": "B2",
      "competency": "R06",
      "prompt": "In paragraph B, what does “It” refer to?",
      "family": "REFERENCE_IDENTIFICATION",
      "response": {
        "options": [
          {
            "id": "option-56f262d5d51bc2ca88117a16dd2cb882",
            "text": "The register"
          },
          {
            "id": "option-ab608793dd39be34d158779d569a3286",
            "text": "The cabinet"
          },
          {
            "id": "option-bb3df6d21e006b800a8ac05fd788187e",
            "text": "the ledger"
          },
          {
            "id": "option-f38c56d2d76427a819dbe6c955e45e95",
            "text": "the noticeboard"
          }
        ],
        "expression": {
          "id": "expression-5918cb58e4b5d54ea08ca840264bff85",
          "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
          "paragraph_id": "para-b45e9e6fcd7ee1ff954846e66508d4be",
          "start": 36,
          "end": 38,
          "text": "It"
        }
      }
    },
    {
      "difficulty": "B1",
      "id": "unit-d83f6ee974652c515661b0d63bf1e424",
      "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
      "target_band": "B2",
      "competency": "R01",
      "prompt": "What site-2091174 detail appears at number 5?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-0c83743eed204ab4efd2c8b07a14b7a9",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
            "text": "Detail 5 choice a"
          },
          {
            "id": "option-93d2beddc87a26144396a69e894f9da3",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-b96d2265a96fd39dc1c4f5dad5f80c1e",
            "text": "Detail 5 choice d"
          }
        ]
      }
    },
    {
      "difficulty": "B1",
      "task_id": "group-23b0cebb430326526cbe3a4aaae7fe07",
      "id": "unit-f318c09c90b163dae38e046f9b7710fd",
      "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
      "target_band": "B2",
      "competency": "R04",
      "prompt": "What site-2091174 detail appears at number 6?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-23b0cebb430326526cbe3a4aaae7fe07"
      }
    },
    {
      "difficulty": "B2",
      "task_id": "group-23b0cebb430326526cbe3a4aaae7fe07",
      "id": "unit-c709c4fe76ba3cbac32b8be245b6ac7c",
      "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
      "target_band": "B2",
      "competency": "R08",
      "prompt": "What site-2091174 detail appears at number 7?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-23b0cebb430326526cbe3a4aaae7fe07"
      }
    },
    {
      "difficulty": "C2",
      "task_id": "group-23b0cebb430326526cbe3a4aaae7fe07",
      "id": "unit-f1df688219774055e5fdb33cba2ce898",
      "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
      "target_band": "B2",
      "competency": "R05",
      "prompt": "What site-2091174 detail appears at number 8?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-23b0cebb430326526cbe3a4aaae7fe07"
      }
    },
    {
      "difficulty": "C1",
      "id": "unit-fb96680b5d9d0f659ff12c9138b938d6",
      "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
      "target_band": "B2",
      "competency": "R07",
      "prompt": "What site-2091174 detail appears at number 9?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-32c8b5c2c928dcd816b3eb5a3ecc57ee",
            "text": "Detail 9 choice d"
          },
          {
            "id": "option-6b71205df2f50aeda1bbd04bb1216dab",
            "text": "Detail 9 choice c"
          },
          {
            "id": "option-7cb9465945007130c2f8acf99ddb8644",
            "text": "Detail 9 choice b"
          },
          {
            "id": "option-bacf415d111c7ed8d5bf8412c2561218",
            "text": "Detail 9 choice a"
          }
        ]
      }
    },
    {
      "difficulty": "C2",
      "id": "unit-6e6b065da0b799afaa7c9ba8af10f7db",
      "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
      "target_band": "B2",
      "competency": "R09",
      "prompt": "What site-2091174 detail appears at number 10?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-07db9d15ec7bd0f3be62baebf085d80e",
            "text": "Detail 10 choice a"
          },
          {
            "id": "option-2c1695d9c04d252d761e4bc9beb06d4e",
            "text": "Detail 10 choice b"
          },
          {
            "id": "option-74dd9bd6137b059713bfe5a3fef3e36f",
            "text": "Detail 10 choice c"
          },
          {
            "id": "option-aabc53a0e31de8ac31d7fbd381207738",
            "text": "Detail 10 choice d"
          }
        ]
      }
    }
  ],
  "author_answers": [
    {
      "unit_id": "unit-567c378e163a757f6e76096d73bcc3a9",
      "answer": [
        "site-2091174-00"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-d27729d90ce2a3a83b61ce8c6f914e3a",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-cf85153453820428b063a78b4f358a62",
            "start": 19,
            "end": 34,
            "text": "site-2091174-00"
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
      "unit_id": "unit-37be2745d31757c5ac94492c617b44d5",
      "answer": [
        "site-2091174-01"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-fef88754ce59f622681eaa96377fba1e",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-cf85153453820428b063a78b4f358a62",
            "start": 36,
            "end": 51,
            "text": "site-2091174-01"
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
      "unit_id": "unit-48496e79d67092f8f9641e72586c5b5e",
      "answer": "option-afef2aa997e7a94f726cd91709794d54",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-67826fafa67f90c2fda976f923756eec",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-c2dc0f544f52233064d718de481d7a18",
            "start": 19,
            "end": 34,
            "text": "site-2091174-02"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-76f615ee71fc64f9bb0ee9f93dc35822",
      "answer": "option-56f262d5d51bc2ca88117a16dd2cb882",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "expression-5918cb58e4b5d54ea08ca840264bff85",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-b45e9e6fcd7ee1ff954846e66508d4be",
            "start": 36,
            "end": 38,
            "text": "It"
          },
          {
            "id": "option-56f262d5d51bc2ca88117a16dd2cb882",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-b45e9e6fcd7ee1ff954846e66508d4be",
            "start": 0,
            "end": 12,
            "text": "The register"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-d83f6ee974652c515661b0d63bf1e424",
      "answer": "option-62b9b398cc04c3774f927b9aef4a1cdf",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-515c3bf9596e9b75186a62a92125721b",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-46a2b5f7f016d965abbfe22feda3f08e",
            "start": 19,
            "end": 34,
            "text": "site-2091174-04"
          },
          {
            "id": "span-b5f6d7e217a64c5d9a0bed76fb799366",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-dbfdc06ed1503422ba15edbee3ae8794",
            "start": 0,
            "end": 34,
            "text": "The register lists site-2091174-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-f318c09c90b163dae38e046f9b7710fd",
      "answer": "option-220663047f019459ee49faea8d3d442d",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-dfb603a3cb9ca9f7c8644bd97a88c869",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-9c89db638064d8d3b1584204f8145cd6",
            "start": 19,
            "end": 34,
            "text": "site-2091174-05"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-c709c4fe76ba3cbac32b8be245b6ac7c",
      "answer": "option-b0ea3777a13a30b7a3deb8b39d001d01",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-c3102458c232288f3a97c46858f9d6aa",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-dbfdc06ed1503422ba15edbee3ae8794",
            "start": 19,
            "end": 34,
            "text": "site-2091174-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-f1df688219774055e5fdb33cba2ce898",
      "answer": "option-50aee7edab9001ea39dce46ea26548af",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-2316c246f5f8020ea1d3bddfa316627a",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-ff731a503153079c607ff0fd291c46fe",
            "start": 19,
            "end": 34,
            "text": "site-2091174-07"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-fb96680b5d9d0f659ff12c9138b938d6",
      "answer": "option-bacf415d111c7ed8d5bf8412c2561218",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-22134327967c58a38b8b55482dd99a8b",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-e0272fbb97adde517cd6c0226af8cf15",
            "start": 19,
            "end": 34,
            "text": "site-2091174-08"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-6e6b065da0b799afaa7c9ba8af10f7db",
      "answer": "option-07db9d15ec7bd0f3be62baebf085d80e",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-32c7c4894393badfc47c4674472afb3f",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-936a6e1136ce15f058b0c11eef256681",
            "start": 19,
            "end": 34,
            "text": "site-2091174-09"
          },
          {
            "id": "span-65b94e9ef515432821446b9b3508b2d7",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-cf85153453820428b063a78b4f358a62",
            "start": 0,
            "end": 75,
            "text": "The register lists site-2091174-00, site-2091174-01, site-2091174-alternate"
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
      "id": "passage-4f69a6dfb675befbe967ce402ae056cd",
      "ordinal": 1,
      "target_band": "B2",
      "genre": "opinion_article",
      "topic": "technology in daily life",
      "reading_purpose": "information_and_argument",
      "title": "site-2091174",
      "word_count": 748,
      "paragraphs": [
        {
          "id": "para-cf85153453820428b063a78b4f358a62",
          "text": "The register lists site-2091174-00, site-2091174-01, site-2091174-alternate. 737168: One director worried that changing the entrance would make the building harder to find. 7970196: Older visitors wanted a bench beside the water so they could rest during the walk. 8637732: The new assistant was patient with callers and always let them explain what had happened. 2875501 3803298 6136698 1223997 6568454 3477864 8309618 5421271 3521166 407465 3759172 3433465 2057505 328949 1364812"
        },
        {
          "id": "para-b45e9e6fcd7ee1ff954846e66508d4be",
          "text": "The register lists site-2091174-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 1515900: One director worried that changing the entrance would make the building harder to find. 9135288: When the rain stopped, the younger volunteers carried every box back inside. 9139341: One director worried that changing the entrance would make the building harder to find. 3582096 1431594 4084525 9814601 4553680 8289524"
        },
        {
          "id": "para-c2dc0f544f52233064d718de481d7a18",
          "text": "The register lists site-2091174-02. 1684606: The manager cancelled the appointment and put the newspapers back on their original shelf. 59804: A month earlier, these changes would have seemed impossible to everyone in the room. 9014323: The new assistant was patient with callers and always let them explain what had happened. 7590165: The new assistant was patient with callers and always let them explain what had happened. 7458552 7863060"
        },
        {
          "id": "para-c61b5b81087b8f577f7d4efdb8808774",
          "text": "The register lists site-2091174-03. 2877511: Older visitors wanted a bench beside the water so they could rest during the walk. 5638187: At first, the application arrived in a sealed envelope that someone left by the main door. 4926944: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 8820540 5214118 7749007 6570648 1398631 8150832 1443610 9099080 4653944 99189 8879581 3833929 9425853 4394406 6800373"
        },
        {
          "id": "para-46a2b5f7f016d965abbfe22feda3f08e",
          "text": "The register lists site-2091174-04. 6628351: A month earlier, these changes would have seemed impossible to everyone in the room. 3369549: A month earlier, these changes would have seemed impossible to everyone in the room. 2042370: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 7698059: People agreed to keep detailed records and come back before the end of the month. 9642127 7521527"
        },
        {
          "id": "para-9c89db638064d8d3b1584204f8145cd6",
          "text": "The register lists site-2091174-05. 5350099: Older visitors wanted a bench beside the water so they could rest during the walk. 5574053: The new assistant was patient with callers and always let them explain what had happened. 1793761: The night staff disagreed with the decision and asked the director to leave the gate open. 9033623 3983970 9104006 2451269 3211721 9569410 4511983 6084657 4019185 592981 9842310 5150966 1733376 6744291 2011816"
        },
        {
          "id": "para-dbfdc06ed1503422ba15edbee3ae8794",
          "text": "The register lists site-2091174-06. 9001087: When the rain stopped, the younger volunteers carried every box back inside. 5410927: People agreed to keep detailed records and come back before the end of the month. 7250752: Several neighbours hoped to share the equipment, although the old timetable made that hard. 968062: At first, the application arrived in a sealed envelope that someone left by the main door. 8165111 838588 937200"
        },
        {
          "id": "para-ff731a503153079c607ff0fd291c46fe",
          "text": "The register lists site-2091174-07. 8607846: During the second visit, each child received a card with a picture of the garden. 2999970: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 9631156: During the second visit, each child received a card with a picture of the garden. 2181198 9716769 2346178 7935191 2122454 5804361 4732723 521025 5094031 8076901 5753385 4268708 1710619 5170186 6647832 4245842"
        },
        {
          "id": "para-e0272fbb97adde517cd6c0226af8cf15",
          "text": "The register lists site-2091174-08. 4294199: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9554008: One director worried that changing the entrance would make the building harder to find. 5211494: The night staff disagreed with the decision and asked the director to leave the gate open. 5426174 379184 3214229 6232054 1386374 1079898 4185845 3240322 5199168 2969995 9562470 2374671 2297594 9487501 4150992 4793873 3992584"
        },
        {
          "id": "para-936a6e1136ce15f058b0c11eef256681",
          "text": "The register lists site-2091174-09. 1741336: After lunch, visitors could examine the notes next to the window near the staircase. 4281875: Before the holidays, the committee asked residents to write one observation on a postcard. 8441156: Several neighbours hoped to share the equipment, although the old timetable made that hard. 6869352: One director worried that changing the entrance would make the building harder to find. 9624963 7423690 2756370 7882514"
        },
        {
          "id": "para-c2978ae1a4b07a8e5b505577c0433498",
          "text": "The register lists site-2091174-10. 8461227: At first, the application arrived in a sealed envelope that someone left by the main door. 6090982: A month earlier, these changes would have seemed impossible to everyone in the room. 9635889: During the second visit, each child received a card with a picture of the garden. 8525837 2174551 4338787 3826931 921355 7858551 8107112 6221757 3539275 2630569 349220 8484466 9052088 2411844 1856718 6972286"
        }
      ]
    }
  ],
  "allocation_slots": {
    "q-a-1": {
      "question_id": "unit-567c378e163a757f6e76096d73bcc3a9",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-2": {
      "question_id": "unit-37be2745d31757c5ac94492c617b44d5",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-3": {
      "question_id": "unit-48496e79d67092f8f9641e72586c5b5e",
      "reading_operation": "Use surrounding language to determine the intended sense of a word or phrase."
    },
    "q-a-4": {
      "question_id": "unit-76f615ee71fc64f9bb0ee9f93dc35822",
      "reading_operation": "Resolve a referring expression or interpret a cohesive link."
    },
    "q-a-5": {
      "question_id": "unit-d83f6ee974652c515661b0d63bf1e424",
      "reading_operation": "Identify the main message or summarize the text as a whole."
    },
    "q-a-6": {
      "question_id": "unit-f318c09c90b163dae38e046f9b7710fd",
      "reading_operation": "Derive a warranted implication from textual clues."
    },
    "q-a-7": {
      "question_id": "unit-c709c4fe76ba3cbac32b8be245b6ac7c",
      "reading_operation": "Explain the relationship between a claim, reason, and evidence using the text."
    },
    "q-a-8": {
      "question_id": "unit-f1df688219774055e5fdb33cba2ce898",
      "reading_operation": "Identify the function, order, or relationship of parts of the discourse."
    },
    "q-a-9": {
      "question_id": "unit-fb96680b5d9d0f659ff12c9138b938d6",
      "reading_operation": "Identify the author's position or communicative intent from textual evidence."
    },
    "q-a-10": {
      "question_id": "unit-6e6b065da0b799afaa7c9ba8af10f7db",
      "reading_operation": "Integrate information from separated parts of the same passage into a single supported interpretation."
    }
  }
}
```

## Independent answers

### 2026-12-31 04:29:26 +0330 · review · independent-answers

[Event 118](events/000118-20261231-042926+0330-review-independent-answers.json)

```
[
  {
    "unit_id": "unit-567c378e163a757f6e76096d73bcc3a9",
    "answer": "site-2091174-00",
    "evidence": {
      "anchors": [
        {
          "id": "span-8a91415b5e9bcc80f895fde728288ebf",
          "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
          "paragraph_id": "para-cf85153453820428b063a78b4f358a62",
          "start": 19,
          "end": 34,
          "text": "site-2091174-00"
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
      "site-2091174-00"
    ],
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-37be2745d31757c5ac94492c617b44d5",
    "answer": "site-2091174-01",
    "evidence": {
      "anchors": [
        {
          "id": "span-72a03056ae3a7aba0d816f03e9d1052a",
          "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
          "paragraph_id": "para-cf85153453820428b063a78b4f358a62",
          "start": 36,
          "end": 51,
          "text": "site-2091174-01"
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
      "site-2091174-01"
    ],
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-48496e79d67092f8f9641e72586c5b5e",
    "answer": "option-afef2aa997e7a94f726cd91709794d54",
    "evidence": {
      "anchors": [
        {
          "id": "span-e9a079a4847bbe7e60e24587ef003381",
          "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
          "paragraph_id": "para-c2dc0f544f52233064d718de481d7a18",
          "start": 19,
          "end": 34,
          "text": "site-2091174-02"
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
        "option": "option-afef2aa997e7a94f726cd91709794d54",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a.",
        "distractor_check": null
      },
      {
        "option": "option-0d46b2b3d491c9068360d457a3da5685",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b.",
        "distractor_check": {
          "ruled_out": true,
          "evidence_sentence_ids": [
            "c1"
          ],
          "plausible": true,
          "difficulty_appropriate": true,
          "grammatical": null,
          "semantic": null
        }
      },
      {
        "option": "option-bd08c5c8500feb588971c40c9196ecdd",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c.",
        "distractor_check": {
          "ruled_out": true,
          "evidence_sentence_ids": [
            "c1"
          ],
          "plausible": true,
          "difficulty_appropriate": true,
          "grammatical": null,
          "semantic": null
        }
      },
      {
        "option": "option-b7b5e6b0b69b3cf818fee05e49cb6ca2",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d.",
        "distractor_check": {
          "ruled_out": true,
          "evidence_sentence_ids": [
            "c1"
          ],
          "plausible": true,
          "difficulty_appropriate": true,
          "grammatical": null,
          "semantic": null
        }
      }
    ],
    "synthesis": null,
    "author_answer": "option-afef2aa997e7a94f726cd91709794d54",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-76f615ee71fc64f9bb0ee9f93dc35822",
    "answer": "option-56f262d5d51bc2ca88117a16dd2cb882",
    "evidence": {
      "anchors": [
        {
          "id": "expression-5918cb58e4b5d54ea08ca840264bff85",
          "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
          "paragraph_id": "para-b45e9e6fcd7ee1ff954846e66508d4be",
          "start": 36,
          "end": 38,
          "text": "It"
        },
        {
          "id": "option-56f262d5d51bc2ca88117a16dd2cb882",
          "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
          "paragraph_id": "para-b45e9e6fcd7ee1ff954846e66508d4be",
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
        "option": "option-56f262d5d51bc2ca88117a16dd2cb882",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a.",
        "distractor_check": null
      },
      {
        "option": "option-ab608793dd39be34d158779d569a3286",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b.",
        "distractor_check": {
          "ruled_out": true,
          "evidence_sentence_ids": [
            "b2"
          ],
          "plausible": true,
          "difficulty_appropriate": true,
          "grammatical": true,
          "semantic": true
        }
      },
      {
        "option": "option-bb3df6d21e006b800a8ac05fd788187e",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c.",
        "distractor_check": {
          "ruled_out": true,
          "evidence_sentence_ids": [
            "b2"
          ],
          "plausible": true,
          "difficulty_appropriate": true,
          "grammatical": true,
          "semantic": true
        }
      },
      {
        "option": "option-f38c56d2d76427a819dbe6c955e45e95",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d.",
        "distractor_check": {
          "ruled_out": true,
          "evidence_sentence_ids": [
            "b2"
          ],
          "plausible": true,
          "difficulty_appropriate": true,
          "grammatical": true,
          "semantic": true
        }
      }
    ],
    "synthesis": null,
    "author_answer": "option-56f262d5d51bc2ca88117a16dd2cb882",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-d83f6ee974652c515661b0d63bf1e424",
    "answer": "option-62b9b398cc04c3774f927b9aef4a1cdf",
    "evidence": {
      "anchors": [
        {
          "id": "span-a84365348f7729db704fa8b6a52349f1",
          "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
          "paragraph_id": "para-46a2b5f7f016d965abbfe22feda3f08e",
          "start": 19,
          "end": 34,
          "text": "site-2091174-04"
        },
        {
          "id": "span-a0a8bd07a247a781a224820fca5e0cbb",
          "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
          "paragraph_id": "para-dbfdc06ed1503422ba15edbee3ae8794",
          "start": 0,
          "end": 34,
          "text": "The register lists site-2091174-06"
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
        "option": "option-62b9b398cc04c3774f927b9aef4a1cdf",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a.",
        "distractor_check": null
      },
      {
        "option": "option-0c83743eed204ab4efd2c8b07a14b7a9",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b.",
        "distractor_check": {
          "ruled_out": true,
          "evidence_sentence_ids": [
            "e1"
          ],
          "plausible": true,
          "difficulty_appropriate": true,
          "grammatical": null,
          "semantic": null
        }
      },
      {
        "option": "option-93d2beddc87a26144396a69e894f9da3",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c.",
        "distractor_check": {
          "ruled_out": true,
          "evidence_sentence_ids": [
            "e1"
          ],
          "plausible": true,
          "difficulty_appropriate": true,
          "grammatical": null,
          "semantic": null
        }
      },
      {
        "option": "option-b96d2265a96fd39dc1c4f5dad5f80c1e",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d.",
        "distractor_check": {
          "ruled_out": true,
          "evidence_sentence_ids": [
            "e1"
          ],
          "plausible": true,
          "difficulty_appropriate": true,
          "grammatical": null,
          "semantic": null
        }
      }
    ],
    "synthesis": null,
    "author_answer": "option-62b9b398cc04c3774f927b9aef4a1cdf",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-f318c09c90b163dae38e046f9b7710fd",
    "answer": "option-220663047f019459ee49faea8d3d442d",
    "evidence": {
      "anchors": [
        {
          "id": "span-95a8c99ea5c709b75af917af44e470b2",
          "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
          "paragraph_id": "para-9c89db638064d8d3b1584204f8145cd6",
          "start": 19,
          "end": 34,
          "text": "site-2091174-05"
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
        "option": "option-59a8ff249727d8784b264bd34333147c",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a.",
        "distractor_check": {
          "ruled_out": true,
          "evidence_sentence_ids": [
            "f1"
          ],
          "plausible": true,
          "difficulty_appropriate": true,
          "grammatical": null,
          "semantic": null
        }
      },
      {
        "option": "option-220663047f019459ee49faea8d3d442d",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b.",
        "distractor_check": null
      },
      {
        "option": "option-b0ea3777a13a30b7a3deb8b39d001d01",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c.",
        "distractor_check": {
          "ruled_out": true,
          "evidence_sentence_ids": [
            "f1"
          ],
          "plausible": true,
          "difficulty_appropriate": true,
          "grammatical": null,
          "semantic": null
        }
      },
      {
        "option": "option-50aee7edab9001ea39dce46ea26548af",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d.",
        "distractor_check": {
          "ruled_out": true,
          "evidence_sentence_ids": [
            "f1"
          ],
          "plausible": true,
          "difficulty_appropriate": true,
          "grammatical": null,
          "semantic": null
        }
      }
    ],
    "synthesis": null,
    "author_answer": "option-220663047f019459ee49faea8d3d442d",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-c709c4fe76ba3cbac32b8be245b6ac7c",
    "answer": "option-b0ea3777a13a30b7a3deb8b39d001d01",
    "evidence": {
      "anchors": [
        {
          "id": "span-99c31bef1002908d2091475ead371fa3",
          "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
          "paragraph_id": "para-dbfdc06ed1503422ba15edbee3ae8794",
          "start": 19,
          "end": 34,
          "text": "site-2091174-06"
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
        "option": "option-59a8ff249727d8784b264bd34333147c",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a.",
        "distractor_check": {
          "ruled_out": true,
          "evidence_sentence_ids": [
            "g1"
          ],
          "plausible": true,
          "difficulty_appropriate": true,
          "grammatical": null,
          "semantic": null
        }
      },
      {
        "option": "option-220663047f019459ee49faea8d3d442d",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b.",
        "distractor_check": {
          "ruled_out": true,
          "evidence_sentence_ids": [
            "g1"
          ],
          "plausible": true,
          "difficulty_appropriate": true,
          "grammatical": null,
          "semantic": null
        }
      },
      {
        "option": "option-b0ea3777a13a30b7a3deb8b39d001d01",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c.",
        "distractor_check": null
      },
      {
        "option": "option-50aee7edab9001ea39dce46ea26548af",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d.",
        "distractor_check": {
          "ruled_out": true,
          "evidence_sentence_ids": [
            "g1"
          ],
          "plausible": true,
          "difficulty_appropriate": true,
          "grammatical": null,
          "semantic": null
        }
      }
    ],
    "synthesis": null,
    "author_answer": "option-b0ea3777a13a30b7a3deb8b39d001d01",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-f1df688219774055e5fdb33cba2ce898",
    "answer": "option-50aee7edab9001ea39dce46ea26548af",
    "evidence": {
      "anchors": [
        {
          "id": "span-ca8341270c1437aabe41e2105993c52f",
          "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
          "paragraph_id": "para-ff731a503153079c607ff0fd291c46fe",
          "start": 19,
          "end": 34,
          "text": "site-2091174-07"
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
        "option": "option-59a8ff249727d8784b264bd34333147c",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a.",
        "distractor_check": {
          "ruled_out": true,
          "evidence_sentence_ids": [
            "h1"
          ],
          "plausible": true,
          "difficulty_appropriate": true,
          "grammatical": null,
          "semantic": null
        }
      },
      {
        "option": "option-220663047f019459ee49faea8d3d442d",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b.",
        "distractor_check": {
          "ruled_out": true,
          "evidence_sentence_ids": [
            "h1"
          ],
          "plausible": true,
          "difficulty_appropriate": true,
          "grammatical": null,
          "semantic": null
        }
      },
      {
        "option": "option-b0ea3777a13a30b7a3deb8b39d001d01",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c.",
        "distractor_check": {
          "ruled_out": true,
          "evidence_sentence_ids": [
            "h1"
          ],
          "plausible": true,
          "difficulty_appropriate": true,
          "grammatical": null,
          "semantic": null
        }
      },
      {
        "option": "option-50aee7edab9001ea39dce46ea26548af",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d.",
        "distractor_check": null
      }
    ],
    "synthesis": null,
    "author_answer": "option-50aee7edab9001ea39dce46ea26548af",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-fb96680b5d9d0f659ff12c9138b938d6",
    "answer": "option-bacf415d111c7ed8d5bf8412c2561218",
    "evidence": {
      "anchors": [
        {
          "id": "span-7821569e7a84ffb1094b54a08e63521a",
          "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
          "paragraph_id": "para-e0272fbb97adde517cd6c0226af8cf15",
          "start": 19,
          "end": 34,
          "text": "site-2091174-08"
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
        "option": "option-bacf415d111c7ed8d5bf8412c2561218",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a.",
        "distractor_check": null
      },
      {
        "option": "option-7cb9465945007130c2f8acf99ddb8644",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b.",
        "distractor_check": {
          "ruled_out": true,
          "evidence_sentence_ids": [
            "i1"
          ],
          "plausible": true,
          "difficulty_appropriate": true,
          "grammatical": null,
          "semantic": null
        }
      },
      {
        "option": "option-6b71205df2f50aeda1bbd04bb1216dab",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c.",
        "distractor_check": {
          "ruled_out": true,
          "evidence_sentence_ids": [
            "i1"
          ],
          "plausible": true,
          "difficulty_appropriate": true,
          "grammatical": null,
          "semantic": null
        }
      },
      {
        "option": "option-32c8b5c2c928dcd816b3eb5a3ecc57ee",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d.",
        "distractor_check": {
          "ruled_out": true,
          "evidence_sentence_ids": [
            "i1"
          ],
          "plausible": true,
          "difficulty_appropriate": true,
          "grammatical": null,
          "semantic": null
        }
      }
    ],
    "synthesis": null,
    "author_answer": "option-bacf415d111c7ed8d5bf8412c2561218",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-6e6b065da0b799afaa7c9ba8af10f7db",
    "answer": "option-07db9d15ec7bd0f3be62baebf085d80e",
    "evidence": {
      "anchors": [
        {
          "id": "span-8d7fed7926d5f1cc1e68a27e2455d97c",
          "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
          "paragraph_id": "para-936a6e1136ce15f058b0c11eef256681",
          "start": 19,
          "end": 34,
          "text": "site-2091174-09"
        },
        {
          "id": "span-4fe8297639491ddcc96740f620d11617",
          "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
          "paragraph_id": "para-cf85153453820428b063a78b4f358a62",
          "start": 0,
          "end": 75,
          "text": "The register lists site-2091174-00, site-2091174-01, site-2091174-alternate"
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
        "option": "option-07db9d15ec7bd0f3be62baebf085d80e",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a.",
        "distractor_check": null
      },
      {
        "option": "option-2c1695d9c04d252d761e4bc9beb06d4e",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b.",
        "distractor_check": {
          "ruled_out": true,
          "evidence_sentence_ids": [
            "j1"
          ],
          "plausible": true,
          "difficulty_appropriate": true,
          "grammatical": null,
          "semantic": null
        }
      },
      {
        "option": "option-74dd9bd6137b059713bfe5a3fef3e36f",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c.",
        "distractor_check": {
          "ruled_out": true,
          "evidence_sentence_ids": [
            "j1"
          ],
          "plausible": true,
          "difficulty_appropriate": true,
          "grammatical": null,
          "semantic": null
        }
      },
      {
        "option": "option-aabc53a0e31de8ac31d7fbd381207738",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d.",
        "distractor_check": {
          "ruled_out": true,
          "evidence_sentence_ids": [
            "j1"
          ],
          "plausible": true,
          "difficulty_appropriate": true,
          "grammatical": null,
          "semantic": null
        }
      }
    ],
    "synthesis": {
      "requires_combination": true,
      "contributions": [
        {
          "paragraph": "para-936a6e1136ce15f058b0c11eef256681",
          "contribution": "Synthetic contribution from j."
        },
        {
          "paragraph": "para-cf85153453820428b063a78b4f358a62",
          "contribution": "Synthetic contribution from a."
        }
      ],
      "explanation": "Synthetic fixture combines the specified contributions."
    },
    "author_answer": "option-07db9d15ec7bd0f3be62baebf085d80e",
    "key_agreement": true,
    "evidence_validation": "passed"
  }
]
```

## Reviews

### 2026-12-31 04:29:23 +0330 · answer_semantics · operation-started

[Event 48](events/000048-20261231-042923+0330-answer_semantics-operation-started.json)

```
{
  "module_id": "5ca447cc-fcbf-46e5-bc07-ce0b6dd654cb",
  "operation": "review",
  "request": {
    "segment": "answer_semantics",
    "passage_version": "fb44b6333baf3df6a5baa933b71f0cbfea589139bfb7eabe8f367044797aa6ec",
    "title": "site-2091174",
    "passage": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 76,
        "text": "The register lists site-2091174-00, site-2091174-01, site-2091174-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 77,
        "end": 172,
        "text": "737168: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 173,
        "end": 264,
        "text": "7970196: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 265,
        "end": 363,
        "text": "8637732: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 364,
        "end": 481,
        "text": "2875501 3803298 6136698 1223997 6568454 3477864 8309618 5421271 3521166 407465 3759172 3433465 2057505 328949 1364812"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-03."
      },
      {
        "id": "b2",
        "paragraph": "b",
        "start": 36,
        "end": 47,
        "text": "It is open."
      },
      {
        "id": "b3",
        "paragraph": "b",
        "start": 48,
        "end": 118,
        "text": "The cabinet and the ledger are locked, and the noticeboard is covered."
      },
      {
        "id": "b4",
        "paragraph": "b",
        "start": 119,
        "end": 215,
        "text": "1515900: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 216,
        "end": 301,
        "text": "9135288: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 302,
        "end": 398,
        "text": "9139341: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 399,
        "end": 446,
        "text": "3582096 1431594 4084525 9814601 4553680 8289524"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 36,
        "end": 135,
        "text": "1684606: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 136,
        "end": 227,
        "text": "59804: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 228,
        "end": 326,
        "text": "9014323: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 327,
        "end": 425,
        "text": "7590165: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 426,
        "end": 441,
        "text": "7458552 7863060"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 36,
        "end": 127,
        "text": "2877511: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 128,
        "end": 227,
        "text": "5638187: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 228,
        "end": 326,
        "text": "4926944: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 327,
        "end": 444,
        "text": "8820540 5214118 7749007 6570648 1398631 8150832 1443610 9099080 4653944 99189 8879581 3833929 9425853 4394406 6800373"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 36,
        "end": 129,
        "text": "6628351: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 130,
        "end": 223,
        "text": "3369549: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 224,
        "end": 322,
        "text": "2042370: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 323,
        "end": 413,
        "text": "7698059: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "e6",
        "paragraph": "e",
        "start": 414,
        "end": 429,
        "text": "9642127 7521527"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 36,
        "end": 127,
        "text": "5350099: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 128,
        "end": 226,
        "text": "5574053: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 227,
        "end": 326,
        "text": "1793761: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 327,
        "end": 445,
        "text": "9033623 3983970 9104006 2451269 3211721 9569410 4511983 6084657 4019185 592981 9842310 5150966 1733376 6744291 2011816"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 36,
        "end": 121,
        "text": "9001087: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 122,
        "end": 212,
        "text": "5410927: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 213,
        "end": 313,
        "text": "7250752: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 314,
        "end": 412,
        "text": "968062: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "start": 413,
        "end": 434,
        "text": "8165111 838588 937200"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 36,
        "end": 126,
        "text": "8607846: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 127,
        "end": 225,
        "text": "2999970: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 226,
        "end": 316,
        "text": "9631156: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 317,
        "end": 443,
        "text": "2181198 9716769 2346178 7935191 2122454 5804361 4732723 521025 5094031 8076901 5753385 4268708 1710619 5170186 6647832 4245842"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 36,
        "end": 136,
        "text": "4294199: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 137,
        "end": 233,
        "text": "9554008: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 234,
        "end": 333,
        "text": "5211494: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 334,
        "end": 468,
        "text": "5426174 379184 3214229 6232054 1386374 1079898 4185845 3240322 5199168 2969995 9562470 2374671 2297594 9487501 4150992 4793873 3992584"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "start": 36,
        "end": 129,
        "text": "1741336: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "start": 130,
        "end": 229,
        "text": "4281875: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "start": 230,
        "end": 330,
        "text": "8441156: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "start": 331,
        "end": 427,
        "text": "6869352: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "j6",
        "paragraph": "j",
        "start": 428,
        "end": 459,
        "text": "9624963 7423690 2756370 7882514"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "start": 36,
        "end": 135,
        "text": "8461227: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "start": 136,
        "end": 229,
        "text": "6090982: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "start": 230,
        "end": 320,
        "text": "9635889: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "start": 321,
        "end": 446,
        "text": "8525837 2174551 4338787 3826931 921355 7858551 8107112 6221757 3539275 2630569 349220 8484466 9052088 2411844 1856718 6972286"
      }
    ],
    "requested_slots": [
      "q-a-5"
    ],
    "comparisons": [
      {
        "slot": "q-a-5",
        "opportunity_id": "o-05",
        "family": "MULTIPLE_CHOICE",
        "approved_opportunity": {
          "concept": "Fixture concept for o-05",
          "reasoning": "Fixture reading operation for o-05",
          "competency": "R01",
          "difficulty": "B1"
        },
        "prompt": "What site-2091174 detail appears at number 5?",
        "options": [
          {
            "id": "option-0c83743eed204ab4efd2c8b07a14b7a9",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
            "text": "Detail 5 choice a with different wording"
          },
          {
            "id": "option-93d2beddc87a26144396a69e894f9da3",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-b96d2265a96fd39dc1c4f5dad5f80c1e",
            "text": "Detail 5 choice d"
          }
        ],
        "keyed_option": {
          "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
          "text": "Detail 5 choice a with different wording"
        },
        "keyed_answer": "option-62b9b398cc04c3774f927b9aef4a1cdf",
        "approved_answer": "Detail 5 choice a",
        "evidence_identifiers": [
          "e1",
          "g1"
        ],
        "authored_evidence": [
          {
            "id": "span-515c3bf9596e9b75186a62a92125721b",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-46a2b5f7f016d965abbfe22feda3f08e",
            "paragraph_ref": "e",
            "sentence_ids": [
              "e1"
            ],
            "start": 19,
            "end": 34,
            "offset_unit": "paragraph_character",
            "text": "site-2091174-04"
          },
          {
            "id": "span-b5f6d7e217a64c5d9a0bed76fb799366",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-dbfdc06ed1503422ba15edbee3ae8794",
            "paragraph_ref": "g",
            "sentence_ids": [
              "g1"
            ],
            "start": 0,
            "end": 34,
            "offset_unit": "paragraph_character",
            "text": "The register lists site-2091174-06"
          }
        ],
        "group_context": null,
        "response_context": {},
        "target_paragraph": null
      }
    ],
    "_http_reserve": 1
  }
}
```

### 2026-12-31 04:29:23 +0330 · answer_semantics · decoded-response

[Event 49](events/000049-20261231-042923+0330-answer_semantics-decoded-response.json)

```
{
  "verdicts": [
    {
      "slot": "q-a-5",
      "verdict": "not_equivalent",
      "problem_field": "keyed_option",
      "grounded": false,
      "question_compatible": false,
      "unique": false,
      "evidence_sentence_ids": [
        "e1",
        "g1"
      ],
      "explanation": "The key differs from the scripted fixture answer."
    }
  ]
}
```

### 2026-12-31 04:29:23 +0330 · answer_semantics · validated-response

[Event 50](events/000050-20261231-042923+0330-answer_semantics-validated-response.json)

```
{
  "verdicts": [
    {
      "slot": "q-a-5",
      "verdict": "not_equivalent",
      "problem_field": "keyed_option",
      "grounded": false,
      "question_compatible": false,
      "unique": false,
      "evidence_sentence_ids": [
        "e1",
        "g1"
      ],
      "explanation": "The key differs from the scripted fixture answer."
    }
  ]
}
```

### 2026-12-31 04:29:23 +0330 · rejection_adjudication · adjudication-request

[Event 53](events/000053-20261231-042923+0330-rejection_adjudication-adjudication-request.json)

```
{
  "segment": "rejection_adjudication",
  "adjudication_policy_version": 1,
  "passage_version": "fb44b6333baf3df6a5baa933b71f0cbfea589139bfb7eabe8f367044797aa6ec",
  "title": "site-2091174",
  "blueprint": {
    "id": "B2",
    "version": "2.6.0",
    "competency_version": "1.0.0",
    "intended_use": "full module",
    "target_band": "B2",
    "passage_count": 1,
    "scoring_unit_count": 10,
    "min_scoring_unit_count": 8,
    "require_independent_passages": true,
    "passage_specs": [
      {
        "difficulty_ranges": {
          "A2": {
            "min": 2,
            "max": 4
          },
          "B1": {
            "min": 1,
            "max": 3
          },
          "B2": {
            "min": 1,
            "max": 3
          },
          "C1": {
            "min": 1,
            "max": 2
          },
          "C2": {
            "min": 1,
            "max": 3
          }
        },
        "paragraphs": {
          "min": 7,
          "max": 11
        },
        "band": "B2",
        "count": 1,
        "scoring_units_per_passage": 10,
        "words": {
          "min": 600,
          "max": 950,
          "target": 750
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
        "complexity": "Include accessible explicit details throughout the passage alongside nuanced claims, qualifications and perspectives that support C1 and C2 reading demands.",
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
        "allowed_families": [
          "SHORT_ANSWER",
          "SENTENCE_COMPLETION",
          "VOCABULARY_IN_CONTEXT",
          "REFERENCE_IDENTIFICATION",
          "MULTIPLE_CHOICE",
          "TRUE_FALSE_NOT_GIVEN",
          "YES_NO_NOT_GIVEN",
          "MATCHING_SENTENCE_ENDINGS"
        ],
        "extractive_max_words": {
          "SHORT_ANSWER": 12,
          "SENTENCE_COMPLETION": 12
        }
      }
    ],
    "min_distinct_competencies": 6,
    "min_distinct_families": 2,
    "max_multiple_choice_units": 6,
    "extractive_units": {
      "min": 0,
      "max": 4
    },
    "evidence_minimum": {
      "anchored_spans_per_answer": 1,
      "separated_spans_for_R09": 2,
      "not_given_scope": "all_paragraphs"
    }
  },
  "passage": [
    {
      "id": "a1",
      "paragraph": "a",
      "start": 0,
      "end": 76,
      "text": "The register lists site-2091174-00, site-2091174-01, site-2091174-alternate."
    },
    {
      "id": "a2",
      "paragraph": "a",
      "start": 77,
      "end": 172,
      "text": "737168: One director worried that changing the entrance would make the building harder to find."
    },
    {
      "id": "a3",
      "paragraph": "a",
      "start": 173,
      "end": 264,
      "text": "7970196: Older visitors wanted a bench beside the water so they could rest during the walk."
    },
    {
      "id": "a4",
      "paragraph": "a",
      "start": 265,
      "end": 363,
      "text": "8637732: The new assistant was patient with callers and always let them explain what had happened."
    },
    {
      "id": "a5",
      "paragraph": "a",
      "start": 364,
      "end": 481,
      "text": "2875501 3803298 6136698 1223997 6568454 3477864 8309618 5421271 3521166 407465 3759172 3433465 2057505 328949 1364812"
    },
    {
      "id": "b1",
      "paragraph": "b",
      "start": 0,
      "end": 35,
      "text": "The register lists site-2091174-03."
    },
    {
      "id": "b2",
      "paragraph": "b",
      "start": 36,
      "end": 47,
      "text": "It is open."
    },
    {
      "id": "b3",
      "paragraph": "b",
      "start": 48,
      "end": 118,
      "text": "The cabinet and the ledger are locked, and the noticeboard is covered."
    },
    {
      "id": "b4",
      "paragraph": "b",
      "start": 119,
      "end": 215,
      "text": "1515900: One director worried that changing the entrance would make the building harder to find."
    },
    {
      "id": "b5",
      "paragraph": "b",
      "start": 216,
      "end": 301,
      "text": "9135288: When the rain stopped, the younger volunteers carried every box back inside."
    },
    {
      "id": "b6",
      "paragraph": "b",
      "start": 302,
      "end": 398,
      "text": "9139341: One director worried that changing the entrance would make the building harder to find."
    },
    {
      "id": "b7",
      "paragraph": "b",
      "start": 399,
      "end": 446,
      "text": "3582096 1431594 4084525 9814601 4553680 8289524"
    },
    {
      "id": "c1",
      "paragraph": "c",
      "start": 0,
      "end": 35,
      "text": "The register lists site-2091174-02."
    },
    {
      "id": "c2",
      "paragraph": "c",
      "start": 36,
      "end": 135,
      "text": "1684606: The manager cancelled the appointment and put the newspapers back on their original shelf."
    },
    {
      "id": "c3",
      "paragraph": "c",
      "start": 136,
      "end": 227,
      "text": "59804: A month earlier, these changes would have seemed impossible to everyone in the room."
    },
    {
      "id": "c4",
      "paragraph": "c",
      "start": 228,
      "end": 326,
      "text": "9014323: The new assistant was patient with callers and always let them explain what had happened."
    },
    {
      "id": "c5",
      "paragraph": "c",
      "start": 327,
      "end": 425,
      "text": "7590165: The new assistant was patient with callers and always let them explain what had happened."
    },
    {
      "id": "c6",
      "paragraph": "c",
      "start": 426,
      "end": 441,
      "text": "7458552 7863060"
    },
    {
      "id": "d1",
      "paragraph": "d",
      "start": 0,
      "end": 35,
      "text": "The register lists site-2091174-03."
    },
    {
      "id": "d2",
      "paragraph": "d",
      "start": 36,
      "end": 127,
      "text": "2877511: Older visitors wanted a bench beside the water so they could rest during the walk."
    },
    {
      "id": "d3",
      "paragraph": "d",
      "start": 128,
      "end": 227,
      "text": "5638187: At first, the application arrived in a sealed envelope that someone left by the main door."
    },
    {
      "id": "d4",
      "paragraph": "d",
      "start": 228,
      "end": 326,
      "text": "4926944: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
    },
    {
      "id": "d5",
      "paragraph": "d",
      "start": 327,
      "end": 444,
      "text": "8820540 5214118 7749007 6570648 1398631 8150832 1443610 9099080 4653944 99189 8879581 3833929 9425853 4394406 6800373"
    },
    {
      "id": "e1",
      "paragraph": "e",
      "start": 0,
      "end": 35,
      "text": "The register lists site-2091174-04."
    },
    {
      "id": "e2",
      "paragraph": "e",
      "start": 36,
      "end": 129,
      "text": "6628351: A month earlier, these changes would have seemed impossible to everyone in the room."
    },
    {
      "id": "e3",
      "paragraph": "e",
      "start": 130,
      "end": 223,
      "text": "3369549: A month earlier, these changes would have seemed impossible to everyone in the room."
    },
    {
      "id": "e4",
      "paragraph": "e",
      "start": 224,
      "end": 322,
      "text": "2042370: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
    },
    {
      "id": "e5",
      "paragraph": "e",
      "start": 323,
      "end": 413,
      "text": "7698059: People agreed to keep detailed records and come back before the end of the month."
    },
    {
      "id": "e6",
      "paragraph": "e",
      "start": 414,
      "end": 429,
      "text": "9642127 7521527"
    },
    {
      "id": "f1",
      "paragraph": "f",
      "start": 0,
      "end": 35,
      "text": "The register lists site-2091174-05."
    },
    {
      "id": "f2",
      "paragraph": "f",
      "start": 36,
      "end": 127,
      "text": "5350099: Older visitors wanted a bench beside the water so they could rest during the walk."
    },
    {
      "id": "f3",
      "paragraph": "f",
      "start": 128,
      "end": 226,
      "text": "5574053: The new assistant was patient with callers and always let them explain what had happened."
    },
    {
      "id": "f4",
      "paragraph": "f",
      "start": 227,
      "end": 326,
      "text": "1793761: The night staff disagreed with the decision and asked the director to leave the gate open."
    },
    {
      "id": "f5",
      "paragraph": "f",
      "start": 327,
      "end": 445,
      "text": "9033623 3983970 9104006 2451269 3211721 9569410 4511983 6084657 4019185 592981 9842310 5150966 1733376 6744291 2011816"
    },
    {
      "id": "g1",
      "paragraph": "g",
      "start": 0,
      "end": 35,
      "text": "The register lists site-2091174-06."
    },
    {
      "id": "g2",
      "paragraph": "g",
      "start": 36,
      "end": 121,
      "text": "9001087: When the rain stopped, the younger volunteers carried every box back inside."
    },
    {
      "id": "g3",
      "paragraph": "g",
      "start": 122,
      "end": 212,
      "text": "5410927: People agreed to keep detailed records and come back before the end of the month."
    },
    {
      "id": "g4",
      "paragraph": "g",
      "start": 213,
      "end": 313,
      "text": "7250752: Several neighbours hoped to share the equipment, although the old timetable made that hard."
    },
    {
      "id": "g5",
      "paragraph": "g",
      "start": 314,
      "end": 412,
      "text": "968062: At first, the application arrived in a sealed envelope that someone left by the main door."
    },
    {
      "id": "g6",
      "paragraph": "g",
      "start": 413,
      "end": 434,
      "text": "8165111 838588 937200"
    },
    {
      "id": "h1",
      "paragraph": "h",
      "start": 0,
      "end": 35,
      "text": "The register lists site-2091174-07."
    },
    {
      "id": "h2",
      "paragraph": "h",
      "start": 36,
      "end": 126,
      "text": "8607846: During the second visit, each child received a card with a picture of the garden."
    },
    {
      "id": "h3",
      "paragraph": "h",
      "start": 127,
      "end": 225,
      "text": "2999970: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
    },
    {
      "id": "h4",
      "paragraph": "h",
      "start": 226,
      "end": 316,
      "text": "9631156: During the second visit, each child received a card with a picture of the garden."
    },
    {
      "id": "h5",
      "paragraph": "h",
      "start": 317,
      "end": 443,
      "text": "2181198 9716769 2346178 7935191 2122454 5804361 4732723 521025 5094031 8076901 5753385 4268708 1710619 5170186 6647832 4245842"
    },
    {
      "id": "i1",
      "paragraph": "i",
      "start": 0,
      "end": 35,
      "text": "The register lists site-2091174-08."
    },
    {
      "id": "i2",
      "paragraph": "i",
      "start": 36,
      "end": 136,
      "text": "4294199: Several neighbours hoped to share the equipment, although the old timetable made that hard."
    },
    {
      "id": "i3",
      "paragraph": "i",
      "start": 137,
      "end": 233,
      "text": "9554008: One director worried that changing the entrance would make the building harder to find."
    },
    {
      "id": "i4",
      "paragraph": "i",
      "start": 234,
      "end": 333,
      "text": "5211494: The night staff disagreed with the decision and asked the director to leave the gate open."
    },
    {
      "id": "i5",
      "paragraph": "i",
      "start": 334,
      "end": 468,
      "text": "5426174 379184 3214229 6232054 1386374 1079898 4185845 3240322 5199168 2969995 9562470 2374671 2297594 9487501 4150992 4793873 3992584"
    },
    {
      "id": "j1",
      "paragraph": "j",
      "start": 0,
      "end": 35,
      "text": "The register lists site-2091174-09."
    },
    {
      "id": "j2",
      "paragraph": "j",
      "start": 36,
      "end": 129,
      "text": "1741336: After lunch, visitors could examine the notes next to the window near the staircase."
    },
    {
      "id": "j3",
      "paragraph": "j",
      "start": 130,
      "end": 229,
      "text": "4281875: Before the holidays, the committee asked residents to write one observation on a postcard."
    },
    {
      "id": "j4",
      "paragraph": "j",
      "start": 230,
      "end": 330,
      "text": "8441156: Several neighbours hoped to share the equipment, although the old timetable made that hard."
    },
    {
      "id": "j5",
      "paragraph": "j",
      "start": 331,
      "end": 427,
      "text": "6869352: One director worried that changing the entrance would make the building harder to find."
    },
    {
      "id": "j6",
      "paragraph": "j",
      "start": 428,
      "end": 459,
      "text": "9624963 7423690 2756370 7882514"
    },
    {
      "id": "k1",
      "paragraph": "k",
      "start": 0,
      "end": 35,
      "text": "The register lists site-2091174-10."
    },
    {
      "id": "k2",
      "paragraph": "k",
      "start": 36,
      "end": 135,
      "text": "8461227: At first, the application arrived in a sealed envelope that someone left by the main door."
    },
    {
      "id": "k3",
      "paragraph": "k",
      "start": 136,
      "end": 229,
      "text": "6090982: A month earlier, these changes would have seemed impossible to everyone in the room."
    },
    {
      "id": "k4",
      "paragraph": "k",
      "start": 230,
      "end": 320,
      "text": "9635889: During the second visit, each child received a card with a picture of the garden."
    },
    {
      "id": "k5",
      "paragraph": "k",
      "start": 321,
      "end": 446,
      "text": "8525837 2174551 4338787 3826931 921355 7858551 8107112 6221757 3539275 2630569 349220 8484466 9052088 2411844 1856718 6972286"
    }
  ],
  "rejections": [
    {
      "id": "62242759ce30d84a610ece651e7c93e3f6d40bc4c227cd152e24b46d6f75e032",
      "rejection": {
        "stage": "answer_semantics",
        "code": "opportunity_answer_changed",
        "entity": "q-a-5",
        "path": [
          "questions",
          "q-a-5",
          "options"
        ],
        "observed": {
          "slot": "q-a-5",
          "opportunity_id": "o-05",
          "family": "MULTIPLE_CHOICE",
          "approved_opportunity": {
            "concept": "Fixture concept for o-05",
            "reasoning": "Fixture reading operation for o-05",
            "competency": "R01",
            "difficulty": "B1"
          },
          "prompt": "What site-2091174 detail appears at number 5?",
          "options": [
            {
              "id": "option-0c83743eed204ab4efd2c8b07a14b7a9",
              "text": "Detail 5 choice b"
            },
            {
              "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
              "text": "Detail 5 choice a with different wording"
            },
            {
              "id": "option-93d2beddc87a26144396a69e894f9da3",
              "text": "Detail 5 choice c"
            },
            {
              "id": "option-b96d2265a96fd39dc1c4f5dad5f80c1e",
              "text": "Detail 5 choice d"
            }
          ],
          "keyed_option": {
            "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
            "text": "Detail 5 choice a with different wording"
          },
          "keyed_answer": "option-62b9b398cc04c3774f927b9aef4a1cdf",
          "approved_answer": "Detail 5 choice a",
          "evidence_identifiers": [
            "e1",
            "g1"
          ],
          "authored_evidence": [
            {
              "id": "span-515c3bf9596e9b75186a62a92125721b",
              "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
              "paragraph_id": "para-46a2b5f7f016d965abbfe22feda3f08e",
              "paragraph_ref": "e",
              "sentence_ids": [
                "e1"
              ],
              "start": 19,
              "end": 34,
              "offset_unit": "paragraph_character",
              "text": "site-2091174-04"
            },
            {
              "id": "span-b5f6d7e217a64c5d9a0bed76fb799366",
              "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
              "paragraph_id": "para-dbfdc06ed1503422ba15edbee3ae8794",
              "paragraph_ref": "g",
              "sentence_ids": [
                "g1"
              ],
              "start": 0,
              "end": 34,
              "offset_unit": "paragraph_character",
              "text": "The register lists site-2091174-06"
            }
          ],
          "group_context": null,
          "response_context": {},
          "target_paragraph": null,
          "reason": "The key differs from the scripted fixture answer.",
          "semantic_verdict": "not_equivalent",
          "problem_field": "keyed_option",
          "reviewer_sentence_ids": [
            "e1",
            "g1"
          ]
        },
        "category": "educational",
        "severity": null,
        "expected": "Make the final item express the approved meaning with one grounded answer. Preserve the approved opportunity and the private key.",
        "original": null,
        "actual": {
          "slot": "q-a-5",
          "opportunity_id": "o-05",
          "family": "MULTIPLE_CHOICE",
          "approved_opportunity": {
            "concept": "Fixture concept for o-05",
            "reasoning": "Fixture reading operation for o-05",
            "competency": "R01",
            "difficulty": "B1"
          },
          "prompt": "What site-2091174 detail appears at number 5?",
          "options": [
            {
              "id": "option-0c83743eed204ab4efd2c8b07a14b7a9",
              "text": "Detail 5 choice b"
            },
            {
              "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
              "text": "Detail 5 choice a with different wording"
            },
            {
              "id": "option-93d2beddc87a26144396a69e894f9da3",
              "text": "Detail 5 choice c"
            },
            {
              "id": "option-b96d2265a96fd39dc1c4f5dad5f80c1e",
              "text": "Detail 5 choice d"
            }
          ],
          "keyed_option": {
            "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
            "text": "Detail 5 choice a with different wording"
          },
          "keyed_answer": "option-62b9b398cc04c3774f927b9aef4a1cdf",
          "approved_answer": "Detail 5 choice a",
          "evidence_identifiers": [
            "e1",
            "g1"
          ],
          "authored_evidence": [
            {
              "id": "span-515c3bf9596e9b75186a62a92125721b",
              "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
              "paragraph_id": "para-46a2b5f7f016d965abbfe22feda3f08e",
              "paragraph_ref": "e",
              "sentence_ids": [
                "e1"
              ],
              "start": 19,
              "end": 34,
              "offset_unit": "paragraph_character",
              "text": "site-2091174-04"
            },
            {
              "id": "span-b5f6d7e217a64c5d9a0bed76fb799366",
              "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
              "paragraph_id": "para-dbfdc06ed1503422ba15edbee3ae8794",
              "paragraph_ref": "g",
              "sentence_ids": [
                "g1"
              ],
              "start": 0,
              "end": 34,
              "offset_unit": "paragraph_character",
              "text": "The register lists site-2091174-06"
            }
          ],
          "group_context": null,
          "response_context": {},
          "target_paragraph": null,
          "reason": "The key differs from the scripted fixture answer.",
          "semantic_verdict": "not_equivalent",
          "problem_field": "keyed_option",
          "reviewer_sentence_ids": [
            "e1",
            "g1"
          ]
        },
        "rejection_code": "opportunity_answer_changed",
        "competency": null,
        "required_correction": "Make the final item express the approved meaning with one grounded answer. Preserve the approved opportunity and the private key.",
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
      "content": {
        "slot": "q-a-5",
        "opportunity_id": "o-05",
        "family": "MULTIPLE_CHOICE",
        "approved_opportunity": {
          "concept": "Fixture concept for o-05",
          "reasoning": "Fixture reading operation for o-05",
          "competency": "R01",
          "difficulty": "B1"
        },
        "prompt": "What site-2091174 detail appears at number 5?",
        "options": [
          {
            "id": "option-0c83743eed204ab4efd2c8b07a14b7a9",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
            "text": "Detail 5 choice a with different wording"
          },
          {
            "id": "option-93d2beddc87a26144396a69e894f9da3",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-b96d2265a96fd39dc1c4f5dad5f80c1e",
            "text": "Detail 5 choice d"
          }
        ],
        "keyed_option": {
          "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
          "text": "Detail 5 choice a with different wording"
        },
        "keyed_answer": "option-62b9b398cc04c3774f927b9aef4a1cdf",
        "approved_answer": "Detail 5 choice a",
        "evidence_identifiers": [
          "e1",
          "g1"
        ],
        "authored_evidence": [
          {
            "id": "span-515c3bf9596e9b75186a62a92125721b",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-46a2b5f7f016d965abbfe22feda3f08e",
            "paragraph_ref": "e",
            "sentence_ids": [
              "e1"
            ],
            "start": 19,
            "end": 34,
            "offset_unit": "paragraph_character",
            "text": "site-2091174-04"
          },
          {
            "id": "span-b5f6d7e217a64c5d9a0bed76fb799366",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-dbfdc06ed1503422ba15edbee3ae8794",
            "paragraph_ref": "g",
            "sentence_ids": [
              "g1"
            ],
            "start": 0,
            "end": 34,
            "offset_unit": "paragraph_character",
            "text": "The register lists site-2091174-06"
          }
        ],
        "group_context": null,
        "response_context": {},
        "target_paragraph": null
      },
      "evidence_sentence_ids": [
        "e1",
        "g1"
      ],
      "required_evidence_sentence_ids": []
    }
  ],
  "_http_reserve": 1
}
```

### 2026-12-31 04:29:23 +0330 · rejection_adjudication · operation-started

[Event 54](events/000054-20261231-042923+0330-rejection_adjudication-operation-started.json)

```
{
  "module_id": "5ca447cc-fcbf-46e5-bc07-ce0b6dd654cb",
  "operation": "review",
  "request": {
    "segment": "rejection_adjudication",
    "adjudication_policy_version": 1,
    "passage_version": "fb44b6333baf3df6a5baa933b71f0cbfea589139bfb7eabe8f367044797aa6ec",
    "title": "site-2091174",
    "blueprint": {
      "id": "B2",
      "version": "2.6.0",
      "competency_version": "1.0.0",
      "intended_use": "full module",
      "target_band": "B2",
      "passage_count": 1,
      "scoring_unit_count": 10,
      "min_scoring_unit_count": 8,
      "require_independent_passages": true,
      "passage_specs": [
        {
          "difficulty_ranges": {
            "A2": {
              "min": 2,
              "max": 4
            },
            "B1": {
              "min": 1,
              "max": 3
            },
            "B2": {
              "min": 1,
              "max": 3
            },
            "C1": {
              "min": 1,
              "max": 2
            },
            "C2": {
              "min": 1,
              "max": 3
            }
          },
          "paragraphs": {
            "min": 7,
            "max": 11
          },
          "band": "B2",
          "count": 1,
          "scoring_units_per_passage": 10,
          "words": {
            "min": 600,
            "max": 950,
            "target": 750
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
          "complexity": "Include accessible explicit details throughout the passage alongside nuanced claims, qualifications and perspectives that support C1 and C2 reading demands.",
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
          "allowed_families": [
            "SHORT_ANSWER",
            "SENTENCE_COMPLETION",
            "VOCABULARY_IN_CONTEXT",
            "REFERENCE_IDENTIFICATION",
            "MULTIPLE_CHOICE",
            "TRUE_FALSE_NOT_GIVEN",
            "YES_NO_NOT_GIVEN",
            "MATCHING_SENTENCE_ENDINGS"
          ],
          "extractive_max_words": {
            "SHORT_ANSWER": 12,
            "SENTENCE_COMPLETION": 12
          }
        }
      ],
      "min_distinct_competencies": 6,
      "min_distinct_families": 2,
      "max_multiple_choice_units": 6,
      "extractive_units": {
        "min": 0,
        "max": 4
      },
      "evidence_minimum": {
        "anchored_spans_per_answer": 1,
        "separated_spans_for_R09": 2,
        "not_given_scope": "all_paragraphs"
      }
    },
    "passage": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 76,
        "text": "The register lists site-2091174-00, site-2091174-01, site-2091174-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 77,
        "end": 172,
        "text": "737168: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 173,
        "end": 264,
        "text": "7970196: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 265,
        "end": 363,
        "text": "8637732: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 364,
        "end": 481,
        "text": "2875501 3803298 6136698 1223997 6568454 3477864 8309618 5421271 3521166 407465 3759172 3433465 2057505 328949 1364812"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-03."
      },
      {
        "id": "b2",
        "paragraph": "b",
        "start": 36,
        "end": 47,
        "text": "It is open."
      },
      {
        "id": "b3",
        "paragraph": "b",
        "start": 48,
        "end": 118,
        "text": "The cabinet and the ledger are locked, and the noticeboard is covered."
      },
      {
        "id": "b4",
        "paragraph": "b",
        "start": 119,
        "end": 215,
        "text": "1515900: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 216,
        "end": 301,
        "text": "9135288: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 302,
        "end": 398,
        "text": "9139341: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 399,
        "end": 446,
        "text": "3582096 1431594 4084525 9814601 4553680 8289524"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 36,
        "end": 135,
        "text": "1684606: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 136,
        "end": 227,
        "text": "59804: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 228,
        "end": 326,
        "text": "9014323: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 327,
        "end": 425,
        "text": "7590165: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 426,
        "end": 441,
        "text": "7458552 7863060"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 36,
        "end": 127,
        "text": "2877511: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 128,
        "end": 227,
        "text": "5638187: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 228,
        "end": 326,
        "text": "4926944: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 327,
        "end": 444,
        "text": "8820540 5214118 7749007 6570648 1398631 8150832 1443610 9099080 4653944 99189 8879581 3833929 9425853 4394406 6800373"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 36,
        "end": 129,
        "text": "6628351: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 130,
        "end": 223,
        "text": "3369549: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 224,
        "end": 322,
        "text": "2042370: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 323,
        "end": 413,
        "text": "7698059: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "e6",
        "paragraph": "e",
        "start": 414,
        "end": 429,
        "text": "9642127 7521527"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 36,
        "end": 127,
        "text": "5350099: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 128,
        "end": 226,
        "text": "5574053: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 227,
        "end": 326,
        "text": "1793761: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 327,
        "end": 445,
        "text": "9033623 3983970 9104006 2451269 3211721 9569410 4511983 6084657 4019185 592981 9842310 5150966 1733376 6744291 2011816"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 36,
        "end": 121,
        "text": "9001087: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 122,
        "end": 212,
        "text": "5410927: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 213,
        "end": 313,
        "text": "7250752: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 314,
        "end": 412,
        "text": "968062: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "start": 413,
        "end": 434,
        "text": "8165111 838588 937200"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 36,
        "end": 126,
        "text": "8607846: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 127,
        "end": 225,
        "text": "2999970: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 226,
        "end": 316,
        "text": "9631156: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 317,
        "end": 443,
        "text": "2181198 9716769 2346178 7935191 2122454 5804361 4732723 521025 5094031 8076901 5753385 4268708 1710619 5170186 6647832 4245842"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 36,
        "end": 136,
        "text": "4294199: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 137,
        "end": 233,
        "text": "9554008: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 234,
        "end": 333,
        "text": "5211494: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 334,
        "end": 468,
        "text": "5426174 379184 3214229 6232054 1386374 1079898 4185845 3240322 5199168 2969995 9562470 2374671 2297594 9487501 4150992 4793873 3992584"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "start": 36,
        "end": 129,
        "text": "1741336: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "start": 130,
        "end": 229,
        "text": "4281875: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "start": 230,
        "end": 330,
        "text": "8441156: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "start": 331,
        "end": 427,
        "text": "6869352: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "j6",
        "paragraph": "j",
        "start": 428,
        "end": 459,
        "text": "9624963 7423690 2756370 7882514"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "start": 36,
        "end": 135,
        "text": "8461227: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "start": 136,
        "end": 229,
        "text": "6090982: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "start": 230,
        "end": 320,
        "text": "9635889: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "start": 321,
        "end": 446,
        "text": "8525837 2174551 4338787 3826931 921355 7858551 8107112 6221757 3539275 2630569 349220 8484466 9052088 2411844 1856718 6972286"
      }
    ],
    "rejections": [
      {
        "id": "62242759ce30d84a610ece651e7c93e3f6d40bc4c227cd152e24b46d6f75e032",
        "rejection": {
          "stage": "answer_semantics",
          "code": "opportunity_answer_changed",
          "entity": "q-a-5",
          "path": [
            "questions",
            "q-a-5",
            "options"
          ],
          "observed": {
            "slot": "q-a-5",
            "opportunity_id": "o-05",
            "family": "MULTIPLE_CHOICE",
            "approved_opportunity": {
              "concept": "Fixture concept for o-05",
              "reasoning": "Fixture reading operation for o-05",
              "competency": "R01",
              "difficulty": "B1"
            },
            "prompt": "What site-2091174 detail appears at number 5?",
            "options": [
              {
                "id": "option-0c83743eed204ab4efd2c8b07a14b7a9",
                "text": "Detail 5 choice b"
              },
              {
                "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
                "text": "Detail 5 choice a with different wording"
              },
              {
                "id": "option-93d2beddc87a26144396a69e894f9da3",
                "text": "Detail 5 choice c"
              },
              {
                "id": "option-b96d2265a96fd39dc1c4f5dad5f80c1e",
                "text": "Detail 5 choice d"
              }
            ],
            "keyed_option": {
              "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
              "text": "Detail 5 choice a with different wording"
            },
            "keyed_answer": "option-62b9b398cc04c3774f927b9aef4a1cdf",
            "approved_answer": "Detail 5 choice a",
            "evidence_identifiers": [
              "e1",
              "g1"
            ],
            "authored_evidence": [
              {
                "id": "span-515c3bf9596e9b75186a62a92125721b",
                "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
                "paragraph_id": "para-46a2b5f7f016d965abbfe22feda3f08e",
                "paragraph_ref": "e",
                "sentence_ids": [
                  "e1"
                ],
                "start": 19,
                "end": 34,
                "offset_unit": "paragraph_character",
                "text": "site-2091174-04"
              },
              {
                "id": "span-b5f6d7e217a64c5d9a0bed76fb799366",
                "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
                "paragraph_id": "para-dbfdc06ed1503422ba15edbee3ae8794",
                "paragraph_ref": "g",
                "sentence_ids": [
                  "g1"
                ],
                "start": 0,
                "end": 34,
                "offset_unit": "paragraph_character",
                "text": "The register lists site-2091174-06"
              }
            ],
            "group_context": null,
            "response_context": {},
            "target_paragraph": null,
            "reason": "The key differs from the scripted fixture answer.",
            "semantic_verdict": "not_equivalent",
            "problem_field": "keyed_option",
            "reviewer_sentence_ids": [
              "e1",
              "g1"
            ]
          },
          "category": "educational",
          "severity": null,
          "expected": "Make the final item express the approved meaning with one grounded answer. Preserve the approved opportunity and the private key.",
          "original": null,
          "actual": {
            "slot": "q-a-5",
            "opportunity_id": "o-05",
            "family": "MULTIPLE_CHOICE",
            "approved_opportunity": {
              "concept": "Fixture concept for o-05",
              "reasoning": "Fixture reading operation for o-05",
              "competency": "R01",
              "difficulty": "B1"
            },
            "prompt": "What site-2091174 detail appears at number 5?",
            "options": [
              {
                "id": "option-0c83743eed204ab4efd2c8b07a14b7a9",
                "text": "Detail 5 choice b"
              },
              {
                "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
                "text": "Detail 5 choice a with different wording"
              },
              {
                "id": "option-93d2beddc87a26144396a69e894f9da3",
                "text": "Detail 5 choice c"
              },
              {
                "id": "option-b96d2265a96fd39dc1c4f5dad5f80c1e",
                "text": "Detail 5 choice d"
              }
            ],
            "keyed_option": {
              "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
              "text": "Detail 5 choice a with different wording"
            },
            "keyed_answer": "option-62b9b398cc04c3774f927b9aef4a1cdf",
            "approved_answer": "Detail 5 choice a",
            "evidence_identifiers": [
              "e1",
              "g1"
            ],
            "authored_evidence": [
              {
                "id": "span-515c3bf9596e9b75186a62a92125721b",
                "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
                "paragraph_id": "para-46a2b5f7f016d965abbfe22feda3f08e",
                "paragraph_ref": "e",
                "sentence_ids": [
                  "e1"
                ],
                "start": 19,
                "end": 34,
                "offset_unit": "paragraph_character",
                "text": "site-2091174-04"
              },
              {
                "id": "span-b5f6d7e217a64c5d9a0bed76fb799366",
                "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
                "paragraph_id": "para-dbfdc06ed1503422ba15edbee3ae8794",
                "paragraph_ref": "g",
                "sentence_ids": [
                  "g1"
                ],
                "start": 0,
                "end": 34,
                "offset_unit": "paragraph_character",
                "text": "The register lists site-2091174-06"
              }
            ],
            "group_context": null,
            "response_context": {},
            "target_paragraph": null,
            "reason": "The key differs from the scripted fixture answer.",
            "semantic_verdict": "not_equivalent",
            "problem_field": "keyed_option",
            "reviewer_sentence_ids": [
              "e1",
              "g1"
            ]
          },
          "rejection_code": "opportunity_answer_changed",
          "competency": null,
          "required_correction": "Make the final item express the approved meaning with one grounded answer. Preserve the approved opportunity and the private key.",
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
        "content": {
          "slot": "q-a-5",
          "opportunity_id": "o-05",
          "family": "MULTIPLE_CHOICE",
          "approved_opportunity": {
            "concept": "Fixture concept for o-05",
            "reasoning": "Fixture reading operation for o-05",
            "competency": "R01",
            "difficulty": "B1"
          },
          "prompt": "What site-2091174 detail appears at number 5?",
          "options": [
            {
              "id": "option-0c83743eed204ab4efd2c8b07a14b7a9",
              "text": "Detail 5 choice b"
            },
            {
              "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
              "text": "Detail 5 choice a with different wording"
            },
            {
              "id": "option-93d2beddc87a26144396a69e894f9da3",
              "text": "Detail 5 choice c"
            },
            {
              "id": "option-b96d2265a96fd39dc1c4f5dad5f80c1e",
              "text": "Detail 5 choice d"
            }
          ],
          "keyed_option": {
            "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
            "text": "Detail 5 choice a with different wording"
          },
          "keyed_answer": "option-62b9b398cc04c3774f927b9aef4a1cdf",
          "approved_answer": "Detail 5 choice a",
          "evidence_identifiers": [
            "e1",
            "g1"
          ],
          "authored_evidence": [
            {
              "id": "span-515c3bf9596e9b75186a62a92125721b",
              "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
              "paragraph_id": "para-46a2b5f7f016d965abbfe22feda3f08e",
              "paragraph_ref": "e",
              "sentence_ids": [
                "e1"
              ],
              "start": 19,
              "end": 34,
              "offset_unit": "paragraph_character",
              "text": "site-2091174-04"
            },
            {
              "id": "span-b5f6d7e217a64c5d9a0bed76fb799366",
              "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
              "paragraph_id": "para-dbfdc06ed1503422ba15edbee3ae8794",
              "paragraph_ref": "g",
              "sentence_ids": [
                "g1"
              ],
              "start": 0,
              "end": 34,
              "offset_unit": "paragraph_character",
              "text": "The register lists site-2091174-06"
            }
          ],
          "group_context": null,
          "response_context": {},
          "target_paragraph": null
        },
        "evidence_sentence_ids": [
          "e1",
          "g1"
        ],
        "required_evidence_sentence_ids": []
      }
    ],
    "_http_reserve": 1
  }
}
```

### 2026-12-31 04:29:23 +0330 · rejection_adjudication · decoded-response

[Event 55](events/000055-20261231-042923+0330-rejection_adjudication-decoded-response.json)

```
{
  "verdicts": [
    {
      "id": "62242759ce30d84a610ece651e7c93e3f6d40bc4c227cd152e24b46d6f75e032",
      "verdict": "ambiguous",
      "evidence": [],
      "explanation": "No adjudication is recorded for this fixture rejection."
    }
  ]
}
```

### 2026-12-31 04:29:23 +0330 · rejection_adjudication · validated-response

[Event 56](events/000056-20261231-042923+0330-rejection_adjudication-validated-response.json)

```
{
  "verdicts": [
    {
      "id": "62242759ce30d84a610ece651e7c93e3f6d40bc4c227cd152e24b46d6f75e032",
      "verdict": "ambiguous",
      "explanation": "No adjudication is recorded for this fixture rejection.",
      "evidence": [],
      "judgment_relation": null,
      "judgment_scope_matches": false,
      "searched_full_passage": false
    }
  ]
}
```

### 2026-12-31 04:29:23 +0330 · rejection_adjudication · adjudication-verdict

[Event 58](events/000058-20261231-042923+0330-rejection_adjudication-adjudication-verdict.json)

```
{
  "request": {
    "id": "62242759ce30d84a610ece651e7c93e3f6d40bc4c227cd152e24b46d6f75e032",
    "rejection": {
      "stage": "answer_semantics",
      "code": "opportunity_answer_changed",
      "entity": "q-a-5",
      "path": [
        "questions",
        "q-a-5",
        "options"
      ],
      "observed": {
        "slot": "q-a-5",
        "opportunity_id": "o-05",
        "family": "MULTIPLE_CHOICE",
        "approved_opportunity": {
          "concept": "Fixture concept for o-05",
          "reasoning": "Fixture reading operation for o-05",
          "competency": "R01",
          "difficulty": "B1"
        },
        "prompt": "What site-2091174 detail appears at number 5?",
        "options": [
          {
            "id": "option-0c83743eed204ab4efd2c8b07a14b7a9",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
            "text": "Detail 5 choice a with different wording"
          },
          {
            "id": "option-93d2beddc87a26144396a69e894f9da3",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-b96d2265a96fd39dc1c4f5dad5f80c1e",
            "text": "Detail 5 choice d"
          }
        ],
        "keyed_option": {
          "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
          "text": "Detail 5 choice a with different wording"
        },
        "keyed_answer": "option-62b9b398cc04c3774f927b9aef4a1cdf",
        "approved_answer": "Detail 5 choice a",
        "evidence_identifiers": [
          "e1",
          "g1"
        ],
        "authored_evidence": [
          {
            "id": "span-515c3bf9596e9b75186a62a92125721b",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-46a2b5f7f016d965abbfe22feda3f08e",
            "paragraph_ref": "e",
            "sentence_ids": [
              "e1"
            ],
            "start": 19,
            "end": 34,
            "offset_unit": "paragraph_character",
            "text": "site-2091174-04"
          },
          {
            "id": "span-b5f6d7e217a64c5d9a0bed76fb799366",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-dbfdc06ed1503422ba15edbee3ae8794",
            "paragraph_ref": "g",
            "sentence_ids": [
              "g1"
            ],
            "start": 0,
            "end": 34,
            "offset_unit": "paragraph_character",
            "text": "The register lists site-2091174-06"
          }
        ],
        "group_context": null,
        "response_context": {},
        "target_paragraph": null,
        "reason": "The key differs from the scripted fixture answer.",
        "semantic_verdict": "not_equivalent",
        "problem_field": "keyed_option",
        "reviewer_sentence_ids": [
          "e1",
          "g1"
        ]
      },
      "category": "educational",
      "severity": null,
      "expected": "Make the final item express the approved meaning with one grounded answer. Preserve the approved opportunity and the private key.",
      "original": null,
      "actual": {
        "slot": "q-a-5",
        "opportunity_id": "o-05",
        "family": "MULTIPLE_CHOICE",
        "approved_opportunity": {
          "concept": "Fixture concept for o-05",
          "reasoning": "Fixture reading operation for o-05",
          "competency": "R01",
          "difficulty": "B1"
        },
        "prompt": "What site-2091174 detail appears at number 5?",
        "options": [
          {
            "id": "option-0c83743eed204ab4efd2c8b07a14b7a9",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
            "text": "Detail 5 choice a with different wording"
          },
          {
            "id": "option-93d2beddc87a26144396a69e894f9da3",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-b96d2265a96fd39dc1c4f5dad5f80c1e",
            "text": "Detail 5 choice d"
          }
        ],
        "keyed_option": {
          "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
          "text": "Detail 5 choice a with different wording"
        },
        "keyed_answer": "option-62b9b398cc04c3774f927b9aef4a1cdf",
        "approved_answer": "Detail 5 choice a",
        "evidence_identifiers": [
          "e1",
          "g1"
        ],
        "authored_evidence": [
          {
            "id": "span-515c3bf9596e9b75186a62a92125721b",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-46a2b5f7f016d965abbfe22feda3f08e",
            "paragraph_ref": "e",
            "sentence_ids": [
              "e1"
            ],
            "start": 19,
            "end": 34,
            "offset_unit": "paragraph_character",
            "text": "site-2091174-04"
          },
          {
            "id": "span-b5f6d7e217a64c5d9a0bed76fb799366",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-dbfdc06ed1503422ba15edbee3ae8794",
            "paragraph_ref": "g",
            "sentence_ids": [
              "g1"
            ],
            "start": 0,
            "end": 34,
            "offset_unit": "paragraph_character",
            "text": "The register lists site-2091174-06"
          }
        ],
        "group_context": null,
        "response_context": {},
        "target_paragraph": null,
        "reason": "The key differs from the scripted fixture answer.",
        "semantic_verdict": "not_equivalent",
        "problem_field": "keyed_option",
        "reviewer_sentence_ids": [
          "e1",
          "g1"
        ]
      },
      "rejection_code": "opportunity_answer_changed",
      "competency": null,
      "required_correction": "Make the final item express the approved meaning with one grounded answer. Preserve the approved opportunity and the private key.",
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
    "content": {
      "slot": "q-a-5",
      "opportunity_id": "o-05",
      "family": "MULTIPLE_CHOICE",
      "approved_opportunity": {
        "concept": "Fixture concept for o-05",
        "reasoning": "Fixture reading operation for o-05",
        "competency": "R01",
        "difficulty": "B1"
      },
      "prompt": "What site-2091174 detail appears at number 5?",
      "options": [
        {
          "id": "option-0c83743eed204ab4efd2c8b07a14b7a9",
          "text": "Detail 5 choice b"
        },
        {
          "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
          "text": "Detail 5 choice a with different wording"
        },
        {
          "id": "option-93d2beddc87a26144396a69e894f9da3",
          "text": "Detail 5 choice c"
        },
        {
          "id": "option-b96d2265a96fd39dc1c4f5dad5f80c1e",
          "text": "Detail 5 choice d"
        }
      ],
      "keyed_option": {
        "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
        "text": "Detail 5 choice a with different wording"
      },
      "keyed_answer": "option-62b9b398cc04c3774f927b9aef4a1cdf",
      "approved_answer": "Detail 5 choice a",
      "evidence_identifiers": [
        "e1",
        "g1"
      ],
      "authored_evidence": [
        {
          "id": "span-515c3bf9596e9b75186a62a92125721b",
          "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
          "paragraph_id": "para-46a2b5f7f016d965abbfe22feda3f08e",
          "paragraph_ref": "e",
          "sentence_ids": [
            "e1"
          ],
          "start": 19,
          "end": 34,
          "offset_unit": "paragraph_character",
          "text": "site-2091174-04"
        },
        {
          "id": "span-b5f6d7e217a64c5d9a0bed76fb799366",
          "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
          "paragraph_id": "para-dbfdc06ed1503422ba15edbee3ae8794",
          "paragraph_ref": "g",
          "sentence_ids": [
            "g1"
          ],
          "start": 0,
          "end": 34,
          "offset_unit": "paragraph_character",
          "text": "The register lists site-2091174-06"
        }
      ],
      "group_context": null,
      "response_context": {},
      "target_paragraph": null
    },
    "evidence_sentence_ids": [
      "e1",
      "g1"
    ],
    "required_evidence_sentence_ids": []
  },
  "passage_version": "fb44b6333baf3df6a5baa933b71f0cbfea589139bfb7eabe8f367044797aa6ec",
  "classification": "semantically_adjudicable",
  "status": "ambiguous",
  "forced_approval": false,
  "final_outcome": "pending",
  "last_candidate_id": "5ca447cc-fcbf-46e5-bc07-ce0b6dd654cb",
  "provider": "injected",
  "model": "synthetic-v1",
  "response": {
    "id": "62242759ce30d84a610ece651e7c93e3f6d40bc4c227cd152e24b46d6f75e032",
    "verdict": "ambiguous",
    "explanation": "No adjudication is recorded for this fixture rejection.",
    "evidence": [],
    "judgment_relation": null,
    "judgment_scope_matches": false,
    "searched_full_passage": false
  }
}
```

### 2026-12-31 04:29:24 +0330 · answer_semantics · operation-started

[Event 78](events/000078-20261231-042924+0330-answer_semantics-operation-started.json)

```
{
  "module_id": "b9f56c2d-6664-44eb-ab8f-53d7b21ff7b9",
  "operation": "review",
  "request": {
    "segment": "answer_semantics",
    "passage_version": "fb44b6333baf3df6a5baa933b71f0cbfea589139bfb7eabe8f367044797aa6ec",
    "title": "site-2091174",
    "passage": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 76,
        "text": "The register lists site-2091174-00, site-2091174-01, site-2091174-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 77,
        "end": 172,
        "text": "737168: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 173,
        "end": 264,
        "text": "7970196: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 265,
        "end": 363,
        "text": "8637732: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 364,
        "end": 481,
        "text": "2875501 3803298 6136698 1223997 6568454 3477864 8309618 5421271 3521166 407465 3759172 3433465 2057505 328949 1364812"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-03."
      },
      {
        "id": "b2",
        "paragraph": "b",
        "start": 36,
        "end": 47,
        "text": "It is open."
      },
      {
        "id": "b3",
        "paragraph": "b",
        "start": 48,
        "end": 118,
        "text": "The cabinet and the ledger are locked, and the noticeboard is covered."
      },
      {
        "id": "b4",
        "paragraph": "b",
        "start": 119,
        "end": 215,
        "text": "1515900: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 216,
        "end": 301,
        "text": "9135288: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 302,
        "end": 398,
        "text": "9139341: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 399,
        "end": 446,
        "text": "3582096 1431594 4084525 9814601 4553680 8289524"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 36,
        "end": 135,
        "text": "1684606: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 136,
        "end": 227,
        "text": "59804: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 228,
        "end": 326,
        "text": "9014323: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 327,
        "end": 425,
        "text": "7590165: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 426,
        "end": 441,
        "text": "7458552 7863060"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 36,
        "end": 127,
        "text": "2877511: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 128,
        "end": 227,
        "text": "5638187: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 228,
        "end": 326,
        "text": "4926944: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 327,
        "end": 444,
        "text": "8820540 5214118 7749007 6570648 1398631 8150832 1443610 9099080 4653944 99189 8879581 3833929 9425853 4394406 6800373"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 36,
        "end": 129,
        "text": "6628351: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 130,
        "end": 223,
        "text": "3369549: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 224,
        "end": 322,
        "text": "2042370: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 323,
        "end": 413,
        "text": "7698059: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "e6",
        "paragraph": "e",
        "start": 414,
        "end": 429,
        "text": "9642127 7521527"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 36,
        "end": 127,
        "text": "5350099: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 128,
        "end": 226,
        "text": "5574053: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 227,
        "end": 326,
        "text": "1793761: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 327,
        "end": 445,
        "text": "9033623 3983970 9104006 2451269 3211721 9569410 4511983 6084657 4019185 592981 9842310 5150966 1733376 6744291 2011816"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 36,
        "end": 121,
        "text": "9001087: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 122,
        "end": 212,
        "text": "5410927: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 213,
        "end": 313,
        "text": "7250752: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 314,
        "end": 412,
        "text": "968062: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "start": 413,
        "end": 434,
        "text": "8165111 838588 937200"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 36,
        "end": 126,
        "text": "8607846: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 127,
        "end": 225,
        "text": "2999970: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 226,
        "end": 316,
        "text": "9631156: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 317,
        "end": 443,
        "text": "2181198 9716769 2346178 7935191 2122454 5804361 4732723 521025 5094031 8076901 5753385 4268708 1710619 5170186 6647832 4245842"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 36,
        "end": 136,
        "text": "4294199: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 137,
        "end": 233,
        "text": "9554008: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 234,
        "end": 333,
        "text": "5211494: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 334,
        "end": 468,
        "text": "5426174 379184 3214229 6232054 1386374 1079898 4185845 3240322 5199168 2969995 9562470 2374671 2297594 9487501 4150992 4793873 3992584"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "start": 36,
        "end": 129,
        "text": "1741336: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "start": 130,
        "end": 229,
        "text": "4281875: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "start": 230,
        "end": 330,
        "text": "8441156: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "start": 331,
        "end": 427,
        "text": "6869352: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "j6",
        "paragraph": "j",
        "start": 428,
        "end": 459,
        "text": "9624963 7423690 2756370 7882514"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "start": 36,
        "end": 135,
        "text": "8461227: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "start": 136,
        "end": 229,
        "text": "6090982: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "start": 230,
        "end": 320,
        "text": "9635889: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "start": 321,
        "end": 446,
        "text": "8525837 2174551 4338787 3826931 921355 7858551 8107112 6221757 3539275 2630569 349220 8484466 9052088 2411844 1856718 6972286"
      }
    ],
    "requested_slots": [
      "q-a-5"
    ],
    "comparisons": [
      {
        "slot": "q-a-5",
        "opportunity_id": "o-05",
        "family": "MULTIPLE_CHOICE",
        "approved_opportunity": {
          "concept": "Fixture concept for o-05",
          "reasoning": "Fixture reading operation for o-05",
          "competency": "R01",
          "difficulty": "B1"
        },
        "prompt": "What site-2091174 detail appears at number 5?",
        "options": [
          {
            "id": "option-0c83743eed204ab4efd2c8b07a14b7a9",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
            "text": "Detail 5 choice a with different wording again"
          },
          {
            "id": "option-93d2beddc87a26144396a69e894f9da3",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-b96d2265a96fd39dc1c4f5dad5f80c1e",
            "text": "Detail 5 choice d"
          }
        ],
        "keyed_option": {
          "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
          "text": "Detail 5 choice a with different wording again"
        },
        "keyed_answer": "option-62b9b398cc04c3774f927b9aef4a1cdf",
        "approved_answer": "Detail 5 choice a",
        "evidence_identifiers": [
          "e1",
          "g1"
        ],
        "authored_evidence": [
          {
            "id": "span-515c3bf9596e9b75186a62a92125721b",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-46a2b5f7f016d965abbfe22feda3f08e",
            "paragraph_ref": "e",
            "sentence_ids": [
              "e1"
            ],
            "start": 19,
            "end": 34,
            "offset_unit": "paragraph_character",
            "text": "site-2091174-04"
          },
          {
            "id": "span-b5f6d7e217a64c5d9a0bed76fb799366",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-dbfdc06ed1503422ba15edbee3ae8794",
            "paragraph_ref": "g",
            "sentence_ids": [
              "g1"
            ],
            "start": 0,
            "end": 34,
            "offset_unit": "paragraph_character",
            "text": "The register lists site-2091174-06"
          }
        ],
        "group_context": null,
        "response_context": {},
        "target_paragraph": null
      }
    ],
    "_http_reserve": 1
  }
}
```

### 2026-12-31 04:29:24 +0330 · answer_semantics · decoded-response

[Event 79](events/000079-20261231-042924+0330-answer_semantics-decoded-response.json)

```
{
  "verdicts": [
    {
      "slot": "q-a-5",
      "verdict": "not_equivalent",
      "problem_field": "keyed_option",
      "grounded": false,
      "question_compatible": false,
      "unique": false,
      "evidence_sentence_ids": [
        "e1",
        "g1"
      ],
      "explanation": "The key differs from the scripted fixture answer."
    }
  ]
}
```

### 2026-12-31 04:29:24 +0330 · answer_semantics · validated-response

[Event 80](events/000080-20261231-042924+0330-answer_semantics-validated-response.json)

```
{
  "verdicts": [
    {
      "slot": "q-a-5",
      "verdict": "not_equivalent",
      "problem_field": "keyed_option",
      "grounded": false,
      "question_compatible": false,
      "unique": false,
      "evidence_sentence_ids": [
        "e1",
        "g1"
      ],
      "explanation": "The key differs from the scripted fixture answer."
    }
  ]
}
```

### 2026-12-31 04:29:25 +0330 · rejection_adjudication · adjudication-request

[Event 83](events/000083-20261231-042925+0330-rejection_adjudication-adjudication-request.json)

```
{
  "segment": "rejection_adjudication",
  "adjudication_policy_version": 1,
  "passage_version": "fb44b6333baf3df6a5baa933b71f0cbfea589139bfb7eabe8f367044797aa6ec",
  "title": "site-2091174",
  "blueprint": {
    "id": "B2",
    "version": "2.6.0",
    "competency_version": "1.0.0",
    "intended_use": "full module",
    "target_band": "B2",
    "passage_count": 1,
    "scoring_unit_count": 10,
    "min_scoring_unit_count": 8,
    "require_independent_passages": true,
    "passage_specs": [
      {
        "difficulty_ranges": {
          "A2": {
            "min": 2,
            "max": 4
          },
          "B1": {
            "min": 1,
            "max": 3
          },
          "B2": {
            "min": 1,
            "max": 3
          },
          "C1": {
            "min": 1,
            "max": 2
          },
          "C2": {
            "min": 1,
            "max": 3
          }
        },
        "paragraphs": {
          "min": 7,
          "max": 11
        },
        "band": "B2",
        "count": 1,
        "scoring_units_per_passage": 10,
        "words": {
          "min": 600,
          "max": 950,
          "target": 750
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
        "complexity": "Include accessible explicit details throughout the passage alongside nuanced claims, qualifications and perspectives that support C1 and C2 reading demands.",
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
        "allowed_families": [
          "SHORT_ANSWER",
          "SENTENCE_COMPLETION",
          "VOCABULARY_IN_CONTEXT",
          "REFERENCE_IDENTIFICATION",
          "MULTIPLE_CHOICE",
          "TRUE_FALSE_NOT_GIVEN",
          "YES_NO_NOT_GIVEN",
          "MATCHING_SENTENCE_ENDINGS"
        ],
        "extractive_max_words": {
          "SHORT_ANSWER": 12,
          "SENTENCE_COMPLETION": 12
        }
      }
    ],
    "min_distinct_competencies": 6,
    "min_distinct_families": 2,
    "max_multiple_choice_units": 6,
    "extractive_units": {
      "min": 0,
      "max": 4
    },
    "evidence_minimum": {
      "anchored_spans_per_answer": 1,
      "separated_spans_for_R09": 2,
      "not_given_scope": "all_paragraphs"
    }
  },
  "passage": [
    {
      "id": "a1",
      "paragraph": "a",
      "start": 0,
      "end": 76,
      "text": "The register lists site-2091174-00, site-2091174-01, site-2091174-alternate."
    },
    {
      "id": "a2",
      "paragraph": "a",
      "start": 77,
      "end": 172,
      "text": "737168: One director worried that changing the entrance would make the building harder to find."
    },
    {
      "id": "a3",
      "paragraph": "a",
      "start": 173,
      "end": 264,
      "text": "7970196: Older visitors wanted a bench beside the water so they could rest during the walk."
    },
    {
      "id": "a4",
      "paragraph": "a",
      "start": 265,
      "end": 363,
      "text": "8637732: The new assistant was patient with callers and always let them explain what had happened."
    },
    {
      "id": "a5",
      "paragraph": "a",
      "start": 364,
      "end": 481,
      "text": "2875501 3803298 6136698 1223997 6568454 3477864 8309618 5421271 3521166 407465 3759172 3433465 2057505 328949 1364812"
    },
    {
      "id": "b1",
      "paragraph": "b",
      "start": 0,
      "end": 35,
      "text": "The register lists site-2091174-03."
    },
    {
      "id": "b2",
      "paragraph": "b",
      "start": 36,
      "end": 47,
      "text": "It is open."
    },
    {
      "id": "b3",
      "paragraph": "b",
      "start": 48,
      "end": 118,
      "text": "The cabinet and the ledger are locked, and the noticeboard is covered."
    },
    {
      "id": "b4",
      "paragraph": "b",
      "start": 119,
      "end": 215,
      "text": "1515900: One director worried that changing the entrance would make the building harder to find."
    },
    {
      "id": "b5",
      "paragraph": "b",
      "start": 216,
      "end": 301,
      "text": "9135288: When the rain stopped, the younger volunteers carried every box back inside."
    },
    {
      "id": "b6",
      "paragraph": "b",
      "start": 302,
      "end": 398,
      "text": "9139341: One director worried that changing the entrance would make the building harder to find."
    },
    {
      "id": "b7",
      "paragraph": "b",
      "start": 399,
      "end": 446,
      "text": "3582096 1431594 4084525 9814601 4553680 8289524"
    },
    {
      "id": "c1",
      "paragraph": "c",
      "start": 0,
      "end": 35,
      "text": "The register lists site-2091174-02."
    },
    {
      "id": "c2",
      "paragraph": "c",
      "start": 36,
      "end": 135,
      "text": "1684606: The manager cancelled the appointment and put the newspapers back on their original shelf."
    },
    {
      "id": "c3",
      "paragraph": "c",
      "start": 136,
      "end": 227,
      "text": "59804: A month earlier, these changes would have seemed impossible to everyone in the room."
    },
    {
      "id": "c4",
      "paragraph": "c",
      "start": 228,
      "end": 326,
      "text": "9014323: The new assistant was patient with callers and always let them explain what had happened."
    },
    {
      "id": "c5",
      "paragraph": "c",
      "start": 327,
      "end": 425,
      "text": "7590165: The new assistant was patient with callers and always let them explain what had happened."
    },
    {
      "id": "c6",
      "paragraph": "c",
      "start": 426,
      "end": 441,
      "text": "7458552 7863060"
    },
    {
      "id": "d1",
      "paragraph": "d",
      "start": 0,
      "end": 35,
      "text": "The register lists site-2091174-03."
    },
    {
      "id": "d2",
      "paragraph": "d",
      "start": 36,
      "end": 127,
      "text": "2877511: Older visitors wanted a bench beside the water so they could rest during the walk."
    },
    {
      "id": "d3",
      "paragraph": "d",
      "start": 128,
      "end": 227,
      "text": "5638187: At first, the application arrived in a sealed envelope that someone left by the main door."
    },
    {
      "id": "d4",
      "paragraph": "d",
      "start": 228,
      "end": 326,
      "text": "4926944: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
    },
    {
      "id": "d5",
      "paragraph": "d",
      "start": 327,
      "end": 444,
      "text": "8820540 5214118 7749007 6570648 1398631 8150832 1443610 9099080 4653944 99189 8879581 3833929 9425853 4394406 6800373"
    },
    {
      "id": "e1",
      "paragraph": "e",
      "start": 0,
      "end": 35,
      "text": "The register lists site-2091174-04."
    },
    {
      "id": "e2",
      "paragraph": "e",
      "start": 36,
      "end": 129,
      "text": "6628351: A month earlier, these changes would have seemed impossible to everyone in the room."
    },
    {
      "id": "e3",
      "paragraph": "e",
      "start": 130,
      "end": 223,
      "text": "3369549: A month earlier, these changes would have seemed impossible to everyone in the room."
    },
    {
      "id": "e4",
      "paragraph": "e",
      "start": 224,
      "end": 322,
      "text": "2042370: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
    },
    {
      "id": "e5",
      "paragraph": "e",
      "start": 323,
      "end": 413,
      "text": "7698059: People agreed to keep detailed records and come back before the end of the month."
    },
    {
      "id": "e6",
      "paragraph": "e",
      "start": 414,
      "end": 429,
      "text": "9642127 7521527"
    },
    {
      "id": "f1",
      "paragraph": "f",
      "start": 0,
      "end": 35,
      "text": "The register lists site-2091174-05."
    },
    {
      "id": "f2",
      "paragraph": "f",
      "start": 36,
      "end": 127,
      "text": "5350099: Older visitors wanted a bench beside the water so they could rest during the walk."
    },
    {
      "id": "f3",
      "paragraph": "f",
      "start": 128,
      "end": 226,
      "text": "5574053: The new assistant was patient with callers and always let them explain what had happened."
    },
    {
      "id": "f4",
      "paragraph": "f",
      "start": 227,
      "end": 326,
      "text": "1793761: The night staff disagreed with the decision and asked the director to leave the gate open."
    },
    {
      "id": "f5",
      "paragraph": "f",
      "start": 327,
      "end": 445,
      "text": "9033623 3983970 9104006 2451269 3211721 9569410 4511983 6084657 4019185 592981 9842310 5150966 1733376 6744291 2011816"
    },
    {
      "id": "g1",
      "paragraph": "g",
      "start": 0,
      "end": 35,
      "text": "The register lists site-2091174-06."
    },
    {
      "id": "g2",
      "paragraph": "g",
      "start": 36,
      "end": 121,
      "text": "9001087: When the rain stopped, the younger volunteers carried every box back inside."
    },
    {
      "id": "g3",
      "paragraph": "g",
      "start": 122,
      "end": 212,
      "text": "5410927: People agreed to keep detailed records and come back before the end of the month."
    },
    {
      "id": "g4",
      "paragraph": "g",
      "start": 213,
      "end": 313,
      "text": "7250752: Several neighbours hoped to share the equipment, although the old timetable made that hard."
    },
    {
      "id": "g5",
      "paragraph": "g",
      "start": 314,
      "end": 412,
      "text": "968062: At first, the application arrived in a sealed envelope that someone left by the main door."
    },
    {
      "id": "g6",
      "paragraph": "g",
      "start": 413,
      "end": 434,
      "text": "8165111 838588 937200"
    },
    {
      "id": "h1",
      "paragraph": "h",
      "start": 0,
      "end": 35,
      "text": "The register lists site-2091174-07."
    },
    {
      "id": "h2",
      "paragraph": "h",
      "start": 36,
      "end": 126,
      "text": "8607846: During the second visit, each child received a card with a picture of the garden."
    },
    {
      "id": "h3",
      "paragraph": "h",
      "start": 127,
      "end": 225,
      "text": "2999970: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
    },
    {
      "id": "h4",
      "paragraph": "h",
      "start": 226,
      "end": 316,
      "text": "9631156: During the second visit, each child received a card with a picture of the garden."
    },
    {
      "id": "h5",
      "paragraph": "h",
      "start": 317,
      "end": 443,
      "text": "2181198 9716769 2346178 7935191 2122454 5804361 4732723 521025 5094031 8076901 5753385 4268708 1710619 5170186 6647832 4245842"
    },
    {
      "id": "i1",
      "paragraph": "i",
      "start": 0,
      "end": 35,
      "text": "The register lists site-2091174-08."
    },
    {
      "id": "i2",
      "paragraph": "i",
      "start": 36,
      "end": 136,
      "text": "4294199: Several neighbours hoped to share the equipment, although the old timetable made that hard."
    },
    {
      "id": "i3",
      "paragraph": "i",
      "start": 137,
      "end": 233,
      "text": "9554008: One director worried that changing the entrance would make the building harder to find."
    },
    {
      "id": "i4",
      "paragraph": "i",
      "start": 234,
      "end": 333,
      "text": "5211494: The night staff disagreed with the decision and asked the director to leave the gate open."
    },
    {
      "id": "i5",
      "paragraph": "i",
      "start": 334,
      "end": 468,
      "text": "5426174 379184 3214229 6232054 1386374 1079898 4185845 3240322 5199168 2969995 9562470 2374671 2297594 9487501 4150992 4793873 3992584"
    },
    {
      "id": "j1",
      "paragraph": "j",
      "start": 0,
      "end": 35,
      "text": "The register lists site-2091174-09."
    },
    {
      "id": "j2",
      "paragraph": "j",
      "start": 36,
      "end": 129,
      "text": "1741336: After lunch, visitors could examine the notes next to the window near the staircase."
    },
    {
      "id": "j3",
      "paragraph": "j",
      "start": 130,
      "end": 229,
      "text": "4281875: Before the holidays, the committee asked residents to write one observation on a postcard."
    },
    {
      "id": "j4",
      "paragraph": "j",
      "start": 230,
      "end": 330,
      "text": "8441156: Several neighbours hoped to share the equipment, although the old timetable made that hard."
    },
    {
      "id": "j5",
      "paragraph": "j",
      "start": 331,
      "end": 427,
      "text": "6869352: One director worried that changing the entrance would make the building harder to find."
    },
    {
      "id": "j6",
      "paragraph": "j",
      "start": 428,
      "end": 459,
      "text": "9624963 7423690 2756370 7882514"
    },
    {
      "id": "k1",
      "paragraph": "k",
      "start": 0,
      "end": 35,
      "text": "The register lists site-2091174-10."
    },
    {
      "id": "k2",
      "paragraph": "k",
      "start": 36,
      "end": 135,
      "text": "8461227: At first, the application arrived in a sealed envelope that someone left by the main door."
    },
    {
      "id": "k3",
      "paragraph": "k",
      "start": 136,
      "end": 229,
      "text": "6090982: A month earlier, these changes would have seemed impossible to everyone in the room."
    },
    {
      "id": "k4",
      "paragraph": "k",
      "start": 230,
      "end": 320,
      "text": "9635889: During the second visit, each child received a card with a picture of the garden."
    },
    {
      "id": "k5",
      "paragraph": "k",
      "start": 321,
      "end": 446,
      "text": "8525837 2174551 4338787 3826931 921355 7858551 8107112 6221757 3539275 2630569 349220 8484466 9052088 2411844 1856718 6972286"
    }
  ],
  "rejections": [
    {
      "id": "0c9743bc52bfd78653bab344c09fa1d7b54ba6d2fc202b8a9ba47f90ddf8c4ee",
      "rejection": {
        "stage": "answer_semantics",
        "code": "opportunity_answer_changed",
        "entity": "q-a-5",
        "path": [
          "questions",
          "q-a-5",
          "options"
        ],
        "observed": {
          "slot": "q-a-5",
          "opportunity_id": "o-05",
          "family": "MULTIPLE_CHOICE",
          "approved_opportunity": {
            "concept": "Fixture concept for o-05",
            "reasoning": "Fixture reading operation for o-05",
            "competency": "R01",
            "difficulty": "B1"
          },
          "prompt": "What site-2091174 detail appears at number 5?",
          "options": [
            {
              "id": "option-0c83743eed204ab4efd2c8b07a14b7a9",
              "text": "Detail 5 choice b"
            },
            {
              "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
              "text": "Detail 5 choice a with different wording again"
            },
            {
              "id": "option-93d2beddc87a26144396a69e894f9da3",
              "text": "Detail 5 choice c"
            },
            {
              "id": "option-b96d2265a96fd39dc1c4f5dad5f80c1e",
              "text": "Detail 5 choice d"
            }
          ],
          "keyed_option": {
            "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
            "text": "Detail 5 choice a with different wording again"
          },
          "keyed_answer": "option-62b9b398cc04c3774f927b9aef4a1cdf",
          "approved_answer": "Detail 5 choice a",
          "evidence_identifiers": [
            "e1",
            "g1"
          ],
          "authored_evidence": [
            {
              "id": "span-515c3bf9596e9b75186a62a92125721b",
              "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
              "paragraph_id": "para-46a2b5f7f016d965abbfe22feda3f08e",
              "paragraph_ref": "e",
              "sentence_ids": [
                "e1"
              ],
              "start": 19,
              "end": 34,
              "offset_unit": "paragraph_character",
              "text": "site-2091174-04"
            },
            {
              "id": "span-b5f6d7e217a64c5d9a0bed76fb799366",
              "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
              "paragraph_id": "para-dbfdc06ed1503422ba15edbee3ae8794",
              "paragraph_ref": "g",
              "sentence_ids": [
                "g1"
              ],
              "start": 0,
              "end": 34,
              "offset_unit": "paragraph_character",
              "text": "The register lists site-2091174-06"
            }
          ],
          "group_context": null,
          "response_context": {},
          "target_paragraph": null,
          "reason": "The key differs from the scripted fixture answer.",
          "semantic_verdict": "not_equivalent",
          "problem_field": "keyed_option",
          "reviewer_sentence_ids": [
            "e1",
            "g1"
          ]
        },
        "category": "educational",
        "severity": null,
        "expected": "Make the final item express the approved meaning with one grounded answer. Preserve the approved opportunity and the private key.",
        "original": null,
        "actual": {
          "slot": "q-a-5",
          "opportunity_id": "o-05",
          "family": "MULTIPLE_CHOICE",
          "approved_opportunity": {
            "concept": "Fixture concept for o-05",
            "reasoning": "Fixture reading operation for o-05",
            "competency": "R01",
            "difficulty": "B1"
          },
          "prompt": "What site-2091174 detail appears at number 5?",
          "options": [
            {
              "id": "option-0c83743eed204ab4efd2c8b07a14b7a9",
              "text": "Detail 5 choice b"
            },
            {
              "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
              "text": "Detail 5 choice a with different wording again"
            },
            {
              "id": "option-93d2beddc87a26144396a69e894f9da3",
              "text": "Detail 5 choice c"
            },
            {
              "id": "option-b96d2265a96fd39dc1c4f5dad5f80c1e",
              "text": "Detail 5 choice d"
            }
          ],
          "keyed_option": {
            "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
            "text": "Detail 5 choice a with different wording again"
          },
          "keyed_answer": "option-62b9b398cc04c3774f927b9aef4a1cdf",
          "approved_answer": "Detail 5 choice a",
          "evidence_identifiers": [
            "e1",
            "g1"
          ],
          "authored_evidence": [
            {
              "id": "span-515c3bf9596e9b75186a62a92125721b",
              "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
              "paragraph_id": "para-46a2b5f7f016d965abbfe22feda3f08e",
              "paragraph_ref": "e",
              "sentence_ids": [
                "e1"
              ],
              "start": 19,
              "end": 34,
              "offset_unit": "paragraph_character",
              "text": "site-2091174-04"
            },
            {
              "id": "span-b5f6d7e217a64c5d9a0bed76fb799366",
              "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
              "paragraph_id": "para-dbfdc06ed1503422ba15edbee3ae8794",
              "paragraph_ref": "g",
              "sentence_ids": [
                "g1"
              ],
              "start": 0,
              "end": 34,
              "offset_unit": "paragraph_character",
              "text": "The register lists site-2091174-06"
            }
          ],
          "group_context": null,
          "response_context": {},
          "target_paragraph": null,
          "reason": "The key differs from the scripted fixture answer.",
          "semantic_verdict": "not_equivalent",
          "problem_field": "keyed_option",
          "reviewer_sentence_ids": [
            "e1",
            "g1"
          ]
        },
        "rejection_code": "opportunity_answer_changed",
        "competency": null,
        "required_correction": "Make the final item express the approved meaning with one grounded answer. Preserve the approved opportunity and the private key.",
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
      "content": {
        "slot": "q-a-5",
        "opportunity_id": "o-05",
        "family": "MULTIPLE_CHOICE",
        "approved_opportunity": {
          "concept": "Fixture concept for o-05",
          "reasoning": "Fixture reading operation for o-05",
          "competency": "R01",
          "difficulty": "B1"
        },
        "prompt": "What site-2091174 detail appears at number 5?",
        "options": [
          {
            "id": "option-0c83743eed204ab4efd2c8b07a14b7a9",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
            "text": "Detail 5 choice a with different wording again"
          },
          {
            "id": "option-93d2beddc87a26144396a69e894f9da3",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-b96d2265a96fd39dc1c4f5dad5f80c1e",
            "text": "Detail 5 choice d"
          }
        ],
        "keyed_option": {
          "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
          "text": "Detail 5 choice a with different wording again"
        },
        "keyed_answer": "option-62b9b398cc04c3774f927b9aef4a1cdf",
        "approved_answer": "Detail 5 choice a",
        "evidence_identifiers": [
          "e1",
          "g1"
        ],
        "authored_evidence": [
          {
            "id": "span-515c3bf9596e9b75186a62a92125721b",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-46a2b5f7f016d965abbfe22feda3f08e",
            "paragraph_ref": "e",
            "sentence_ids": [
              "e1"
            ],
            "start": 19,
            "end": 34,
            "offset_unit": "paragraph_character",
            "text": "site-2091174-04"
          },
          {
            "id": "span-b5f6d7e217a64c5d9a0bed76fb799366",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-dbfdc06ed1503422ba15edbee3ae8794",
            "paragraph_ref": "g",
            "sentence_ids": [
              "g1"
            ],
            "start": 0,
            "end": 34,
            "offset_unit": "paragraph_character",
            "text": "The register lists site-2091174-06"
          }
        ],
        "group_context": null,
        "response_context": {},
        "target_paragraph": null
      },
      "evidence_sentence_ids": [
        "e1",
        "g1"
      ],
      "required_evidence_sentence_ids": []
    }
  ],
  "_http_reserve": 1
}
```

### 2026-12-31 04:29:25 +0330 · rejection_adjudication · operation-started

[Event 84](events/000084-20261231-042925+0330-rejection_adjudication-operation-started.json)

```
{
  "module_id": "b9f56c2d-6664-44eb-ab8f-53d7b21ff7b9",
  "operation": "review",
  "request": {
    "segment": "rejection_adjudication",
    "adjudication_policy_version": 1,
    "passage_version": "fb44b6333baf3df6a5baa933b71f0cbfea589139bfb7eabe8f367044797aa6ec",
    "title": "site-2091174",
    "blueprint": {
      "id": "B2",
      "version": "2.6.0",
      "competency_version": "1.0.0",
      "intended_use": "full module",
      "target_band": "B2",
      "passage_count": 1,
      "scoring_unit_count": 10,
      "min_scoring_unit_count": 8,
      "require_independent_passages": true,
      "passage_specs": [
        {
          "difficulty_ranges": {
            "A2": {
              "min": 2,
              "max": 4
            },
            "B1": {
              "min": 1,
              "max": 3
            },
            "B2": {
              "min": 1,
              "max": 3
            },
            "C1": {
              "min": 1,
              "max": 2
            },
            "C2": {
              "min": 1,
              "max": 3
            }
          },
          "paragraphs": {
            "min": 7,
            "max": 11
          },
          "band": "B2",
          "count": 1,
          "scoring_units_per_passage": 10,
          "words": {
            "min": 600,
            "max": 950,
            "target": 750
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
          "complexity": "Include accessible explicit details throughout the passage alongside nuanced claims, qualifications and perspectives that support C1 and C2 reading demands.",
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
          "allowed_families": [
            "SHORT_ANSWER",
            "SENTENCE_COMPLETION",
            "VOCABULARY_IN_CONTEXT",
            "REFERENCE_IDENTIFICATION",
            "MULTIPLE_CHOICE",
            "TRUE_FALSE_NOT_GIVEN",
            "YES_NO_NOT_GIVEN",
            "MATCHING_SENTENCE_ENDINGS"
          ],
          "extractive_max_words": {
            "SHORT_ANSWER": 12,
            "SENTENCE_COMPLETION": 12
          }
        }
      ],
      "min_distinct_competencies": 6,
      "min_distinct_families": 2,
      "max_multiple_choice_units": 6,
      "extractive_units": {
        "min": 0,
        "max": 4
      },
      "evidence_minimum": {
        "anchored_spans_per_answer": 1,
        "separated_spans_for_R09": 2,
        "not_given_scope": "all_paragraphs"
      }
    },
    "passage": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 76,
        "text": "The register lists site-2091174-00, site-2091174-01, site-2091174-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 77,
        "end": 172,
        "text": "737168: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 173,
        "end": 264,
        "text": "7970196: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 265,
        "end": 363,
        "text": "8637732: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 364,
        "end": 481,
        "text": "2875501 3803298 6136698 1223997 6568454 3477864 8309618 5421271 3521166 407465 3759172 3433465 2057505 328949 1364812"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-03."
      },
      {
        "id": "b2",
        "paragraph": "b",
        "start": 36,
        "end": 47,
        "text": "It is open."
      },
      {
        "id": "b3",
        "paragraph": "b",
        "start": 48,
        "end": 118,
        "text": "The cabinet and the ledger are locked, and the noticeboard is covered."
      },
      {
        "id": "b4",
        "paragraph": "b",
        "start": 119,
        "end": 215,
        "text": "1515900: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 216,
        "end": 301,
        "text": "9135288: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 302,
        "end": 398,
        "text": "9139341: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 399,
        "end": 446,
        "text": "3582096 1431594 4084525 9814601 4553680 8289524"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 36,
        "end": 135,
        "text": "1684606: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 136,
        "end": 227,
        "text": "59804: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 228,
        "end": 326,
        "text": "9014323: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 327,
        "end": 425,
        "text": "7590165: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 426,
        "end": 441,
        "text": "7458552 7863060"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 36,
        "end": 127,
        "text": "2877511: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 128,
        "end": 227,
        "text": "5638187: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 228,
        "end": 326,
        "text": "4926944: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 327,
        "end": 444,
        "text": "8820540 5214118 7749007 6570648 1398631 8150832 1443610 9099080 4653944 99189 8879581 3833929 9425853 4394406 6800373"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 36,
        "end": 129,
        "text": "6628351: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 130,
        "end": 223,
        "text": "3369549: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 224,
        "end": 322,
        "text": "2042370: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 323,
        "end": 413,
        "text": "7698059: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "e6",
        "paragraph": "e",
        "start": 414,
        "end": 429,
        "text": "9642127 7521527"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 36,
        "end": 127,
        "text": "5350099: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 128,
        "end": 226,
        "text": "5574053: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 227,
        "end": 326,
        "text": "1793761: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 327,
        "end": 445,
        "text": "9033623 3983970 9104006 2451269 3211721 9569410 4511983 6084657 4019185 592981 9842310 5150966 1733376 6744291 2011816"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 36,
        "end": 121,
        "text": "9001087: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 122,
        "end": 212,
        "text": "5410927: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 213,
        "end": 313,
        "text": "7250752: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 314,
        "end": 412,
        "text": "968062: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "start": 413,
        "end": 434,
        "text": "8165111 838588 937200"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 36,
        "end": 126,
        "text": "8607846: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 127,
        "end": 225,
        "text": "2999970: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 226,
        "end": 316,
        "text": "9631156: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 317,
        "end": 443,
        "text": "2181198 9716769 2346178 7935191 2122454 5804361 4732723 521025 5094031 8076901 5753385 4268708 1710619 5170186 6647832 4245842"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 36,
        "end": 136,
        "text": "4294199: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 137,
        "end": 233,
        "text": "9554008: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 234,
        "end": 333,
        "text": "5211494: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 334,
        "end": 468,
        "text": "5426174 379184 3214229 6232054 1386374 1079898 4185845 3240322 5199168 2969995 9562470 2374671 2297594 9487501 4150992 4793873 3992584"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "start": 36,
        "end": 129,
        "text": "1741336: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "start": 130,
        "end": 229,
        "text": "4281875: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "start": 230,
        "end": 330,
        "text": "8441156: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "start": 331,
        "end": 427,
        "text": "6869352: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "j6",
        "paragraph": "j",
        "start": 428,
        "end": 459,
        "text": "9624963 7423690 2756370 7882514"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "start": 36,
        "end": 135,
        "text": "8461227: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "start": 136,
        "end": 229,
        "text": "6090982: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "start": 230,
        "end": 320,
        "text": "9635889: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "start": 321,
        "end": 446,
        "text": "8525837 2174551 4338787 3826931 921355 7858551 8107112 6221757 3539275 2630569 349220 8484466 9052088 2411844 1856718 6972286"
      }
    ],
    "rejections": [
      {
        "id": "0c9743bc52bfd78653bab344c09fa1d7b54ba6d2fc202b8a9ba47f90ddf8c4ee",
        "rejection": {
          "stage": "answer_semantics",
          "code": "opportunity_answer_changed",
          "entity": "q-a-5",
          "path": [
            "questions",
            "q-a-5",
            "options"
          ],
          "observed": {
            "slot": "q-a-5",
            "opportunity_id": "o-05",
            "family": "MULTIPLE_CHOICE",
            "approved_opportunity": {
              "concept": "Fixture concept for o-05",
              "reasoning": "Fixture reading operation for o-05",
              "competency": "R01",
              "difficulty": "B1"
            },
            "prompt": "What site-2091174 detail appears at number 5?",
            "options": [
              {
                "id": "option-0c83743eed204ab4efd2c8b07a14b7a9",
                "text": "Detail 5 choice b"
              },
              {
                "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
                "text": "Detail 5 choice a with different wording again"
              },
              {
                "id": "option-93d2beddc87a26144396a69e894f9da3",
                "text": "Detail 5 choice c"
              },
              {
                "id": "option-b96d2265a96fd39dc1c4f5dad5f80c1e",
                "text": "Detail 5 choice d"
              }
            ],
            "keyed_option": {
              "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
              "text": "Detail 5 choice a with different wording again"
            },
            "keyed_answer": "option-62b9b398cc04c3774f927b9aef4a1cdf",
            "approved_answer": "Detail 5 choice a",
            "evidence_identifiers": [
              "e1",
              "g1"
            ],
            "authored_evidence": [
              {
                "id": "span-515c3bf9596e9b75186a62a92125721b",
                "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
                "paragraph_id": "para-46a2b5f7f016d965abbfe22feda3f08e",
                "paragraph_ref": "e",
                "sentence_ids": [
                  "e1"
                ],
                "start": 19,
                "end": 34,
                "offset_unit": "paragraph_character",
                "text": "site-2091174-04"
              },
              {
                "id": "span-b5f6d7e217a64c5d9a0bed76fb799366",
                "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
                "paragraph_id": "para-dbfdc06ed1503422ba15edbee3ae8794",
                "paragraph_ref": "g",
                "sentence_ids": [
                  "g1"
                ],
                "start": 0,
                "end": 34,
                "offset_unit": "paragraph_character",
                "text": "The register lists site-2091174-06"
              }
            ],
            "group_context": null,
            "response_context": {},
            "target_paragraph": null,
            "reason": "The key differs from the scripted fixture answer.",
            "semantic_verdict": "not_equivalent",
            "problem_field": "keyed_option",
            "reviewer_sentence_ids": [
              "e1",
              "g1"
            ]
          },
          "category": "educational",
          "severity": null,
          "expected": "Make the final item express the approved meaning with one grounded answer. Preserve the approved opportunity and the private key.",
          "original": null,
          "actual": {
            "slot": "q-a-5",
            "opportunity_id": "o-05",
            "family": "MULTIPLE_CHOICE",
            "approved_opportunity": {
              "concept": "Fixture concept for o-05",
              "reasoning": "Fixture reading operation for o-05",
              "competency": "R01",
              "difficulty": "B1"
            },
            "prompt": "What site-2091174 detail appears at number 5?",
            "options": [
              {
                "id": "option-0c83743eed204ab4efd2c8b07a14b7a9",
                "text": "Detail 5 choice b"
              },
              {
                "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
                "text": "Detail 5 choice a with different wording again"
              },
              {
                "id": "option-93d2beddc87a26144396a69e894f9da3",
                "text": "Detail 5 choice c"
              },
              {
                "id": "option-b96d2265a96fd39dc1c4f5dad5f80c1e",
                "text": "Detail 5 choice d"
              }
            ],
            "keyed_option": {
              "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
              "text": "Detail 5 choice a with different wording again"
            },
            "keyed_answer": "option-62b9b398cc04c3774f927b9aef4a1cdf",
            "approved_answer": "Detail 5 choice a",
            "evidence_identifiers": [
              "e1",
              "g1"
            ],
            "authored_evidence": [
              {
                "id": "span-515c3bf9596e9b75186a62a92125721b",
                "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
                "paragraph_id": "para-46a2b5f7f016d965abbfe22feda3f08e",
                "paragraph_ref": "e",
                "sentence_ids": [
                  "e1"
                ],
                "start": 19,
                "end": 34,
                "offset_unit": "paragraph_character",
                "text": "site-2091174-04"
              },
              {
                "id": "span-b5f6d7e217a64c5d9a0bed76fb799366",
                "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
                "paragraph_id": "para-dbfdc06ed1503422ba15edbee3ae8794",
                "paragraph_ref": "g",
                "sentence_ids": [
                  "g1"
                ],
                "start": 0,
                "end": 34,
                "offset_unit": "paragraph_character",
                "text": "The register lists site-2091174-06"
              }
            ],
            "group_context": null,
            "response_context": {},
            "target_paragraph": null,
            "reason": "The key differs from the scripted fixture answer.",
            "semantic_verdict": "not_equivalent",
            "problem_field": "keyed_option",
            "reviewer_sentence_ids": [
              "e1",
              "g1"
            ]
          },
          "rejection_code": "opportunity_answer_changed",
          "competency": null,
          "required_correction": "Make the final item express the approved meaning with one grounded answer. Preserve the approved opportunity and the private key.",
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
        "content": {
          "slot": "q-a-5",
          "opportunity_id": "o-05",
          "family": "MULTIPLE_CHOICE",
          "approved_opportunity": {
            "concept": "Fixture concept for o-05",
            "reasoning": "Fixture reading operation for o-05",
            "competency": "R01",
            "difficulty": "B1"
          },
          "prompt": "What site-2091174 detail appears at number 5?",
          "options": [
            {
              "id": "option-0c83743eed204ab4efd2c8b07a14b7a9",
              "text": "Detail 5 choice b"
            },
            {
              "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
              "text": "Detail 5 choice a with different wording again"
            },
            {
              "id": "option-93d2beddc87a26144396a69e894f9da3",
              "text": "Detail 5 choice c"
            },
            {
              "id": "option-b96d2265a96fd39dc1c4f5dad5f80c1e",
              "text": "Detail 5 choice d"
            }
          ],
          "keyed_option": {
            "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
            "text": "Detail 5 choice a with different wording again"
          },
          "keyed_answer": "option-62b9b398cc04c3774f927b9aef4a1cdf",
          "approved_answer": "Detail 5 choice a",
          "evidence_identifiers": [
            "e1",
            "g1"
          ],
          "authored_evidence": [
            {
              "id": "span-515c3bf9596e9b75186a62a92125721b",
              "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
              "paragraph_id": "para-46a2b5f7f016d965abbfe22feda3f08e",
              "paragraph_ref": "e",
              "sentence_ids": [
                "e1"
              ],
              "start": 19,
              "end": 34,
              "offset_unit": "paragraph_character",
              "text": "site-2091174-04"
            },
            {
              "id": "span-b5f6d7e217a64c5d9a0bed76fb799366",
              "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
              "paragraph_id": "para-dbfdc06ed1503422ba15edbee3ae8794",
              "paragraph_ref": "g",
              "sentence_ids": [
                "g1"
              ],
              "start": 0,
              "end": 34,
              "offset_unit": "paragraph_character",
              "text": "The register lists site-2091174-06"
            }
          ],
          "group_context": null,
          "response_context": {},
          "target_paragraph": null
        },
        "evidence_sentence_ids": [
          "e1",
          "g1"
        ],
        "required_evidence_sentence_ids": []
      }
    ],
    "_http_reserve": 1
  }
}
```

### 2026-12-31 04:29:25 +0330 · rejection_adjudication · decoded-response

[Event 85](events/000085-20261231-042925+0330-rejection_adjudication-decoded-response.json)

```
{
  "verdicts": [
    {
      "id": "0c9743bc52bfd78653bab344c09fa1d7b54ba6d2fc202b8a9ba47f90ddf8c4ee",
      "verdict": "ambiguous",
      "evidence": [],
      "explanation": "No adjudication is recorded for this fixture rejection."
    }
  ]
}
```

### 2026-12-31 04:29:25 +0330 · rejection_adjudication · validated-response

[Event 86](events/000086-20261231-042925+0330-rejection_adjudication-validated-response.json)

```
{
  "verdicts": [
    {
      "id": "0c9743bc52bfd78653bab344c09fa1d7b54ba6d2fc202b8a9ba47f90ddf8c4ee",
      "verdict": "ambiguous",
      "explanation": "No adjudication is recorded for this fixture rejection.",
      "evidence": [],
      "judgment_relation": null,
      "judgment_scope_matches": false,
      "searched_full_passage": false
    }
  ]
}
```

### 2026-12-31 04:29:25 +0330 · rejection_adjudication · adjudication-verdict

[Event 88](events/000088-20261231-042925+0330-rejection_adjudication-adjudication-verdict.json)

```
{
  "request": {
    "id": "0c9743bc52bfd78653bab344c09fa1d7b54ba6d2fc202b8a9ba47f90ddf8c4ee",
    "rejection": {
      "stage": "answer_semantics",
      "code": "opportunity_answer_changed",
      "entity": "q-a-5",
      "path": [
        "questions",
        "q-a-5",
        "options"
      ],
      "observed": {
        "slot": "q-a-5",
        "opportunity_id": "o-05",
        "family": "MULTIPLE_CHOICE",
        "approved_opportunity": {
          "concept": "Fixture concept for o-05",
          "reasoning": "Fixture reading operation for o-05",
          "competency": "R01",
          "difficulty": "B1"
        },
        "prompt": "What site-2091174 detail appears at number 5?",
        "options": [
          {
            "id": "option-0c83743eed204ab4efd2c8b07a14b7a9",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
            "text": "Detail 5 choice a with different wording again"
          },
          {
            "id": "option-93d2beddc87a26144396a69e894f9da3",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-b96d2265a96fd39dc1c4f5dad5f80c1e",
            "text": "Detail 5 choice d"
          }
        ],
        "keyed_option": {
          "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
          "text": "Detail 5 choice a with different wording again"
        },
        "keyed_answer": "option-62b9b398cc04c3774f927b9aef4a1cdf",
        "approved_answer": "Detail 5 choice a",
        "evidence_identifiers": [
          "e1",
          "g1"
        ],
        "authored_evidence": [
          {
            "id": "span-515c3bf9596e9b75186a62a92125721b",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-46a2b5f7f016d965abbfe22feda3f08e",
            "paragraph_ref": "e",
            "sentence_ids": [
              "e1"
            ],
            "start": 19,
            "end": 34,
            "offset_unit": "paragraph_character",
            "text": "site-2091174-04"
          },
          {
            "id": "span-b5f6d7e217a64c5d9a0bed76fb799366",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-dbfdc06ed1503422ba15edbee3ae8794",
            "paragraph_ref": "g",
            "sentence_ids": [
              "g1"
            ],
            "start": 0,
            "end": 34,
            "offset_unit": "paragraph_character",
            "text": "The register lists site-2091174-06"
          }
        ],
        "group_context": null,
        "response_context": {},
        "target_paragraph": null,
        "reason": "The key differs from the scripted fixture answer.",
        "semantic_verdict": "not_equivalent",
        "problem_field": "keyed_option",
        "reviewer_sentence_ids": [
          "e1",
          "g1"
        ]
      },
      "category": "educational",
      "severity": null,
      "expected": "Make the final item express the approved meaning with one grounded answer. Preserve the approved opportunity and the private key.",
      "original": null,
      "actual": {
        "slot": "q-a-5",
        "opportunity_id": "o-05",
        "family": "MULTIPLE_CHOICE",
        "approved_opportunity": {
          "concept": "Fixture concept for o-05",
          "reasoning": "Fixture reading operation for o-05",
          "competency": "R01",
          "difficulty": "B1"
        },
        "prompt": "What site-2091174 detail appears at number 5?",
        "options": [
          {
            "id": "option-0c83743eed204ab4efd2c8b07a14b7a9",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
            "text": "Detail 5 choice a with different wording again"
          },
          {
            "id": "option-93d2beddc87a26144396a69e894f9da3",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-b96d2265a96fd39dc1c4f5dad5f80c1e",
            "text": "Detail 5 choice d"
          }
        ],
        "keyed_option": {
          "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
          "text": "Detail 5 choice a with different wording again"
        },
        "keyed_answer": "option-62b9b398cc04c3774f927b9aef4a1cdf",
        "approved_answer": "Detail 5 choice a",
        "evidence_identifiers": [
          "e1",
          "g1"
        ],
        "authored_evidence": [
          {
            "id": "span-515c3bf9596e9b75186a62a92125721b",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-46a2b5f7f016d965abbfe22feda3f08e",
            "paragraph_ref": "e",
            "sentence_ids": [
              "e1"
            ],
            "start": 19,
            "end": 34,
            "offset_unit": "paragraph_character",
            "text": "site-2091174-04"
          },
          {
            "id": "span-b5f6d7e217a64c5d9a0bed76fb799366",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-dbfdc06ed1503422ba15edbee3ae8794",
            "paragraph_ref": "g",
            "sentence_ids": [
              "g1"
            ],
            "start": 0,
            "end": 34,
            "offset_unit": "paragraph_character",
            "text": "The register lists site-2091174-06"
          }
        ],
        "group_context": null,
        "response_context": {},
        "target_paragraph": null,
        "reason": "The key differs from the scripted fixture answer.",
        "semantic_verdict": "not_equivalent",
        "problem_field": "keyed_option",
        "reviewer_sentence_ids": [
          "e1",
          "g1"
        ]
      },
      "rejection_code": "opportunity_answer_changed",
      "competency": null,
      "required_correction": "Make the final item express the approved meaning with one grounded answer. Preserve the approved opportunity and the private key.",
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
    "content": {
      "slot": "q-a-5",
      "opportunity_id": "o-05",
      "family": "MULTIPLE_CHOICE",
      "approved_opportunity": {
        "concept": "Fixture concept for o-05",
        "reasoning": "Fixture reading operation for o-05",
        "competency": "R01",
        "difficulty": "B1"
      },
      "prompt": "What site-2091174 detail appears at number 5?",
      "options": [
        {
          "id": "option-0c83743eed204ab4efd2c8b07a14b7a9",
          "text": "Detail 5 choice b"
        },
        {
          "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
          "text": "Detail 5 choice a with different wording again"
        },
        {
          "id": "option-93d2beddc87a26144396a69e894f9da3",
          "text": "Detail 5 choice c"
        },
        {
          "id": "option-b96d2265a96fd39dc1c4f5dad5f80c1e",
          "text": "Detail 5 choice d"
        }
      ],
      "keyed_option": {
        "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
        "text": "Detail 5 choice a with different wording again"
      },
      "keyed_answer": "option-62b9b398cc04c3774f927b9aef4a1cdf",
      "approved_answer": "Detail 5 choice a",
      "evidence_identifiers": [
        "e1",
        "g1"
      ],
      "authored_evidence": [
        {
          "id": "span-515c3bf9596e9b75186a62a92125721b",
          "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
          "paragraph_id": "para-46a2b5f7f016d965abbfe22feda3f08e",
          "paragraph_ref": "e",
          "sentence_ids": [
            "e1"
          ],
          "start": 19,
          "end": 34,
          "offset_unit": "paragraph_character",
          "text": "site-2091174-04"
        },
        {
          "id": "span-b5f6d7e217a64c5d9a0bed76fb799366",
          "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
          "paragraph_id": "para-dbfdc06ed1503422ba15edbee3ae8794",
          "paragraph_ref": "g",
          "sentence_ids": [
            "g1"
          ],
          "start": 0,
          "end": 34,
          "offset_unit": "paragraph_character",
          "text": "The register lists site-2091174-06"
        }
      ],
      "group_context": null,
      "response_context": {},
      "target_paragraph": null
    },
    "evidence_sentence_ids": [
      "e1",
      "g1"
    ],
    "required_evidence_sentence_ids": []
  },
  "passage_version": "fb44b6333baf3df6a5baa933b71f0cbfea589139bfb7eabe8f367044797aa6ec",
  "classification": "semantically_adjudicable",
  "status": "ambiguous",
  "forced_approval": false,
  "final_outcome": "pending",
  "last_candidate_id": "b9f56c2d-6664-44eb-ab8f-53d7b21ff7b9",
  "provider": "injected",
  "model": "synthetic-v1",
  "response": {
    "id": "0c9743bc52bfd78653bab344c09fa1d7b54ba6d2fc202b8a9ba47f90ddf8c4ee",
    "verdict": "ambiguous",
    "explanation": "No adjudication is recorded for this fixture rejection.",
    "evidence": [],
    "judgment_relation": null,
    "judgment_scope_matches": false,
    "searched_full_passage": false
  }
}
```

### 2026-12-31 04:29:26 +0330 · answer_semantics · operation-started

[Event 108](events/000108-20261231-042926+0330-answer_semantics-operation-started.json)

```
{
  "module_id": "2872438f-9f6d-4401-9a23-1474582fe335",
  "operation": "review",
  "request": {
    "segment": "answer_semantics",
    "passage_version": "fb44b6333baf3df6a5baa933b71f0cbfea589139bfb7eabe8f367044797aa6ec",
    "title": "site-2091174",
    "passage": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 76,
        "text": "The register lists site-2091174-00, site-2091174-01, site-2091174-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 77,
        "end": 172,
        "text": "737168: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 173,
        "end": 264,
        "text": "7970196: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 265,
        "end": 363,
        "text": "8637732: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 364,
        "end": 481,
        "text": "2875501 3803298 6136698 1223997 6568454 3477864 8309618 5421271 3521166 407465 3759172 3433465 2057505 328949 1364812"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-03."
      },
      {
        "id": "b2",
        "paragraph": "b",
        "start": 36,
        "end": 47,
        "text": "It is open."
      },
      {
        "id": "b3",
        "paragraph": "b",
        "start": 48,
        "end": 118,
        "text": "The cabinet and the ledger are locked, and the noticeboard is covered."
      },
      {
        "id": "b4",
        "paragraph": "b",
        "start": 119,
        "end": 215,
        "text": "1515900: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 216,
        "end": 301,
        "text": "9135288: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 302,
        "end": 398,
        "text": "9139341: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 399,
        "end": 446,
        "text": "3582096 1431594 4084525 9814601 4553680 8289524"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 36,
        "end": 135,
        "text": "1684606: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 136,
        "end": 227,
        "text": "59804: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 228,
        "end": 326,
        "text": "9014323: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 327,
        "end": 425,
        "text": "7590165: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 426,
        "end": 441,
        "text": "7458552 7863060"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 36,
        "end": 127,
        "text": "2877511: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 128,
        "end": 227,
        "text": "5638187: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 228,
        "end": 326,
        "text": "4926944: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 327,
        "end": 444,
        "text": "8820540 5214118 7749007 6570648 1398631 8150832 1443610 9099080 4653944 99189 8879581 3833929 9425853 4394406 6800373"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 36,
        "end": 129,
        "text": "6628351: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 130,
        "end": 223,
        "text": "3369549: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 224,
        "end": 322,
        "text": "2042370: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 323,
        "end": 413,
        "text": "7698059: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "e6",
        "paragraph": "e",
        "start": 414,
        "end": 429,
        "text": "9642127 7521527"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 36,
        "end": 127,
        "text": "5350099: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 128,
        "end": 226,
        "text": "5574053: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 227,
        "end": 326,
        "text": "1793761: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 327,
        "end": 445,
        "text": "9033623 3983970 9104006 2451269 3211721 9569410 4511983 6084657 4019185 592981 9842310 5150966 1733376 6744291 2011816"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 36,
        "end": 121,
        "text": "9001087: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 122,
        "end": 212,
        "text": "5410927: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 213,
        "end": 313,
        "text": "7250752: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 314,
        "end": 412,
        "text": "968062: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "start": 413,
        "end": 434,
        "text": "8165111 838588 937200"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 36,
        "end": 126,
        "text": "8607846: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 127,
        "end": 225,
        "text": "2999970: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 226,
        "end": 316,
        "text": "9631156: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 317,
        "end": 443,
        "text": "2181198 9716769 2346178 7935191 2122454 5804361 4732723 521025 5094031 8076901 5753385 4268708 1710619 5170186 6647832 4245842"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 36,
        "end": 136,
        "text": "4294199: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 137,
        "end": 233,
        "text": "9554008: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 234,
        "end": 333,
        "text": "5211494: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 334,
        "end": 468,
        "text": "5426174 379184 3214229 6232054 1386374 1079898 4185845 3240322 5199168 2969995 9562470 2374671 2297594 9487501 4150992 4793873 3992584"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "start": 36,
        "end": 129,
        "text": "1741336: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "start": 130,
        "end": 229,
        "text": "4281875: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "start": 230,
        "end": 330,
        "text": "8441156: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "start": 331,
        "end": 427,
        "text": "6869352: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "j6",
        "paragraph": "j",
        "start": 428,
        "end": 459,
        "text": "9624963 7423690 2756370 7882514"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "start": 36,
        "end": 135,
        "text": "8461227: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "start": 136,
        "end": 229,
        "text": "6090982: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "start": 230,
        "end": 320,
        "text": "9635889: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "start": 321,
        "end": 446,
        "text": "8525837 2174551 4338787 3826931 921355 7858551 8107112 6221757 3539275 2630569 349220 8484466 9052088 2411844 1856718 6972286"
      }
    ],
    "requested_slots": [
      "q-a-5"
    ],
    "comparisons": [
      {
        "slot": "q-a-5",
        "opportunity_id": "o-05",
        "family": "MULTIPLE_CHOICE",
        "approved_opportunity": {
          "concept": "Fixture concept for o-05",
          "reasoning": "Fixture reading operation for o-05",
          "competency": "R01",
          "difficulty": "B1"
        },
        "prompt": "What site-2091174 detail appears at number 5?",
        "options": [
          {
            "id": "option-0c83743eed204ab4efd2c8b07a14b7a9",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
            "text": "Detail 5 choice a"
          },
          {
            "id": "option-93d2beddc87a26144396a69e894f9da3",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-b96d2265a96fd39dc1c4f5dad5f80c1e",
            "text": "Detail 5 choice d"
          }
        ],
        "keyed_option": {
          "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
          "text": "Detail 5 choice a"
        },
        "keyed_answer": "option-62b9b398cc04c3774f927b9aef4a1cdf",
        "approved_answer": "Detail 5 choice a",
        "evidence_identifiers": [
          "e1",
          "g1"
        ],
        "authored_evidence": [
          {
            "id": "span-515c3bf9596e9b75186a62a92125721b",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-46a2b5f7f016d965abbfe22feda3f08e",
            "paragraph_ref": "e",
            "sentence_ids": [
              "e1"
            ],
            "start": 19,
            "end": 34,
            "offset_unit": "paragraph_character",
            "text": "site-2091174-04"
          },
          {
            "id": "span-b5f6d7e217a64c5d9a0bed76fb799366",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-dbfdc06ed1503422ba15edbee3ae8794",
            "paragraph_ref": "g",
            "sentence_ids": [
              "g1"
            ],
            "start": 0,
            "end": 34,
            "offset_unit": "paragraph_character",
            "text": "The register lists site-2091174-06"
          }
        ],
        "group_context": null,
        "response_context": {},
        "target_paragraph": null
      }
    ],
    "_http_reserve": 1
  }
}
```

### 2026-12-31 04:29:26 +0330 · answer_semantics · decoded-response

[Event 109](events/000109-20261231-042926+0330-answer_semantics-decoded-response.json)

```
{
  "verdicts": [
    {
      "slot": "q-a-5",
      "verdict": "equivalent",
      "problem_field": null,
      "grounded": true,
      "question_compatible": true,
      "unique": true,
      "evidence_sentence_ids": [
        "e1",
        "g1"
      ],
      "explanation": "The key matches the scripted fixture answer."
    }
  ]
}
```

### 2026-12-31 04:29:26 +0330 · answer_semantics · validated-response

[Event 110](events/000110-20261231-042926+0330-answer_semantics-validated-response.json)

```
{
  "verdicts": [
    {
      "slot": "q-a-5",
      "verdict": "equivalent",
      "problem_field": null,
      "grounded": true,
      "question_compatible": true,
      "unique": true,
      "evidence_sentence_ids": [
        "e1",
        "g1"
      ],
      "explanation": "The key matches the scripted fixture answer."
    }
  ]
}
```

### 2026-12-31 04:29:26 +0330 · review · operation-started

[Event 113](events/000113-20261231-042926+0330-review-operation-started.json)

```
{
  "module_id": "2872438f-9f6d-4401-9a23-1474582fe335",
  "operation": "review",
  "request": {
    "public": {
      "passages": [
        {
          "id": "passage-4f69a6dfb675befbe967ce402ae056cd",
          "slot": "passage-a",
          "band": "B2",
          "genre": "opinion_article",
          "topic": "technology in daily life",
          "purpose": "information_and_argument",
          "title": "site-2091174",
          "paragraphs": [
            {
              "id": "para-cf85153453820428b063a78b4f358a62",
              "ref": "a",
              "text": "The register lists site-2091174-00, site-2091174-01, site-2091174-alternate. 737168: One director worried that changing the entrance would make the building harder to find. 7970196: Older visitors wanted a bench beside the water so they could rest during the walk. 8637732: The new assistant was patient with callers and always let them explain what had happened. 2875501 3803298 6136698 1223997 6568454 3477864 8309618 5421271 3521166 407465 3759172 3433465 2057505 328949 1364812"
            },
            {
              "id": "para-b45e9e6fcd7ee1ff954846e66508d4be",
              "ref": "b",
              "text": "The register lists site-2091174-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 1515900: One director worried that changing the entrance would make the building harder to find. 9135288: When the rain stopped, the younger volunteers carried every box back inside. 9139341: One director worried that changing the entrance would make the building harder to find. 3582096 1431594 4084525 9814601 4553680 8289524"
            },
            {
              "id": "para-c2dc0f544f52233064d718de481d7a18",
              "ref": "c",
              "text": "The register lists site-2091174-02. 1684606: The manager cancelled the appointment and put the newspapers back on their original shelf. 59804: A month earlier, these changes would have seemed impossible to everyone in the room. 9014323: The new assistant was patient with callers and always let them explain what had happened. 7590165: The new assistant was patient with callers and always let them explain what had happened. 7458552 7863060"
            },
            {
              "id": "para-c61b5b81087b8f577f7d4efdb8808774",
              "ref": "d",
              "text": "The register lists site-2091174-03. 2877511: Older visitors wanted a bench beside the water so they could rest during the walk. 5638187: At first, the application arrived in a sealed envelope that someone left by the main door. 4926944: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 8820540 5214118 7749007 6570648 1398631 8150832 1443610 9099080 4653944 99189 8879581 3833929 9425853 4394406 6800373"
            },
            {
              "id": "para-46a2b5f7f016d965abbfe22feda3f08e",
              "ref": "e",
              "text": "The register lists site-2091174-04. 6628351: A month earlier, these changes would have seemed impossible to everyone in the room. 3369549: A month earlier, these changes would have seemed impossible to everyone in the room. 2042370: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 7698059: People agreed to keep detailed records and come back before the end of the month. 9642127 7521527"
            },
            {
              "id": "para-9c89db638064d8d3b1584204f8145cd6",
              "ref": "f",
              "text": "The register lists site-2091174-05. 5350099: Older visitors wanted a bench beside the water so they could rest during the walk. 5574053: The new assistant was patient with callers and always let them explain what had happened. 1793761: The night staff disagreed with the decision and asked the director to leave the gate open. 9033623 3983970 9104006 2451269 3211721 9569410 4511983 6084657 4019185 592981 9842310 5150966 1733376 6744291 2011816"
            },
            {
              "id": "para-dbfdc06ed1503422ba15edbee3ae8794",
              "ref": "g",
              "text": "The register lists site-2091174-06. 9001087: When the rain stopped, the younger volunteers carried every box back inside. 5410927: People agreed to keep detailed records and come back before the end of the month. 7250752: Several neighbours hoped to share the equipment, although the old timetable made that hard. 968062: At first, the application arrived in a sealed envelope that someone left by the main door. 8165111 838588 937200"
            },
            {
              "id": "para-ff731a503153079c607ff0fd291c46fe",
              "ref": "h",
              "text": "The register lists site-2091174-07. 8607846: During the second visit, each child received a card with a picture of the garden. 2999970: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 9631156: During the second visit, each child received a card with a picture of the garden. 2181198 9716769 2346178 7935191 2122454 5804361 4732723 521025 5094031 8076901 5753385 4268708 1710619 5170186 6647832 4245842"
            },
            {
              "id": "para-e0272fbb97adde517cd6c0226af8cf15",
              "ref": "i",
              "text": "The register lists site-2091174-08. 4294199: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9554008: One director worried that changing the entrance would make the building harder to find. 5211494: The night staff disagreed with the decision and asked the director to leave the gate open. 5426174 379184 3214229 6232054 1386374 1079898 4185845 3240322 5199168 2969995 9562470 2374671 2297594 9487501 4150992 4793873 3992584"
            },
            {
              "id": "para-936a6e1136ce15f058b0c11eef256681",
              "ref": "j",
              "text": "The register lists site-2091174-09. 1741336: After lunch, visitors could examine the notes next to the window near the staircase. 4281875: Before the holidays, the committee asked residents to write one observation on a postcard. 8441156: Several neighbours hoped to share the equipment, although the old timetable made that hard. 6869352: One director worried that changing the entrance would make the building harder to find. 9624963 7423690 2756370 7882514"
            },
            {
              "id": "para-c2978ae1a4b07a8e5b505577c0433498",
              "ref": "k",
              "text": "The register lists site-2091174-10. 8461227: At first, the application arrived in a sealed envelope that someone left by the main door. 6090982: A month earlier, these changes would have seemed impossible to everyone in the room. 9635889: During the second visit, each child received a card with a picture of the garden. 8525837 2174551 4338787 3826931 921355 7858551 8107112 6221757 3539275 2630569 349220 8484466 9052088 2411844 1856718 6972286"
            }
          ],
          "groups": [
            {
              "ref": "g-a",
              "reuse": false,
              "options": [
                {
                  "ref": "b",
                  "text": "Endings option b"
                },
                {
                  "ref": "d",
                  "text": "Endings option d"
                },
                {
                  "ref": "a",
                  "text": "Endings option a"
                },
                {
                  "ref": "c",
                  "text": "Endings option c"
                }
              ],
              "instructions": "Complete the task.",
              "headers": "[redacted]"
            }
          ],
          "sentences": [
            {
              "ref": "a",
              "text": "[a1] The register lists site-2091174-00, site-2091174-01, site-2091174-alternate. [a2] 737168: One director worried that changing the entrance would make the building harder to find. [a3] 7970196: Older visitors wanted a bench beside the water so they could rest during the walk. [a4] 8637732: The new assistant was patient with callers and always let them explain what had happened. [a5] 2875501 3803298 6136698 1223997 6568454 3477864 8309618 5421271 3521166 407465 3759172 3433465 2057505 328949 1364812"
            },
            {
              "ref": "b",
              "text": "[b1] The register lists site-2091174-03. [b2] It is open. [b3] The cabinet and the ledger are locked, and the noticeboard is covered. [b4] 1515900: One director worried that changing the entrance would make the building harder to find. [b5] 9135288: When the rain stopped, the younger volunteers carried every box back inside. [b6] 9139341: One director worried that changing the entrance would make the building harder to find. [b7] 3582096 1431594 4084525 9814601 4553680 8289524"
            },
            {
              "ref": "c",
              "text": "[c1] The register lists site-2091174-02. [c2] 1684606: The manager cancelled the appointment and put the newspapers back on their original shelf. [c3] 59804: A month earlier, these changes would have seemed impossible to everyone in the room. [c4] 9014323: The new assistant was patient with callers and always let them explain what had happened. [c5] 7590165: The new assistant was patient with callers and always let them explain what had happened. [c6] 7458552 7863060"
            },
            {
              "ref": "d",
              "text": "[d1] The register lists site-2091174-03. [d2] 2877511: Older visitors wanted a bench beside the water so they could rest during the walk. [d3] 5638187: At first, the application arrived in a sealed envelope that someone left by the main door. [d4] 4926944: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. [d5] 8820540 5214118 7749007 6570648 1398631 8150832 1443610 9099080 4653944 99189 8879581 3833929 9425853 4394406 6800373"
            },
            {
              "ref": "e",
              "text": "[e1] The register lists site-2091174-04. [e2] 6628351: A month earlier, these changes would have seemed impossible to everyone in the room. [e3] 3369549: A month earlier, these changes would have seemed impossible to everyone in the room. [e4] 2042370: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. [e5] 7698059: People agreed to keep detailed records and come back before the end of the month. [e6] 9642127 7521527"
            },
            {
              "ref": "f",
              "text": "[f1] The register lists site-2091174-05. [f2] 5350099: Older visitors wanted a bench beside the water so they could rest during the walk. [f3] 5574053: The new assistant was patient with callers and always let them explain what had happened. [f4] 1793761: The night staff disagreed with the decision and asked the director to leave the gate open. [f5] 9033623 3983970 9104006 2451269 3211721 9569410 4511983 6084657 4019185 592981 9842310 5150966 1733376 6744291 2011816"
            },
            {
              "ref": "g",
              "text": "[g1] The register lists site-2091174-06. [g2] 9001087: When the rain stopped, the younger volunteers carried every box back inside. [g3] 5410927: People agreed to keep detailed records and come back before the end of the month. [g4] 7250752: Several neighbours hoped to share the equipment, although the old timetable made that hard. [g5] 968062: At first, the application arrived in a sealed envelope that someone left by the main door. [g6] 8165111 838588 937200"
            },
            {
              "ref": "h",
              "text": "[h1] The register lists site-2091174-07. [h2] 8607846: During the second visit, each child received a card with a picture of the garden. [h3] 2999970: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. [h4] 9631156: During the second visit, each child received a card with a picture of the garden. [h5] 2181198 9716769 2346178 7935191 2122454 5804361 4732723 521025 5094031 8076901 5753385 4268708 1710619 5170186 6647832 4245842"
            },
            {
              "ref": "i",
              "text": "[i1] The register lists site-2091174-08. [i2] 4294199: Several neighbours hoped to share the equipment, although the old timetable made that hard. [i3] 9554008: One director worried that changing the entrance would make the building harder to find. [i4] 5211494: The night staff disagreed with the decision and asked the director to leave the gate open. [i5] 5426174 379184 3214229 6232054 1386374 1079898 4185845 3240322 5199168 2969995 9562470 2374671 2297594 9487501 4150992 4793873 3992584"
            },
            {
              "ref": "j",
              "text": "[j1] The register lists site-2091174-09. [j2] 1741336: After lunch, visitors could examine the notes next to the window near the staircase. [j3] 4281875: Before the holidays, the committee asked residents to write one observation on a postcard. [j4] 8441156: Several neighbours hoped to share the equipment, although the old timetable made that hard. [j5] 6869352: One director worried that changing the entrance would make the building harder to find. [j6] 9624963 7423690 2756370 7882514"
            },
            {
              "ref": "k",
              "text": "[k1] The register lists site-2091174-10. [k2] 8461227: At first, the application arrived in a sealed envelope that someone left by the main door. [k3] 6090982: A month earlier, these changes would have seemed impossible to everyone in the room. [k4] 9635889: During the second visit, each child received a card with a picture of the garden. [k5] 8525837 2174551 4338787 3826931 921355 7858551 8107112 6221757 3539275 2630569 349220 8484466 9052088 2411844 1856718 6972286"
            }
          ],
          "sentence_ids": [
            "a1",
            "a2",
            "a3",
            "a4",
            "a5",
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
            "i1",
            "i2",
            "i3",
            "i4",
            "i5",
            "j1",
            "j2",
            "j3",
            "j4",
            "j5",
            "j6",
            "k1",
            "k2",
            "k3",
            "k4",
            "k5"
          ],
          "passage_version": "fb44b6333baf3df6a5baa933b71f0cbfea589139bfb7eabe8f367044797aa6ec"
        }
      ],
      "questions": [
        {
          "id": "unit-567c378e163a757f6e76096d73bcc3a9",
          "slot": "q-a-1",
          "family": "SHORT_ANSWER",
          "prompt": "What site-2091174 detail appears at number 1?",
          "competency": "R02",
          "passage": "passage-a",
          "difficulty": "A2",
          "max_words": 12,
          "reading_scope": {
            "mode": "explicit_detail",
            "paragraph_refs": []
          }
        },
        {
          "id": "unit-37be2745d31757c5ac94492c617b44d5",
          "slot": "q-a-2",
          "family": "SHORT_ANSWER",
          "prompt": "What site-2091174 detail appears at number 2?",
          "competency": "R02",
          "passage": "passage-a",
          "difficulty": "B2",
          "max_words": 12,
          "reading_scope": {
            "mode": "explicit_detail",
            "paragraph_refs": []
          }
        },
        {
          "id": "unit-48496e79d67092f8f9641e72586c5b5e",
          "slot": "q-a-3",
          "family": "VOCABULARY_IN_CONTEXT",
          "prompt": "What site-2091174 detail appears at number 3?",
          "competency": "R03",
          "passage": "passage-a",
          "difficulty": "A2",
          "options": [
            {
              "ref": "b",
              "text": "Detail 3 choice b"
            },
            {
              "ref": "a",
              "text": "Detail 3 choice a"
            },
            {
              "ref": "d",
              "text": "Detail 3 choice d"
            },
            {
              "ref": "c",
              "text": "Detail 3 choice c"
            }
          ],
          "reading_scope": {
            "mode": "contextual",
            "paragraph_refs": []
          }
        },
        {
          "id": "unit-76f615ee71fc64f9bb0ee9f93dc35822",
          "slot": "q-a-4",
          "family": "REFERENCE_IDENTIFICATION",
          "prompt": "In paragraph B, what does “It” refer to?",
          "competency": "R06",
          "passage": "passage-a",
          "difficulty": "A2",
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
          "expression": {
            "paragraph": "b",
            "text": "It",
            "highlighted_paragraph": "The register lists site-2091174-03. <u>It</u> is open. The cabinet and the ledger are locked, and the noticeboard is covered. 1515900: One director worried that changing the entrance would make the building harder to find. 9135288: When the rain stopped, the younger volunteers carried every box back inside. 9139341: One director worried that changing the entrance would make the building harder to find. 3582096 1431594 4084525 9814601 4553680 8289524"
          },
          "reading_scope": {
            "mode": "target_and_antecedent",
            "paragraph_refs": []
          }
        },
        {
          "id": "unit-d83f6ee974652c515661b0d63bf1e424",
          "slot": "q-a-5",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-2091174 detail appears at number 5?",
          "competency": "R01",
          "passage": "passage-a",
          "difficulty": "B1",
          "options": [
            {
              "ref": "b",
              "text": "Detail 5 choice b"
            },
            {
              "ref": "a",
              "text": "Detail 5 choice a"
            },
            {
              "ref": "c",
              "text": "Detail 5 choice c"
            },
            {
              "ref": "d",
              "text": "Detail 5 choice d"
            }
          ],
          "reading_scope": {
            "mode": "whole_passage",
            "paragraph_refs": [
              "a",
              "b",
              "c",
              "d",
              "e",
              "f",
              "g",
              "h",
              "i",
              "j",
              "k"
            ]
          }
        },
        {
          "id": "unit-f318c09c90b163dae38e046f9b7710fd",
          "slot": "q-a-6",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-2091174 detail appears at number 6?",
          "competency": "R04",
          "passage": "passage-a",
          "difficulty": "B1",
          "group": "g-a",
          "reading_scope": {
            "mode": "contextual",
            "paragraph_refs": []
          }
        },
        {
          "id": "unit-c709c4fe76ba3cbac32b8be245b6ac7c",
          "slot": "q-a-7",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-2091174 detail appears at number 7?",
          "competency": "R08",
          "passage": "passage-a",
          "difficulty": "B2",
          "group": "g-a",
          "reading_scope": {
            "mode": "contextual",
            "paragraph_refs": []
          }
        },
        {
          "id": "unit-f1df688219774055e5fdb33cba2ce898",
          "slot": "q-a-8",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-2091174 detail appears at number 8?",
          "competency": "R05",
          "passage": "passage-a",
          "difficulty": "C2",
          "group": "g-a",
          "reading_scope": {
            "mode": "contextual",
            "paragraph_refs": []
          }
        },
        {
          "id": "unit-fb96680b5d9d0f659ff12c9138b938d6",
          "slot": "q-a-9",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-2091174 detail appears at number 9?",
          "competency": "R07",
          "passage": "passage-a",
          "difficulty": "C1",
          "options": [
            {
              "ref": "d",
              "text": "Detail 9 choice d"
            },
            {
              "ref": "c",
              "text": "Detail 9 choice c"
            },
            {
              "ref": "b",
              "text": "Detail 9 choice b"
            },
            {
              "ref": "a",
              "text": "Detail 9 choice a"
            }
          ],
          "reading_scope": {
            "mode": "whole_passage",
            "paragraph_refs": [
              "a",
              "b",
              "c",
              "d",
              "e",
              "f",
              "g",
              "h",
              "i",
              "j",
              "k"
            ]
          }
        },
        {
          "id": "unit-6e6b065da0b799afaa7c9ba8af10f7db",
          "slot": "q-a-10",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-2091174 detail appears at number 10?",
          "competency": "R09",
          "passage": "passage-a",
          "difficulty": "C2",
          "options": [
            {
              "ref": "a",
              "text": "Detail 10 choice a"
            },
            {
              "ref": "b",
              "text": "Detail 10 choice b"
            },
            {
              "ref": "c",
              "text": "Detail 10 choice c"
            },
            {
              "ref": "d",
              "text": "Detail 10 choice d"
            }
          ],
          "reading_scope": {
            "mode": "whole_passage",
            "paragraph_refs": [
              "a",
              "b",
              "c",
              "d",
              "e",
              "f",
              "g",
              "h",
              "i",
              "j",
              "k"
            ]
          }
        }
      ]
    }
  }
}
```

### 2026-12-31 04:29:26 +0330 · review · decoded-response

[Event 114](events/000114-20261231-042926+0330-review-decoded-response.json)

```
{
  "units": [
    {
      "family": "SHORT_ANSWER",
      "question": "q-a-1",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "site-2091174-00",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-2091174-00",
            "sentence_id": null,
            "context": null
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
      "answer": "site-2091174-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-2091174-01",
            "sentence_id": null,
            "context": null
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
            "text": "site-2091174-02",
            "sentence_id": null,
            "context": null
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
          "explanation": "Synthetic fixture verdict for option b.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "c1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
        },
        {
          "option": "c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "c1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
        },
        {
          "option": "d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "c1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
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
            "text": "It",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "b",
            "text": "The register",
            "sentence_id": null,
            "context": null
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
          "explanation": "Synthetic fixture verdict for option b.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "b2"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": true,
            "semantic": true
          }
        },
        {
          "option": "c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "b2"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": true,
            "semantic": true
          }
        },
        {
          "option": "d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "b2"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": true,
            "semantic": true
          }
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
            "text": "site-2091174-04",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "g",
            "text": "The register lists site-2091174-06",
            "sentence_id": null,
            "context": null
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
          "explanation": "Synthetic fixture verdict for option b.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "e1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
        },
        {
          "option": "c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "e1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
        },
        {
          "option": "d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "e1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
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
            "text": "site-2091174-05",
            "sentence_id": null,
            "context": null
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
          "explanation": "Synthetic fixture verdict for option a.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "f1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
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
          "explanation": "Synthetic fixture verdict for option c.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "f1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
        },
        {
          "option": "d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "f1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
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
            "text": "site-2091174-06",
            "sentence_id": null,
            "context": null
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
          "explanation": "Synthetic fixture verdict for option a.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "g1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
        },
        {
          "option": "b",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "g1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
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
          "explanation": "Synthetic fixture verdict for option d.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "g1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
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
            "text": "site-2091174-07",
            "sentence_id": null,
            "context": null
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
          "explanation": "Synthetic fixture verdict for option a.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "h1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
        },
        {
          "option": "b",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "h1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
        },
        {
          "option": "c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "h1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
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
            "text": "site-2091174-08",
            "sentence_id": null,
            "context": null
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
          "explanation": "Synthetic fixture verdict for option b.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "i1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
        },
        {
          "option": "c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "i1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
        },
        {
          "option": "d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "i1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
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
            "paragraph": "j",
            "text": "site-2091174-09",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "a",
            "text": "The register lists site-2091174-00, site-2091174-01, site-2091174-alternate",
            "sentence_id": null,
            "context": null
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
          "explanation": "Synthetic fixture verdict for option b.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "j1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
        },
        {
          "option": "c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "j1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
        },
        {
          "option": "d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "j1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
        }
      ],
      "synthesis": {
        "requires_combination": true,
        "contributions": [
          {
            "paragraph": "j",
            "contribution": "Synthetic contribution from j."
          },
          {
            "paragraph": "a",
            "contribution": "Synthetic contribution from a."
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

### 2026-12-31 04:29:26 +0330 · review · normalized-response

[Event 115](events/000115-20261231-042926+0330-review-normalized-response.json)

```
{
  "units": [
    {
      "family": "SHORT_ANSWER",
      "question": "q-a-1",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "site-2091174-00",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-2091174-00",
            "sentence_id": null,
            "context": null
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
      "answer": "site-2091174-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-2091174-01",
            "sentence_id": null,
            "context": null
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
            "text": "site-2091174-02",
            "sentence_id": null,
            "context": null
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
          "explanation": "Synthetic fixture verdict for option b.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "c1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
        },
        {
          "option": "c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "c1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
        },
        {
          "option": "d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "c1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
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
            "text": "It",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "b",
            "text": "The register",
            "sentence_id": null,
            "context": null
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
          "explanation": "Synthetic fixture verdict for option b.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "b2"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": true,
            "semantic": true
          }
        },
        {
          "option": "c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "b2"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": true,
            "semantic": true
          }
        },
        {
          "option": "d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "b2"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": true,
            "semantic": true
          }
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
            "text": "site-2091174-04",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "g",
            "text": "The register lists site-2091174-06",
            "sentence_id": null,
            "context": null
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
          "explanation": "Synthetic fixture verdict for option b.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "e1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
        },
        {
          "option": "c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "e1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
        },
        {
          "option": "d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "e1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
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
            "text": "site-2091174-05",
            "sentence_id": null,
            "context": null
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
          "explanation": "Synthetic fixture verdict for option a.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "f1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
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
          "explanation": "Synthetic fixture verdict for option c.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "f1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
        },
        {
          "option": "d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "f1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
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
            "text": "site-2091174-06",
            "sentence_id": null,
            "context": null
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
          "explanation": "Synthetic fixture verdict for option a.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "g1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
        },
        {
          "option": "b",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "g1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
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
          "explanation": "Synthetic fixture verdict for option d.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "g1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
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
            "text": "site-2091174-07",
            "sentence_id": null,
            "context": null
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
          "explanation": "Synthetic fixture verdict for option a.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "h1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
        },
        {
          "option": "b",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "h1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
        },
        {
          "option": "c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "h1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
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
            "text": "site-2091174-08",
            "sentence_id": null,
            "context": null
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
          "explanation": "Synthetic fixture verdict for option b.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "i1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
        },
        {
          "option": "c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "i1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
        },
        {
          "option": "d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "i1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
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
            "paragraph": "j",
            "text": "site-2091174-09",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "a",
            "text": "The register lists site-2091174-00, site-2091174-01, site-2091174-alternate",
            "sentence_id": null,
            "context": null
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
          "explanation": "Synthetic fixture verdict for option b.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "j1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
        },
        {
          "option": "c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "j1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
        },
        {
          "option": "d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "j1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
        }
      ],
      "synthesis": {
        "requires_combination": true,
        "contributions": [
          {
            "paragraph": "j",
            "contribution": "Synthetic contribution from j."
          },
          {
            "paragraph": "a",
            "contribution": "Synthetic contribution from a."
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

### 2026-12-31 04:29:26 +0330 · review · validated-response

[Event 116](events/000116-20261231-042926+0330-review-validated-response.json)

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
      "answer": "site-2091174-00",
      "equivalent_answers": [],
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-2091174-00",
            "sentence_id": null,
            "context": null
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
      "answer": "site-2091174-01",
      "equivalent_answers": [],
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-2091174-01",
            "sentence_id": null,
            "context": null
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
          "explanation": "Synthetic fixture verdict for option a.",
          "distractor_check": null
        },
        {
          "option": "b",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "c1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
        },
        {
          "option": "c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "c1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
        },
        {
          "option": "d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "c1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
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
            "text": "site-2091174-02",
            "sentence_id": null,
            "context": null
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
          "explanation": "Synthetic fixture verdict for option a.",
          "distractor_check": null
        },
        {
          "option": "b",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "b2"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": true,
            "semantic": true
          }
        },
        {
          "option": "c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "b2"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": true,
            "semantic": true
          }
        },
        {
          "option": "d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "b2"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": true,
            "semantic": true
          }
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
            "text": "It",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "b",
            "text": "The register",
            "sentence_id": null,
            "context": null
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
          "explanation": "Synthetic fixture verdict for option a.",
          "distractor_check": null
        },
        {
          "option": "b",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "e1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
        },
        {
          "option": "c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "e1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
        },
        {
          "option": "d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "e1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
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
            "text": "site-2091174-04",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "g",
            "text": "The register lists site-2091174-06",
            "sentence_id": null,
            "context": null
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
          "explanation": "Synthetic fixture verdict for option a.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "f1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
        },
        {
          "option": "b",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b.",
          "distractor_check": null
        },
        {
          "option": "c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "f1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
        },
        {
          "option": "d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "f1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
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
            "text": "site-2091174-05",
            "sentence_id": null,
            "context": null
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
          "explanation": "Synthetic fixture verdict for option a.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "g1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
        },
        {
          "option": "b",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "g1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
        },
        {
          "option": "c",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c.",
          "distractor_check": null
        },
        {
          "option": "d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "g1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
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
            "text": "site-2091174-06",
            "sentence_id": null,
            "context": null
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
          "explanation": "Synthetic fixture verdict for option a.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "h1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
        },
        {
          "option": "b",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "h1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
        },
        {
          "option": "c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "h1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
        },
        {
          "option": "d",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d.",
          "distractor_check": null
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
            "text": "site-2091174-07",
            "sentence_id": null,
            "context": null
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
          "explanation": "Synthetic fixture verdict for option a.",
          "distractor_check": null
        },
        {
          "option": "b",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "i1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
        },
        {
          "option": "c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "i1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
        },
        {
          "option": "d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "i1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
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
            "text": "site-2091174-08",
            "sentence_id": null,
            "context": null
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
          "explanation": "Synthetic fixture verdict for option a.",
          "distractor_check": null
        },
        {
          "option": "b",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "j1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
        },
        {
          "option": "c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "j1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
        },
        {
          "option": "d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "j1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
        }
      ],
      "synthesis": {
        "requires_combination": true,
        "contributions": [
          {
            "paragraph": "j",
            "contribution": "Synthetic contribution from j."
          },
          {
            "paragraph": "a",
            "contribution": "Synthetic contribution from a."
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
            "paragraph": "j",
            "text": "site-2091174-09",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "a",
            "text": "The register lists site-2091174-00, site-2091174-01, site-2091174-alternate",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    }
  ]
}
```

### 2026-12-31 04:29:26 +0330 · review · canonical-review

[Event 119](events/000119-20261231-042926+0330-review-canonical-review.json)

```
{
  "contract_id": "reading-module-review",
  "contract_version": "2.6.0",
  "units": [
    {
      "unit_id": "unit-567c378e163a757f6e76096d73bcc3a9",
      "answer": "site-2091174-00",
      "evidence": {
        "anchors": [
          {
            "id": "span-8a91415b5e9bcc80f895fde728288ebf",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-cf85153453820428b063a78b4f358a62",
            "start": 19,
            "end": 34,
            "text": "site-2091174-00"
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
      "unit_id": "unit-37be2745d31757c5ac94492c617b44d5",
      "answer": "site-2091174-01",
      "evidence": {
        "anchors": [
          {
            "id": "span-72a03056ae3a7aba0d816f03e9d1052a",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-cf85153453820428b063a78b4f358a62",
            "start": 36,
            "end": 51,
            "text": "site-2091174-01"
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
      "unit_id": "unit-48496e79d67092f8f9641e72586c5b5e",
      "answer": "option-afef2aa997e7a94f726cd91709794d54",
      "evidence": {
        "anchors": [
          {
            "id": "span-e9a079a4847bbe7e60e24587ef003381",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-c2dc0f544f52233064d718de481d7a18",
            "start": 19,
            "end": 34,
            "text": "site-2091174-02"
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
          "option": "option-afef2aa997e7a94f726cd91709794d54",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a.",
          "distractor_check": null
        },
        {
          "option": "option-0d46b2b3d491c9068360d457a3da5685",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "c1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
        },
        {
          "option": "option-bd08c5c8500feb588971c40c9196ecdd",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "c1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
        },
        {
          "option": "option-b7b5e6b0b69b3cf818fee05e49cb6ca2",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "c1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
        }
      ],
      "synthesis": null
    },
    {
      "unit_id": "unit-76f615ee71fc64f9bb0ee9f93dc35822",
      "answer": "option-56f262d5d51bc2ca88117a16dd2cb882",
      "evidence": {
        "anchors": [
          {
            "id": "expression-5918cb58e4b5d54ea08ca840264bff85",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-b45e9e6fcd7ee1ff954846e66508d4be",
            "start": 36,
            "end": 38,
            "text": "It"
          },
          {
            "id": "option-56f262d5d51bc2ca88117a16dd2cb882",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-b45e9e6fcd7ee1ff954846e66508d4be",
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
          "option": "option-56f262d5d51bc2ca88117a16dd2cb882",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a.",
          "distractor_check": null
        },
        {
          "option": "option-ab608793dd39be34d158779d569a3286",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "b2"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": true,
            "semantic": true
          }
        },
        {
          "option": "option-bb3df6d21e006b800a8ac05fd788187e",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "b2"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": true,
            "semantic": true
          }
        },
        {
          "option": "option-f38c56d2d76427a819dbe6c955e45e95",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "b2"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": true,
            "semantic": true
          }
        }
      ],
      "synthesis": null
    },
    {
      "unit_id": "unit-d83f6ee974652c515661b0d63bf1e424",
      "answer": "option-62b9b398cc04c3774f927b9aef4a1cdf",
      "evidence": {
        "anchors": [
          {
            "id": "span-a84365348f7729db704fa8b6a52349f1",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-46a2b5f7f016d965abbfe22feda3f08e",
            "start": 19,
            "end": 34,
            "text": "site-2091174-04"
          },
          {
            "id": "span-a0a8bd07a247a781a224820fca5e0cbb",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-dbfdc06ed1503422ba15edbee3ae8794",
            "start": 0,
            "end": 34,
            "text": "The register lists site-2091174-06"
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
          "option": "option-62b9b398cc04c3774f927b9aef4a1cdf",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a.",
          "distractor_check": null
        },
        {
          "option": "option-0c83743eed204ab4efd2c8b07a14b7a9",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "e1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
        },
        {
          "option": "option-93d2beddc87a26144396a69e894f9da3",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "e1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
        },
        {
          "option": "option-b96d2265a96fd39dc1c4f5dad5f80c1e",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "e1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
        }
      ],
      "synthesis": null
    },
    {
      "unit_id": "unit-f318c09c90b163dae38e046f9b7710fd",
      "answer": "option-220663047f019459ee49faea8d3d442d",
      "evidence": {
        "anchors": [
          {
            "id": "span-95a8c99ea5c709b75af917af44e470b2",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-9c89db638064d8d3b1584204f8145cd6",
            "start": 19,
            "end": 34,
            "text": "site-2091174-05"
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
          "option": "option-59a8ff249727d8784b264bd34333147c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "f1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
        },
        {
          "option": "option-220663047f019459ee49faea8d3d442d",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b.",
          "distractor_check": null
        },
        {
          "option": "option-b0ea3777a13a30b7a3deb8b39d001d01",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "f1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
        },
        {
          "option": "option-50aee7edab9001ea39dce46ea26548af",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "f1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
        }
      ],
      "synthesis": null
    },
    {
      "unit_id": "unit-c709c4fe76ba3cbac32b8be245b6ac7c",
      "answer": "option-b0ea3777a13a30b7a3deb8b39d001d01",
      "evidence": {
        "anchors": [
          {
            "id": "span-99c31bef1002908d2091475ead371fa3",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-dbfdc06ed1503422ba15edbee3ae8794",
            "start": 19,
            "end": 34,
            "text": "site-2091174-06"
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
          "option": "option-59a8ff249727d8784b264bd34333147c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "g1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
        },
        {
          "option": "option-220663047f019459ee49faea8d3d442d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "g1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
        },
        {
          "option": "option-b0ea3777a13a30b7a3deb8b39d001d01",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c.",
          "distractor_check": null
        },
        {
          "option": "option-50aee7edab9001ea39dce46ea26548af",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "g1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
        }
      ],
      "synthesis": null
    },
    {
      "unit_id": "unit-f1df688219774055e5fdb33cba2ce898",
      "answer": "option-50aee7edab9001ea39dce46ea26548af",
      "evidence": {
        "anchors": [
          {
            "id": "span-ca8341270c1437aabe41e2105993c52f",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-ff731a503153079c607ff0fd291c46fe",
            "start": 19,
            "end": 34,
            "text": "site-2091174-07"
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
          "option": "option-59a8ff249727d8784b264bd34333147c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "h1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
        },
        {
          "option": "option-220663047f019459ee49faea8d3d442d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "h1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
        },
        {
          "option": "option-b0ea3777a13a30b7a3deb8b39d001d01",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "h1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
        },
        {
          "option": "option-50aee7edab9001ea39dce46ea26548af",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d.",
          "distractor_check": null
        }
      ],
      "synthesis": null
    },
    {
      "unit_id": "unit-fb96680b5d9d0f659ff12c9138b938d6",
      "answer": "option-bacf415d111c7ed8d5bf8412c2561218",
      "evidence": {
        "anchors": [
          {
            "id": "span-7821569e7a84ffb1094b54a08e63521a",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-e0272fbb97adde517cd6c0226af8cf15",
            "start": 19,
            "end": 34,
            "text": "site-2091174-08"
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
          "option": "option-bacf415d111c7ed8d5bf8412c2561218",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a.",
          "distractor_check": null
        },
        {
          "option": "option-7cb9465945007130c2f8acf99ddb8644",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "i1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
        },
        {
          "option": "option-6b71205df2f50aeda1bbd04bb1216dab",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "i1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
        },
        {
          "option": "option-32c8b5c2c928dcd816b3eb5a3ecc57ee",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "i1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
        }
      ],
      "synthesis": null
    },
    {
      "unit_id": "unit-6e6b065da0b799afaa7c9ba8af10f7db",
      "answer": "option-07db9d15ec7bd0f3be62baebf085d80e",
      "evidence": {
        "anchors": [
          {
            "id": "span-8d7fed7926d5f1cc1e68a27e2455d97c",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-936a6e1136ce15f058b0c11eef256681",
            "start": 19,
            "end": 34,
            "text": "site-2091174-09"
          },
          {
            "id": "span-4fe8297639491ddcc96740f620d11617",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-cf85153453820428b063a78b4f358a62",
            "start": 0,
            "end": 75,
            "text": "The register lists site-2091174-00, site-2091174-01, site-2091174-alternate"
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
          "option": "option-07db9d15ec7bd0f3be62baebf085d80e",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a.",
          "distractor_check": null
        },
        {
          "option": "option-2c1695d9c04d252d761e4bc9beb06d4e",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "j1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
        },
        {
          "option": "option-74dd9bd6137b059713bfe5a3fef3e36f",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "j1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
        },
        {
          "option": "option-aabc53a0e31de8ac31d7fbd381207738",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option d.",
          "distractor_check": {
            "ruled_out": true,
            "evidence_sentence_ids": [
              "j1"
            ],
            "plausible": true,
            "difficulty_appropriate": true,
            "grammatical": null,
            "semantic": null
          }
        }
      ],
      "synthesis": {
        "requires_combination": true,
        "contributions": [
          {
            "paragraph": "para-936a6e1136ce15f058b0c11eef256681",
            "contribution": "Synthetic contribution from j."
          },
          {
            "paragraph": "para-cf85153453820428b063a78b4f358a62",
            "contribution": "Synthetic contribution from a."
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
      "unit_id": "unit-567c378e163a757f6e76096d73bcc3a9",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-37be2745d31757c5ac94492c617b44d5",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-48496e79d67092f8f9641e72586c5b5e",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-76f615ee71fc64f9bb0ee9f93dc35822",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-d83f6ee974652c515661b0d63bf1e424",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-f318c09c90b163dae38e046f9b7710fd",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-c709c4fe76ba3cbac32b8be245b6ac7c",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-f1df688219774055e5fdb33cba2ce898",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-fb96680b5d9d0f659ff12c9138b938d6",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-6e6b065da0b799afaa7c9ba8af10f7db",
      "source": "reviewer_selected"
    }
  ]
}
```

### 2026-12-31 04:29:26 +0330 · review · question-dependencies

[Event 120](events/000120-20261231-042926+0330-review-question-dependencies.json)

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
        "q-a-10"
      ]
    },
    {
      "relationship": "shared_evidence",
      "slots": [
        "q-a-2",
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

### 2026-12-31 04:29:23 +0330 · answer_semantics · validation-rejected

[Event 59](events/000059-20261231-042923+0330-answer_semantics-validation-rejected.json)

```
{
  "defects": [
    {
      "stage": "answer_semantics",
      "code": "opportunity_answer_changed",
      "entity": "q-a-5",
      "path": [
        "questions",
        "q-a-5",
        "options"
      ],
      "observed": {
        "slot": "q-a-5",
        "opportunity_id": "o-05",
        "family": "MULTIPLE_CHOICE",
        "approved_opportunity": {
          "concept": "Fixture concept for o-05",
          "reasoning": "Fixture reading operation for o-05",
          "competency": "R01",
          "difficulty": "B1"
        },
        "prompt": "What site-2091174 detail appears at number 5?",
        "options": [
          {
            "id": "option-0c83743eed204ab4efd2c8b07a14b7a9",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
            "text": "Detail 5 choice a with different wording"
          },
          {
            "id": "option-93d2beddc87a26144396a69e894f9da3",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-b96d2265a96fd39dc1c4f5dad5f80c1e",
            "text": "Detail 5 choice d"
          }
        ],
        "keyed_option": {
          "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
          "text": "Detail 5 choice a with different wording"
        },
        "keyed_answer": "option-62b9b398cc04c3774f927b9aef4a1cdf",
        "approved_answer": "Detail 5 choice a",
        "evidence_identifiers": [
          "e1",
          "g1"
        ],
        "authored_evidence": [
          {
            "id": "span-515c3bf9596e9b75186a62a92125721b",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-46a2b5f7f016d965abbfe22feda3f08e",
            "paragraph_ref": "e",
            "sentence_ids": [
              "e1"
            ],
            "start": 19,
            "end": 34,
            "offset_unit": "paragraph_character",
            "text": "site-2091174-04"
          },
          {
            "id": "span-b5f6d7e217a64c5d9a0bed76fb799366",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-dbfdc06ed1503422ba15edbee3ae8794",
            "paragraph_ref": "g",
            "sentence_ids": [
              "g1"
            ],
            "start": 0,
            "end": 34,
            "offset_unit": "paragraph_character",
            "text": "The register lists site-2091174-06"
          }
        ],
        "group_context": null,
        "response_context": {},
        "target_paragraph": null,
        "reason": "The key differs from the scripted fixture answer.",
        "semantic_verdict": "not_equivalent",
        "problem_field": "keyed_option",
        "reviewer_sentence_ids": [
          "e1",
          "g1"
        ]
      },
      "category": "educational",
      "severity": null,
      "expected": "Make the final item express the approved meaning with one grounded answer. Preserve the approved opportunity and the private key.",
      "original": null,
      "actual": {
        "slot": "q-a-5",
        "opportunity_id": "o-05",
        "family": "MULTIPLE_CHOICE",
        "approved_opportunity": {
          "concept": "Fixture concept for o-05",
          "reasoning": "Fixture reading operation for o-05",
          "competency": "R01",
          "difficulty": "B1"
        },
        "prompt": "What site-2091174 detail appears at number 5?",
        "options": [
          {
            "id": "option-0c83743eed204ab4efd2c8b07a14b7a9",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
            "text": "Detail 5 choice a with different wording"
          },
          {
            "id": "option-93d2beddc87a26144396a69e894f9da3",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-b96d2265a96fd39dc1c4f5dad5f80c1e",
            "text": "Detail 5 choice d"
          }
        ],
        "keyed_option": {
          "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
          "text": "Detail 5 choice a with different wording"
        },
        "keyed_answer": "option-62b9b398cc04c3774f927b9aef4a1cdf",
        "approved_answer": "Detail 5 choice a",
        "evidence_identifiers": [
          "e1",
          "g1"
        ],
        "authored_evidence": [
          {
            "id": "span-515c3bf9596e9b75186a62a92125721b",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-46a2b5f7f016d965abbfe22feda3f08e",
            "paragraph_ref": "e",
            "sentence_ids": [
              "e1"
            ],
            "start": 19,
            "end": 34,
            "offset_unit": "paragraph_character",
            "text": "site-2091174-04"
          },
          {
            "id": "span-b5f6d7e217a64c5d9a0bed76fb799366",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-dbfdc06ed1503422ba15edbee3ae8794",
            "paragraph_ref": "g",
            "sentence_ids": [
              "g1"
            ],
            "start": 0,
            "end": 34,
            "offset_unit": "paragraph_character",
            "text": "The register lists site-2091174-06"
          }
        ],
        "group_context": null,
        "response_context": {},
        "target_paragraph": null,
        "reason": "The key differs from the scripted fixture answer.",
        "semantic_verdict": "not_equivalent",
        "problem_field": "keyed_option",
        "reviewer_sentence_ids": [
          "e1",
          "g1"
        ]
      },
      "rejection_code": "opportunity_answer_changed",
      "competency": null,
      "required_correction": "Make the final item express the approved meaning with one grounded answer. Preserve the approved opportunity and the private key.",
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
        "j",
        "k",
        "a1",
        "a2",
        "a3",
        "a4",
        "a5",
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
        "i1",
        "i2",
        "i3",
        "i4",
        "i5",
        "j1",
        "j2",
        "j3",
        "j4",
        "j5",
        "j6",
        "k1",
        "k2",
        "k3",
        "k4",
        "k5"
      ],
      "passage_context": {
        "passage": "passage-a",
        "question_prompt": "What site-2091174 detail appears at number 5?",
        "paragraphs": [
          {
            "ref": "e",
            "text": "The register lists site-2091174-04. 6628351: A month earlier, these changes would have seemed impossible to everyone in the room. 3369549: A month earlier, these changes would have seemed impossible to everyone in the room. 2042370: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 7698059: People agreed to keep detailed records and come back before the end of the month. 9642127 7521527"
          },
          {
            "ref": "g",
            "text": "The register lists site-2091174-06. 9001087: When the rain stopped, the younger volunteers carried every box back inside. 5410927: People agreed to keep detailed records and come back before the end of the month. 7250752: Several neighbours hoped to share the equipment, although the old timetable made that hard. 968062: At first, the application arrived in a sealed envelope that someone left by the main door. 8165111 838588 937200"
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
      "recoverability": "refine_question"
    }
  ],
  "retrying_stage": false,
  "recovery": "repair_component"
}
```

### 2026-12-31 04:29:25 +0330 · answer_semantics · validation-rejected

[Event 89](events/000089-20261231-042925+0330-answer_semantics-validation-rejected.json)

```
{
  "defects": [
    {
      "stage": "answer_semantics",
      "code": "opportunity_answer_changed",
      "entity": "q-a-5",
      "path": [
        "questions",
        "q-a-5",
        "options"
      ],
      "observed": {
        "slot": "q-a-5",
        "opportunity_id": "o-05",
        "family": "MULTIPLE_CHOICE",
        "approved_opportunity": {
          "concept": "Fixture concept for o-05",
          "reasoning": "Fixture reading operation for o-05",
          "competency": "R01",
          "difficulty": "B1"
        },
        "prompt": "What site-2091174 detail appears at number 5?",
        "options": [
          {
            "id": "option-0c83743eed204ab4efd2c8b07a14b7a9",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
            "text": "Detail 5 choice a with different wording again"
          },
          {
            "id": "option-93d2beddc87a26144396a69e894f9da3",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-b96d2265a96fd39dc1c4f5dad5f80c1e",
            "text": "Detail 5 choice d"
          }
        ],
        "keyed_option": {
          "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
          "text": "Detail 5 choice a with different wording again"
        },
        "keyed_answer": "option-62b9b398cc04c3774f927b9aef4a1cdf",
        "approved_answer": "Detail 5 choice a",
        "evidence_identifiers": [
          "e1",
          "g1"
        ],
        "authored_evidence": [
          {
            "id": "span-515c3bf9596e9b75186a62a92125721b",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-46a2b5f7f016d965abbfe22feda3f08e",
            "paragraph_ref": "e",
            "sentence_ids": [
              "e1"
            ],
            "start": 19,
            "end": 34,
            "offset_unit": "paragraph_character",
            "text": "site-2091174-04"
          },
          {
            "id": "span-b5f6d7e217a64c5d9a0bed76fb799366",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-dbfdc06ed1503422ba15edbee3ae8794",
            "paragraph_ref": "g",
            "sentence_ids": [
              "g1"
            ],
            "start": 0,
            "end": 34,
            "offset_unit": "paragraph_character",
            "text": "The register lists site-2091174-06"
          }
        ],
        "group_context": null,
        "response_context": {},
        "target_paragraph": null,
        "reason": "The key differs from the scripted fixture answer.",
        "semantic_verdict": "not_equivalent",
        "problem_field": "keyed_option",
        "reviewer_sentence_ids": [
          "e1",
          "g1"
        ]
      },
      "category": "educational",
      "severity": null,
      "expected": "Make the final item express the approved meaning with one grounded answer. Preserve the approved opportunity and the private key.",
      "original": null,
      "actual": {
        "slot": "q-a-5",
        "opportunity_id": "o-05",
        "family": "MULTIPLE_CHOICE",
        "approved_opportunity": {
          "concept": "Fixture concept for o-05",
          "reasoning": "Fixture reading operation for o-05",
          "competency": "R01",
          "difficulty": "B1"
        },
        "prompt": "What site-2091174 detail appears at number 5?",
        "options": [
          {
            "id": "option-0c83743eed204ab4efd2c8b07a14b7a9",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
            "text": "Detail 5 choice a with different wording again"
          },
          {
            "id": "option-93d2beddc87a26144396a69e894f9da3",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-b96d2265a96fd39dc1c4f5dad5f80c1e",
            "text": "Detail 5 choice d"
          }
        ],
        "keyed_option": {
          "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
          "text": "Detail 5 choice a with different wording again"
        },
        "keyed_answer": "option-62b9b398cc04c3774f927b9aef4a1cdf",
        "approved_answer": "Detail 5 choice a",
        "evidence_identifiers": [
          "e1",
          "g1"
        ],
        "authored_evidence": [
          {
            "id": "span-515c3bf9596e9b75186a62a92125721b",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-46a2b5f7f016d965abbfe22feda3f08e",
            "paragraph_ref": "e",
            "sentence_ids": [
              "e1"
            ],
            "start": 19,
            "end": 34,
            "offset_unit": "paragraph_character",
            "text": "site-2091174-04"
          },
          {
            "id": "span-b5f6d7e217a64c5d9a0bed76fb799366",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-dbfdc06ed1503422ba15edbee3ae8794",
            "paragraph_ref": "g",
            "sentence_ids": [
              "g1"
            ],
            "start": 0,
            "end": 34,
            "offset_unit": "paragraph_character",
            "text": "The register lists site-2091174-06"
          }
        ],
        "group_context": null,
        "response_context": {},
        "target_paragraph": null,
        "reason": "The key differs from the scripted fixture answer.",
        "semantic_verdict": "not_equivalent",
        "problem_field": "keyed_option",
        "reviewer_sentence_ids": [
          "e1",
          "g1"
        ]
      },
      "rejection_code": "opportunity_answer_changed",
      "competency": null,
      "required_correction": "Make the final item express the approved meaning with one grounded answer. Preserve the approved opportunity and the private key.",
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
        "j",
        "k",
        "a1",
        "a2",
        "a3",
        "a4",
        "a5",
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
        "i1",
        "i2",
        "i3",
        "i4",
        "i5",
        "j1",
        "j2",
        "j3",
        "j4",
        "j5",
        "j6",
        "k1",
        "k2",
        "k3",
        "k4",
        "k5"
      ],
      "passage_context": {
        "passage": "passage-a",
        "question_prompt": "What site-2091174 detail appears at number 5?",
        "paragraphs": [
          {
            "ref": "e",
            "text": "The register lists site-2091174-04. 6628351: A month earlier, these changes would have seemed impossible to everyone in the room. 3369549: A month earlier, these changes would have seemed impossible to everyone in the room. 2042370: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 7698059: People agreed to keep detailed records and come back before the end of the month. 9642127 7521527"
          },
          {
            "ref": "g",
            "text": "The register lists site-2091174-06. 9001087: When the rain stopped, the younger volunteers carried every box back inside. 5410927: People agreed to keep detailed records and come back before the end of the month. 7250752: Several neighbours hoped to share the equipment, although the old timetable made that hard. 968062: At first, the application arrived in a sealed envelope that someone left by the main door. 8165111 838588 937200"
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
      "recoverability": "refine_question"
    }
  ],
  "retrying_stage": false,
  "recovery": "repair_component"
}
```

## Refinement

### 2026-12-31 04:29:24 +0330 · refine · before-refinement

[Event 63](events/000063-20261231-042924+0330-refine-before-refinement.json)

```
{
  "draft": {
    "passages": [
      {
        "slot": "passage-a",
        "title": "site-2091174",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-2091174-00, site-2091174-01, site-2091174-alternate. 737168: One director worried that changing the entrance would make the building harder to find. 7970196: Older visitors wanted a bench beside the water so they could rest during the walk. 8637732: The new assistant was patient with callers and always let them explain what had happened. 2875501 3803298 6136698 1223997 6568454 3477864 8309618 5421271 3521166 407465 3759172 3433465 2057505 328949 1364812"
          },
          {
            "ref": "b",
            "text": "The register lists site-2091174-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 1515900: One director worried that changing the entrance would make the building harder to find. 9135288: When the rain stopped, the younger volunteers carried every box back inside. 9139341: One director worried that changing the entrance would make the building harder to find. 3582096 1431594 4084525 9814601 4553680 8289524"
          },
          {
            "ref": "c",
            "text": "The register lists site-2091174-02. 1684606: The manager cancelled the appointment and put the newspapers back on their original shelf. 59804: A month earlier, these changes would have seemed impossible to everyone in the room. 9014323: The new assistant was patient with callers and always let them explain what had happened. 7590165: The new assistant was patient with callers and always let them explain what had happened. 7458552 7863060"
          },
          {
            "ref": "d",
            "text": "The register lists site-2091174-03. 2877511: Older visitors wanted a bench beside the water so they could rest during the walk. 5638187: At first, the application arrived in a sealed envelope that someone left by the main door. 4926944: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 8820540 5214118 7749007 6570648 1398631 8150832 1443610 9099080 4653944 99189 8879581 3833929 9425853 4394406 6800373"
          },
          {
            "ref": "e",
            "text": "The register lists site-2091174-04. 6628351: A month earlier, these changes would have seemed impossible to everyone in the room. 3369549: A month earlier, these changes would have seemed impossible to everyone in the room. 2042370: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 7698059: People agreed to keep detailed records and come back before the end of the month. 9642127 7521527"
          },
          {
            "ref": "f",
            "text": "The register lists site-2091174-05. 5350099: Older visitors wanted a bench beside the water so they could rest during the walk. 5574053: The new assistant was patient with callers and always let them explain what had happened. 1793761: The night staff disagreed with the decision and asked the director to leave the gate open. 9033623 3983970 9104006 2451269 3211721 9569410 4511983 6084657 4019185 592981 9842310 5150966 1733376 6744291 2011816"
          },
          {
            "ref": "g",
            "text": "The register lists site-2091174-06. 9001087: When the rain stopped, the younger volunteers carried every box back inside. 5410927: People agreed to keep detailed records and come back before the end of the month. 7250752: Several neighbours hoped to share the equipment, although the old timetable made that hard. 968062: At first, the application arrived in a sealed envelope that someone left by the main door. 8165111 838588 937200"
          },
          {
            "ref": "h",
            "text": "The register lists site-2091174-07. 8607846: During the second visit, each child received a card with a picture of the garden. 2999970: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 9631156: During the second visit, each child received a card with a picture of the garden. 2181198 9716769 2346178 7935191 2122454 5804361 4732723 521025 5094031 8076901 5753385 4268708 1710619 5170186 6647832 4245842"
          },
          {
            "ref": "i",
            "text": "The register lists site-2091174-08. 4294199: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9554008: One director worried that changing the entrance would make the building harder to find. 5211494: The night staff disagreed with the decision and asked the director to leave the gate open. 5426174 379184 3214229 6232054 1386374 1079898 4185845 3240322 5199168 2969995 9562470 2374671 2297594 9487501 4150992 4793873 3992584"
          },
          {
            "ref": "j",
            "text": "The register lists site-2091174-09. 1741336: After lunch, visitors could examine the notes next to the window near the staircase. 4281875: Before the holidays, the committee asked residents to write one observation on a postcard. 8441156: Several neighbours hoped to share the equipment, although the old timetable made that hard. 6869352: One director worried that changing the entrance would make the building harder to find. 9624963 7423690 2756370 7882514"
          },
          {
            "ref": "k",
            "text": "The register lists site-2091174-10. 8461227: At first, the application arrived in a sealed envelope that someone left by the main door. 6090982: A month earlier, these changes would have seemed impossible to everyone in the room. 9635889: During the second visit, each child received a card with a picture of the garden. 8525837 2174551 4338787 3826931 921355 7858551 8107112 6221757 3539275 2630569 349220 8484466 9052088 2411844 1856718 6972286"
          }
        ],
        "groups": [
          {
            "ref": "g-a",
            "instructions": "Complete the task.",
            "headers": "[redacted]",
            "reuse": false,
            "options": [
              {
                "ref": "a",
                "text": "Endings option a"
              },
              {
                "ref": "b",
                "text": "Endings option b"
              },
              {
                "ref": "c",
                "text": "Endings option c"
              },
              {
                "ref": "d",
                "text": "Endings option d"
              }
            ]
          }
        ]
      }
    ],
    "questions": [
      {
        "slot": "q-a-1",
        "prompt": "What site-2091174 detail appears at number 1?",
        "justification": "Fixture",
        "family": "SHORT_ANSWER",
        "answer": [
          "site-2091174-00"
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
              "text": "site-2091174-00",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-2",
        "prompt": "What site-2091174 detail appears at number 2?",
        "justification": "Fixture",
        "family": "SHORT_ANSWER",
        "answer": [
          "site-2091174-01"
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
              "text": "site-2091174-01",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-3",
        "prompt": "What site-2091174 detail appears at number 3?",
        "justification": "Fixture",
        "family": "VOCABULARY_IN_CONTEXT",
        "options": [
          {
            "ref": "a",
            "text": "Detail 3 choice a"
          },
          {
            "ref": "b",
            "text": "Detail 3 choice b"
          },
          {
            "ref": "c",
            "text": "Detail 3 choice c"
          },
          {
            "ref": "d",
            "text": "Detail 3 choice d"
          }
        ],
        "answer": "a",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "c",
              "text": "site-2091174-02",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-4",
        "prompt": "What site-2091174 detail appears at number 4?",
        "justification": "Fixture",
        "family": "REFERENCE_IDENTIFICATION",
        "candidate_id": "s-498a4549c12425ddce56a3dfe04761",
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
          "text": "It",
          "sentence_id": null,
          "context": null
        },
        "referent": {
          "paragraph": "b",
          "text": "The register",
          "sentence_id": null,
          "context": null
        },
        "additional_anchors": []
      },
      {
        "slot": "q-a-5",
        "prompt": "What site-2091174 detail appears at number 5?",
        "justification": "Fixture",
        "family": "MULTIPLE_CHOICE",
        "options": [
          {
            "ref": "a",
            "text": "Detail 5 choice a with different wording"
          },
          {
            "ref": "b",
            "text": "Detail 5 choice b"
          },
          {
            "ref": "c",
            "text": "Detail 5 choice c"
          },
          {
            "ref": "d",
            "text": "Detail 5 choice d"
          }
        ],
        "answer": "a",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "e",
              "text": "site-2091174-04",
              "sentence_id": null,
              "context": null
            },
            {
              "paragraph": "g",
              "text": "The register lists site-2091174-06",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-6",
        "prompt": "What site-2091174 detail appears at number 6?",
        "justification": "Fixture",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "group": "g-a",
        "answer": "b",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "f",
              "text": "site-2091174-05",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-7",
        "prompt": "What site-2091174 detail appears at number 7?",
        "justification": "Fixture",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "group": "g-a",
        "answer": "c",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "g",
              "text": "site-2091174-06",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-8",
        "prompt": "What site-2091174 detail appears at number 8?",
        "justification": "Fixture",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "group": "g-a",
        "answer": "d",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "h",
              "text": "site-2091174-07",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-9",
        "prompt": "What site-2091174 detail appears at number 9?",
        "justification": "Fixture",
        "family": "MULTIPLE_CHOICE",
        "options": [
          {
            "ref": "a",
            "text": "Detail 9 choice a"
          },
          {
            "ref": "b",
            "text": "Detail 9 choice b"
          },
          {
            "ref": "c",
            "text": "Detail 9 choice c"
          },
          {
            "ref": "d",
            "text": "Detail 9 choice d"
          }
        ],
        "answer": "a",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "i",
              "text": "site-2091174-08",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-10",
        "prompt": "What site-2091174 detail appears at number 10?",
        "justification": "Fixture",
        "family": "MULTIPLE_CHOICE",
        "options": [
          {
            "ref": "a",
            "text": "Detail 10 choice a"
          },
          {
            "ref": "b",
            "text": "Detail 10 choice b"
          },
          {
            "ref": "c",
            "text": "Detail 10 choice c"
          },
          {
            "ref": "d",
            "text": "Detail 10 choice d"
          }
        ],
        "answer": "a",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "j",
              "text": "site-2091174-09",
              "sentence_id": null,
              "context": null
            },
            {
              "paragraph": "a",
              "text": "The register lists site-2091174-00, site-2091174-01, site-2091174-alternate",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      }
    ],
    "rationale": "Offline fixture"
  },
  "scope": [
    "q-a-5"
  ],
  "defects": [
    {
      "stage": "answer_semantics",
      "code": "opportunity_answer_changed",
      "entity": "q-a-5",
      "path": [
        "questions",
        "q-a-5",
        "options"
      ],
      "observed": {
        "slot": "q-a-5",
        "opportunity_id": "o-05",
        "family": "MULTIPLE_CHOICE",
        "approved_opportunity": {
          "concept": "Fixture concept for o-05",
          "reasoning": "Fixture reading operation for o-05",
          "competency": "R01",
          "difficulty": "B1"
        },
        "prompt": "What site-2091174 detail appears at number 5?",
        "options": [
          {
            "id": "option-0c83743eed204ab4efd2c8b07a14b7a9",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
            "text": "Detail 5 choice a with different wording"
          },
          {
            "id": "option-93d2beddc87a26144396a69e894f9da3",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-b96d2265a96fd39dc1c4f5dad5f80c1e",
            "text": "Detail 5 choice d"
          }
        ],
        "keyed_option": {
          "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
          "text": "Detail 5 choice a with different wording"
        },
        "keyed_answer": "option-62b9b398cc04c3774f927b9aef4a1cdf",
        "approved_answer": "Detail 5 choice a",
        "evidence_identifiers": [
          "e1",
          "g1"
        ],
        "authored_evidence": [
          {
            "id": "span-515c3bf9596e9b75186a62a92125721b",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-46a2b5f7f016d965abbfe22feda3f08e",
            "paragraph_ref": "e",
            "sentence_ids": [
              "e1"
            ],
            "start": 19,
            "end": 34,
            "offset_unit": "paragraph_character",
            "text": "site-2091174-04"
          },
          {
            "id": "span-b5f6d7e217a64c5d9a0bed76fb799366",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-dbfdc06ed1503422ba15edbee3ae8794",
            "paragraph_ref": "g",
            "sentence_ids": [
              "g1"
            ],
            "start": 0,
            "end": 34,
            "offset_unit": "paragraph_character",
            "text": "The register lists site-2091174-06"
          }
        ],
        "group_context": null,
        "response_context": {},
        "target_paragraph": null,
        "reason": "The key differs from the scripted fixture answer.",
        "semantic_verdict": "not_equivalent",
        "problem_field": "keyed_option",
        "reviewer_sentence_ids": [
          "e1",
          "g1"
        ]
      },
      "category": "educational",
      "severity": null,
      "expected": "Make the final item express the approved meaning with one grounded answer. Preserve the approved opportunity and the private key.",
      "original": null,
      "actual": {
        "slot": "q-a-5",
        "opportunity_id": "o-05",
        "family": "MULTIPLE_CHOICE",
        "approved_opportunity": {
          "concept": "Fixture concept for o-05",
          "reasoning": "Fixture reading operation for o-05",
          "competency": "R01",
          "difficulty": "B1"
        },
        "prompt": "What site-2091174 detail appears at number 5?",
        "options": [
          {
            "id": "option-0c83743eed204ab4efd2c8b07a14b7a9",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
            "text": "Detail 5 choice a with different wording"
          },
          {
            "id": "option-93d2beddc87a26144396a69e894f9da3",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-b96d2265a96fd39dc1c4f5dad5f80c1e",
            "text": "Detail 5 choice d"
          }
        ],
        "keyed_option": {
          "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
          "text": "Detail 5 choice a with different wording"
        },
        "keyed_answer": "option-62b9b398cc04c3774f927b9aef4a1cdf",
        "approved_answer": "Detail 5 choice a",
        "evidence_identifiers": [
          "e1",
          "g1"
        ],
        "authored_evidence": [
          {
            "id": "span-515c3bf9596e9b75186a62a92125721b",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-46a2b5f7f016d965abbfe22feda3f08e",
            "paragraph_ref": "e",
            "sentence_ids": [
              "e1"
            ],
            "start": 19,
            "end": 34,
            "offset_unit": "paragraph_character",
            "text": "site-2091174-04"
          },
          {
            "id": "span-b5f6d7e217a64c5d9a0bed76fb799366",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-dbfdc06ed1503422ba15edbee3ae8794",
            "paragraph_ref": "g",
            "sentence_ids": [
              "g1"
            ],
            "start": 0,
            "end": 34,
            "offset_unit": "paragraph_character",
            "text": "The register lists site-2091174-06"
          }
        ],
        "group_context": null,
        "response_context": {},
        "target_paragraph": null,
        "reason": "The key differs from the scripted fixture answer.",
        "semantic_verdict": "not_equivalent",
        "problem_field": "keyed_option",
        "reviewer_sentence_ids": [
          "e1",
          "g1"
        ]
      },
      "rejection_code": "opportunity_answer_changed",
      "competency": "R01",
      "required_correction": "Make the final item express the approved meaning with one grounded answer. Preserve the approved opportunity and the private key.",
      "immutable_fields": [
        "passage",
        "paragraph_ids",
        "sentence_ids",
        "group_banks",
        "question_ids",
        "allocation",
        "unaffected_slots",
        "passage_version",
        "blueprint_version",
        "blueprint_hash",
        "competency",
        "difficulty",
        "unaffected_keys",
        "unaffected_evidence",
        "approved_opportunity",
        "private_key"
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
        "j",
        "k",
        "a1",
        "a2",
        "a3",
        "a4",
        "a5",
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
        "i1",
        "i2",
        "i3",
        "i4",
        "i5",
        "j1",
        "j2",
        "j3",
        "j4",
        "j5",
        "j6",
        "k1",
        "k2",
        "k3",
        "k4",
        "k5"
      ],
      "passage_context": {
        "passage": "passage-a",
        "question_prompt": "What site-2091174 detail appears at number 5?",
        "paragraphs": [
          {
            "ref": "e",
            "text": "The register lists site-2091174-04. 6628351: A month earlier, these changes would have seemed impossible to everyone in the room. 3369549: A month earlier, these changes would have seemed impossible to everyone in the room. 2042370: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 7698059: People agreed to keep detailed records and come back before the end of the month. 9642127 7521527"
          },
          {
            "ref": "g",
            "text": "The register lists site-2091174-06. 9001087: When the rain stopped, the younger volunteers carried every box back inside. 5410927: People agreed to keep detailed records and come back before the end of the month. 7250752: Several neighbours hoped to share the equipment, although the old timetable made that hard. 968062: At first, the application arrived in a sealed envelope that someone left by the main door. 8165111 838588 937200"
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
      "question_id": "unit-d83f6ee974652c515661b0d63bf1e424",
      "slot_id": "q-a-5",
      "family": "MULTIPLE_CHOICE",
      "difficulty": "B1",
      "defective_field": [
        "options"
      ],
      "reviewer_explanation": "The key differs from the scripted fixture answer.",
      "supporting_evidence": {
        "author": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "e",
              "text": "site-2091174-04",
              "sentence_id": null,
              "context": null
            },
            {
              "paragraph": "g",
              "text": "The register lists site-2091174-06",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        },
        "independent": [
          "e1",
          "g1"
        ]
      },
      "repair_action": "restore_answer_in_context",
      "editable_fields": [
        [
          "prompt"
        ],
        [
          "options",
          "a"
        ]
      ],
      "repair_scope": [
        "q-a-5"
      ],
      "rejected_content": {
        "slot": "q-a-5",
        "prompt": "What site-2091174 detail appears at number 5?",
        "justification": "Fixture",
        "family": "MULTIPLE_CHOICE",
        "options": [
          {
            "ref": "a",
            "text": "Detail 5 choice a with different wording"
          },
          {
            "ref": "b",
            "text": "Detail 5 choice b"
          },
          {
            "ref": "c",
            "text": "Detail 5 choice c"
          },
          {
            "ref": "d",
            "text": "Detail 5 choice d"
          }
        ],
        "answer": "a",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "e",
              "text": "site-2091174-04",
              "sentence_id": null,
              "context": null
            },
            {
              "paragraph": "g",
              "text": "The register lists site-2091174-06",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      "opportunity_id": "o-05"
    }
  ],
  "frozen_passage_fingerprint": "e326ce328cf763c0d02344209c4303764ae5d78eeffd1d3849aeee0a3642e786"
}
```

### 2026-12-31 04:29:24 +0330 · refine · operation-started

[Event 64](events/000064-20261231-042924+0330-refine-operation-started.json)

```
{
  "module_id": "b9f56c2d-6664-44eb-ab8f-53d7b21ff7b9",
  "operation": "refine",
  "request": {
    "_candidate_id": "b9f56c2d-6664-44eb-ab8f-53d7b21ff7b9",
    "slots": [
      {
        "slot": "passage-a",
        "band": "B2",
        "genre": "opinion_article",
        "topic": "technology in daily life",
        "purpose": "information_and_argument",
        "words": {
          "min": 600,
          "max": 950,
          "target": 750
        },
        "questions": [
          {
            "slot": "q-a-5",
            "family": "MULTIPLE_CHOICE",
            "competency": "R01",
            "difficulty": "B1",
            "opportunity_id": "o-05"
          }
        ],
        "word_budget": [
          55,
          86
        ],
        "groups": [],
        "paragraphs": {
          "min": 7,
          "max": 11
        },
        "complexity": "Include accessible explicit details throughout the passage alongside nuanced claims, qualifications and perspectives that support C1 and C2 reading demands."
      }
    ],
    "skill_version": "2.6.0",
    "previous_content": [],
    "defects": [
      {
        "stage": "answer_semantics",
        "code": "opportunity_answer_changed",
        "entity": "q-a-5",
        "path": [
          "questions",
          "q-a-5",
          "options"
        ],
        "observed": {
          "slot": "q-a-5",
          "opportunity_id": "o-05",
          "family": "MULTIPLE_CHOICE",
          "approved_opportunity": {
            "concept": "Fixture concept for o-05",
            "reasoning": "Fixture reading operation for o-05",
            "competency": "R01",
            "difficulty": "B1"
          },
          "prompt": "What site-2091174 detail appears at number 5?",
          "options": [
            {
              "id": "option-0c83743eed204ab4efd2c8b07a14b7a9",
              "text": "Detail 5 choice b"
            },
            {
              "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
              "text": "Detail 5 choice a with different wording"
            },
            {
              "id": "option-93d2beddc87a26144396a69e894f9da3",
              "text": "Detail 5 choice c"
            },
            {
              "id": "option-b96d2265a96fd39dc1c4f5dad5f80c1e",
              "text": "Detail 5 choice d"
            }
          ],
          "keyed_option": {
            "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
            "text": "Detail 5 choice a with different wording"
          },
          "keyed_answer": "option-62b9b398cc04c3774f927b9aef4a1cdf",
          "approved_answer": "Detail 5 choice a",
          "evidence_identifiers": [
            "e1",
            "g1"
          ],
          "authored_evidence": [
            {
              "id": "span-515c3bf9596e9b75186a62a92125721b",
              "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
              "paragraph_id": "para-46a2b5f7f016d965abbfe22feda3f08e",
              "paragraph_ref": "e",
              "sentence_ids": [
                "e1"
              ],
              "start": 19,
              "end": 34,
              "offset_unit": "paragraph_character",
              "text": "site-2091174-04"
            },
            {
              "id": "span-b5f6d7e217a64c5d9a0bed76fb799366",
              "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
              "paragraph_id": "para-dbfdc06ed1503422ba15edbee3ae8794",
              "paragraph_ref": "g",
              "sentence_ids": [
                "g1"
              ],
              "start": 0,
              "end": 34,
              "offset_unit": "paragraph_character",
              "text": "The register lists site-2091174-06"
            }
          ],
          "group_context": null,
          "response_context": {},
          "target_paragraph": null,
          "reason": "The key differs from the scripted fixture answer.",
          "semantic_verdict": "not_equivalent",
          "problem_field": "keyed_option",
          "reviewer_sentence_ids": [
            "e1",
            "g1"
          ]
        },
        "category": "educational",
        "severity": null,
        "expected": "Make the final item express the approved meaning with one grounded answer. Preserve the approved opportunity and the private key.",
        "original": null,
        "actual": {
          "slot": "q-a-5",
          "opportunity_id": "o-05",
          "family": "MULTIPLE_CHOICE",
          "approved_opportunity": {
            "concept": "Fixture concept for o-05",
            "reasoning": "Fixture reading operation for o-05",
            "competency": "R01",
            "difficulty": "B1"
          },
          "prompt": "What site-2091174 detail appears at number 5?",
          "options": [
            {
              "id": "option-0c83743eed204ab4efd2c8b07a14b7a9",
              "text": "Detail 5 choice b"
            },
            {
              "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
              "text": "Detail 5 choice a with different wording"
            },
            {
              "id": "option-93d2beddc87a26144396a69e894f9da3",
              "text": "Detail 5 choice c"
            },
            {
              "id": "option-b96d2265a96fd39dc1c4f5dad5f80c1e",
              "text": "Detail 5 choice d"
            }
          ],
          "keyed_option": {
            "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
            "text": "Detail 5 choice a with different wording"
          },
          "keyed_answer": "option-62b9b398cc04c3774f927b9aef4a1cdf",
          "approved_answer": "Detail 5 choice a",
          "evidence_identifiers": [
            "e1",
            "g1"
          ],
          "authored_evidence": [
            {
              "id": "span-515c3bf9596e9b75186a62a92125721b",
              "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
              "paragraph_id": "para-46a2b5f7f016d965abbfe22feda3f08e",
              "paragraph_ref": "e",
              "sentence_ids": [
                "e1"
              ],
              "start": 19,
              "end": 34,
              "offset_unit": "paragraph_character",
              "text": "site-2091174-04"
            },
            {
              "id": "span-b5f6d7e217a64c5d9a0bed76fb799366",
              "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
              "paragraph_id": "para-dbfdc06ed1503422ba15edbee3ae8794",
              "paragraph_ref": "g",
              "sentence_ids": [
                "g1"
              ],
              "start": 0,
              "end": 34,
              "offset_unit": "paragraph_character",
              "text": "The register lists site-2091174-06"
            }
          ],
          "group_context": null,
          "response_context": {},
          "target_paragraph": null,
          "reason": "The key differs from the scripted fixture answer.",
          "semantic_verdict": "not_equivalent",
          "problem_field": "keyed_option",
          "reviewer_sentence_ids": [
            "e1",
            "g1"
          ]
        },
        "rejection_code": "opportunity_answer_changed",
        "competency": "R01",
        "required_correction": "Make the final item express the approved meaning with one grounded answer. Preserve the approved opportunity and the private key.",
        "immutable_fields": [
          "passage",
          "paragraph_ids",
          "sentence_ids",
          "group_banks",
          "question_ids",
          "allocation",
          "unaffected_slots",
          "passage_version",
          "blueprint_version",
          "blueprint_hash",
          "competency",
          "difficulty",
          "unaffected_keys",
          "unaffected_evidence",
          "approved_opportunity",
          "private_key"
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
          "j",
          "k",
          "a1",
          "a2",
          "a3",
          "a4",
          "a5",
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
          "i1",
          "i2",
          "i3",
          "i4",
          "i5",
          "j1",
          "j2",
          "j3",
          "j4",
          "j5",
          "j6",
          "k1",
          "k2",
          "k3",
          "k4",
          "k5"
        ],
        "passage_context": {
          "passage": "passage-a",
          "question_prompt": "What site-2091174 detail appears at number 5?",
          "paragraphs": [
            {
              "ref": "e",
              "text": "The register lists site-2091174-04. 6628351: A month earlier, these changes would have seemed impossible to everyone in the room. 3369549: A month earlier, these changes would have seemed impossible to everyone in the room. 2042370: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 7698059: People agreed to keep detailed records and come back before the end of the month. 9642127 7521527"
            },
            {
              "ref": "g",
              "text": "The register lists site-2091174-06. 9001087: When the rain stopped, the younger volunteers carried every box back inside. 5410927: People agreed to keep detailed records and come back before the end of the month. 7250752: Several neighbours hoped to share the equipment, although the old timetable made that hard. 968062: At first, the application arrived in a sealed envelope that someone left by the main door. 8165111 838588 937200"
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
        "question_id": "unit-d83f6ee974652c515661b0d63bf1e424",
        "slot_id": "q-a-5",
        "family": "MULTIPLE_CHOICE",
        "difficulty": "B1",
        "defective_field": [
          "options"
        ],
        "reviewer_explanation": "The key differs from the scripted fixture answer.",
        "supporting_evidence": {
          "author": {
            "kind": "text",
            "anchors": [
              {
                "paragraph": "e",
                "text": "site-2091174-04",
                "sentence_id": null,
                "context": null
              },
              {
                "paragraph": "g",
                "text": "The register lists site-2091174-06",
                "sentence_id": null,
                "context": null
              }
            ],
            "sentence_ids": []
          },
          "independent": [
            "e1",
            "g1"
          ]
        },
        "repair_action": "restore_answer_in_context",
        "editable_fields": [
          [
            "prompt"
          ],
          [
            "options",
            "a"
          ]
        ],
        "repair_scope": [
          "q-a-5"
        ],
        "rejected_content": {
          "slot": "q-a-5",
          "prompt": "What site-2091174 detail appears at number 5?",
          "justification": "Fixture",
          "family": "MULTIPLE_CHOICE",
          "options": [
            {
              "ref": "a",
              "text": "Detail 5 choice a with different wording"
            },
            {
              "ref": "b",
              "text": "Detail 5 choice b"
            },
            {
              "ref": "c",
              "text": "Detail 5 choice c"
            },
            {
              "ref": "d",
              "text": "Detail 5 choice d"
            }
          ],
          "answer": "a",
          "evidence": {
            "kind": "text",
            "anchors": [
              {
                "paragraph": "e",
                "text": "site-2091174-04",
                "sentence_id": null,
                "context": null
              },
              {
                "paragraph": "g",
                "text": "The register lists site-2091174-06",
                "sentence_id": null,
                "context": null
              }
            ],
            "sentence_ids": []
          }
        },
        "opportunity_id": "o-05"
      }
    ],
    "previous_draft": {
      "passages": [
        {
          "slot": "passage-a",
          "title": "site-2091174",
          "paragraphs": [
            {
              "ref": "a",
              "text": "The register lists site-2091174-00, site-2091174-01, site-2091174-alternate. 737168: One director worried that changing the entrance would make the building harder to find. 7970196: Older visitors wanted a bench beside the water so they could rest during the walk. 8637732: The new assistant was patient with callers and always let them explain what had happened. 2875501 3803298 6136698 1223997 6568454 3477864 8309618 5421271 3521166 407465 3759172 3433465 2057505 328949 1364812"
            },
            {
              "ref": "b",
              "text": "The register lists site-2091174-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 1515900: One director worried that changing the entrance would make the building harder to find. 9135288: When the rain stopped, the younger volunteers carried every box back inside. 9139341: One director worried that changing the entrance would make the building harder to find. 3582096 1431594 4084525 9814601 4553680 8289524"
            },
            {
              "ref": "c",
              "text": "The register lists site-2091174-02. 1684606: The manager cancelled the appointment and put the newspapers back on their original shelf. 59804: A month earlier, these changes would have seemed impossible to everyone in the room. 9014323: The new assistant was patient with callers and always let them explain what had happened. 7590165: The new assistant was patient with callers and always let them explain what had happened. 7458552 7863060"
            },
            {
              "ref": "d",
              "text": "The register lists site-2091174-03. 2877511: Older visitors wanted a bench beside the water so they could rest during the walk. 5638187: At first, the application arrived in a sealed envelope that someone left by the main door. 4926944: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 8820540 5214118 7749007 6570648 1398631 8150832 1443610 9099080 4653944 99189 8879581 3833929 9425853 4394406 6800373"
            },
            {
              "ref": "e",
              "text": "The register lists site-2091174-04. 6628351: A month earlier, these changes would have seemed impossible to everyone in the room. 3369549: A month earlier, these changes would have seemed impossible to everyone in the room. 2042370: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 7698059: People agreed to keep detailed records and come back before the end of the month. 9642127 7521527"
            },
            {
              "ref": "f",
              "text": "The register lists site-2091174-05. 5350099: Older visitors wanted a bench beside the water so they could rest during the walk. 5574053: The new assistant was patient with callers and always let them explain what had happened. 1793761: The night staff disagreed with the decision and asked the director to leave the gate open. 9033623 3983970 9104006 2451269 3211721 9569410 4511983 6084657 4019185 592981 9842310 5150966 1733376 6744291 2011816"
            },
            {
              "ref": "g",
              "text": "The register lists site-2091174-06. 9001087: When the rain stopped, the younger volunteers carried every box back inside. 5410927: People agreed to keep detailed records and come back before the end of the month. 7250752: Several neighbours hoped to share the equipment, although the old timetable made that hard. 968062: At first, the application arrived in a sealed envelope that someone left by the main door. 8165111 838588 937200"
            },
            {
              "ref": "h",
              "text": "The register lists site-2091174-07. 8607846: During the second visit, each child received a card with a picture of the garden. 2999970: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 9631156: During the second visit, each child received a card with a picture of the garden. 2181198 9716769 2346178 7935191 2122454 5804361 4732723 521025 5094031 8076901 5753385 4268708 1710619 5170186 6647832 4245842"
            },
            {
              "ref": "i",
              "text": "The register lists site-2091174-08. 4294199: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9554008: One director worried that changing the entrance would make the building harder to find. 5211494: The night staff disagreed with the decision and asked the director to leave the gate open. 5426174 379184 3214229 6232054 1386374 1079898 4185845 3240322 5199168 2969995 9562470 2374671 2297594 9487501 4150992 4793873 3992584"
            },
            {
              "ref": "j",
              "text": "The register lists site-2091174-09. 1741336: After lunch, visitors could examine the notes next to the window near the staircase. 4281875: Before the holidays, the committee asked residents to write one observation on a postcard. 8441156: Several neighbours hoped to share the equipment, although the old timetable made that hard. 6869352: One director worried that changing the entrance would make the building harder to find. 9624963 7423690 2756370 7882514"
            },
            {
              "ref": "k",
              "text": "The register lists site-2091174-10. 8461227: At first, the application arrived in a sealed envelope that someone left by the main door. 6090982: A month earlier, these changes would have seemed impossible to everyone in the room. 9635889: During the second visit, each child received a card with a picture of the garden. 8525837 2174551 4338787 3826931 921355 7858551 8107112 6221757 3539275 2630569 349220 8484466 9052088 2411844 1856718 6972286"
            }
          ],
          "groups": []
        }
      ],
      "questions": [
        {
          "slot": "q-a-5",
          "prompt": "What site-2091174 detail appears at number 5?",
          "justification": "Fixture",
          "family": "MULTIPLE_CHOICE",
          "options": [
            {
              "ref": "a",
              "text": "Detail 5 choice a with different wording"
            },
            {
              "ref": "b",
              "text": "Detail 5 choice b"
            },
            {
              "ref": "c",
              "text": "Detail 5 choice c"
            },
            {
              "ref": "d",
              "text": "Detail 5 choice d"
            }
          ],
          "answer": "a",
          "evidence": {
            "kind": "text",
            "anchors": [
              {
                "paragraph": "e",
                "text": "site-2091174-04",
                "sentence_id": null,
                "context": null
              },
              {
                "paragraph": "g",
                "text": "The register lists site-2091174-06",
                "sentence_id": null,
                "context": null
              }
            ],
            "sentence_ids": []
          }
        }
      ]
    },
    "repair_scope": [
      "q-a-5"
    ],
    "question_dependencies": [],
    "question_blueprints": [
      {
        "slot": "q-a-5",
        "opportunity_id": "o-05",
        "family": "MULTIPLE_CHOICE",
        "competency": "R01",
        "difficulty": "B1",
        "tested_concept": "Fixture concept for o-05",
        "required_reasoning": "Fixture reading operation for o-05",
        "correct_answer": "Detail 5 choice a",
        "supporting_sentence_ids": [
          "e1",
          "g1"
        ],
        "reading_scope": {
          "mode": "whole_passage",
          "paragraph_refs": [
            "a",
            "b",
            "c",
            "d",
            "e",
            "f",
            "g",
            "h",
            "i",
            "j",
            "k"
          ]
        },
        "distractor_difficulty": "Reasonable alternatives requiring attention to nearby context."
      }
    ],
    "approved_references": [],
    "sentences": [
      {
        "ref": "a",
        "text": "[a1] The register lists site-2091174-00, site-2091174-01, site-2091174-alternate. [a2] 737168: One director worried that changing the entrance would make the building harder to find. [a3] 7970196: Older visitors wanted a bench beside the water so they could rest during the walk. [a4] 8637732: The new assistant was patient with callers and always let them explain what had happened. [a5] 2875501 3803298 6136698 1223997 6568454 3477864 8309618 5421271 3521166 407465 3759172 3433465 2057505 328949 1364812"
      },
      {
        "ref": "b",
        "text": "[b1] The register lists site-2091174-03. [b2] It is open. [b3] The cabinet and the ledger are locked, and the noticeboard is covered. [b4] 1515900: One director worried that changing the entrance would make the building harder to find. [b5] 9135288: When the rain stopped, the younger volunteers carried every box back inside. [b6] 9139341: One director worried that changing the entrance would make the building harder to find. [b7] 3582096 1431594 4084525 9814601 4553680 8289524"
      },
      {
        "ref": "c",
        "text": "[c1] The register lists site-2091174-02. [c2] 1684606: The manager cancelled the appointment and put the newspapers back on their original shelf. [c3] 59804: A month earlier, these changes would have seemed impossible to everyone in the room. [c4] 9014323: The new assistant was patient with callers and always let them explain what had happened. [c5] 7590165: The new assistant was patient with callers and always let them explain what had happened. [c6] 7458552 7863060"
      },
      {
        "ref": "d",
        "text": "[d1] The register lists site-2091174-03. [d2] 2877511: Older visitors wanted a bench beside the water so they could rest during the walk. [d3] 5638187: At first, the application arrived in a sealed envelope that someone left by the main door. [d4] 4926944: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. [d5] 8820540 5214118 7749007 6570648 1398631 8150832 1443610 9099080 4653944 99189 8879581 3833929 9425853 4394406 6800373"
      },
      {
        "ref": "e",
        "text": "[e1] The register lists site-2091174-04. [e2] 6628351: A month earlier, these changes would have seemed impossible to everyone in the room. [e3] 3369549: A month earlier, these changes would have seemed impossible to everyone in the room. [e4] 2042370: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. [e5] 7698059: People agreed to keep detailed records and come back before the end of the month. [e6] 9642127 7521527"
      },
      {
        "ref": "f",
        "text": "[f1] The register lists site-2091174-05. [f2] 5350099: Older visitors wanted a bench beside the water so they could rest during the walk. [f3] 5574053: The new assistant was patient with callers and always let them explain what had happened. [f4] 1793761: The night staff disagreed with the decision and asked the director to leave the gate open. [f5] 9033623 3983970 9104006 2451269 3211721 9569410 4511983 6084657 4019185 592981 9842310 5150966 1733376 6744291 2011816"
      },
      {
        "ref": "g",
        "text": "[g1] The register lists site-2091174-06. [g2] 9001087: When the rain stopped, the younger volunteers carried every box back inside. [g3] 5410927: People agreed to keep detailed records and come back before the end of the month. [g4] 7250752: Several neighbours hoped to share the equipment, although the old timetable made that hard. [g5] 968062: At first, the application arrived in a sealed envelope that someone left by the main door. [g6] 8165111 838588 937200"
      },
      {
        "ref": "h",
        "text": "[h1] The register lists site-2091174-07. [h2] 8607846: During the second visit, each child received a card with a picture of the garden. [h3] 2999970: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. [h4] 9631156: During the second visit, each child received a card with a picture of the garden. [h5] 2181198 9716769 2346178 7935191 2122454 5804361 4732723 521025 5094031 8076901 5753385 4268708 1710619 5170186 6647832 4245842"
      },
      {
        "ref": "i",
        "text": "[i1] The register lists site-2091174-08. [i2] 4294199: Several neighbours hoped to share the equipment, although the old timetable made that hard. [i3] 9554008: One director worried that changing the entrance would make the building harder to find. [i4] 5211494: The night staff disagreed with the decision and asked the director to leave the gate open. [i5] 5426174 379184 3214229 6232054 1386374 1079898 4185845 3240322 5199168 2969995 9562470 2374671 2297594 9487501 4150992 4793873 3992584"
      },
      {
        "ref": "j",
        "text": "[j1] The register lists site-2091174-09. [j2] 1741336: After lunch, visitors could examine the notes next to the window near the staircase. [j3] 4281875: Before the holidays, the committee asked residents to write one observation on a postcard. [j4] 8441156: Several neighbours hoped to share the equipment, although the old timetable made that hard. [j5] 6869352: One director worried that changing the entrance would make the building harder to find. [j6] 9624963 7423690 2756370 7882514"
      },
      {
        "ref": "k",
        "text": "[k1] The register lists site-2091174-10. [k2] 8461227: At first, the application arrived in a sealed envelope that someone left by the main door. [k3] 6090982: A month earlier, these changes would have seemed impossible to everyone in the room. [k4] 9635889: During the second visit, each child received a card with a picture of the garden. [k5] 8525837 2174551 4338787 3826931 921355 7858551 8107112 6221757 3539275 2630569 349220 8484466 9052088 2411844 1856718 6972286"
      }
    ],
    "passage_version": "fb44b6333baf3df6a5baa933b71f0cbfea589139bfb7eabe8f367044797aa6ec",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 76,
        "text": "The register lists site-2091174-00, site-2091174-01, site-2091174-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 77,
        "end": 172,
        "text": "737168: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 173,
        "end": 264,
        "text": "7970196: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 265,
        "end": 363,
        "text": "8637732: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 364,
        "end": 481,
        "text": "2875501 3803298 6136698 1223997 6568454 3477864 8309618 5421271 3521166 407465 3759172 3433465 2057505 328949 1364812"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-03."
      },
      {
        "id": "b2",
        "paragraph": "b",
        "start": 36,
        "end": 47,
        "text": "It is open."
      },
      {
        "id": "b3",
        "paragraph": "b",
        "start": 48,
        "end": 118,
        "text": "The cabinet and the ledger are locked, and the noticeboard is covered."
      },
      {
        "id": "b4",
        "paragraph": "b",
        "start": 119,
        "end": 215,
        "text": "1515900: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 216,
        "end": 301,
        "text": "9135288: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 302,
        "end": 398,
        "text": "9139341: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 399,
        "end": 446,
        "text": "3582096 1431594 4084525 9814601 4553680 8289524"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 36,
        "end": 135,
        "text": "1684606: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 136,
        "end": 227,
        "text": "59804: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 228,
        "end": 326,
        "text": "9014323: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 327,
        "end": 425,
        "text": "7590165: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 426,
        "end": 441,
        "text": "7458552 7863060"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 36,
        "end": 127,
        "text": "2877511: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 128,
        "end": 227,
        "text": "5638187: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 228,
        "end": 326,
        "text": "4926944: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 327,
        "end": 444,
        "text": "8820540 5214118 7749007 6570648 1398631 8150832 1443610 9099080 4653944 99189 8879581 3833929 9425853 4394406 6800373"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 36,
        "end": 129,
        "text": "6628351: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 130,
        "end": 223,
        "text": "3369549: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 224,
        "end": 322,
        "text": "2042370: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 323,
        "end": 413,
        "text": "7698059: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "e6",
        "paragraph": "e",
        "start": 414,
        "end": 429,
        "text": "9642127 7521527"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 36,
        "end": 127,
        "text": "5350099: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 128,
        "end": 226,
        "text": "5574053: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 227,
        "end": 326,
        "text": "1793761: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 327,
        "end": 445,
        "text": "9033623 3983970 9104006 2451269 3211721 9569410 4511983 6084657 4019185 592981 9842310 5150966 1733376 6744291 2011816"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 36,
        "end": 121,
        "text": "9001087: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 122,
        "end": 212,
        "text": "5410927: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 213,
        "end": 313,
        "text": "7250752: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 314,
        "end": 412,
        "text": "968062: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "start": 413,
        "end": 434,
        "text": "8165111 838588 937200"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 36,
        "end": 126,
        "text": "8607846: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 127,
        "end": 225,
        "text": "2999970: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 226,
        "end": 316,
        "text": "9631156: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 317,
        "end": 443,
        "text": "2181198 9716769 2346178 7935191 2122454 5804361 4732723 521025 5094031 8076901 5753385 4268708 1710619 5170186 6647832 4245842"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 36,
        "end": 136,
        "text": "4294199: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 137,
        "end": 233,
        "text": "9554008: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 234,
        "end": 333,
        "text": "5211494: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 334,
        "end": 468,
        "text": "5426174 379184 3214229 6232054 1386374 1079898 4185845 3240322 5199168 2969995 9562470 2374671 2297594 9487501 4150992 4793873 3992584"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "start": 36,
        "end": 129,
        "text": "1741336: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "start": 130,
        "end": 229,
        "text": "4281875: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "start": 230,
        "end": 330,
        "text": "8441156: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "start": 331,
        "end": 427,
        "text": "6869352: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "j6",
        "paragraph": "j",
        "start": 428,
        "end": 459,
        "text": "9624963 7423690 2756370 7882514"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "start": 36,
        "end": 135,
        "text": "8461227: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "start": 136,
        "end": 229,
        "text": "6090982: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "start": 230,
        "end": 320,
        "text": "9635889: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "start": 321,
        "end": 446,
        "text": "8525837 2174551 4338787 3826931 921355 7858551 8107112 6221757 3539275 2630569 349220 8484466 9052088 2411844 1856718 6972286"
      }
    ]
  }
}
```

### 2026-12-31 04:29:24 +0330 · refine · decoded-response

[Event 65](events/000065-20261231-042924+0330-refine-decoded-response.json)

```
{
  "questions": {
    "q-a-5": {
      "slot": "q-a-5",
      "prompt": "What site-2091174 detail appears at number 5?",
      "justification": "Fixture",
      "family": "MULTIPLE_CHOICE",
      "options": [
        {
          "ref": "a",
          "text": "Detail 5 choice a with different wording again"
        },
        {
          "ref": "b",
          "text": "Detail 5 choice b"
        },
        {
          "ref": "c",
          "text": "Detail 5 choice c"
        },
        {
          "ref": "d",
          "text": "Detail 5 choice d"
        }
      ],
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "e",
            "text": "site-2091174-04",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "g",
            "text": "The register lists site-2091174-06",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    }
  }
}
```

### 2026-12-31 04:29:24 +0330 · refine · validated-response

[Event 66](events/000066-20261231-042924+0330-refine-validated-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "site-2091174",
      "paragraphs": [
        {
          "ref": "a",
          "text": "The register lists site-2091174-00, site-2091174-01, site-2091174-alternate. 737168: One director worried that changing the entrance would make the building harder to find. 7970196: Older visitors wanted a bench beside the water so they could rest during the walk. 8637732: The new assistant was patient with callers and always let them explain what had happened. 2875501 3803298 6136698 1223997 6568454 3477864 8309618 5421271 3521166 407465 3759172 3433465 2057505 328949 1364812"
        },
        {
          "ref": "b",
          "text": "The register lists site-2091174-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 1515900: One director worried that changing the entrance would make the building harder to find. 9135288: When the rain stopped, the younger volunteers carried every box back inside. 9139341: One director worried that changing the entrance would make the building harder to find. 3582096 1431594 4084525 9814601 4553680 8289524"
        },
        {
          "ref": "c",
          "text": "The register lists site-2091174-02. 1684606: The manager cancelled the appointment and put the newspapers back on their original shelf. 59804: A month earlier, these changes would have seemed impossible to everyone in the room. 9014323: The new assistant was patient with callers and always let them explain what had happened. 7590165: The new assistant was patient with callers and always let them explain what had happened. 7458552 7863060"
        },
        {
          "ref": "d",
          "text": "The register lists site-2091174-03. 2877511: Older visitors wanted a bench beside the water so they could rest during the walk. 5638187: At first, the application arrived in a sealed envelope that someone left by the main door. 4926944: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 8820540 5214118 7749007 6570648 1398631 8150832 1443610 9099080 4653944 99189 8879581 3833929 9425853 4394406 6800373"
        },
        {
          "ref": "e",
          "text": "The register lists site-2091174-04. 6628351: A month earlier, these changes would have seemed impossible to everyone in the room. 3369549: A month earlier, these changes would have seemed impossible to everyone in the room. 2042370: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 7698059: People agreed to keep detailed records and come back before the end of the month. 9642127 7521527"
        },
        {
          "ref": "f",
          "text": "The register lists site-2091174-05. 5350099: Older visitors wanted a bench beside the water so they could rest during the walk. 5574053: The new assistant was patient with callers and always let them explain what had happened. 1793761: The night staff disagreed with the decision and asked the director to leave the gate open. 9033623 3983970 9104006 2451269 3211721 9569410 4511983 6084657 4019185 592981 9842310 5150966 1733376 6744291 2011816"
        },
        {
          "ref": "g",
          "text": "The register lists site-2091174-06. 9001087: When the rain stopped, the younger volunteers carried every box back inside. 5410927: People agreed to keep detailed records and come back before the end of the month. 7250752: Several neighbours hoped to share the equipment, although the old timetable made that hard. 968062: At first, the application arrived in a sealed envelope that someone left by the main door. 8165111 838588 937200"
        },
        {
          "ref": "h",
          "text": "The register lists site-2091174-07. 8607846: During the second visit, each child received a card with a picture of the garden. 2999970: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 9631156: During the second visit, each child received a card with a picture of the garden. 2181198 9716769 2346178 7935191 2122454 5804361 4732723 521025 5094031 8076901 5753385 4268708 1710619 5170186 6647832 4245842"
        },
        {
          "ref": "i",
          "text": "The register lists site-2091174-08. 4294199: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9554008: One director worried that changing the entrance would make the building harder to find. 5211494: The night staff disagreed with the decision and asked the director to leave the gate open. 5426174 379184 3214229 6232054 1386374 1079898 4185845 3240322 5199168 2969995 9562470 2374671 2297594 9487501 4150992 4793873 3992584"
        },
        {
          "ref": "j",
          "text": "The register lists site-2091174-09. 1741336: After lunch, visitors could examine the notes next to the window near the staircase. 4281875: Before the holidays, the committee asked residents to write one observation on a postcard. 8441156: Several neighbours hoped to share the equipment, although the old timetable made that hard. 6869352: One director worried that changing the entrance would make the building harder to find. 9624963 7423690 2756370 7882514"
        },
        {
          "ref": "k",
          "text": "The register lists site-2091174-10. 8461227: At first, the application arrived in a sealed envelope that someone left by the main door. 6090982: A month earlier, these changes would have seemed impossible to everyone in the room. 9635889: During the second visit, each child received a card with a picture of the garden. 8525837 2174551 4338787 3826931 921355 7858551 8107112 6221757 3539275 2630569 349220 8484466 9052088 2411844 1856718 6972286"
        }
      ],
      "groups": [
        {
          "ref": "g-a",
          "instructions": "Complete the task.",
          "headers": "[redacted]",
          "reuse": false,
          "options": [
            {
              "ref": "a",
              "text": "Endings option a"
            },
            {
              "ref": "b",
              "text": "Endings option b"
            },
            {
              "ref": "c",
              "text": "Endings option c"
            },
            {
              "ref": "d",
              "text": "Endings option d"
            }
          ]
        }
      ]
    }
  ],
  "questions": [
    {
      "slot": "q-a-1",
      "prompt": "What site-2091174 detail appears at number 1?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-2091174-00"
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
            "text": "site-2091174-00",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-2",
      "prompt": "What site-2091174 detail appears at number 2?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-2091174-01"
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
            "text": "site-2091174-01",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-3",
      "prompt": "What site-2091174 detail appears at number 3?",
      "justification": "Fixture",
      "family": "VOCABULARY_IN_CONTEXT",
      "options": [
        {
          "ref": "a",
          "text": "Detail 3 choice a"
        },
        {
          "ref": "b",
          "text": "Detail 3 choice b"
        },
        {
          "ref": "c",
          "text": "Detail 3 choice c"
        },
        {
          "ref": "d",
          "text": "Detail 3 choice d"
        }
      ],
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "c",
            "text": "site-2091174-02",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-4",
      "prompt": "What site-2091174 detail appears at number 4?",
      "justification": "Fixture",
      "family": "REFERENCE_IDENTIFICATION",
      "candidate_id": "s-498a4549c12425ddce56a3dfe04761",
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
        "text": "It",
        "sentence_id": null,
        "context": null
      },
      "referent": {
        "paragraph": "b",
        "text": "The register",
        "sentence_id": null,
        "context": null
      },
      "additional_anchors": []
    },
    {
      "slot": "q-a-5",
      "prompt": "What site-2091174 detail appears at number 5?",
      "justification": "Fixture",
      "family": "MULTIPLE_CHOICE",
      "options": [
        {
          "ref": "a",
          "text": "Detail 5 choice a with different wording again"
        },
        {
          "ref": "b",
          "text": "Detail 5 choice b"
        },
        {
          "ref": "c",
          "text": "Detail 5 choice c"
        },
        {
          "ref": "d",
          "text": "Detail 5 choice d"
        }
      ],
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "e",
            "text": "site-2091174-04",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "g",
            "text": "The register lists site-2091174-06",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-6",
      "prompt": "What site-2091174 detail appears at number 6?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "site-2091174-05",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-7",
      "prompt": "What site-2091174 detail appears at number 7?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-2091174-06",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-8",
      "prompt": "What site-2091174 detail appears at number 8?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-2091174-07",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-9",
      "prompt": "What site-2091174 detail appears at number 9?",
      "justification": "Fixture",
      "family": "MULTIPLE_CHOICE",
      "options": [
        {
          "ref": "a",
          "text": "Detail 9 choice a"
        },
        {
          "ref": "b",
          "text": "Detail 9 choice b"
        },
        {
          "ref": "c",
          "text": "Detail 9 choice c"
        },
        {
          "ref": "d",
          "text": "Detail 9 choice d"
        }
      ],
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "i",
            "text": "site-2091174-08",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-10",
      "prompt": "What site-2091174 detail appears at number 10?",
      "justification": "Fixture",
      "family": "MULTIPLE_CHOICE",
      "options": [
        {
          "ref": "a",
          "text": "Detail 10 choice a"
        },
        {
          "ref": "b",
          "text": "Detail 10 choice b"
        },
        {
          "ref": "c",
          "text": "Detail 10 choice c"
        },
        {
          "ref": "d",
          "text": "Detail 10 choice d"
        }
      ],
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "j",
            "text": "site-2091174-09",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "a",
            "text": "The register lists site-2091174-00, site-2091174-01, site-2091174-alternate",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    }
  ],
  "rationale": "Offline fixture"
}
```

### 2026-12-31 04:29:24 +0330 · refine · refinement-validated

[Event 70](events/000070-20261231-042924+0330-refine-refinement-validated.json)

```
{
  "scope": [
    "q-a-5"
  ],
  "changes": [
    {
      "slot": "q-a-5",
      "before": {
        "slot": "q-a-5",
        "prompt": "What site-2091174 detail appears at number 5?",
        "justification": "Fixture",
        "family": "MULTIPLE_CHOICE",
        "options": [
          {
            "ref": "a",
            "text": "Detail 5 choice a with different wording"
          },
          {
            "ref": "b",
            "text": "Detail 5 choice b"
          },
          {
            "ref": "c",
            "text": "Detail 5 choice c"
          },
          {
            "ref": "d",
            "text": "Detail 5 choice d"
          }
        ],
        "answer": "a",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "e",
              "text": "site-2091174-04",
              "sentence_id": null,
              "context": null
            },
            {
              "paragraph": "g",
              "text": "The register lists site-2091174-06",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      "after": {
        "slot": "q-a-5",
        "prompt": "What site-2091174 detail appears at number 5?",
        "justification": "Fixture",
        "family": "MULTIPLE_CHOICE",
        "options": [
          {
            "ref": "a",
            "text": "Detail 5 choice a with different wording again"
          },
          {
            "ref": "b",
            "text": "Detail 5 choice b"
          },
          {
            "ref": "c",
            "text": "Detail 5 choice c"
          },
          {
            "ref": "d",
            "text": "Detail 5 choice d"
          }
        ],
        "answer": "a",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "e",
              "text": "site-2091174-04",
              "sentence_id": null,
              "context": null
            },
            {
              "paragraph": "g",
              "text": "The register lists site-2091174-06",
              "sentence_id": null,
              "context": null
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
    "q-a-6",
    "q-a-7",
    "q-a-8",
    "q-a-9"
  ],
  "frozen_passage_fingerprint": "8ac29a77356fed2b2f18dd4b822c8e4cdc8b1fb169efb24a7186491b6af4522b",
  "requires_fresh_review": true
}
```

### 2026-12-31 04:29:25 +0330 · refine · before-refinement

[Event 93](events/000093-20261231-042925+0330-refine-before-refinement.json)

```
{
  "draft": {
    "passages": [
      {
        "slot": "passage-a",
        "title": "site-2091174",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-2091174-00, site-2091174-01, site-2091174-alternate. 737168: One director worried that changing the entrance would make the building harder to find. 7970196: Older visitors wanted a bench beside the water so they could rest during the walk. 8637732: The new assistant was patient with callers and always let them explain what had happened. 2875501 3803298 6136698 1223997 6568454 3477864 8309618 5421271 3521166 407465 3759172 3433465 2057505 328949 1364812"
          },
          {
            "ref": "b",
            "text": "The register lists site-2091174-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 1515900: One director worried that changing the entrance would make the building harder to find. 9135288: When the rain stopped, the younger volunteers carried every box back inside. 9139341: One director worried that changing the entrance would make the building harder to find. 3582096 1431594 4084525 9814601 4553680 8289524"
          },
          {
            "ref": "c",
            "text": "The register lists site-2091174-02. 1684606: The manager cancelled the appointment and put the newspapers back on their original shelf. 59804: A month earlier, these changes would have seemed impossible to everyone in the room. 9014323: The new assistant was patient with callers and always let them explain what had happened. 7590165: The new assistant was patient with callers and always let them explain what had happened. 7458552 7863060"
          },
          {
            "ref": "d",
            "text": "The register lists site-2091174-03. 2877511: Older visitors wanted a bench beside the water so they could rest during the walk. 5638187: At first, the application arrived in a sealed envelope that someone left by the main door. 4926944: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 8820540 5214118 7749007 6570648 1398631 8150832 1443610 9099080 4653944 99189 8879581 3833929 9425853 4394406 6800373"
          },
          {
            "ref": "e",
            "text": "The register lists site-2091174-04. 6628351: A month earlier, these changes would have seemed impossible to everyone in the room. 3369549: A month earlier, these changes would have seemed impossible to everyone in the room. 2042370: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 7698059: People agreed to keep detailed records and come back before the end of the month. 9642127 7521527"
          },
          {
            "ref": "f",
            "text": "The register lists site-2091174-05. 5350099: Older visitors wanted a bench beside the water so they could rest during the walk. 5574053: The new assistant was patient with callers and always let them explain what had happened. 1793761: The night staff disagreed with the decision and asked the director to leave the gate open. 9033623 3983970 9104006 2451269 3211721 9569410 4511983 6084657 4019185 592981 9842310 5150966 1733376 6744291 2011816"
          },
          {
            "ref": "g",
            "text": "The register lists site-2091174-06. 9001087: When the rain stopped, the younger volunteers carried every box back inside. 5410927: People agreed to keep detailed records and come back before the end of the month. 7250752: Several neighbours hoped to share the equipment, although the old timetable made that hard. 968062: At first, the application arrived in a sealed envelope that someone left by the main door. 8165111 838588 937200"
          },
          {
            "ref": "h",
            "text": "The register lists site-2091174-07. 8607846: During the second visit, each child received a card with a picture of the garden. 2999970: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 9631156: During the second visit, each child received a card with a picture of the garden. 2181198 9716769 2346178 7935191 2122454 5804361 4732723 521025 5094031 8076901 5753385 4268708 1710619 5170186 6647832 4245842"
          },
          {
            "ref": "i",
            "text": "The register lists site-2091174-08. 4294199: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9554008: One director worried that changing the entrance would make the building harder to find. 5211494: The night staff disagreed with the decision and asked the director to leave the gate open. 5426174 379184 3214229 6232054 1386374 1079898 4185845 3240322 5199168 2969995 9562470 2374671 2297594 9487501 4150992 4793873 3992584"
          },
          {
            "ref": "j",
            "text": "The register lists site-2091174-09. 1741336: After lunch, visitors could examine the notes next to the window near the staircase. 4281875: Before the holidays, the committee asked residents to write one observation on a postcard. 8441156: Several neighbours hoped to share the equipment, although the old timetable made that hard. 6869352: One director worried that changing the entrance would make the building harder to find. 9624963 7423690 2756370 7882514"
          },
          {
            "ref": "k",
            "text": "The register lists site-2091174-10. 8461227: At first, the application arrived in a sealed envelope that someone left by the main door. 6090982: A month earlier, these changes would have seemed impossible to everyone in the room. 9635889: During the second visit, each child received a card with a picture of the garden. 8525837 2174551 4338787 3826931 921355 7858551 8107112 6221757 3539275 2630569 349220 8484466 9052088 2411844 1856718 6972286"
          }
        ],
        "groups": [
          {
            "ref": "g-a",
            "instructions": "Complete the task.",
            "headers": "[redacted]",
            "reuse": false,
            "options": [
              {
                "ref": "a",
                "text": "Endings option a"
              },
              {
                "ref": "b",
                "text": "Endings option b"
              },
              {
                "ref": "c",
                "text": "Endings option c"
              },
              {
                "ref": "d",
                "text": "Endings option d"
              }
            ]
          }
        ]
      }
    ],
    "questions": [
      {
        "slot": "q-a-1",
        "prompt": "What site-2091174 detail appears at number 1?",
        "justification": "Fixture",
        "family": "SHORT_ANSWER",
        "answer": [
          "site-2091174-00"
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
              "text": "site-2091174-00",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-2",
        "prompt": "What site-2091174 detail appears at number 2?",
        "justification": "Fixture",
        "family": "SHORT_ANSWER",
        "answer": [
          "site-2091174-01"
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
              "text": "site-2091174-01",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-3",
        "prompt": "What site-2091174 detail appears at number 3?",
        "justification": "Fixture",
        "family": "VOCABULARY_IN_CONTEXT",
        "options": [
          {
            "ref": "a",
            "text": "Detail 3 choice a"
          },
          {
            "ref": "b",
            "text": "Detail 3 choice b"
          },
          {
            "ref": "c",
            "text": "Detail 3 choice c"
          },
          {
            "ref": "d",
            "text": "Detail 3 choice d"
          }
        ],
        "answer": "a",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "c",
              "text": "site-2091174-02",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-4",
        "prompt": "What site-2091174 detail appears at number 4?",
        "justification": "Fixture",
        "family": "REFERENCE_IDENTIFICATION",
        "candidate_id": "s-498a4549c12425ddce56a3dfe04761",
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
          "text": "It",
          "sentence_id": null,
          "context": null
        },
        "referent": {
          "paragraph": "b",
          "text": "The register",
          "sentence_id": null,
          "context": null
        },
        "additional_anchors": []
      },
      {
        "slot": "q-a-5",
        "prompt": "What site-2091174 detail appears at number 5?",
        "justification": "Fixture",
        "family": "MULTIPLE_CHOICE",
        "options": [
          {
            "ref": "a",
            "text": "Detail 5 choice a with different wording again"
          },
          {
            "ref": "b",
            "text": "Detail 5 choice b"
          },
          {
            "ref": "c",
            "text": "Detail 5 choice c"
          },
          {
            "ref": "d",
            "text": "Detail 5 choice d"
          }
        ],
        "answer": "a",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "e",
              "text": "site-2091174-04",
              "sentence_id": null,
              "context": null
            },
            {
              "paragraph": "g",
              "text": "The register lists site-2091174-06",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-6",
        "prompt": "What site-2091174 detail appears at number 6?",
        "justification": "Fixture",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "group": "g-a",
        "answer": "b",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "f",
              "text": "site-2091174-05",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-7",
        "prompt": "What site-2091174 detail appears at number 7?",
        "justification": "Fixture",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "group": "g-a",
        "answer": "c",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "g",
              "text": "site-2091174-06",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-8",
        "prompt": "What site-2091174 detail appears at number 8?",
        "justification": "Fixture",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "group": "g-a",
        "answer": "d",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "h",
              "text": "site-2091174-07",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-9",
        "prompt": "What site-2091174 detail appears at number 9?",
        "justification": "Fixture",
        "family": "MULTIPLE_CHOICE",
        "options": [
          {
            "ref": "a",
            "text": "Detail 9 choice a"
          },
          {
            "ref": "b",
            "text": "Detail 9 choice b"
          },
          {
            "ref": "c",
            "text": "Detail 9 choice c"
          },
          {
            "ref": "d",
            "text": "Detail 9 choice d"
          }
        ],
        "answer": "a",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "i",
              "text": "site-2091174-08",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-10",
        "prompt": "What site-2091174 detail appears at number 10?",
        "justification": "Fixture",
        "family": "MULTIPLE_CHOICE",
        "options": [
          {
            "ref": "a",
            "text": "Detail 10 choice a"
          },
          {
            "ref": "b",
            "text": "Detail 10 choice b"
          },
          {
            "ref": "c",
            "text": "Detail 10 choice c"
          },
          {
            "ref": "d",
            "text": "Detail 10 choice d"
          }
        ],
        "answer": "a",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "j",
              "text": "site-2091174-09",
              "sentence_id": null,
              "context": null
            },
            {
              "paragraph": "a",
              "text": "The register lists site-2091174-00, site-2091174-01, site-2091174-alternate",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      }
    ],
    "rationale": "Offline fixture"
  },
  "scope": [
    "q-a-5"
  ],
  "defects": [
    {
      "stage": "answer_semantics",
      "code": "opportunity_answer_changed",
      "entity": "q-a-5",
      "path": [
        "questions",
        "q-a-5",
        "options"
      ],
      "observed": {
        "slot": "q-a-5",
        "opportunity_id": "o-05",
        "family": "MULTIPLE_CHOICE",
        "approved_opportunity": {
          "concept": "Fixture concept for o-05",
          "reasoning": "Fixture reading operation for o-05",
          "competency": "R01",
          "difficulty": "B1"
        },
        "prompt": "What site-2091174 detail appears at number 5?",
        "options": [
          {
            "id": "option-0c83743eed204ab4efd2c8b07a14b7a9",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
            "text": "Detail 5 choice a with different wording again"
          },
          {
            "id": "option-93d2beddc87a26144396a69e894f9da3",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-b96d2265a96fd39dc1c4f5dad5f80c1e",
            "text": "Detail 5 choice d"
          }
        ],
        "keyed_option": {
          "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
          "text": "Detail 5 choice a with different wording again"
        },
        "keyed_answer": "option-62b9b398cc04c3774f927b9aef4a1cdf",
        "approved_answer": "Detail 5 choice a",
        "evidence_identifiers": [
          "e1",
          "g1"
        ],
        "authored_evidence": [
          {
            "id": "span-515c3bf9596e9b75186a62a92125721b",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-46a2b5f7f016d965abbfe22feda3f08e",
            "paragraph_ref": "e",
            "sentence_ids": [
              "e1"
            ],
            "start": 19,
            "end": 34,
            "offset_unit": "paragraph_character",
            "text": "site-2091174-04"
          },
          {
            "id": "span-b5f6d7e217a64c5d9a0bed76fb799366",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-dbfdc06ed1503422ba15edbee3ae8794",
            "paragraph_ref": "g",
            "sentence_ids": [
              "g1"
            ],
            "start": 0,
            "end": 34,
            "offset_unit": "paragraph_character",
            "text": "The register lists site-2091174-06"
          }
        ],
        "group_context": null,
        "response_context": {},
        "target_paragraph": null,
        "reason": "The key differs from the scripted fixture answer.",
        "semantic_verdict": "not_equivalent",
        "problem_field": "keyed_option",
        "reviewer_sentence_ids": [
          "e1",
          "g1"
        ]
      },
      "category": "educational",
      "severity": null,
      "expected": "Make the final item express the approved meaning with one grounded answer. Preserve the approved opportunity and the private key.",
      "original": null,
      "actual": {
        "slot": "q-a-5",
        "opportunity_id": "o-05",
        "family": "MULTIPLE_CHOICE",
        "approved_opportunity": {
          "concept": "Fixture concept for o-05",
          "reasoning": "Fixture reading operation for o-05",
          "competency": "R01",
          "difficulty": "B1"
        },
        "prompt": "What site-2091174 detail appears at number 5?",
        "options": [
          {
            "id": "option-0c83743eed204ab4efd2c8b07a14b7a9",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
            "text": "Detail 5 choice a with different wording again"
          },
          {
            "id": "option-93d2beddc87a26144396a69e894f9da3",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-b96d2265a96fd39dc1c4f5dad5f80c1e",
            "text": "Detail 5 choice d"
          }
        ],
        "keyed_option": {
          "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
          "text": "Detail 5 choice a with different wording again"
        },
        "keyed_answer": "option-62b9b398cc04c3774f927b9aef4a1cdf",
        "approved_answer": "Detail 5 choice a",
        "evidence_identifiers": [
          "e1",
          "g1"
        ],
        "authored_evidence": [
          {
            "id": "span-515c3bf9596e9b75186a62a92125721b",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-46a2b5f7f016d965abbfe22feda3f08e",
            "paragraph_ref": "e",
            "sentence_ids": [
              "e1"
            ],
            "start": 19,
            "end": 34,
            "offset_unit": "paragraph_character",
            "text": "site-2091174-04"
          },
          {
            "id": "span-b5f6d7e217a64c5d9a0bed76fb799366",
            "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
            "paragraph_id": "para-dbfdc06ed1503422ba15edbee3ae8794",
            "paragraph_ref": "g",
            "sentence_ids": [
              "g1"
            ],
            "start": 0,
            "end": 34,
            "offset_unit": "paragraph_character",
            "text": "The register lists site-2091174-06"
          }
        ],
        "group_context": null,
        "response_context": {},
        "target_paragraph": null,
        "reason": "The key differs from the scripted fixture answer.",
        "semantic_verdict": "not_equivalent",
        "problem_field": "keyed_option",
        "reviewer_sentence_ids": [
          "e1",
          "g1"
        ]
      },
      "rejection_code": "opportunity_answer_changed",
      "competency": "R01",
      "required_correction": "Make the final item express the approved meaning with one grounded answer. Preserve the approved opportunity and the private key.",
      "immutable_fields": [
        "passage",
        "paragraph_ids",
        "sentence_ids",
        "group_banks",
        "question_ids",
        "allocation",
        "unaffected_slots",
        "passage_version",
        "blueprint_version",
        "blueprint_hash",
        "competency",
        "difficulty",
        "unaffected_keys",
        "unaffected_evidence",
        "approved_opportunity",
        "private_key"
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
        "j",
        "k",
        "a1",
        "a2",
        "a3",
        "a4",
        "a5",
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
        "i1",
        "i2",
        "i3",
        "i4",
        "i5",
        "j1",
        "j2",
        "j3",
        "j4",
        "j5",
        "j6",
        "k1",
        "k2",
        "k3",
        "k4",
        "k5"
      ],
      "passage_context": {
        "passage": "passage-a",
        "question_prompt": "What site-2091174 detail appears at number 5?",
        "paragraphs": [
          {
            "ref": "e",
            "text": "The register lists site-2091174-04. 6628351: A month earlier, these changes would have seemed impossible to everyone in the room. 3369549: A month earlier, these changes would have seemed impossible to everyone in the room. 2042370: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 7698059: People agreed to keep detailed records and come back before the end of the month. 9642127 7521527"
          },
          {
            "ref": "g",
            "text": "The register lists site-2091174-06. 9001087: When the rain stopped, the younger volunteers carried every box back inside. 5410927: People agreed to keep detailed records and come back before the end of the month. 7250752: Several neighbours hoped to share the equipment, although the old timetable made that hard. 968062: At first, the application arrived in a sealed envelope that someone left by the main door. 8165111 838588 937200"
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
      "question_id": "unit-d83f6ee974652c515661b0d63bf1e424",
      "slot_id": "q-a-5",
      "family": "MULTIPLE_CHOICE",
      "difficulty": "B1",
      "defective_field": [
        "options"
      ],
      "reviewer_explanation": "The key differs from the scripted fixture answer.",
      "supporting_evidence": {
        "author": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "e",
              "text": "site-2091174-04",
              "sentence_id": null,
              "context": null
            },
            {
              "paragraph": "g",
              "text": "The register lists site-2091174-06",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        },
        "independent": [
          "e1",
          "g1"
        ]
      },
      "repair_action": "restore_answer_in_context",
      "editable_fields": [
        [
          "prompt"
        ],
        [
          "options",
          "a"
        ]
      ],
      "repair_scope": [
        "q-a-5"
      ],
      "rejected_content": {
        "slot": "q-a-5",
        "prompt": "What site-2091174 detail appears at number 5?",
        "justification": "Fixture",
        "family": "MULTIPLE_CHOICE",
        "options": [
          {
            "ref": "a",
            "text": "Detail 5 choice a with different wording again"
          },
          {
            "ref": "b",
            "text": "Detail 5 choice b"
          },
          {
            "ref": "c",
            "text": "Detail 5 choice c"
          },
          {
            "ref": "d",
            "text": "Detail 5 choice d"
          }
        ],
        "answer": "a",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "e",
              "text": "site-2091174-04",
              "sentence_id": null,
              "context": null
            },
            {
              "paragraph": "g",
              "text": "The register lists site-2091174-06",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      "opportunity_id": "o-05",
      "previous_repair_input": {
        "slot": "q-a-5",
        "prompt": "What site-2091174 detail appears at number 5?",
        "justification": "Fixture",
        "family": "MULTIPLE_CHOICE",
        "options": [
          {
            "ref": "a",
            "text": "Detail 5 choice a with different wording"
          },
          {
            "ref": "b",
            "text": "Detail 5 choice b"
          },
          {
            "ref": "c",
            "text": "Detail 5 choice c"
          },
          {
            "ref": "d",
            "text": "Detail 5 choice d"
          }
        ],
        "answer": "a",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "e",
              "text": "site-2091174-04",
              "sentence_id": null,
              "context": null
            },
            {
              "paragraph": "g",
              "text": "The register lists site-2091174-06",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      }
    }
  ],
  "frozen_passage_fingerprint": "e326ce328cf763c0d02344209c4303764ae5d78eeffd1d3849aeee0a3642e786"
}
```

### 2026-12-31 04:29:25 +0330 · refine · operation-started

[Event 94](events/000094-20261231-042925+0330-refine-operation-started.json)

```
{
  "module_id": "2872438f-9f6d-4401-9a23-1474582fe335",
  "operation": "refine",
  "request": {
    "_candidate_id": "2872438f-9f6d-4401-9a23-1474582fe335",
    "slots": [
      {
        "slot": "passage-a",
        "band": "B2",
        "genre": "opinion_article",
        "topic": "technology in daily life",
        "purpose": "information_and_argument",
        "words": {
          "min": 600,
          "max": 950,
          "target": 750
        },
        "questions": [
          {
            "slot": "q-a-5",
            "family": "MULTIPLE_CHOICE",
            "competency": "R01",
            "difficulty": "B1",
            "opportunity_id": "o-05"
          }
        ],
        "word_budget": [
          55,
          86
        ],
        "groups": [],
        "paragraphs": {
          "min": 7,
          "max": 11
        },
        "complexity": "Include accessible explicit details throughout the passage alongside nuanced claims, qualifications and perspectives that support C1 and C2 reading demands."
      }
    ],
    "skill_version": "2.6.0",
    "previous_content": [],
    "defects": [
      {
        "stage": "answer_semantics",
        "code": "opportunity_answer_changed",
        "entity": "q-a-5",
        "path": [
          "questions",
          "q-a-5",
          "options"
        ],
        "observed": {
          "slot": "q-a-5",
          "opportunity_id": "o-05",
          "family": "MULTIPLE_CHOICE",
          "approved_opportunity": {
            "concept": "Fixture concept for o-05",
            "reasoning": "Fixture reading operation for o-05",
            "competency": "R01",
            "difficulty": "B1"
          },
          "prompt": "What site-2091174 detail appears at number 5?",
          "options": [
            {
              "id": "option-0c83743eed204ab4efd2c8b07a14b7a9",
              "text": "Detail 5 choice b"
            },
            {
              "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
              "text": "Detail 5 choice a with different wording again"
            },
            {
              "id": "option-93d2beddc87a26144396a69e894f9da3",
              "text": "Detail 5 choice c"
            },
            {
              "id": "option-b96d2265a96fd39dc1c4f5dad5f80c1e",
              "text": "Detail 5 choice d"
            }
          ],
          "keyed_option": {
            "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
            "text": "Detail 5 choice a with different wording again"
          },
          "keyed_answer": "option-62b9b398cc04c3774f927b9aef4a1cdf",
          "approved_answer": "Detail 5 choice a",
          "evidence_identifiers": [
            "e1",
            "g1"
          ],
          "authored_evidence": [
            {
              "id": "span-515c3bf9596e9b75186a62a92125721b",
              "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
              "paragraph_id": "para-46a2b5f7f016d965abbfe22feda3f08e",
              "paragraph_ref": "e",
              "sentence_ids": [
                "e1"
              ],
              "start": 19,
              "end": 34,
              "offset_unit": "paragraph_character",
              "text": "site-2091174-04"
            },
            {
              "id": "span-b5f6d7e217a64c5d9a0bed76fb799366",
              "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
              "paragraph_id": "para-dbfdc06ed1503422ba15edbee3ae8794",
              "paragraph_ref": "g",
              "sentence_ids": [
                "g1"
              ],
              "start": 0,
              "end": 34,
              "offset_unit": "paragraph_character",
              "text": "The register lists site-2091174-06"
            }
          ],
          "group_context": null,
          "response_context": {},
          "target_paragraph": null,
          "reason": "The key differs from the scripted fixture answer.",
          "semantic_verdict": "not_equivalent",
          "problem_field": "keyed_option",
          "reviewer_sentence_ids": [
            "e1",
            "g1"
          ]
        },
        "category": "educational",
        "severity": null,
        "expected": "Make the final item express the approved meaning with one grounded answer. Preserve the approved opportunity and the private key.",
        "original": null,
        "actual": {
          "slot": "q-a-5",
          "opportunity_id": "o-05",
          "family": "MULTIPLE_CHOICE",
          "approved_opportunity": {
            "concept": "Fixture concept for o-05",
            "reasoning": "Fixture reading operation for o-05",
            "competency": "R01",
            "difficulty": "B1"
          },
          "prompt": "What site-2091174 detail appears at number 5?",
          "options": [
            {
              "id": "option-0c83743eed204ab4efd2c8b07a14b7a9",
              "text": "Detail 5 choice b"
            },
            {
              "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
              "text": "Detail 5 choice a with different wording again"
            },
            {
              "id": "option-93d2beddc87a26144396a69e894f9da3",
              "text": "Detail 5 choice c"
            },
            {
              "id": "option-b96d2265a96fd39dc1c4f5dad5f80c1e",
              "text": "Detail 5 choice d"
            }
          ],
          "keyed_option": {
            "id": "option-62b9b398cc04c3774f927b9aef4a1cdf",
            "text": "Detail 5 choice a with different wording again"
          },
          "keyed_answer": "option-62b9b398cc04c3774f927b9aef4a1cdf",
          "approved_answer": "Detail 5 choice a",
          "evidence_identifiers": [
            "e1",
            "g1"
          ],
          "authored_evidence": [
            {
              "id": "span-515c3bf9596e9b75186a62a92125721b",
              "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
              "paragraph_id": "para-46a2b5f7f016d965abbfe22feda3f08e",
              "paragraph_ref": "e",
              "sentence_ids": [
                "e1"
              ],
              "start": 19,
              "end": 34,
              "offset_unit": "paragraph_character",
              "text": "site-2091174-04"
            },
            {
              "id": "span-b5f6d7e217a64c5d9a0bed76fb799366",
              "passage_id": "passage-4f69a6dfb675befbe967ce402ae056cd",
              "paragraph_id": "para-dbfdc06ed1503422ba15edbee3ae8794",
              "paragraph_ref": "g",
              "sentence_ids": [
                "g1"
              ],
              "start": 0,
              "end": 34,
              "offset_unit": "paragraph_character",
              "text": "The register lists site-2091174-06"
            }
          ],
          "group_context": null,
          "response_context": {},
          "target_paragraph": null,
          "reason": "The key differs from the scripted fixture answer.",
          "semantic_verdict": "not_equivalent",
          "problem_field": "keyed_option",
          "reviewer_sentence_ids": [
            "e1",
            "g1"
          ]
        },
        "rejection_code": "opportunity_answer_changed",
        "competency": "R01",
        "required_correction": "Make the final item express the approved meaning with one grounded answer. Preserve the approved opportunity and the private key.",
        "immutable_fields": [
          "passage",
          "paragraph_ids",
          "sentence_ids",
          "group_banks",
          "question_ids",
          "allocation",
          "unaffected_slots",
          "passage_version",
          "blueprint_version",
          "blueprint_hash",
          "competency",
          "difficulty",
          "unaffected_keys",
          "unaffected_evidence",
          "approved_opportunity",
          "private_key"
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
          "j",
          "k",
          "a1",
          "a2",
          "a3",
          "a4",
          "a5",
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
          "i1",
          "i2",
          "i3",
          "i4",
          "i5",
          "j1",
          "j2",
          "j3",
          "j4",
          "j5",
          "j6",
          "k1",
          "k2",
          "k3",
          "k4",
          "k5"
        ],
        "passage_context": {
          "passage": "passage-a",
          "question_prompt": "What site-2091174 detail appears at number 5?",
          "paragraphs": [
            {
              "ref": "e",
              "text": "The register lists site-2091174-04. 6628351: A month earlier, these changes would have seemed impossible to everyone in the room. 3369549: A month earlier, these changes would have seemed impossible to everyone in the room. 2042370: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 7698059: People agreed to keep detailed records and come back before the end of the month. 9642127 7521527"
            },
            {
              "ref": "g",
              "text": "The register lists site-2091174-06. 9001087: When the rain stopped, the younger volunteers carried every box back inside. 5410927: People agreed to keep detailed records and come back before the end of the month. 7250752: Several neighbours hoped to share the equipment, although the old timetable made that hard. 968062: At first, the application arrived in a sealed envelope that someone left by the main door. 8165111 838588 937200"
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
        "question_id": "unit-d83f6ee974652c515661b0d63bf1e424",
        "slot_id": "q-a-5",
        "family": "MULTIPLE_CHOICE",
        "difficulty": "B1",
        "defective_field": [
          "options"
        ],
        "reviewer_explanation": "The key differs from the scripted fixture answer.",
        "supporting_evidence": {
          "author": {
            "kind": "text",
            "anchors": [
              {
                "paragraph": "e",
                "text": "site-2091174-04",
                "sentence_id": null,
                "context": null
              },
              {
                "paragraph": "g",
                "text": "The register lists site-2091174-06",
                "sentence_id": null,
                "context": null
              }
            ],
            "sentence_ids": []
          },
          "independent": [
            "e1",
            "g1"
          ]
        },
        "repair_action": "restore_answer_in_context",
        "editable_fields": [
          [
            "prompt"
          ],
          [
            "options",
            "a"
          ]
        ],
        "repair_scope": [
          "q-a-5"
        ],
        "rejected_content": {
          "slot": "q-a-5",
          "prompt": "What site-2091174 detail appears at number 5?",
          "justification": "Fixture",
          "family": "MULTIPLE_CHOICE",
          "options": [
            {
              "ref": "a",
              "text": "Detail 5 choice a with different wording again"
            },
            {
              "ref": "b",
              "text": "Detail 5 choice b"
            },
            {
              "ref": "c",
              "text": "Detail 5 choice c"
            },
            {
              "ref": "d",
              "text": "Detail 5 choice d"
            }
          ],
          "answer": "a",
          "evidence": {
            "kind": "text",
            "anchors": [
              {
                "paragraph": "e",
                "text": "site-2091174-04",
                "sentence_id": null,
                "context": null
              },
              {
                "paragraph": "g",
                "text": "The register lists site-2091174-06",
                "sentence_id": null,
                "context": null
              }
            ],
            "sentence_ids": []
          }
        },
        "opportunity_id": "o-05",
        "previous_repair_input": {
          "slot": "q-a-5",
          "prompt": "What site-2091174 detail appears at number 5?",
          "justification": "Fixture",
          "family": "MULTIPLE_CHOICE",
          "options": [
            {
              "ref": "a",
              "text": "Detail 5 choice a with different wording"
            },
            {
              "ref": "b",
              "text": "Detail 5 choice b"
            },
            {
              "ref": "c",
              "text": "Detail 5 choice c"
            },
            {
              "ref": "d",
              "text": "Detail 5 choice d"
            }
          ],
          "answer": "a",
          "evidence": {
            "kind": "text",
            "anchors": [
              {
                "paragraph": "e",
                "text": "site-2091174-04",
                "sentence_id": null,
                "context": null
              },
              {
                "paragraph": "g",
                "text": "The register lists site-2091174-06",
                "sentence_id": null,
                "context": null
              }
            ],
            "sentence_ids": []
          }
        }
      }
    ],
    "previous_draft": {
      "passages": [
        {
          "slot": "passage-a",
          "title": "site-2091174",
          "paragraphs": [
            {
              "ref": "a",
              "text": "The register lists site-2091174-00, site-2091174-01, site-2091174-alternate. 737168: One director worried that changing the entrance would make the building harder to find. 7970196: Older visitors wanted a bench beside the water so they could rest during the walk. 8637732: The new assistant was patient with callers and always let them explain what had happened. 2875501 3803298 6136698 1223997 6568454 3477864 8309618 5421271 3521166 407465 3759172 3433465 2057505 328949 1364812"
            },
            {
              "ref": "b",
              "text": "The register lists site-2091174-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 1515900: One director worried that changing the entrance would make the building harder to find. 9135288: When the rain stopped, the younger volunteers carried every box back inside. 9139341: One director worried that changing the entrance would make the building harder to find. 3582096 1431594 4084525 9814601 4553680 8289524"
            },
            {
              "ref": "c",
              "text": "The register lists site-2091174-02. 1684606: The manager cancelled the appointment and put the newspapers back on their original shelf. 59804: A month earlier, these changes would have seemed impossible to everyone in the room. 9014323: The new assistant was patient with callers and always let them explain what had happened. 7590165: The new assistant was patient with callers and always let them explain what had happened. 7458552 7863060"
            },
            {
              "ref": "d",
              "text": "The register lists site-2091174-03. 2877511: Older visitors wanted a bench beside the water so they could rest during the walk. 5638187: At first, the application arrived in a sealed envelope that someone left by the main door. 4926944: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 8820540 5214118 7749007 6570648 1398631 8150832 1443610 9099080 4653944 99189 8879581 3833929 9425853 4394406 6800373"
            },
            {
              "ref": "e",
              "text": "The register lists site-2091174-04. 6628351: A month earlier, these changes would have seemed impossible to everyone in the room. 3369549: A month earlier, these changes would have seemed impossible to everyone in the room. 2042370: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 7698059: People agreed to keep detailed records and come back before the end of the month. 9642127 7521527"
            },
            {
              "ref": "f",
              "text": "The register lists site-2091174-05. 5350099: Older visitors wanted a bench beside the water so they could rest during the walk. 5574053: The new assistant was patient with callers and always let them explain what had happened. 1793761: The night staff disagreed with the decision and asked the director to leave the gate open. 9033623 3983970 9104006 2451269 3211721 9569410 4511983 6084657 4019185 592981 9842310 5150966 1733376 6744291 2011816"
            },
            {
              "ref": "g",
              "text": "The register lists site-2091174-06. 9001087: When the rain stopped, the younger volunteers carried every box back inside. 5410927: People agreed to keep detailed records and come back before the end of the month. 7250752: Several neighbours hoped to share the equipment, although the old timetable made that hard. 968062: At first, the application arrived in a sealed envelope that someone left by the main door. 8165111 838588 937200"
            },
            {
              "ref": "h",
              "text": "The register lists site-2091174-07. 8607846: During the second visit, each child received a card with a picture of the garden. 2999970: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 9631156: During the second visit, each child received a card with a picture of the garden. 2181198 9716769 2346178 7935191 2122454 5804361 4732723 521025 5094031 8076901 5753385 4268708 1710619 5170186 6647832 4245842"
            },
            {
              "ref": "i",
              "text": "The register lists site-2091174-08. 4294199: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9554008: One director worried that changing the entrance would make the building harder to find. 5211494: The night staff disagreed with the decision and asked the director to leave the gate open. 5426174 379184 3214229 6232054 1386374 1079898 4185845 3240322 5199168 2969995 9562470 2374671 2297594 9487501 4150992 4793873 3992584"
            },
            {
              "ref": "j",
              "text": "The register lists site-2091174-09. 1741336: After lunch, visitors could examine the notes next to the window near the staircase. 4281875: Before the holidays, the committee asked residents to write one observation on a postcard. 8441156: Several neighbours hoped to share the equipment, although the old timetable made that hard. 6869352: One director worried that changing the entrance would make the building harder to find. 9624963 7423690 2756370 7882514"
            },
            {
              "ref": "k",
              "text": "The register lists site-2091174-10. 8461227: At first, the application arrived in a sealed envelope that someone left by the main door. 6090982: A month earlier, these changes would have seemed impossible to everyone in the room. 9635889: During the second visit, each child received a card with a picture of the garden. 8525837 2174551 4338787 3826931 921355 7858551 8107112 6221757 3539275 2630569 349220 8484466 9052088 2411844 1856718 6972286"
            }
          ],
          "groups": []
        }
      ],
      "questions": [
        {
          "slot": "q-a-5",
          "prompt": "What site-2091174 detail appears at number 5?",
          "justification": "Fixture",
          "family": "MULTIPLE_CHOICE",
          "options": [
            {
              "ref": "a",
              "text": "Detail 5 choice a with different wording again"
            },
            {
              "ref": "b",
              "text": "Detail 5 choice b"
            },
            {
              "ref": "c",
              "text": "Detail 5 choice c"
            },
            {
              "ref": "d",
              "text": "Detail 5 choice d"
            }
          ],
          "answer": "a",
          "evidence": {
            "kind": "text",
            "anchors": [
              {
                "paragraph": "e",
                "text": "site-2091174-04",
                "sentence_id": null,
                "context": null
              },
              {
                "paragraph": "g",
                "text": "The register lists site-2091174-06",
                "sentence_id": null,
                "context": null
              }
            ],
            "sentence_ids": []
          }
        }
      ]
    },
    "repair_scope": [
      "q-a-5"
    ],
    "question_dependencies": [],
    "question_blueprints": [
      {
        "slot": "q-a-5",
        "opportunity_id": "o-05",
        "family": "MULTIPLE_CHOICE",
        "competency": "R01",
        "difficulty": "B1",
        "tested_concept": "Fixture concept for o-05",
        "required_reasoning": "Fixture reading operation for o-05",
        "correct_answer": "Detail 5 choice a",
        "supporting_sentence_ids": [
          "e1",
          "g1"
        ],
        "reading_scope": {
          "mode": "whole_passage",
          "paragraph_refs": [
            "a",
            "b",
            "c",
            "d",
            "e",
            "f",
            "g",
            "h",
            "i",
            "j",
            "k"
          ]
        },
        "distractor_difficulty": "Reasonable alternatives requiring attention to nearby context."
      }
    ],
    "approved_references": [],
    "sentences": [
      {
        "ref": "a",
        "text": "[a1] The register lists site-2091174-00, site-2091174-01, site-2091174-alternate. [a2] 737168: One director worried that changing the entrance would make the building harder to find. [a3] 7970196: Older visitors wanted a bench beside the water so they could rest during the walk. [a4] 8637732: The new assistant was patient with callers and always let them explain what had happened. [a5] 2875501 3803298 6136698 1223997 6568454 3477864 8309618 5421271 3521166 407465 3759172 3433465 2057505 328949 1364812"
      },
      {
        "ref": "b",
        "text": "[b1] The register lists site-2091174-03. [b2] It is open. [b3] The cabinet and the ledger are locked, and the noticeboard is covered. [b4] 1515900: One director worried that changing the entrance would make the building harder to find. [b5] 9135288: When the rain stopped, the younger volunteers carried every box back inside. [b6] 9139341: One director worried that changing the entrance would make the building harder to find. [b7] 3582096 1431594 4084525 9814601 4553680 8289524"
      },
      {
        "ref": "c",
        "text": "[c1] The register lists site-2091174-02. [c2] 1684606: The manager cancelled the appointment and put the newspapers back on their original shelf. [c3] 59804: A month earlier, these changes would have seemed impossible to everyone in the room. [c4] 9014323: The new assistant was patient with callers and always let them explain what had happened. [c5] 7590165: The new assistant was patient with callers and always let them explain what had happened. [c6] 7458552 7863060"
      },
      {
        "ref": "d",
        "text": "[d1] The register lists site-2091174-03. [d2] 2877511: Older visitors wanted a bench beside the water so they could rest during the walk. [d3] 5638187: At first, the application arrived in a sealed envelope that someone left by the main door. [d4] 4926944: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. [d5] 8820540 5214118 7749007 6570648 1398631 8150832 1443610 9099080 4653944 99189 8879581 3833929 9425853 4394406 6800373"
      },
      {
        "ref": "e",
        "text": "[e1] The register lists site-2091174-04. [e2] 6628351: A month earlier, these changes would have seemed impossible to everyone in the room. [e3] 3369549: A month earlier, these changes would have seemed impossible to everyone in the room. [e4] 2042370: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. [e5] 7698059: People agreed to keep detailed records and come back before the end of the month. [e6] 9642127 7521527"
      },
      {
        "ref": "f",
        "text": "[f1] The register lists site-2091174-05. [f2] 5350099: Older visitors wanted a bench beside the water so they could rest during the walk. [f3] 5574053: The new assistant was patient with callers and always let them explain what had happened. [f4] 1793761: The night staff disagreed with the decision and asked the director to leave the gate open. [f5] 9033623 3983970 9104006 2451269 3211721 9569410 4511983 6084657 4019185 592981 9842310 5150966 1733376 6744291 2011816"
      },
      {
        "ref": "g",
        "text": "[g1] The register lists site-2091174-06. [g2] 9001087: When the rain stopped, the younger volunteers carried every box back inside. [g3] 5410927: People agreed to keep detailed records and come back before the end of the month. [g4] 7250752: Several neighbours hoped to share the equipment, although the old timetable made that hard. [g5] 968062: At first, the application arrived in a sealed envelope that someone left by the main door. [g6] 8165111 838588 937200"
      },
      {
        "ref": "h",
        "text": "[h1] The register lists site-2091174-07. [h2] 8607846: During the second visit, each child received a card with a picture of the garden. [h3] 2999970: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. [h4] 9631156: During the second visit, each child received a card with a picture of the garden. [h5] 2181198 9716769 2346178 7935191 2122454 5804361 4732723 521025 5094031 8076901 5753385 4268708 1710619 5170186 6647832 4245842"
      },
      {
        "ref": "i",
        "text": "[i1] The register lists site-2091174-08. [i2] 4294199: Several neighbours hoped to share the equipment, although the old timetable made that hard. [i3] 9554008: One director worried that changing the entrance would make the building harder to find. [i4] 5211494: The night staff disagreed with the decision and asked the director to leave the gate open. [i5] 5426174 379184 3214229 6232054 1386374 1079898 4185845 3240322 5199168 2969995 9562470 2374671 2297594 9487501 4150992 4793873 3992584"
      },
      {
        "ref": "j",
        "text": "[j1] The register lists site-2091174-09. [j2] 1741336: After lunch, visitors could examine the notes next to the window near the staircase. [j3] 4281875: Before the holidays, the committee asked residents to write one observation on a postcard. [j4] 8441156: Several neighbours hoped to share the equipment, although the old timetable made that hard. [j5] 6869352: One director worried that changing the entrance would make the building harder to find. [j6] 9624963 7423690 2756370 7882514"
      },
      {
        "ref": "k",
        "text": "[k1] The register lists site-2091174-10. [k2] 8461227: At first, the application arrived in a sealed envelope that someone left by the main door. [k3] 6090982: A month earlier, these changes would have seemed impossible to everyone in the room. [k4] 9635889: During the second visit, each child received a card with a picture of the garden. [k5] 8525837 2174551 4338787 3826931 921355 7858551 8107112 6221757 3539275 2630569 349220 8484466 9052088 2411844 1856718 6972286"
      }
    ],
    "passage_version": "fb44b6333baf3df6a5baa933b71f0cbfea589139bfb7eabe8f367044797aa6ec",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 76,
        "text": "The register lists site-2091174-00, site-2091174-01, site-2091174-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 77,
        "end": 172,
        "text": "737168: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 173,
        "end": 264,
        "text": "7970196: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 265,
        "end": 363,
        "text": "8637732: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 364,
        "end": 481,
        "text": "2875501 3803298 6136698 1223997 6568454 3477864 8309618 5421271 3521166 407465 3759172 3433465 2057505 328949 1364812"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-03."
      },
      {
        "id": "b2",
        "paragraph": "b",
        "start": 36,
        "end": 47,
        "text": "It is open."
      },
      {
        "id": "b3",
        "paragraph": "b",
        "start": 48,
        "end": 118,
        "text": "The cabinet and the ledger are locked, and the noticeboard is covered."
      },
      {
        "id": "b4",
        "paragraph": "b",
        "start": 119,
        "end": 215,
        "text": "1515900: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 216,
        "end": 301,
        "text": "9135288: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 302,
        "end": 398,
        "text": "9139341: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 399,
        "end": 446,
        "text": "3582096 1431594 4084525 9814601 4553680 8289524"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 36,
        "end": 135,
        "text": "1684606: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 136,
        "end": 227,
        "text": "59804: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 228,
        "end": 326,
        "text": "9014323: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 327,
        "end": 425,
        "text": "7590165: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 426,
        "end": 441,
        "text": "7458552 7863060"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 36,
        "end": 127,
        "text": "2877511: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 128,
        "end": 227,
        "text": "5638187: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 228,
        "end": 326,
        "text": "4926944: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 327,
        "end": 444,
        "text": "8820540 5214118 7749007 6570648 1398631 8150832 1443610 9099080 4653944 99189 8879581 3833929 9425853 4394406 6800373"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 36,
        "end": 129,
        "text": "6628351: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 130,
        "end": 223,
        "text": "3369549: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 224,
        "end": 322,
        "text": "2042370: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 323,
        "end": 413,
        "text": "7698059: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "e6",
        "paragraph": "e",
        "start": 414,
        "end": 429,
        "text": "9642127 7521527"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 36,
        "end": 127,
        "text": "5350099: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 128,
        "end": 226,
        "text": "5574053: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 227,
        "end": 326,
        "text": "1793761: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 327,
        "end": 445,
        "text": "9033623 3983970 9104006 2451269 3211721 9569410 4511983 6084657 4019185 592981 9842310 5150966 1733376 6744291 2011816"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 36,
        "end": 121,
        "text": "9001087: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 122,
        "end": 212,
        "text": "5410927: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 213,
        "end": 313,
        "text": "7250752: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 314,
        "end": 412,
        "text": "968062: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "start": 413,
        "end": 434,
        "text": "8165111 838588 937200"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 36,
        "end": 126,
        "text": "8607846: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 127,
        "end": 225,
        "text": "2999970: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 226,
        "end": 316,
        "text": "9631156: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 317,
        "end": 443,
        "text": "2181198 9716769 2346178 7935191 2122454 5804361 4732723 521025 5094031 8076901 5753385 4268708 1710619 5170186 6647832 4245842"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 36,
        "end": 136,
        "text": "4294199: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 137,
        "end": 233,
        "text": "9554008: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 234,
        "end": 333,
        "text": "5211494: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 334,
        "end": 468,
        "text": "5426174 379184 3214229 6232054 1386374 1079898 4185845 3240322 5199168 2969995 9562470 2374671 2297594 9487501 4150992 4793873 3992584"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "start": 36,
        "end": 129,
        "text": "1741336: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "start": 130,
        "end": 229,
        "text": "4281875: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "start": 230,
        "end": 330,
        "text": "8441156: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "start": 331,
        "end": 427,
        "text": "6869352: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "j6",
        "paragraph": "j",
        "start": 428,
        "end": 459,
        "text": "9624963 7423690 2756370 7882514"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "start": 0,
        "end": 35,
        "text": "The register lists site-2091174-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "start": 36,
        "end": 135,
        "text": "8461227: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "start": 136,
        "end": 229,
        "text": "6090982: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "start": 230,
        "end": 320,
        "text": "9635889: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "start": 321,
        "end": 446,
        "text": "8525837 2174551 4338787 3826931 921355 7858551 8107112 6221757 3539275 2630569 349220 8484466 9052088 2411844 1856718 6972286"
      }
    ]
  }
}
```

### 2026-12-31 04:29:25 +0330 · refine · decoded-response

[Event 95](events/000095-20261231-042925+0330-refine-decoded-response.json)

```
{
  "questions": {
    "q-a-5": {
      "slot": "q-a-5",
      "prompt": "What site-2091174 detail appears at number 5?",
      "justification": "Fixture",
      "family": "MULTIPLE_CHOICE",
      "options": [
        {
          "ref": "a",
          "text": "Detail 5 choice a"
        },
        {
          "ref": "b",
          "text": "Detail 5 choice b"
        },
        {
          "ref": "c",
          "text": "Detail 5 choice c"
        },
        {
          "ref": "d",
          "text": "Detail 5 choice d"
        }
      ],
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "e",
            "text": "site-2091174-04",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "g",
            "text": "The register lists site-2091174-06",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    }
  }
}
```

### 2026-12-31 04:29:25 +0330 · refine · validated-response

[Event 96](events/000096-20261231-042925+0330-refine-validated-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "site-2091174",
      "paragraphs": [
        {
          "ref": "a",
          "text": "The register lists site-2091174-00, site-2091174-01, site-2091174-alternate. 737168: One director worried that changing the entrance would make the building harder to find. 7970196: Older visitors wanted a bench beside the water so they could rest during the walk. 8637732: The new assistant was patient with callers and always let them explain what had happened. 2875501 3803298 6136698 1223997 6568454 3477864 8309618 5421271 3521166 407465 3759172 3433465 2057505 328949 1364812"
        },
        {
          "ref": "b",
          "text": "The register lists site-2091174-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 1515900: One director worried that changing the entrance would make the building harder to find. 9135288: When the rain stopped, the younger volunteers carried every box back inside. 9139341: One director worried that changing the entrance would make the building harder to find. 3582096 1431594 4084525 9814601 4553680 8289524"
        },
        {
          "ref": "c",
          "text": "The register lists site-2091174-02. 1684606: The manager cancelled the appointment and put the newspapers back on their original shelf. 59804: A month earlier, these changes would have seemed impossible to everyone in the room. 9014323: The new assistant was patient with callers and always let them explain what had happened. 7590165: The new assistant was patient with callers and always let them explain what had happened. 7458552 7863060"
        },
        {
          "ref": "d",
          "text": "The register lists site-2091174-03. 2877511: Older visitors wanted a bench beside the water so they could rest during the walk. 5638187: At first, the application arrived in a sealed envelope that someone left by the main door. 4926944: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 8820540 5214118 7749007 6570648 1398631 8150832 1443610 9099080 4653944 99189 8879581 3833929 9425853 4394406 6800373"
        },
        {
          "ref": "e",
          "text": "The register lists site-2091174-04. 6628351: A month earlier, these changes would have seemed impossible to everyone in the room. 3369549: A month earlier, these changes would have seemed impossible to everyone in the room. 2042370: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 7698059: People agreed to keep detailed records and come back before the end of the month. 9642127 7521527"
        },
        {
          "ref": "f",
          "text": "The register lists site-2091174-05. 5350099: Older visitors wanted a bench beside the water so they could rest during the walk. 5574053: The new assistant was patient with callers and always let them explain what had happened. 1793761: The night staff disagreed with the decision and asked the director to leave the gate open. 9033623 3983970 9104006 2451269 3211721 9569410 4511983 6084657 4019185 592981 9842310 5150966 1733376 6744291 2011816"
        },
        {
          "ref": "g",
          "text": "The register lists site-2091174-06. 9001087: When the rain stopped, the younger volunteers carried every box back inside. 5410927: People agreed to keep detailed records and come back before the end of the month. 7250752: Several neighbours hoped to share the equipment, although the old timetable made that hard. 968062: At first, the application arrived in a sealed envelope that someone left by the main door. 8165111 838588 937200"
        },
        {
          "ref": "h",
          "text": "The register lists site-2091174-07. 8607846: During the second visit, each child received a card with a picture of the garden. 2999970: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 9631156: During the second visit, each child received a card with a picture of the garden. 2181198 9716769 2346178 7935191 2122454 5804361 4732723 521025 5094031 8076901 5753385 4268708 1710619 5170186 6647832 4245842"
        },
        {
          "ref": "i",
          "text": "The register lists site-2091174-08. 4294199: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9554008: One director worried that changing the entrance would make the building harder to find. 5211494: The night staff disagreed with the decision and asked the director to leave the gate open. 5426174 379184 3214229 6232054 1386374 1079898 4185845 3240322 5199168 2969995 9562470 2374671 2297594 9487501 4150992 4793873 3992584"
        },
        {
          "ref": "j",
          "text": "The register lists site-2091174-09. 1741336: After lunch, visitors could examine the notes next to the window near the staircase. 4281875: Before the holidays, the committee asked residents to write one observation on a postcard. 8441156: Several neighbours hoped to share the equipment, although the old timetable made that hard. 6869352: One director worried that changing the entrance would make the building harder to find. 9624963 7423690 2756370 7882514"
        },
        {
          "ref": "k",
          "text": "The register lists site-2091174-10. 8461227: At first, the application arrived in a sealed envelope that someone left by the main door. 6090982: A month earlier, these changes would have seemed impossible to everyone in the room. 9635889: During the second visit, each child received a card with a picture of the garden. 8525837 2174551 4338787 3826931 921355 7858551 8107112 6221757 3539275 2630569 349220 8484466 9052088 2411844 1856718 6972286"
        }
      ],
      "groups": [
        {
          "ref": "g-a",
          "instructions": "Complete the task.",
          "headers": "[redacted]",
          "reuse": false,
          "options": [
            {
              "ref": "a",
              "text": "Endings option a"
            },
            {
              "ref": "b",
              "text": "Endings option b"
            },
            {
              "ref": "c",
              "text": "Endings option c"
            },
            {
              "ref": "d",
              "text": "Endings option d"
            }
          ]
        }
      ]
    }
  ],
  "questions": [
    {
      "slot": "q-a-1",
      "prompt": "What site-2091174 detail appears at number 1?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-2091174-00"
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
            "text": "site-2091174-00",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-2",
      "prompt": "What site-2091174 detail appears at number 2?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-2091174-01"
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
            "text": "site-2091174-01",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-3",
      "prompt": "What site-2091174 detail appears at number 3?",
      "justification": "Fixture",
      "family": "VOCABULARY_IN_CONTEXT",
      "options": [
        {
          "ref": "a",
          "text": "Detail 3 choice a"
        },
        {
          "ref": "b",
          "text": "Detail 3 choice b"
        },
        {
          "ref": "c",
          "text": "Detail 3 choice c"
        },
        {
          "ref": "d",
          "text": "Detail 3 choice d"
        }
      ],
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "c",
            "text": "site-2091174-02",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-4",
      "prompt": "What site-2091174 detail appears at number 4?",
      "justification": "Fixture",
      "family": "REFERENCE_IDENTIFICATION",
      "candidate_id": "s-498a4549c12425ddce56a3dfe04761",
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
        "text": "It",
        "sentence_id": null,
        "context": null
      },
      "referent": {
        "paragraph": "b",
        "text": "The register",
        "sentence_id": null,
        "context": null
      },
      "additional_anchors": []
    },
    {
      "slot": "q-a-5",
      "prompt": "What site-2091174 detail appears at number 5?",
      "justification": "Fixture",
      "family": "MULTIPLE_CHOICE",
      "options": [
        {
          "ref": "a",
          "text": "Detail 5 choice a"
        },
        {
          "ref": "b",
          "text": "Detail 5 choice b"
        },
        {
          "ref": "c",
          "text": "Detail 5 choice c"
        },
        {
          "ref": "d",
          "text": "Detail 5 choice d"
        }
      ],
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "e",
            "text": "site-2091174-04",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "g",
            "text": "The register lists site-2091174-06",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-6",
      "prompt": "What site-2091174 detail appears at number 6?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "site-2091174-05",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-7",
      "prompt": "What site-2091174 detail appears at number 7?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-2091174-06",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-8",
      "prompt": "What site-2091174 detail appears at number 8?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-2091174-07",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-9",
      "prompt": "What site-2091174 detail appears at number 9?",
      "justification": "Fixture",
      "family": "MULTIPLE_CHOICE",
      "options": [
        {
          "ref": "a",
          "text": "Detail 9 choice a"
        },
        {
          "ref": "b",
          "text": "Detail 9 choice b"
        },
        {
          "ref": "c",
          "text": "Detail 9 choice c"
        },
        {
          "ref": "d",
          "text": "Detail 9 choice d"
        }
      ],
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "i",
            "text": "site-2091174-08",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-10",
      "prompt": "What site-2091174 detail appears at number 10?",
      "justification": "Fixture",
      "family": "MULTIPLE_CHOICE",
      "options": [
        {
          "ref": "a",
          "text": "Detail 10 choice a"
        },
        {
          "ref": "b",
          "text": "Detail 10 choice b"
        },
        {
          "ref": "c",
          "text": "Detail 10 choice c"
        },
        {
          "ref": "d",
          "text": "Detail 10 choice d"
        }
      ],
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "j",
            "text": "site-2091174-09",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "a",
            "text": "The register lists site-2091174-00, site-2091174-01, site-2091174-alternate",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    }
  ],
  "rationale": "Offline fixture"
}
```

### 2026-12-31 04:29:25 +0330 · refine · refinement-validated

[Event 100](events/000100-20261231-042925+0330-refine-refinement-validated.json)

```
{
  "scope": [
    "q-a-5"
  ],
  "changes": [
    {
      "slot": "q-a-5",
      "before": {
        "slot": "q-a-5",
        "prompt": "What site-2091174 detail appears at number 5?",
        "justification": "Fixture",
        "family": "MULTIPLE_CHOICE",
        "options": [
          {
            "ref": "a",
            "text": "Detail 5 choice a with different wording again"
          },
          {
            "ref": "b",
            "text": "Detail 5 choice b"
          },
          {
            "ref": "c",
            "text": "Detail 5 choice c"
          },
          {
            "ref": "d",
            "text": "Detail 5 choice d"
          }
        ],
        "answer": "a",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "e",
              "text": "site-2091174-04",
              "sentence_id": null,
              "context": null
            },
            {
              "paragraph": "g",
              "text": "The register lists site-2091174-06",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      "after": {
        "slot": "q-a-5",
        "prompt": "What site-2091174 detail appears at number 5?",
        "justification": "Fixture",
        "family": "MULTIPLE_CHOICE",
        "options": [
          {
            "ref": "a",
            "text": "Detail 5 choice a"
          },
          {
            "ref": "b",
            "text": "Detail 5 choice b"
          },
          {
            "ref": "c",
            "text": "Detail 5 choice c"
          },
          {
            "ref": "d",
            "text": "Detail 5 choice d"
          }
        ],
        "answer": "a",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "e",
              "text": "site-2091174-04",
              "sentence_id": null,
              "context": null
            },
            {
              "paragraph": "g",
              "text": "The register lists site-2091174-06",
              "sentence_id": null,
              "context": null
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
    "q-a-6",
    "q-a-7",
    "q-a-8",
    "q-a-9"
  ],
  "frozen_passage_fingerprint": "8ac29a77356fed2b2f18dd4b822c8e4cdc8b1fb169efb24a7186491b6af4522b",
  "requires_fresh_review": true
}
```

### 2026-12-31 04:29:26 +0330 · refine · fresh-review-decision

[Event 121](events/000121-20261231-042926+0330-refine-fresh-review-decision.json)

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
  "blueprint_version": "2.6.0",
  "blueprint_hash": "7355364d3fe282d93ba874f03faed3a4609faf53d79d7d90201bf5fbf2890aa7",
  "completed": "2026-12-31 04:29:27 +0330",
  "last_completed_stage": "approval",
  "final_rejection_reason": "Not available",
  "retry_number": 0,
  "recovery_count": 0,
  "inference_operations_started": 13,
  "generation_started_at": "2026-12-31T00:59:22.047356Z",
  "generation_completed_at": "2026-12-31T00:59:27.000341Z",
  "generation_duration_ms": 4942,
  "generation_duration_seconds": 4.942,
  "reason": null,
  "chain_operations": 13,
  "elapsed_ms": 5111,
  "usage": {
    "operations": 13,
    "requests_attempted": 0,
    "responses_received": 0,
    "validation_failures": 0,
    "total_tokens": {
      "sum": 130,
      "observations": 13
    }
  },
  "passage_word_counts": {
    "initial_words": 748,
    "final_words": 748
  },
  "retry_counters": {
    "candidate_attempts": 1,
    "candidate_retries": 0,
    "passage_draft_repairs": 0,
    "passage_length_repairs": 0,
    "passage_opportunity_repairs": 0,
    "opportunity_retries": 0,
    "suitability_schema_corrections": 0,
    "opportunity_schema_corrections": 0,
    "opportunity_review_schema_corrections": 0,
    "opportunity_semantic_revisions": 0,
    "transport_retries": 0,
    "provider_response_retries": 0,
    "wire_compatibility_retries": 0,
    "question_generation_repairs": 0,
    "question_refinements": 2,
    "independent_review_repairs": 0
  },
  "stages": {
    "refine_draft": "passed",
    "reference_resolution": "passed",
    "assembly": "passed",
    "canonical_schema": "passed",
    "educational_validation": "passed",
    "refinement": "validated",
    "answer_semantics_draft": "passed",
    "review_draft": "passed",
    "review_assembly": "passed",
    "review": "passed",
    "duplicate_check": "passed",
    "bank_acceptance": "passed"
  },
  "adjudication_by_rule": {
    "answer_semantics/opportunity_answer_changed": {
      "rejections": 2,
      "verdicts": 2,
      "false_positives": 0,
      "false_positive_rate": 0.0
    }
  },
  "adjudication_outcomes": {
    "62242759ce30d84a610ece651e7c93e3f6d40bc4c227cd152e24b46d6f75e032": "rejected",
    "0c9743bc52bfd78653bab344c09fa1d7b54ba6d2fc202b8a9ba47f90ddf8c4ee": "rejected"
  },
  "reported_cost": "Not available"
}
```
