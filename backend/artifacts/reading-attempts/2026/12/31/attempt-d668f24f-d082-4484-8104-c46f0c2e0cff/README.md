# Reading attempt

## Attempt overview

Created 2026-12-31 04:08:02 +0330 (Asia/Tehran). Noted status: approved.

```
{
  "logging_schema_version": 1,
  "attempt_id": "d668f24f-d082-4484-8104-c46f0c2e0cff",
  "parent_attempt_id": null,
  "retry_number": 0,
  "timezone": "Asia/Tehran",
  "source_host": "AryanDesktop",
  "reading_skill_version": "2.6.0",
  "blueprint_id": "B2",
  "blueprint_version": "2.6.0",
  "blueprint_hash": "daa98d62b2df40e601e7099f0b3b4416a98a096ff0612846ae99b0d13a3c22f8",
  "cefr_level": "B2",
  "language": "en",
  "session_id": "fe35debe-db35-40a8-a2a1-1ec43420a4d8",
  "provider_and_model": {
    "provider": "injected"
  }
}
```

[Timeline](timeline.md) · [Attempt metadata](attempt.json)

## Generation configuration

### 2026-12-31 04:08:02 +0330 · configuration · assessment-contract

[Event 2](events/000002-20261231-040802+0330-configuration-assessment-contract.json)

```
{
  "module_id": "1310a7e9-79c5-46cf-aa00-4d9e0bd31657",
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
      "topic": "public services",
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
  "blueprint_hash": "daa98d62b2df40e601e7099f0b3b4416a98a096ff0612846ae99b0d13a3c22f8",
  "stage_configuration": {
    "provider": "injected"
  },
  "budgets": {
    "operations": 10,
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
    "deadline_at": "2026-12-31T00:53:02.259459+00:00"
  }
}
```

### 2026-12-31 04:08:04 +0330 · configuration · assessment-contract

[Event 59](events/000059-20261231-040804+0330-configuration-assessment-contract.json)

```
{
  "module_id": "ceed66ec-7892-470e-ad01-17c838c35074",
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
      "topic": "public services",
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
  "blueprint_hash": "daa98d62b2df40e601e7099f0b3b4416a98a096ff0612846ae99b0d13a3c22f8",
  "stage_configuration": {
    "provider": "injected"
  },
  "budgets": {
    "operations": 10,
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
    "deadline_at": "2026-12-31T00:53:02.259459+00:00"
  }
}
```

### 2026-12-31 04:08:06 +0330 · configuration · assessment-contract

[Event 87](events/000087-20261231-040806+0330-configuration-assessment-contract.json)

```
{
  "module_id": "86d08005-3f50-4969-bf01-a4aff100cf0d",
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
      "topic": "public services",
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
  "blueprint_hash": "daa98d62b2df40e601e7099f0b3b4416a98a096ff0612846ae99b0d13a3c22f8",
  "stage_configuration": {
    "provider": "injected"
  },
  "budgets": {
    "operations": 10,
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
    "deadline_at": "2026-12-31T00:53:02.259459+00:00"
  }
}
```

## Passage generation

### 2026-12-31 04:08:02 +0330 · passage · operation-started

[Event 5](events/000005-20261231-040802+0330-passage-operation-started.json)

```
{
  "module_id": "1310a7e9-79c5-46cf-aa00-4d9e0bd31657",
  "operation": "generate",
  "request": {
    "_candidate_id": "1310a7e9-79c5-46cf-aa00-4d9e0bd31657",
    "slots": [
      {
        "slot": "passage-a",
        "band": "B2",
        "genre": "opinion_article",
        "topic": "public services",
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

### 2026-12-31 04:08:02 +0330 · passage · decoded-response

[Event 6](events/000006-20261231-040802+0330-passage-decoded-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "site-36775000",
      "paragraphs": [
        {
          "ref": "a",
          "text": "The register lists site-36775000-00, site-36775000-01, site-36775000-alternate. 4680157: During the second visit, each child received a card with a picture of the garden. 4479196: The group met without a formal chair, since nobody had offered to lead the discussion. 5311688: People agreed to keep detailed records and come back before the end of the month. 365800 314597 3903869 8813074 885797 6815724 7128584 5597613 4120915 6513455 3953454 6945810 3087678 1156746"
        },
        {
          "ref": "b",
          "text": "The register lists site-36775000-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 9342555: At first, the application arrived in a sealed envelope that someone left by the main door. 2249045: During the second visit, each child received a card with a picture of the garden. 3971280 8069111 5543819 4874233 2897974 9806635 7654504 2087975 3236591 5847038 9915397 6899619 9349768 4700507 8389579 7829232"
        },
        {
          "ref": "c",
          "text": "The register lists site-36775000-02. 4329818: Once the shelves were empty, people brought the books down to the tram stop together. 4008975: Once the shelves were empty, people brought the books down to the tram stop together. 3630820: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 1693326 9759267 3980140 4929019 9470497 7077826 3969480 3727622 672416 104714 8740230 7091307 7324240 4409792 103637 9716987"
        },
        {
          "ref": "d",
          "text": "The register lists site-36775000-03. 8424744: A month earlier, these changes would have seemed impossible to everyone in the room. 1327491: Older visitors wanted a bench beside the water so they could rest during the walk. 7319517: The manager cancelled the appointment and put the newspapers back on their original shelf. 701880: Once the shelves were empty, people brought the books down to the tram stop together. 1639504 9743264"
        },
        {
          "ref": "e",
          "text": "The register lists site-36775000-04. 9831775: Once the shelves were empty, people brought the books down to the tram stop together. 9733971: The manager cancelled the appointment and put the newspapers back on their original shelf. 6139863: Once the shelves were empty, people brought the books down to the tram stop together. 6357828 674010 214179 5497649 4033510 9436950 1790779 3694969 5976526 8001484 9727031 4406342 2159627 260926 5342848 585323 6717669"
        },
        {
          "ref": "f",
          "text": "The register lists site-36775000-05. 5098059: Older visitors wanted a bench beside the water so they could rest during the walk. 2039207: One director worried that changing the entrance would make the building harder to find. 6454775: The new assistant was patient with callers and always let them explain what had happened. 7840473 292490 8966237 4343529 94823 9984795 2156910 6812257 1262801 277520 4281782 1751806 8682796 8250004 2535277 3616344 6547303"
        },
        {
          "ref": "g",
          "text": "The register lists site-36775000-06. 986543: A month earlier, these changes would have seemed impossible to everyone in the room. 9946849: The manager cancelled the appointment and put the newspapers back on their original shelf. 4873389: Several neighbours hoped to share the equipment, although the old timetable made that hard. 129121: People agreed to keep detailed records and come back before the end of the month. 7566666 4460541 9261867"
        },
        {
          "ref": "h",
          "text": "The register lists site-36775000-07. 4090972: The manager cancelled the appointment and put the newspapers back on their original shelf. 2369811: The group met without a formal chair, since nobody had offered to lead the discussion. 1036235: The group met without a formal chair, since nobody had offered to lead the discussion. 9625199 4240967 7197035 4908954 2650948 4984227 612082 676660 3158333 6675784 7094366 6308070 7957738 5958489 3397148 9722798 8077938"
        },
        {
          "ref": "i",
          "text": "The register lists site-36775000-08. 8964543: One director worried that changing the entrance would make the building harder to find. 3153946: People agreed to keep detailed records and come back before the end of the month. 1613803: The new assistant was patient with callers and always let them explain what had happened. 7179333 2712280 2625054 9242457 5209136 2705518 1991521 3191478 8885701 8066252 6797701 2237424 3752757 7454104 861504 1715074 4194324"
        },
        {
          "ref": "j",
          "text": "The register lists site-36775000-09. 6091539: Once the shelves were empty, people brought the books down to the tram stop together. 4717458: People agreed to keep detailed records and come back before the end of the month. 1211895: A month earlier, these changes would have seemed impossible to everyone in the room. 5963126 1498071 5890008 850241 3650725 2515237 9890270 7718478 2607742 9375785 8136885 4715050 4874744 1021048 5901008 6030190 1085347"
        },
        {
          "ref": "k",
          "text": "The register lists site-36775000-10. 4902935: Before the holidays, the committee asked residents to write one observation on a postcard. 9867589: Several neighbours hoped to share the equipment, although the old timetable made that hard. 2685157: A month earlier, these changes would have seemed impossible to everyone in the room. 4722644: The new assistant was patient with callers and always let them explain what had happened. 6730152 2107371 1649703"
        }
      ]
    }
  ]
}
```

### 2026-12-31 04:08:02 +0330 · passage · validated-response

[Event 7](events/000007-20261231-040802+0330-passage-validated-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "site-36775000",
      "paragraphs": [
        {
          "ref": "a",
          "text": "The register lists site-36775000-00, site-36775000-01, site-36775000-alternate. 4680157: During the second visit, each child received a card with a picture of the garden. 4479196: The group met without a formal chair, since nobody had offered to lead the discussion. 5311688: People agreed to keep detailed records and come back before the end of the month. 365800 314597 3903869 8813074 885797 6815724 7128584 5597613 4120915 6513455 3953454 6945810 3087678 1156746"
        },
        {
          "ref": "b",
          "text": "The register lists site-36775000-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 9342555: At first, the application arrived in a sealed envelope that someone left by the main door. 2249045: During the second visit, each child received a card with a picture of the garden. 3971280 8069111 5543819 4874233 2897974 9806635 7654504 2087975 3236591 5847038 9915397 6899619 9349768 4700507 8389579 7829232"
        },
        {
          "ref": "c",
          "text": "The register lists site-36775000-02. 4329818: Once the shelves were empty, people brought the books down to the tram stop together. 4008975: Once the shelves were empty, people brought the books down to the tram stop together. 3630820: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 1693326 9759267 3980140 4929019 9470497 7077826 3969480 3727622 672416 104714 8740230 7091307 7324240 4409792 103637 9716987"
        },
        {
          "ref": "d",
          "text": "The register lists site-36775000-03. 8424744: A month earlier, these changes would have seemed impossible to everyone in the room. 1327491: Older visitors wanted a bench beside the water so they could rest during the walk. 7319517: The manager cancelled the appointment and put the newspapers back on their original shelf. 701880: Once the shelves were empty, people brought the books down to the tram stop together. 1639504 9743264"
        },
        {
          "ref": "e",
          "text": "The register lists site-36775000-04. 9831775: Once the shelves were empty, people brought the books down to the tram stop together. 9733971: The manager cancelled the appointment and put the newspapers back on their original shelf. 6139863: Once the shelves were empty, people brought the books down to the tram stop together. 6357828 674010 214179 5497649 4033510 9436950 1790779 3694969 5976526 8001484 9727031 4406342 2159627 260926 5342848 585323 6717669"
        },
        {
          "ref": "f",
          "text": "The register lists site-36775000-05. 5098059: Older visitors wanted a bench beside the water so they could rest during the walk. 2039207: One director worried that changing the entrance would make the building harder to find. 6454775: The new assistant was patient with callers and always let them explain what had happened. 7840473 292490 8966237 4343529 94823 9984795 2156910 6812257 1262801 277520 4281782 1751806 8682796 8250004 2535277 3616344 6547303"
        },
        {
          "ref": "g",
          "text": "The register lists site-36775000-06. 986543: A month earlier, these changes would have seemed impossible to everyone in the room. 9946849: The manager cancelled the appointment and put the newspapers back on their original shelf. 4873389: Several neighbours hoped to share the equipment, although the old timetable made that hard. 129121: People agreed to keep detailed records and come back before the end of the month. 7566666 4460541 9261867"
        },
        {
          "ref": "h",
          "text": "The register lists site-36775000-07. 4090972: The manager cancelled the appointment and put the newspapers back on their original shelf. 2369811: The group met without a formal chair, since nobody had offered to lead the discussion. 1036235: The group met without a formal chair, since nobody had offered to lead the discussion. 9625199 4240967 7197035 4908954 2650948 4984227 612082 676660 3158333 6675784 7094366 6308070 7957738 5958489 3397148 9722798 8077938"
        },
        {
          "ref": "i",
          "text": "The register lists site-36775000-08. 8964543: One director worried that changing the entrance would make the building harder to find. 3153946: People agreed to keep detailed records and come back before the end of the month. 1613803: The new assistant was patient with callers and always let them explain what had happened. 7179333 2712280 2625054 9242457 5209136 2705518 1991521 3191478 8885701 8066252 6797701 2237424 3752757 7454104 861504 1715074 4194324"
        },
        {
          "ref": "j",
          "text": "The register lists site-36775000-09. 6091539: Once the shelves were empty, people brought the books down to the tram stop together. 4717458: People agreed to keep detailed records and come back before the end of the month. 1211895: A month earlier, these changes would have seemed impossible to everyone in the room. 5963126 1498071 5890008 850241 3650725 2515237 9890270 7718478 2607742 9375785 8136885 4715050 4874744 1021048 5901008 6030190 1085347"
        },
        {
          "ref": "k",
          "text": "The register lists site-36775000-10. 4902935: Before the holidays, the committee asked residents to write one observation on a postcard. 9867589: Several neighbours hoped to share the equipment, although the old timetable made that hard. 2685157: A month earlier, these changes would have seemed impossible to everyone in the room. 4722644: The new assistant was patient with callers and always let them explain what had happened. 6730152 2107371 1649703"
        }
      ]
    }
  ]
}
```

### 2026-12-31 04:08:02 +0330 · passage · passage-validation

[Event 9](events/000009-20261231-040802+0330-passage-passage-validation.json)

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

### 2026-12-31 04:08:03 +0330 · passage_suitability · operation-started

[Event 11](events/000011-20261231-040803+0330-passage_suitability-operation-started.json)

```
{
  "module_id": "1310a7e9-79c5-46cf-aa00-4d9e0bd31657",
  "operation": "generate",
  "request": {
    "passage_version": "210b81972fd92564e2985f2c0284162d643c5fc46e10a7595afe063f5e3fc5e7",
    "title": "site-36775000",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "text": "The register lists site-36775000-00, site-36775000-01, site-36775000-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "text": "4680157: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "text": "4479196: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "text": "5311688: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "text": "365800 314597 3903869 8813074 885797 6815724 7128584 5597613 4120915 6513455 3953454 6945810 3087678 1156746"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "text": "The register lists site-36775000-03."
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
        "text": "9342555: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "text": "2249045: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "text": "3971280 8069111 5543819 4874233 2897974 9806635 7654504 2087975 3236591 5847038 9915397 6899619 9349768 4700507 8389579 7829232"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "text": "The register lists site-36775000-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "text": "4329818: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "text": "4008975: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "text": "3630820: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "text": "1693326 9759267 3980140 4929019 9470497 7077826 3969480 3727622 672416 104714 8740230 7091307 7324240 4409792 103637 9716987"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "text": "The register lists site-36775000-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "text": "8424744: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "text": "1327491: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "text": "7319517: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "text": "701880: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "d6",
        "paragraph": "d",
        "text": "1639504 9743264"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "text": "The register lists site-36775000-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "text": "9831775: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "text": "9733971: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "text": "6139863: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "text": "6357828 674010 214179 5497649 4033510 9436950 1790779 3694969 5976526 8001484 9727031 4406342 2159627 260926 5342848 585323 6717669"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "text": "The register lists site-36775000-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "text": "5098059: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "text": "2039207: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "text": "6454775: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "text": "7840473 292490 8966237 4343529 94823 9984795 2156910 6812257 1262801 277520 4281782 1751806 8682796 8250004 2535277 3616344 6547303"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "text": "The register lists site-36775000-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "text": "986543: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "text": "9946849: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "text": "4873389: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "text": "129121: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "text": "7566666 4460541 9261867"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "text": "The register lists site-36775000-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "text": "4090972: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "text": "2369811: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "text": "1036235: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "text": "9625199 4240967 7197035 4908954 2650948 4984227 612082 676660 3158333 6675784 7094366 6308070 7957738 5958489 3397148 9722798 8077938"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "text": "The register lists site-36775000-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "text": "8964543: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "text": "3153946: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "text": "1613803: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "text": "7179333 2712280 2625054 9242457 5209136 2705518 1991521 3191478 8885701 8066252 6797701 2237424 3752757 7454104 861504 1715074 4194324"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "text": "The register lists site-36775000-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "text": "6091539: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "text": "4717458: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "text": "1211895: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "text": "5963126 1498071 5890008 850241 3650725 2515237 9890270 7718478 2607742 9375785 8136885 4715050 4874744 1021048 5901008 6030190 1085347"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "text": "The register lists site-36775000-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "text": "4902935: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "text": "9867589: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "text": "2685157: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "text": "4722644: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "k6",
        "paragraph": "k",
        "text": "6730152 2107371 1649703"
      }
    ],
    "assessment_contract": {
      "scoring_units": 10,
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
        "title": "site-36775000",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-36775000-00, site-36775000-01, site-36775000-alternate. 4680157: During the second visit, each child received a card with a picture of the garden. 4479196: The group met without a formal chair, since nobody had offered to lead the discussion. 5311688: People agreed to keep detailed records and come back before the end of the month. 365800 314597 3903869 8813074 885797 6815724 7128584 5597613 4120915 6513455 3953454 6945810 3087678 1156746"
          },
          {
            "ref": "b",
            "text": "The register lists site-36775000-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 9342555: At first, the application arrived in a sealed envelope that someone left by the main door. 2249045: During the second visit, each child received a card with a picture of the garden. 3971280 8069111 5543819 4874233 2897974 9806635 7654504 2087975 3236591 5847038 9915397 6899619 9349768 4700507 8389579 7829232"
          },
          {
            "ref": "c",
            "text": "The register lists site-36775000-02. 4329818: Once the shelves were empty, people brought the books down to the tram stop together. 4008975: Once the shelves were empty, people brought the books down to the tram stop together. 3630820: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 1693326 9759267 3980140 4929019 9470497 7077826 3969480 3727622 672416 104714 8740230 7091307 7324240 4409792 103637 9716987"
          },
          {
            "ref": "d",
            "text": "The register lists site-36775000-03. 8424744: A month earlier, these changes would have seemed impossible to everyone in the room. 1327491: Older visitors wanted a bench beside the water so they could rest during the walk. 7319517: The manager cancelled the appointment and put the newspapers back on their original shelf. 701880: Once the shelves were empty, people brought the books down to the tram stop together. 1639504 9743264"
          },
          {
            "ref": "e",
            "text": "The register lists site-36775000-04. 9831775: Once the shelves were empty, people brought the books down to the tram stop together. 9733971: The manager cancelled the appointment and put the newspapers back on their original shelf. 6139863: Once the shelves were empty, people brought the books down to the tram stop together. 6357828 674010 214179 5497649 4033510 9436950 1790779 3694969 5976526 8001484 9727031 4406342 2159627 260926 5342848 585323 6717669"
          },
          {
            "ref": "f",
            "text": "The register lists site-36775000-05. 5098059: Older visitors wanted a bench beside the water so they could rest during the walk. 2039207: One director worried that changing the entrance would make the building harder to find. 6454775: The new assistant was patient with callers and always let them explain what had happened. 7840473 292490 8966237 4343529 94823 9984795 2156910 6812257 1262801 277520 4281782 1751806 8682796 8250004 2535277 3616344 6547303"
          },
          {
            "ref": "g",
            "text": "The register lists site-36775000-06. 986543: A month earlier, these changes would have seemed impossible to everyone in the room. 9946849: The manager cancelled the appointment and put the newspapers back on their original shelf. 4873389: Several neighbours hoped to share the equipment, although the old timetable made that hard. 129121: People agreed to keep detailed records and come back before the end of the month. 7566666 4460541 9261867"
          },
          {
            "ref": "h",
            "text": "The register lists site-36775000-07. 4090972: The manager cancelled the appointment and put the newspapers back on their original shelf. 2369811: The group met without a formal chair, since nobody had offered to lead the discussion. 1036235: The group met without a formal chair, since nobody had offered to lead the discussion. 9625199 4240967 7197035 4908954 2650948 4984227 612082 676660 3158333 6675784 7094366 6308070 7957738 5958489 3397148 9722798 8077938"
          },
          {
            "ref": "i",
            "text": "The register lists site-36775000-08. 8964543: One director worried that changing the entrance would make the building harder to find. 3153946: People agreed to keep detailed records and come back before the end of the month. 1613803: The new assistant was patient with callers and always let them explain what had happened. 7179333 2712280 2625054 9242457 5209136 2705518 1991521 3191478 8885701 8066252 6797701 2237424 3752757 7454104 861504 1715074 4194324"
          },
          {
            "ref": "j",
            "text": "The register lists site-36775000-09. 6091539: Once the shelves were empty, people brought the books down to the tram stop together. 4717458: People agreed to keep detailed records and come back before the end of the month. 1211895: A month earlier, these changes would have seemed impossible to everyone in the room. 5963126 1498071 5890008 850241 3650725 2515237 9890270 7718478 2607742 9375785 8136885 4715050 4874744 1021048 5901008 6030190 1085347"
          },
          {
            "ref": "k",
            "text": "The register lists site-36775000-10. 4902935: Before the holidays, the committee asked residents to write one observation on a postcard. 9867589: Several neighbours hoped to share the equipment, although the old timetable made that hard. 2685157: A month earlier, these changes would have seemed impossible to everyone in the room. 4722644: The new assistant was patient with callers and always let them explain what had happened. 6730152 2107371 1649703"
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

### 2026-12-31 04:08:03 +0330 · passage_suitability · decoded-response

[Event 12](events/000012-20261231-040803+0330-passage_suitability-decoded-response.json)

```
{
  "passage_version": "210b81972fd92564e2985f2c0284162d643c5fc46e10a7595afe063f5e3fc5e7",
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
        "k6"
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

### 2026-12-31 04:08:03 +0330 · passage_suitability · validated-response

[Event 13](events/000013-20261231-040803+0330-passage_suitability-validated-response.json)

```
{
  "passage_version": "210b81972fd92564e2985f2c0284162d643c5fc46e10a7595afe063f5e3fc5e7",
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
        "k6"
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

### 2026-12-31 04:08:03 +0330 · passage_suitability · suitability-record-validation

[Event 15](events/000015-20261231-040803+0330-passage_suitability-suitability-record-validation.json)

```
{
  "attempt": 1,
  "passage_version": "210b81972fd92564e2985f2c0284162d643c5fc46e10a7595afe063f5e3fc5e7",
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
        "k6"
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

### 2026-12-31 04:08:03 +0330 · passage_suitability · suitability-disposition

[Event 16](events/000016-20261231-040803+0330-passage_suitability-suitability-disposition.json)

```
{
  "passage_version": "210b81972fd92564e2985f2c0284162d643c5fc46e10a7595afe063f5e3fc5e7",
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
        "k6"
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
  "global_operations_remaining": 8,
  "global_http_requests_remaining": 14
}
```

### 2026-12-31 04:08:03 +0330 · passage · passage-retained

[Event 31](events/000031-20261231-040803+0330-passage-passage-retained.json)

```
{
  "passage_version": "210b81972fd92564e2985f2c0284162d643c5fc46e10a7595afe063f5e3fc5e7",
  "reason": "approved_opportunities_satisfy_blueprint"
}
```

### 2026-12-31 04:08:03 +0330 · passage · passage-frozen

[Event 33](events/000033-20261231-040803+0330-passage-passage-frozen.json)

```
[
  {
    "slot": "passage-a",
    "title": "site-36775000",
    "paragraphs": [
      {
        "ref": "a",
        "text": "The register lists site-36775000-00, site-36775000-01, site-36775000-alternate. 4680157: During the second visit, each child received a card with a picture of the garden. 4479196: The group met without a formal chair, since nobody had offered to lead the discussion. 5311688: People agreed to keep detailed records and come back before the end of the month. 365800 314597 3903869 8813074 885797 6815724 7128584 5597613 4120915 6513455 3953454 6945810 3087678 1156746"
      },
      {
        "ref": "b",
        "text": "The register lists site-36775000-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 9342555: At first, the application arrived in a sealed envelope that someone left by the main door. 2249045: During the second visit, each child received a card with a picture of the garden. 3971280 8069111 5543819 4874233 2897974 9806635 7654504 2087975 3236591 5847038 9915397 6899619 9349768 4700507 8389579 7829232"
      },
      {
        "ref": "c",
        "text": "The register lists site-36775000-02. 4329818: Once the shelves were empty, people brought the books down to the tram stop together. 4008975: Once the shelves were empty, people brought the books down to the tram stop together. 3630820: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 1693326 9759267 3980140 4929019 9470497 7077826 3969480 3727622 672416 104714 8740230 7091307 7324240 4409792 103637 9716987"
      },
      {
        "ref": "d",
        "text": "The register lists site-36775000-03. 8424744: A month earlier, these changes would have seemed impossible to everyone in the room. 1327491: Older visitors wanted a bench beside the water so they could rest during the walk. 7319517: The manager cancelled the appointment and put the newspapers back on their original shelf. 701880: Once the shelves were empty, people brought the books down to the tram stop together. 1639504 9743264"
      },
      {
        "ref": "e",
        "text": "The register lists site-36775000-04. 9831775: Once the shelves were empty, people brought the books down to the tram stop together. 9733971: The manager cancelled the appointment and put the newspapers back on their original shelf. 6139863: Once the shelves were empty, people brought the books down to the tram stop together. 6357828 674010 214179 5497649 4033510 9436950 1790779 3694969 5976526 8001484 9727031 4406342 2159627 260926 5342848 585323 6717669"
      },
      {
        "ref": "f",
        "text": "The register lists site-36775000-05. 5098059: Older visitors wanted a bench beside the water so they could rest during the walk. 2039207: One director worried that changing the entrance would make the building harder to find. 6454775: The new assistant was patient with callers and always let them explain what had happened. 7840473 292490 8966237 4343529 94823 9984795 2156910 6812257 1262801 277520 4281782 1751806 8682796 8250004 2535277 3616344 6547303"
      },
      {
        "ref": "g",
        "text": "The register lists site-36775000-06. 986543: A month earlier, these changes would have seemed impossible to everyone in the room. 9946849: The manager cancelled the appointment and put the newspapers back on their original shelf. 4873389: Several neighbours hoped to share the equipment, although the old timetable made that hard. 129121: People agreed to keep detailed records and come back before the end of the month. 7566666 4460541 9261867"
      },
      {
        "ref": "h",
        "text": "The register lists site-36775000-07. 4090972: The manager cancelled the appointment and put the newspapers back on their original shelf. 2369811: The group met without a formal chair, since nobody had offered to lead the discussion. 1036235: The group met without a formal chair, since nobody had offered to lead the discussion. 9625199 4240967 7197035 4908954 2650948 4984227 612082 676660 3158333 6675784 7094366 6308070 7957738 5958489 3397148 9722798 8077938"
      },
      {
        "ref": "i",
        "text": "The register lists site-36775000-08. 8964543: One director worried that changing the entrance would make the building harder to find. 3153946: People agreed to keep detailed records and come back before the end of the month. 1613803: The new assistant was patient with callers and always let them explain what had happened. 7179333 2712280 2625054 9242457 5209136 2705518 1991521 3191478 8885701 8066252 6797701 2237424 3752757 7454104 861504 1715074 4194324"
      },
      {
        "ref": "j",
        "text": "The register lists site-36775000-09. 6091539: Once the shelves were empty, people brought the books down to the tram stop together. 4717458: People agreed to keep detailed records and come back before the end of the month. 1211895: A month earlier, these changes would have seemed impossible to everyone in the room. 5963126 1498071 5890008 850241 3650725 2515237 9890270 7718478 2607742 9375785 8136885 4715050 4874744 1021048 5901008 6030190 1085347"
      },
      {
        "ref": "k",
        "text": "The register lists site-36775000-10. 4902935: Before the holidays, the committee asked residents to write one observation on a postcard. 9867589: Several neighbours hoped to share the equipment, although the old timetable made that hard. 2685157: A month earlier, these changes would have seemed impossible to everyone in the room. 4722644: The new assistant was patient with callers and always let them explain what had happened. 6730152 2107371 1649703"
      }
    ]
  }
]
```

## Question generation

### 2026-12-31 04:08:03 +0330 · question_feasibility · operation-started

[Event 18](events/000018-20261231-040803+0330-question_feasibility-operation-started.json)

```
{
  "module_id": "1310a7e9-79c5-46cf-aa00-4d9e0bd31657",
  "operation": "generate",
  "request": {
    "passage_version": "210b81972fd92564e2985f2c0284162d643c5fc46e10a7595afe063f5e3fc5e7",
    "title": "site-36775000",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "text": "The register lists site-36775000-00, site-36775000-01, site-36775000-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "text": "4680157: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "text": "4479196: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "text": "5311688: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "text": "365800 314597 3903869 8813074 885797 6815724 7128584 5597613 4120915 6513455 3953454 6945810 3087678 1156746"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "text": "The register lists site-36775000-03."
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
        "text": "9342555: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "text": "2249045: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "text": "3971280 8069111 5543819 4874233 2897974 9806635 7654504 2087975 3236591 5847038 9915397 6899619 9349768 4700507 8389579 7829232"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "text": "The register lists site-36775000-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "text": "4329818: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "text": "4008975: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "text": "3630820: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "text": "1693326 9759267 3980140 4929019 9470497 7077826 3969480 3727622 672416 104714 8740230 7091307 7324240 4409792 103637 9716987"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "text": "The register lists site-36775000-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "text": "8424744: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "text": "1327491: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "text": "7319517: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "text": "701880: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "d6",
        "paragraph": "d",
        "text": "1639504 9743264"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "text": "The register lists site-36775000-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "text": "9831775: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "text": "9733971: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "text": "6139863: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "text": "6357828 674010 214179 5497649 4033510 9436950 1790779 3694969 5976526 8001484 9727031 4406342 2159627 260926 5342848 585323 6717669"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "text": "The register lists site-36775000-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "text": "5098059: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "text": "2039207: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "text": "6454775: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "text": "7840473 292490 8966237 4343529 94823 9984795 2156910 6812257 1262801 277520 4281782 1751806 8682796 8250004 2535277 3616344 6547303"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "text": "The register lists site-36775000-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "text": "986543: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "text": "9946849: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "text": "4873389: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "text": "129121: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "text": "7566666 4460541 9261867"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "text": "The register lists site-36775000-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "text": "4090972: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "text": "2369811: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "text": "1036235: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "text": "9625199 4240967 7197035 4908954 2650948 4984227 612082 676660 3158333 6675784 7094366 6308070 7957738 5958489 3397148 9722798 8077938"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "text": "The register lists site-36775000-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "text": "8964543: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "text": "3153946: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "text": "1613803: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "text": "7179333 2712280 2625054 9242457 5209136 2705518 1991521 3191478 8885701 8066252 6797701 2237424 3752757 7454104 861504 1715074 4194324"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "text": "The register lists site-36775000-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "text": "6091539: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "text": "4717458: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "text": "1211895: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "text": "5963126 1498071 5890008 850241 3650725 2515237 9890270 7718478 2607742 9375785 8136885 4715050 4874744 1021048 5901008 6030190 1085347"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "text": "The register lists site-36775000-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "text": "4902935: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "text": "9867589: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "text": "2685157: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "text": "4722644: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "k6",
        "paragraph": "k",
        "text": "6730152 2107371 1649703"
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
          "k6"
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
        "title": "site-36775000",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-36775000-00, site-36775000-01, site-36775000-alternate. 4680157: During the second visit, each child received a card with a picture of the garden. 4479196: The group met without a formal chair, since nobody had offered to lead the discussion. 5311688: People agreed to keep detailed records and come back before the end of the month. 365800 314597 3903869 8813074 885797 6815724 7128584 5597613 4120915 6513455 3953454 6945810 3087678 1156746"
          },
          {
            "ref": "b",
            "text": "The register lists site-36775000-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 9342555: At first, the application arrived in a sealed envelope that someone left by the main door. 2249045: During the second visit, each child received a card with a picture of the garden. 3971280 8069111 5543819 4874233 2897974 9806635 7654504 2087975 3236591 5847038 9915397 6899619 9349768 4700507 8389579 7829232"
          },
          {
            "ref": "c",
            "text": "The register lists site-36775000-02. 4329818: Once the shelves were empty, people brought the books down to the tram stop together. 4008975: Once the shelves were empty, people brought the books down to the tram stop together. 3630820: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 1693326 9759267 3980140 4929019 9470497 7077826 3969480 3727622 672416 104714 8740230 7091307 7324240 4409792 103637 9716987"
          },
          {
            "ref": "d",
            "text": "The register lists site-36775000-03. 8424744: A month earlier, these changes would have seemed impossible to everyone in the room. 1327491: Older visitors wanted a bench beside the water so they could rest during the walk. 7319517: The manager cancelled the appointment and put the newspapers back on their original shelf. 701880: Once the shelves were empty, people brought the books down to the tram stop together. 1639504 9743264"
          },
          {
            "ref": "e",
            "text": "The register lists site-36775000-04. 9831775: Once the shelves were empty, people brought the books down to the tram stop together. 9733971: The manager cancelled the appointment and put the newspapers back on their original shelf. 6139863: Once the shelves were empty, people brought the books down to the tram stop together. 6357828 674010 214179 5497649 4033510 9436950 1790779 3694969 5976526 8001484 9727031 4406342 2159627 260926 5342848 585323 6717669"
          },
          {
            "ref": "f",
            "text": "The register lists site-36775000-05. 5098059: Older visitors wanted a bench beside the water so they could rest during the walk. 2039207: One director worried that changing the entrance would make the building harder to find. 6454775: The new assistant was patient with callers and always let them explain what had happened. 7840473 292490 8966237 4343529 94823 9984795 2156910 6812257 1262801 277520 4281782 1751806 8682796 8250004 2535277 3616344 6547303"
          },
          {
            "ref": "g",
            "text": "The register lists site-36775000-06. 986543: A month earlier, these changes would have seemed impossible to everyone in the room. 9946849: The manager cancelled the appointment and put the newspapers back on their original shelf. 4873389: Several neighbours hoped to share the equipment, although the old timetable made that hard. 129121: People agreed to keep detailed records and come back before the end of the month. 7566666 4460541 9261867"
          },
          {
            "ref": "h",
            "text": "The register lists site-36775000-07. 4090972: The manager cancelled the appointment and put the newspapers back on their original shelf. 2369811: The group met without a formal chair, since nobody had offered to lead the discussion. 1036235: The group met without a formal chair, since nobody had offered to lead the discussion. 9625199 4240967 7197035 4908954 2650948 4984227 612082 676660 3158333 6675784 7094366 6308070 7957738 5958489 3397148 9722798 8077938"
          },
          {
            "ref": "i",
            "text": "The register lists site-36775000-08. 8964543: One director worried that changing the entrance would make the building harder to find. 3153946: People agreed to keep detailed records and come back before the end of the month. 1613803: The new assistant was patient with callers and always let them explain what had happened. 7179333 2712280 2625054 9242457 5209136 2705518 1991521 3191478 8885701 8066252 6797701 2237424 3752757 7454104 861504 1715074 4194324"
          },
          {
            "ref": "j",
            "text": "The register lists site-36775000-09. 6091539: Once the shelves were empty, people brought the books down to the tram stop together. 4717458: People agreed to keep detailed records and come back before the end of the month. 1211895: A month earlier, these changes would have seemed impossible to everyone in the room. 5963126 1498071 5890008 850241 3650725 2515237 9890270 7718478 2607742 9375785 8136885 4715050 4874744 1021048 5901008 6030190 1085347"
          },
          {
            "ref": "k",
            "text": "The register lists site-36775000-10. 4902935: Before the holidays, the committee asked residents to write one observation on a postcard. 9867589: Several neighbours hoped to share the equipment, although the old timetable made that hard. 2685157: A month earlier, these changes would have seemed impossible to everyone in the room. 4722644: The new assistant was patient with callers and always let them explain what had happened. 6730152 2107371 1649703"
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

### 2026-12-31 04:08:03 +0330 · question_feasibility · decoded-response

[Event 19](events/000019-20261231-040803+0330-question_feasibility-decoded-response.json)

```
{
  "passage_version": "210b81972fd92564e2985f2c0284162d643c5fc46e10a7595afe063f5e3fc5e7",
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

### 2026-12-31 04:08:03 +0330 · question_feasibility · validated-response

[Event 20](events/000020-20261231-040803+0330-question_feasibility-validated-response.json)

```
{
  "passage_version": "210b81972fd92564e2985f2c0284162d643c5fc46e10a7595afe063f5e3fc5e7",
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

### 2026-12-31 04:08:03 +0330 · questions · opportunities-discovered

[Event 22](events/000022-20261231-040803+0330-questions-opportunities-discovered.json)

```
{
  "passage_version": "210b81972fd92564e2985f2c0284162d643c5fc46e10a7595afe063f5e3fc5e7",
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
  "rejected": [],
  "retained_proposals": []
}
```

### 2026-12-31 04:08:03 +0330 · opportunity_review · operation-started

[Event 24](events/000024-20261231-040803+0330-opportunity_review-operation-started.json)

```
{
  "module_id": "1310a7e9-79c5-46cf-aa00-4d9e0bd31657",
  "operation": "generate",
  "request": {
    "passage_version": "210b81972fd92564e2985f2c0284162d643c5fc46e10a7595afe063f5e3fc5e7",
    "title": "site-36775000",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "text": "The register lists site-36775000-00, site-36775000-01, site-36775000-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "text": "4680157: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "text": "4479196: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "text": "5311688: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "text": "365800 314597 3903869 8813074 885797 6815724 7128584 5597613 4120915 6513455 3953454 6945810 3087678 1156746"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "text": "The register lists site-36775000-03."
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
        "text": "9342555: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "text": "2249045: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "text": "3971280 8069111 5543819 4874233 2897974 9806635 7654504 2087975 3236591 5847038 9915397 6899619 9349768 4700507 8389579 7829232"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "text": "The register lists site-36775000-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "text": "4329818: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "text": "4008975: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "text": "3630820: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "text": "1693326 9759267 3980140 4929019 9470497 7077826 3969480 3727622 672416 104714 8740230 7091307 7324240 4409792 103637 9716987"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "text": "The register lists site-36775000-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "text": "8424744: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "text": "1327491: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "text": "7319517: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "text": "701880: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "d6",
        "paragraph": "d",
        "text": "1639504 9743264"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "text": "The register lists site-36775000-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "text": "9831775: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "text": "9733971: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "text": "6139863: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "text": "6357828 674010 214179 5497649 4033510 9436950 1790779 3694969 5976526 8001484 9727031 4406342 2159627 260926 5342848 585323 6717669"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "text": "The register lists site-36775000-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "text": "5098059: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "text": "2039207: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "text": "6454775: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "text": "7840473 292490 8966237 4343529 94823 9984795 2156910 6812257 1262801 277520 4281782 1751806 8682796 8250004 2535277 3616344 6547303"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "text": "The register lists site-36775000-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "text": "986543: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "text": "9946849: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "text": "4873389: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "text": "129121: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "text": "7566666 4460541 9261867"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "text": "The register lists site-36775000-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "text": "4090972: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "text": "2369811: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "text": "1036235: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "text": "9625199 4240967 7197035 4908954 2650948 4984227 612082 676660 3158333 6675784 7094366 6308070 7957738 5958489 3397148 9722798 8077938"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "text": "The register lists site-36775000-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "text": "8964543: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "text": "3153946: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "text": "1613803: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "text": "7179333 2712280 2625054 9242457 5209136 2705518 1991521 3191478 8885701 8066252 6797701 2237424 3752757 7454104 861504 1715074 4194324"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "text": "The register lists site-36775000-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "text": "6091539: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "text": "4717458: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "text": "1211895: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "text": "5963126 1498071 5890008 850241 3650725 2515237 9890270 7718478 2607742 9375785 8136885 4715050 4874744 1021048 5901008 6030190 1085347"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "text": "The register lists site-36775000-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "text": "4902935: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "text": "9867589: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "text": "2685157: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "text": "4722644: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "k6",
        "paragraph": "k",
        "text": "6730152 2107371 1649703"
      }
    ],
    "assessment_contract": {
      "scoring_units": 10,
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
        "task_id": null,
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
        "task_id": null,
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
        "task_id": null,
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
        "task_id": null,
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
        "task_id": null,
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
        "task_id": null,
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
        "task_id": null,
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
        "task_id": null,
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

### 2026-12-31 04:08:03 +0330 · opportunity_review · decoded-response

[Event 25](events/000025-20261231-040803+0330-opportunity_review-decoded-response.json)

```
{
  "passage_version": "210b81972fd92564e2985f2c0284162d643c5fc46e10a7595afe063f5e3fc5e7",
  "verdicts": [
    {
      "id": "o-01",
      "answer": "site-36775000-00",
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
      "answer": "site-36775000-01",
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
      "answer": "site-36775000-alternate",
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

### 2026-12-31 04:08:03 +0330 · opportunity_review · validated-response

[Event 26](events/000026-20261231-040803+0330-opportunity_review-validated-response.json)

```
{
  "passage_version": "210b81972fd92564e2985f2c0284162d643c5fc46e10a7595afe063f5e3fc5e7",
  "opportunities": [],
  "verdicts": [
    {
      "id": "o-01",
      "answer": "site-36775000-00",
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
      "answer": "site-36775000-01",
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
      "answer": "site-36775000-alternate",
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

### 2026-12-31 04:08:03 +0330 · questions · opportunity-review

[Event 28](events/000028-20261231-040803+0330-questions-opportunity-review.json)

```
{
  "passage_version": "210b81972fd92564e2985f2c0284162d643c5fc46e10a7595afe063f5e3fc5e7",
  "verdicts": [
    {
      "id": "o-01",
      "answer": "site-36775000-00",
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
      "answer": "site-36775000-01",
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
      "answer": "site-36775000-alternate",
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
    "global_operations_remaining": 6,
    "global_http_requests_remaining": 12
  }
}
```

### 2026-12-31 04:08:03 +0330 · questions · opportunities-qualified

[Event 29](events/000029-20261231-040803+0330-questions-opportunities-qualified.json)

```
{
  "passage_version": "210b81972fd92564e2985f2c0284162d643c5fc46e10a7595afe063f5e3fc5e7",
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
        "task_id": null
      },
      "verdict": {
        "id": "o-01",
        "reason": "Fixture opportunity evaluation.",
        "answer": "site-36775000-00",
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
        "task_id": null
      },
      "verdict": {
        "id": "o-02",
        "reason": "Fixture opportunity evaluation.",
        "answer": "site-36775000-01",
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
        "task_id": null
      },
      "verdict": {
        "id": "o-03",
        "reason": "Fixture opportunity evaluation.",
        "answer": "Detail 3 choice a",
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
        "task_id": null
      },
      "verdict": {
        "id": "o-04",
        "reason": "Fixture opportunity evaluation.",
        "answer": "The register",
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
        "task_id": null
      },
      "verdict": {
        "id": "o-05",
        "reason": "Fixture opportunity evaluation.",
        "answer": "Detail 5 choice a",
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
        "task_id": "g-a"
      },
      "verdict": {
        "id": "o-06",
        "reason": "Fixture opportunity evaluation.",
        "answer": "Endings option b",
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
        "task_id": "g-a"
      },
      "verdict": {
        "id": "o-07",
        "reason": "Fixture opportunity evaluation.",
        "answer": "Endings option c",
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
        "task_id": "g-a"
      },
      "verdict": {
        "id": "o-08",
        "reason": "Fixture opportunity evaluation.",
        "answer": "Endings option d",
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
        "task_id": null
      },
      "verdict": {
        "id": "o-09",
        "reason": "Fixture opportunity evaluation.",
        "answer": "Detail 9 choice a",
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
        "task_id": null
      },
      "verdict": {
        "id": "o-10",
        "reason": "Fixture opportunity evaluation.",
        "answer": "Detail 10 choice a",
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
        "task_id": null
      },
      "verdict": {
        "id": "o-11",
        "reason": "Fixture opportunity evaluation.",
        "answer": "site-36775000-alternate",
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

### 2026-12-31 04:08:03 +0330 · questions · allocation-succeeded

[Event 30](events/000030-20261231-040803+0330-questions-allocation-succeeded.json)

```
{
  "passage_version": "210b81972fd92564e2985f2c0284162d643c5fc46e10a7595afe063f5e3fc5e7",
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

### 2026-12-31 04:08:03 +0330 · questions · operation-started

[Event 35](events/000035-20261231-040803+0330-questions-operation-started.json)

```
{
  "module_id": "1310a7e9-79c5-46cf-aa00-4d9e0bd31657",
  "operation": "generate",
  "request": {
    "_candidate_id": "1310a7e9-79c5-46cf-aa00-4d9e0bd31657",
    "slots": [
      {
        "slot": "passage-a",
        "band": "B2",
        "genre": "opinion_article",
        "topic": "public services",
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
        "title": "site-36775000",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-36775000-00, site-36775000-01, site-36775000-alternate. 4680157: During the second visit, each child received a card with a picture of the garden. 4479196: The group met without a formal chair, since nobody had offered to lead the discussion. 5311688: People agreed to keep detailed records and come back before the end of the month. 365800 314597 3903869 8813074 885797 6815724 7128584 5597613 4120915 6513455 3953454 6945810 3087678 1156746"
          },
          {
            "ref": "b",
            "text": "The register lists site-36775000-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 9342555: At first, the application arrived in a sealed envelope that someone left by the main door. 2249045: During the second visit, each child received a card with a picture of the garden. 3971280 8069111 5543819 4874233 2897974 9806635 7654504 2087975 3236591 5847038 9915397 6899619 9349768 4700507 8389579 7829232"
          },
          {
            "ref": "c",
            "text": "The register lists site-36775000-02. 4329818: Once the shelves were empty, people brought the books down to the tram stop together. 4008975: Once the shelves were empty, people brought the books down to the tram stop together. 3630820: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 1693326 9759267 3980140 4929019 9470497 7077826 3969480 3727622 672416 104714 8740230 7091307 7324240 4409792 103637 9716987"
          },
          {
            "ref": "d",
            "text": "The register lists site-36775000-03. 8424744: A month earlier, these changes would have seemed impossible to everyone in the room. 1327491: Older visitors wanted a bench beside the water so they could rest during the walk. 7319517: The manager cancelled the appointment and put the newspapers back on their original shelf. 701880: Once the shelves were empty, people brought the books down to the tram stop together. 1639504 9743264"
          },
          {
            "ref": "e",
            "text": "The register lists site-36775000-04. 9831775: Once the shelves were empty, people brought the books down to the tram stop together. 9733971: The manager cancelled the appointment and put the newspapers back on their original shelf. 6139863: Once the shelves were empty, people brought the books down to the tram stop together. 6357828 674010 214179 5497649 4033510 9436950 1790779 3694969 5976526 8001484 9727031 4406342 2159627 260926 5342848 585323 6717669"
          },
          {
            "ref": "f",
            "text": "The register lists site-36775000-05. 5098059: Older visitors wanted a bench beside the water so they could rest during the walk. 2039207: One director worried that changing the entrance would make the building harder to find. 6454775: The new assistant was patient with callers and always let them explain what had happened. 7840473 292490 8966237 4343529 94823 9984795 2156910 6812257 1262801 277520 4281782 1751806 8682796 8250004 2535277 3616344 6547303"
          },
          {
            "ref": "g",
            "text": "The register lists site-36775000-06. 986543: A month earlier, these changes would have seemed impossible to everyone in the room. 9946849: The manager cancelled the appointment and put the newspapers back on their original shelf. 4873389: Several neighbours hoped to share the equipment, although the old timetable made that hard. 129121: People agreed to keep detailed records and come back before the end of the month. 7566666 4460541 9261867"
          },
          {
            "ref": "h",
            "text": "The register lists site-36775000-07. 4090972: The manager cancelled the appointment and put the newspapers back on their original shelf. 2369811: The group met without a formal chair, since nobody had offered to lead the discussion. 1036235: The group met without a formal chair, since nobody had offered to lead the discussion. 9625199 4240967 7197035 4908954 2650948 4984227 612082 676660 3158333 6675784 7094366 6308070 7957738 5958489 3397148 9722798 8077938"
          },
          {
            "ref": "i",
            "text": "The register lists site-36775000-08. 8964543: One director worried that changing the entrance would make the building harder to find. 3153946: People agreed to keep detailed records and come back before the end of the month. 1613803: The new assistant was patient with callers and always let them explain what had happened. 7179333 2712280 2625054 9242457 5209136 2705518 1991521 3191478 8885701 8066252 6797701 2237424 3752757 7454104 861504 1715074 4194324"
          },
          {
            "ref": "j",
            "text": "The register lists site-36775000-09. 6091539: Once the shelves were empty, people brought the books down to the tram stop together. 4717458: People agreed to keep detailed records and come back before the end of the month. 1211895: A month earlier, these changes would have seemed impossible to everyone in the room. 5963126 1498071 5890008 850241 3650725 2515237 9890270 7718478 2607742 9375785 8136885 4715050 4874744 1021048 5901008 6030190 1085347"
          },
          {
            "ref": "k",
            "text": "The register lists site-36775000-10. 4902935: Before the holidays, the committee asked residents to write one observation on a postcard. 9867589: Several neighbours hoped to share the equipment, although the old timetable made that hard. 2685157: A month earlier, these changes would have seemed impossible to everyone in the room. 4722644: The new assistant was patient with callers and always let them explain what had happened. 6730152 2107371 1649703"
          }
        ]
      }
    ],
    "passage_version": "210b81972fd92564e2985f2c0284162d643c5fc46e10a7595afe063f5e3fc5e7",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 79,
        "text": "The register lists site-36775000-00, site-36775000-01, site-36775000-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 80,
        "end": 170,
        "text": "4680157: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 171,
        "end": 266,
        "text": "4479196: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 267,
        "end": 357,
        "text": "5311688: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 358,
        "end": 466,
        "text": "365800 314597 3903869 8813074 885797 6815724 7128584 5597613 4120915 6513455 3953454 6945810 3087678 1156746"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 36,
        "text": "The register lists site-36775000-03."
      },
      {
        "id": "b2",
        "paragraph": "b",
        "start": 37,
        "end": 48,
        "text": "It is open."
      },
      {
        "id": "b3",
        "paragraph": "b",
        "start": 49,
        "end": 119,
        "text": "The cabinet and the ledger are locked, and the noticeboard is covered."
      },
      {
        "id": "b4",
        "paragraph": "b",
        "start": 120,
        "end": 219,
        "text": "9342555: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 220,
        "end": 310,
        "text": "2249045: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 311,
        "end": 438,
        "text": "3971280 8069111 5543819 4874233 2897974 9806635 7654504 2087975 3236591 5847038 9915397 6899619 9349768 4700507 8389579 7829232"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 36,
        "text": "The register lists site-36775000-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 37,
        "end": 131,
        "text": "4329818: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 132,
        "end": 226,
        "text": "4008975: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 227,
        "end": 325,
        "text": "3630820: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 326,
        "end": 450,
        "text": "1693326 9759267 3980140 4929019 9470497 7077826 3969480 3727622 672416 104714 8740230 7091307 7324240 4409792 103637 9716987"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 36,
        "text": "The register lists site-36775000-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 37,
        "end": 130,
        "text": "8424744: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 131,
        "end": 222,
        "text": "1327491: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 223,
        "end": 322,
        "text": "7319517: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 323,
        "end": 416,
        "text": "701880: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "d6",
        "paragraph": "d",
        "start": 417,
        "end": 432,
        "text": "1639504 9743264"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 36,
        "text": "The register lists site-36775000-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 37,
        "end": 131,
        "text": "9831775: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 132,
        "end": 231,
        "text": "9733971: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 232,
        "end": 326,
        "text": "6139863: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 327,
        "end": 458,
        "text": "6357828 674010 214179 5497649 4033510 9436950 1790779 3694969 5976526 8001484 9727031 4406342 2159627 260926 5342848 585323 6717669"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 36,
        "text": "The register lists site-36775000-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 37,
        "end": 128,
        "text": "5098059: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 129,
        "end": 225,
        "text": "2039207: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 226,
        "end": 324,
        "text": "6454775: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 325,
        "end": 456,
        "text": "7840473 292490 8966237 4343529 94823 9984795 2156910 6812257 1262801 277520 4281782 1751806 8682796 8250004 2535277 3616344 6547303"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 36,
        "text": "The register lists site-36775000-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 37,
        "end": 129,
        "text": "986543: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 130,
        "end": 229,
        "text": "9946849: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 230,
        "end": 330,
        "text": "4873389: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 331,
        "end": 420,
        "text": "129121: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "start": 421,
        "end": 444,
        "text": "7566666 4460541 9261867"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 36,
        "text": "The register lists site-36775000-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 37,
        "end": 136,
        "text": "4090972: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 137,
        "end": 232,
        "text": "2369811: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 233,
        "end": 328,
        "text": "1036235: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 329,
        "end": 462,
        "text": "9625199 4240967 7197035 4908954 2650948 4984227 612082 676660 3158333 6675784 7094366 6308070 7957738 5958489 3397148 9722798 8077938"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 36,
        "text": "The register lists site-36775000-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 37,
        "end": 133,
        "text": "8964543: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 134,
        "end": 224,
        "text": "3153946: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 225,
        "end": 323,
        "text": "1613803: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 324,
        "end": 458,
        "text": "7179333 2712280 2625054 9242457 5209136 2705518 1991521 3191478 8885701 8066252 6797701 2237424 3752757 7454104 861504 1715074 4194324"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "start": 0,
        "end": 36,
        "text": "The register lists site-36775000-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "start": 37,
        "end": 131,
        "text": "6091539: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "start": 132,
        "end": 222,
        "text": "4717458: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "start": 223,
        "end": 316,
        "text": "1211895: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "start": 317,
        "end": 451,
        "text": "5963126 1498071 5890008 850241 3650725 2515237 9890270 7718478 2607742 9375785 8136885 4715050 4874744 1021048 5901008 6030190 1085347"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "start": 0,
        "end": 36,
        "text": "The register lists site-36775000-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "start": 37,
        "end": 136,
        "text": "4902935: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "start": 137,
        "end": 237,
        "text": "9867589: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "start": 238,
        "end": 331,
        "text": "2685157: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "start": 332,
        "end": 430,
        "text": "4722644: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "k6",
        "paragraph": "k",
        "start": 431,
        "end": 454,
        "text": "6730152 2107371 1649703"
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
        "correct_answer": "site-36775000-00",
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
        "correct_answer": "site-36775000-01",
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
        "id": "s-04cd007b91b656a60a503d554f51bf",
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

### 2026-12-31 04:08:03 +0330 · questions · decoded-response

[Event 36](events/000036-20261231-040803+0330-questions-decoded-response.json)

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
      "prompt": "What site-36775000 detail appears at number 1?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-36775000-00"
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
            "text": "site-36775000-00",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-2",
      "prompt": "What site-36775000 detail appears at number 2?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-36775000-01"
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
            "text": "site-36775000-01",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-3",
      "prompt": "What site-36775000 detail appears at number 3?",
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
            "text": "site-36775000-02",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-4",
      "prompt": "What site-36775000 detail appears at number 4?",
      "justification": "Fixture",
      "family": "REFERENCE_IDENTIFICATION",
      "candidate_id": "s-04cd007b91b656a60a503d554f51bf",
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
      "prompt": "What site-36775000 detail appears at number 5?",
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
            "text": "site-36775000-04",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "g",
            "text": "The register lists site-36775000-06",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-6",
      "prompt": "What site-36775000 detail appears at number 6?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "site-36775000-05",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-7",
      "prompt": "What site-36775000 detail appears at number 7?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-36775000-06",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-8",
      "prompt": "What site-36775000 detail appears at number 8?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-36775000-07",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-9",
      "prompt": "What site-36775000 detail appears at number 9?",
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
            "text": "site-36775000-08",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-10",
      "prompt": "What site-36775000 detail appears at number 10?",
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
            "text": "site-36775000-09",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "a",
            "text": "The register lists site-36775000-00, site-36775000-01, site-36775000-alternate",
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

### 2026-12-31 04:08:03 +0330 · questions · validated-response

[Event 37](events/000037-20261231-040803+0330-questions-validated-response.json)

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
      "prompt": "What site-36775000 detail appears at number 1?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-36775000-00"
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
            "text": "site-36775000-00",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-2",
      "prompt": "What site-36775000 detail appears at number 2?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-36775000-01"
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
            "text": "site-36775000-01",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-3",
      "prompt": "What site-36775000 detail appears at number 3?",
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
            "text": "site-36775000-02",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-4",
      "prompt": "What site-36775000 detail appears at number 4?",
      "justification": "Fixture",
      "family": "REFERENCE_IDENTIFICATION",
      "candidate_id": "s-04cd007b91b656a60a503d554f51bf",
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
      "prompt": "What site-36775000 detail appears at number 5?",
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
            "text": "site-36775000-04",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "g",
            "text": "The register lists site-36775000-06",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-6",
      "prompt": "What site-36775000 detail appears at number 6?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "site-36775000-05",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-7",
      "prompt": "What site-36775000 detail appears at number 7?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-36775000-06",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-8",
      "prompt": "What site-36775000 detail appears at number 8?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-36775000-07",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-9",
      "prompt": "What site-36775000 detail appears at number 9?",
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
            "text": "site-36775000-08",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-10",
      "prompt": "What site-36775000 detail appears at number 10?",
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
            "text": "site-36775000-09",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "a",
            "text": "The register lists site-36775000-00, site-36775000-01, site-36775000-alternate",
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

### 2026-12-31 04:08:04 +0330 · reference_resolution · reference-spans

[Event 39](events/000039-20261231-040804+0330-reference_resolution-reference-spans.json)

```
{
  "slot": "q-a-4",
  "opportunity_id": "o-04",
  "target_span_id": "s-04cd007b91b656a60a503d554f51bf",
  "options": {
    "a": {
      "span_id": "s-0b135cbdb9c3fe1db7130f8f8067e2",
      "paragraph": "b",
      "text": "The register",
      "sentence_id": "b1",
      "context": null,
      "start": 0,
      "end": 12
    },
    "b": {
      "span_id": "s-36ce5963d407671ef6edbebf6b016e",
      "paragraph": "b",
      "text": "The cabinet",
      "sentence_id": "b3",
      "context": null,
      "start": 49,
      "end": 60
    },
    "c": {
      "span_id": "s-fc6190a4a4081dc685439d35b71551",
      "paragraph": "b",
      "text": "the ledger",
      "sentence_id": "b3",
      "context": null,
      "start": 65,
      "end": 75
    },
    "d": {
      "span_id": "s-ed7d9a261aa24c6bbd74954a44bb51",
      "paragraph": "b",
      "text": "the noticeboard",
      "sentence_id": "b3",
      "context": null,
      "start": 92,
      "end": 107
    }
  }
}
```

### 2026-12-31 04:08:04 +0330 · questions · candidate-validated

[Event 40](events/000040-20261231-040804+0330-questions-candidate-validated.json)

```
{
  "questions": [
    {
      "difficulty": "A2",
      "id": "unit-f26f505d7ce079ec2e67db73dc103f81",
      "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
      "target_band": "B2",
      "competency": "R02",
      "prompt": "What site-36775000 detail appears at number 1?",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 12
      }
    },
    {
      "difficulty": "B2",
      "id": "unit-a63f926568ec523016a2d3afb557a40b",
      "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
      "target_band": "B2",
      "competency": "R02",
      "prompt": "What site-36775000 detail appears at number 2?",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 12
      }
    },
    {
      "difficulty": "A2",
      "id": "unit-9d9b4da36f3a15b4eea4d238cfb63325",
      "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
      "target_band": "B2",
      "competency": "R03",
      "prompt": "What site-36775000 detail appears at number 3?",
      "family": "VOCABULARY_IN_CONTEXT",
      "response": {
        "options": [
          {
            "id": "option-3b3d9f4018582293fa69a8409031fa30",
            "text": "Detail 3 choice c"
          },
          {
            "id": "option-4e432dfe3ff7d31c52a8920ef30a73cc",
            "text": "Detail 3 choice b"
          },
          {
            "id": "option-74656e8441a2291dfe9ebdb8a5fe3b5d",
            "text": "Detail 3 choice d"
          },
          {
            "id": "option-85d8061ece3f5f9ac77cff8affa0281a",
            "text": "Detail 3 choice a"
          }
        ]
      }
    },
    {
      "difficulty": "A2",
      "id": "unit-e1186d1b515e5ab79e12d3e08ead3051",
      "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
      "target_band": "B2",
      "competency": "R06",
      "prompt": "In paragraph B, what does “It” refer to?",
      "family": "REFERENCE_IDENTIFICATION",
      "response": {
        "options": [
          {
            "id": "option-7259de72f81e8f5d1098bac58d7c1acd",
            "text": "The cabinet"
          },
          {
            "id": "option-77a49b8b335f4d228fc2c1c449ec626a",
            "text": "The register"
          },
          {
            "id": "option-dbed22517eddfb9b9928afa14044f0ad",
            "text": "the noticeboard"
          },
          {
            "id": "option-f3afab91e4947d6f1193c71998c5671c",
            "text": "the ledger"
          }
        ],
        "expression": {
          "id": "expression-387011f3a8e63e97063cdae13daa1067",
          "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
          "paragraph_id": "para-821130f1c64be3eadf2b58686944fe3e",
          "start": 37,
          "end": 39,
          "text": "It"
        }
      }
    },
    {
      "difficulty": "B1",
      "id": "unit-267652f1241de514c2b5f7c3182bce8b",
      "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
      "target_band": "B2",
      "competency": "R01",
      "prompt": "What site-36775000 detail appears at number 5?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-6d9059c3f5497d36e109704674ca474f",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-ad6032c876b27b995ef9f24cebe1936e",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-b0b3e3469f4284306fc51f41c472e808",
            "text": "Detail 5 choice d"
          },
          {
            "id": "option-cbfa20885cddb7ca503ef6298833a320",
            "text": "Detail 5 choice a"
          }
        ]
      }
    },
    {
      "difficulty": "B1",
      "task_id": "group-d42735685aca645bb483d1a80078dcab",
      "id": "unit-e49f091e4c1d2e006f3ce700c431d5c2",
      "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
      "target_band": "B2",
      "competency": "R04",
      "prompt": "What site-36775000 detail appears at number 6?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-d42735685aca645bb483d1a80078dcab"
      }
    },
    {
      "difficulty": "B2",
      "task_id": "group-d42735685aca645bb483d1a80078dcab",
      "id": "unit-2012b795ab4e67a101a980861f23239d",
      "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
      "target_band": "B2",
      "competency": "R08",
      "prompt": "What site-36775000 detail appears at number 7?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-d42735685aca645bb483d1a80078dcab"
      }
    },
    {
      "difficulty": "C2",
      "task_id": "group-d42735685aca645bb483d1a80078dcab",
      "id": "unit-ab2999d793cfe6db59aa50f3ebac1565",
      "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
      "target_band": "B2",
      "competency": "R05",
      "prompt": "What site-36775000 detail appears at number 8?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-d42735685aca645bb483d1a80078dcab"
      }
    },
    {
      "difficulty": "C1",
      "id": "unit-2e8d3ce02d200bcc2dc96eb275fad262",
      "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
      "target_band": "B2",
      "competency": "R07",
      "prompt": "What site-36775000 detail appears at number 9?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-2ac4da638dbe1b68d791ecd2ac25aedd",
            "text": "Detail 9 choice a"
          },
          {
            "id": "option-475d7ea2f0ec75de76a3f5194f0345fa",
            "text": "Detail 9 choice b"
          },
          {
            "id": "option-4e47bb16fa0c8b91a57c7f0a88cfb5be",
            "text": "Detail 9 choice c"
          },
          {
            "id": "option-f4746215a141272a667ce78d1fd65b0e",
            "text": "Detail 9 choice d"
          }
        ]
      }
    },
    {
      "difficulty": "C2",
      "id": "unit-ba3e7fbc703ca06eae5f9c69a301144f",
      "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
      "target_band": "B2",
      "competency": "R09",
      "prompt": "What site-36775000 detail appears at number 10?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-889a7bccbabd700d5f82ab8f87e8513e",
            "text": "Detail 10 choice c"
          },
          {
            "id": "option-a8543fa4f8223f18e48ac57cf6b60a50",
            "text": "Detail 10 choice a"
          },
          {
            "id": "option-bf9868eaf99f8d6c9dd267d94ffaa065",
            "text": "Detail 10 choice d"
          },
          {
            "id": "option-e73d6a6c74e0220aaeec54ea568e3ed8",
            "text": "Detail 10 choice b"
          }
        ]
      }
    }
  ],
  "author_answers": [
    {
      "unit_id": "unit-f26f505d7ce079ec2e67db73dc103f81",
      "answer": [
        "site-36775000-00"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-b03fe32a139c2f4cfbdcadf9e35f2151",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-a05450d08a00f04cd1a7d04b4fdac30b",
            "start": 19,
            "end": 35,
            "text": "site-36775000-00"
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
      "unit_id": "unit-a63f926568ec523016a2d3afb557a40b",
      "answer": [
        "site-36775000-01"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-a2bb04642b6b270a27dc6d46d28b162d",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-a05450d08a00f04cd1a7d04b4fdac30b",
            "start": 37,
            "end": 53,
            "text": "site-36775000-01"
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
      "unit_id": "unit-9d9b4da36f3a15b4eea4d238cfb63325",
      "answer": "option-85d8061ece3f5f9ac77cff8affa0281a",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-4ada91455222c418747cfed7620c78e1",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-c7a9bd3b69ec10f3d00186b63482905e",
            "start": 19,
            "end": 35,
            "text": "site-36775000-02"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-e1186d1b515e5ab79e12d3e08ead3051",
      "answer": "option-77a49b8b335f4d228fc2c1c449ec626a",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "expression-387011f3a8e63e97063cdae13daa1067",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-821130f1c64be3eadf2b58686944fe3e",
            "start": 37,
            "end": 39,
            "text": "It"
          },
          {
            "id": "option-77a49b8b335f4d228fc2c1c449ec626a",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-821130f1c64be3eadf2b58686944fe3e",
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
      "unit_id": "unit-267652f1241de514c2b5f7c3182bce8b",
      "answer": "option-cbfa20885cddb7ca503ef6298833a320",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-48a3b11e92996281c96412ecb85c5777",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-9ed4894f4765ff0121f75f3edc725729",
            "start": 19,
            "end": 35,
            "text": "site-36775000-04"
          },
          {
            "id": "span-2bf30b8fe6d70f7f79e43f60b42e06c1",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-54af853e964e53c5f63f699ab1469b19",
            "start": 0,
            "end": 35,
            "text": "The register lists site-36775000-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-e49f091e4c1d2e006f3ce700c431d5c2",
      "answer": "option-f662d4112497420ffc635dd168777083",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-8107d4eb8bbb277c6568d72a72becf2b",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-47c8bdf933592c4c7ea48f75ef29716e",
            "start": 19,
            "end": 35,
            "text": "site-36775000-05"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-2012b795ab4e67a101a980861f23239d",
      "answer": "option-f43dfaedc10c54240bed1a2732be671f",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-7b3c045d3d9a988c58d431a8a3613226",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-54af853e964e53c5f63f699ab1469b19",
            "start": 19,
            "end": 35,
            "text": "site-36775000-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-ab2999d793cfe6db59aa50f3ebac1565",
      "answer": "option-c22c254c13b66d36ec15ad2830222af0",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-6455cc97602e1f6163f01b58d9e56179",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-1d9148d7485db920ef7170be96601f64",
            "start": 19,
            "end": 35,
            "text": "site-36775000-07"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-2e8d3ce02d200bcc2dc96eb275fad262",
      "answer": "option-2ac4da638dbe1b68d791ecd2ac25aedd",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-6f7fd192bec5f4a6084c8b1da16ed63f",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-e053cb0c7fc8d987945ec906456cd5a0",
            "start": 19,
            "end": 35,
            "text": "site-36775000-08"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-ba3e7fbc703ca06eae5f9c69a301144f",
      "answer": "option-a8543fa4f8223f18e48ac57cf6b60a50",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-170af629688b7a24032e9029d3ceaef2",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-c740d8e1c5bdf0aa2ca566c2925b70f4",
            "start": 19,
            "end": 35,
            "text": "site-36775000-09"
          },
          {
            "id": "span-4daac85429d20b7d186adce7b1685f60",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-a05450d08a00f04cd1a7d04b4fdac30b",
            "start": 0,
            "end": 78,
            "text": "The register lists site-36775000-00, site-36775000-01, site-36775000-alternate"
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
      "id": "passage-39b614e98f08b1d46aea59099f676dc1",
      "ordinal": 1,
      "target_band": "B2",
      "genre": "opinion_article",
      "topic": "public services",
      "reading_purpose": "information_and_argument",
      "title": "site-36775000",
      "word_count": 748,
      "paragraphs": [
        {
          "id": "para-a05450d08a00f04cd1a7d04b4fdac30b",
          "text": "The register lists site-36775000-00, site-36775000-01, site-36775000-alternate. 4680157: During the second visit, each child received a card with a picture of the garden. 4479196: The group met without a formal chair, since nobody had offered to lead the discussion. 5311688: People agreed to keep detailed records and come back before the end of the month. 365800 314597 3903869 8813074 885797 6815724 7128584 5597613 4120915 6513455 3953454 6945810 3087678 1156746"
        },
        {
          "id": "para-821130f1c64be3eadf2b58686944fe3e",
          "text": "The register lists site-36775000-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 9342555: At first, the application arrived in a sealed envelope that someone left by the main door. 2249045: During the second visit, each child received a card with a picture of the garden. 3971280 8069111 5543819 4874233 2897974 9806635 7654504 2087975 3236591 5847038 9915397 6899619 9349768 4700507 8389579 7829232"
        },
        {
          "id": "para-c7a9bd3b69ec10f3d00186b63482905e",
          "text": "The register lists site-36775000-02. 4329818: Once the shelves were empty, people brought the books down to the tram stop together. 4008975: Once the shelves were empty, people brought the books down to the tram stop together. 3630820: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 1693326 9759267 3980140 4929019 9470497 7077826 3969480 3727622 672416 104714 8740230 7091307 7324240 4409792 103637 9716987"
        },
        {
          "id": "para-e5c9c6588b934c84bbd47a99b22a7254",
          "text": "The register lists site-36775000-03. 8424744: A month earlier, these changes would have seemed impossible to everyone in the room. 1327491: Older visitors wanted a bench beside the water so they could rest during the walk. 7319517: The manager cancelled the appointment and put the newspapers back on their original shelf. 701880: Once the shelves were empty, people brought the books down to the tram stop together. 1639504 9743264"
        },
        {
          "id": "para-9ed4894f4765ff0121f75f3edc725729",
          "text": "The register lists site-36775000-04. 9831775: Once the shelves were empty, people brought the books down to the tram stop together. 9733971: The manager cancelled the appointment and put the newspapers back on their original shelf. 6139863: Once the shelves were empty, people brought the books down to the tram stop together. 6357828 674010 214179 5497649 4033510 9436950 1790779 3694969 5976526 8001484 9727031 4406342 2159627 260926 5342848 585323 6717669"
        },
        {
          "id": "para-47c8bdf933592c4c7ea48f75ef29716e",
          "text": "The register lists site-36775000-05. 5098059: Older visitors wanted a bench beside the water so they could rest during the walk. 2039207: One director worried that changing the entrance would make the building harder to find. 6454775: The new assistant was patient with callers and always let them explain what had happened. 7840473 292490 8966237 4343529 94823 9984795 2156910 6812257 1262801 277520 4281782 1751806 8682796 8250004 2535277 3616344 6547303"
        },
        {
          "id": "para-54af853e964e53c5f63f699ab1469b19",
          "text": "The register lists site-36775000-06. 986543: A month earlier, these changes would have seemed impossible to everyone in the room. 9946849: The manager cancelled the appointment and put the newspapers back on their original shelf. 4873389: Several neighbours hoped to share the equipment, although the old timetable made that hard. 129121: People agreed to keep detailed records and come back before the end of the month. 7566666 4460541 9261867"
        },
        {
          "id": "para-1d9148d7485db920ef7170be96601f64",
          "text": "The register lists site-36775000-07. 4090972: The manager cancelled the appointment and put the newspapers back on their original shelf. 2369811: The group met without a formal chair, since nobody had offered to lead the discussion. 1036235: The group met without a formal chair, since nobody had offered to lead the discussion. 9625199 4240967 7197035 4908954 2650948 4984227 612082 676660 3158333 6675784 7094366 6308070 7957738 5958489 3397148 9722798 8077938"
        },
        {
          "id": "para-e053cb0c7fc8d987945ec906456cd5a0",
          "text": "The register lists site-36775000-08. 8964543: One director worried that changing the entrance would make the building harder to find. 3153946: People agreed to keep detailed records and come back before the end of the month. 1613803: The new assistant was patient with callers and always let them explain what had happened. 7179333 2712280 2625054 9242457 5209136 2705518 1991521 3191478 8885701 8066252 6797701 2237424 3752757 7454104 861504 1715074 4194324"
        },
        {
          "id": "para-c740d8e1c5bdf0aa2ca566c2925b70f4",
          "text": "The register lists site-36775000-09. 6091539: Once the shelves were empty, people brought the books down to the tram stop together. 4717458: People agreed to keep detailed records and come back before the end of the month. 1211895: A month earlier, these changes would have seemed impossible to everyone in the room. 5963126 1498071 5890008 850241 3650725 2515237 9890270 7718478 2607742 9375785 8136885 4715050 4874744 1021048 5901008 6030190 1085347"
        },
        {
          "id": "para-9efdea968072eb40a0673e9a429d9cac",
          "text": "The register lists site-36775000-10. 4902935: Before the holidays, the committee asked residents to write one observation on a postcard. 9867589: Several neighbours hoped to share the equipment, although the old timetable made that hard. 2685157: A month earlier, these changes would have seemed impossible to everyone in the room. 4722644: The new assistant was patient with callers and always let them explain what had happened. 6730152 2107371 1649703"
        }
      ]
    }
  ],
  "allocation_slots": {
    "q-a-1": {
      "question_id": "unit-f26f505d7ce079ec2e67db73dc103f81",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-2": {
      "question_id": "unit-a63f926568ec523016a2d3afb557a40b",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-3": {
      "question_id": "unit-9d9b4da36f3a15b4eea4d238cfb63325",
      "reading_operation": "Use surrounding language to determine the intended sense of a word or phrase."
    },
    "q-a-4": {
      "question_id": "unit-e1186d1b515e5ab79e12d3e08ead3051",
      "reading_operation": "Resolve a referring expression or interpret a cohesive link."
    },
    "q-a-5": {
      "question_id": "unit-267652f1241de514c2b5f7c3182bce8b",
      "reading_operation": "Identify the main message or summarize the text as a whole."
    },
    "q-a-6": {
      "question_id": "unit-e49f091e4c1d2e006f3ce700c431d5c2",
      "reading_operation": "Derive a warranted implication from textual clues."
    },
    "q-a-7": {
      "question_id": "unit-2012b795ab4e67a101a980861f23239d",
      "reading_operation": "Explain the relationship between a claim, reason, and evidence using the text."
    },
    "q-a-8": {
      "question_id": "unit-ab2999d793cfe6db59aa50f3ebac1565",
      "reading_operation": "Identify the function, order, or relationship of parts of the discourse."
    },
    "q-a-9": {
      "question_id": "unit-2e8d3ce02d200bcc2dc96eb275fad262",
      "reading_operation": "Identify the author's position or communicative intent from textual evidence."
    },
    "q-a-10": {
      "question_id": "unit-ba3e7fbc703ca06eae5f9c69a301144f",
      "reading_operation": "Integrate information from separated parts of the same passage into a single supported interpretation."
    }
  }
}
```

### 2026-12-31 04:08:05 +0330 · reference_resolution · reference-spans

[Event 65](events/000065-20261231-040805+0330-reference_resolution-reference-spans.json)

```
{
  "slot": "q-a-4",
  "opportunity_id": "o-04",
  "target_span_id": "s-04cd007b91b656a60a503d554f51bf",
  "options": {
    "a": {
      "span_id": "s-0b135cbdb9c3fe1db7130f8f8067e2",
      "paragraph": "b",
      "text": "The register",
      "sentence_id": "b1",
      "context": null,
      "start": 0,
      "end": 12
    },
    "b": {
      "span_id": "s-36ce5963d407671ef6edbebf6b016e",
      "paragraph": "b",
      "text": "The cabinet",
      "sentence_id": "b3",
      "context": null,
      "start": 49,
      "end": 60
    },
    "c": {
      "span_id": "s-fc6190a4a4081dc685439d35b71551",
      "paragraph": "b",
      "text": "the ledger",
      "sentence_id": "b3",
      "context": null,
      "start": 65,
      "end": 75
    },
    "d": {
      "span_id": "s-ed7d9a261aa24c6bbd74954a44bb51",
      "paragraph": "b",
      "text": "the noticeboard",
      "sentence_id": "b3",
      "context": null,
      "start": 92,
      "end": 107
    }
  }
}
```

### 2026-12-31 04:08:05 +0330 · questions · candidate-validated

[Event 66](events/000066-20261231-040805+0330-questions-candidate-validated.json)

```
{
  "questions": [
    {
      "difficulty": "A2",
      "id": "unit-f26f505d7ce079ec2e67db73dc103f81",
      "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
      "target_band": "B2",
      "competency": "R02",
      "prompt": "What site-36775000 detail appears at number 1? Give the full detail on attempt 1.",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 12
      }
    },
    {
      "difficulty": "B2",
      "id": "unit-a63f926568ec523016a2d3afb557a40b",
      "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
      "target_band": "B2",
      "competency": "R02",
      "prompt": "What site-36775000 detail appears at number 2?",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 12
      }
    },
    {
      "difficulty": "A2",
      "id": "unit-9d9b4da36f3a15b4eea4d238cfb63325",
      "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
      "target_band": "B2",
      "competency": "R03",
      "prompt": "What site-36775000 detail appears at number 3?",
      "family": "VOCABULARY_IN_CONTEXT",
      "response": {
        "options": [
          {
            "id": "option-3b3d9f4018582293fa69a8409031fa30",
            "text": "Detail 3 choice c"
          },
          {
            "id": "option-4e432dfe3ff7d31c52a8920ef30a73cc",
            "text": "Detail 3 choice b"
          },
          {
            "id": "option-74656e8441a2291dfe9ebdb8a5fe3b5d",
            "text": "Detail 3 choice d"
          },
          {
            "id": "option-85d8061ece3f5f9ac77cff8affa0281a",
            "text": "Detail 3 choice a"
          }
        ]
      }
    },
    {
      "difficulty": "A2",
      "id": "unit-e1186d1b515e5ab79e12d3e08ead3051",
      "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
      "target_band": "B2",
      "competency": "R06",
      "prompt": "In paragraph B, what does “It” refer to?",
      "family": "REFERENCE_IDENTIFICATION",
      "response": {
        "options": [
          {
            "id": "option-7259de72f81e8f5d1098bac58d7c1acd",
            "text": "The cabinet"
          },
          {
            "id": "option-77a49b8b335f4d228fc2c1c449ec626a",
            "text": "The register"
          },
          {
            "id": "option-dbed22517eddfb9b9928afa14044f0ad",
            "text": "the noticeboard"
          },
          {
            "id": "option-f3afab91e4947d6f1193c71998c5671c",
            "text": "the ledger"
          }
        ],
        "expression": {
          "id": "expression-387011f3a8e63e97063cdae13daa1067",
          "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
          "paragraph_id": "para-821130f1c64be3eadf2b58686944fe3e",
          "start": 37,
          "end": 39,
          "text": "It"
        }
      }
    },
    {
      "difficulty": "B1",
      "id": "unit-267652f1241de514c2b5f7c3182bce8b",
      "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
      "target_band": "B2",
      "competency": "R01",
      "prompt": "What site-36775000 detail appears at number 5?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-6d9059c3f5497d36e109704674ca474f",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-ad6032c876b27b995ef9f24cebe1936e",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-b0b3e3469f4284306fc51f41c472e808",
            "text": "Detail 5 choice d"
          },
          {
            "id": "option-cbfa20885cddb7ca503ef6298833a320",
            "text": "Detail 5 choice a"
          }
        ]
      }
    },
    {
      "difficulty": "B1",
      "task_id": "group-d42735685aca645bb483d1a80078dcab",
      "id": "unit-e49f091e4c1d2e006f3ce700c431d5c2",
      "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
      "target_band": "B2",
      "competency": "R04",
      "prompt": "What site-36775000 detail appears at number 6?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-d42735685aca645bb483d1a80078dcab"
      }
    },
    {
      "difficulty": "B2",
      "task_id": "group-d42735685aca645bb483d1a80078dcab",
      "id": "unit-2012b795ab4e67a101a980861f23239d",
      "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
      "target_band": "B2",
      "competency": "R08",
      "prompt": "What site-36775000 detail appears at number 7?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-d42735685aca645bb483d1a80078dcab"
      }
    },
    {
      "difficulty": "C2",
      "task_id": "group-d42735685aca645bb483d1a80078dcab",
      "id": "unit-ab2999d793cfe6db59aa50f3ebac1565",
      "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
      "target_band": "B2",
      "competency": "R05",
      "prompt": "What site-36775000 detail appears at number 8?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-d42735685aca645bb483d1a80078dcab"
      }
    },
    {
      "difficulty": "C1",
      "id": "unit-2e8d3ce02d200bcc2dc96eb275fad262",
      "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
      "target_band": "B2",
      "competency": "R07",
      "prompt": "What site-36775000 detail appears at number 9?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-2ac4da638dbe1b68d791ecd2ac25aedd",
            "text": "Detail 9 choice a"
          },
          {
            "id": "option-475d7ea2f0ec75de76a3f5194f0345fa",
            "text": "Detail 9 choice b"
          },
          {
            "id": "option-4e47bb16fa0c8b91a57c7f0a88cfb5be",
            "text": "Detail 9 choice c"
          },
          {
            "id": "option-f4746215a141272a667ce78d1fd65b0e",
            "text": "Detail 9 choice d"
          }
        ]
      }
    },
    {
      "difficulty": "C2",
      "id": "unit-ba3e7fbc703ca06eae5f9c69a301144f",
      "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
      "target_band": "B2",
      "competency": "R09",
      "prompt": "What site-36775000 detail appears at number 10?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-889a7bccbabd700d5f82ab8f87e8513e",
            "text": "Detail 10 choice c"
          },
          {
            "id": "option-a8543fa4f8223f18e48ac57cf6b60a50",
            "text": "Detail 10 choice a"
          },
          {
            "id": "option-bf9868eaf99f8d6c9dd267d94ffaa065",
            "text": "Detail 10 choice d"
          },
          {
            "id": "option-e73d6a6c74e0220aaeec54ea568e3ed8",
            "text": "Detail 10 choice b"
          }
        ]
      }
    }
  ],
  "author_answers": [
    {
      "unit_id": "unit-f26f505d7ce079ec2e67db73dc103f81",
      "answer": [
        "site-36775000-00"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-b03fe32a139c2f4cfbdcadf9e35f2151",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-a05450d08a00f04cd1a7d04b4fdac30b",
            "start": 19,
            "end": 35,
            "text": "site-36775000-00"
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
      "unit_id": "unit-a63f926568ec523016a2d3afb557a40b",
      "answer": [
        "site-36775000-01"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-a2bb04642b6b270a27dc6d46d28b162d",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-a05450d08a00f04cd1a7d04b4fdac30b",
            "start": 37,
            "end": 53,
            "text": "site-36775000-01"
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
      "unit_id": "unit-9d9b4da36f3a15b4eea4d238cfb63325",
      "answer": "option-85d8061ece3f5f9ac77cff8affa0281a",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-4ada91455222c418747cfed7620c78e1",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-c7a9bd3b69ec10f3d00186b63482905e",
            "start": 19,
            "end": 35,
            "text": "site-36775000-02"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-e1186d1b515e5ab79e12d3e08ead3051",
      "answer": "option-77a49b8b335f4d228fc2c1c449ec626a",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "expression-387011f3a8e63e97063cdae13daa1067",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-821130f1c64be3eadf2b58686944fe3e",
            "start": 37,
            "end": 39,
            "text": "It"
          },
          {
            "id": "option-77a49b8b335f4d228fc2c1c449ec626a",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-821130f1c64be3eadf2b58686944fe3e",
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
      "unit_id": "unit-267652f1241de514c2b5f7c3182bce8b",
      "answer": "option-cbfa20885cddb7ca503ef6298833a320",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-48a3b11e92996281c96412ecb85c5777",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-9ed4894f4765ff0121f75f3edc725729",
            "start": 19,
            "end": 35,
            "text": "site-36775000-04"
          },
          {
            "id": "span-2bf30b8fe6d70f7f79e43f60b42e06c1",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-54af853e964e53c5f63f699ab1469b19",
            "start": 0,
            "end": 35,
            "text": "The register lists site-36775000-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-e49f091e4c1d2e006f3ce700c431d5c2",
      "answer": "option-f662d4112497420ffc635dd168777083",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-8107d4eb8bbb277c6568d72a72becf2b",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-47c8bdf933592c4c7ea48f75ef29716e",
            "start": 19,
            "end": 35,
            "text": "site-36775000-05"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-2012b795ab4e67a101a980861f23239d",
      "answer": "option-f43dfaedc10c54240bed1a2732be671f",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-7b3c045d3d9a988c58d431a8a3613226",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-54af853e964e53c5f63f699ab1469b19",
            "start": 19,
            "end": 35,
            "text": "site-36775000-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-ab2999d793cfe6db59aa50f3ebac1565",
      "answer": "option-c22c254c13b66d36ec15ad2830222af0",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-6455cc97602e1f6163f01b58d9e56179",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-1d9148d7485db920ef7170be96601f64",
            "start": 19,
            "end": 35,
            "text": "site-36775000-07"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-2e8d3ce02d200bcc2dc96eb275fad262",
      "answer": "option-2ac4da638dbe1b68d791ecd2ac25aedd",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-6f7fd192bec5f4a6084c8b1da16ed63f",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-e053cb0c7fc8d987945ec906456cd5a0",
            "start": 19,
            "end": 35,
            "text": "site-36775000-08"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-ba3e7fbc703ca06eae5f9c69a301144f",
      "answer": "option-a8543fa4f8223f18e48ac57cf6b60a50",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-170af629688b7a24032e9029d3ceaef2",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-c740d8e1c5bdf0aa2ca566c2925b70f4",
            "start": 19,
            "end": 35,
            "text": "site-36775000-09"
          },
          {
            "id": "span-4daac85429d20b7d186adce7b1685f60",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-a05450d08a00f04cd1a7d04b4fdac30b",
            "start": 0,
            "end": 78,
            "text": "The register lists site-36775000-00, site-36775000-01, site-36775000-alternate"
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
      "id": "passage-39b614e98f08b1d46aea59099f676dc1",
      "ordinal": 1,
      "target_band": "B2",
      "genre": "opinion_article",
      "topic": "public services",
      "reading_purpose": "information_and_argument",
      "title": "site-36775000",
      "word_count": 748,
      "paragraphs": [
        {
          "id": "para-a05450d08a00f04cd1a7d04b4fdac30b",
          "text": "The register lists site-36775000-00, site-36775000-01, site-36775000-alternate. 4680157: During the second visit, each child received a card with a picture of the garden. 4479196: The group met without a formal chair, since nobody had offered to lead the discussion. 5311688: People agreed to keep detailed records and come back before the end of the month. 365800 314597 3903869 8813074 885797 6815724 7128584 5597613 4120915 6513455 3953454 6945810 3087678 1156746"
        },
        {
          "id": "para-821130f1c64be3eadf2b58686944fe3e",
          "text": "The register lists site-36775000-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 9342555: At first, the application arrived in a sealed envelope that someone left by the main door. 2249045: During the second visit, each child received a card with a picture of the garden. 3971280 8069111 5543819 4874233 2897974 9806635 7654504 2087975 3236591 5847038 9915397 6899619 9349768 4700507 8389579 7829232"
        },
        {
          "id": "para-c7a9bd3b69ec10f3d00186b63482905e",
          "text": "The register lists site-36775000-02. 4329818: Once the shelves were empty, people brought the books down to the tram stop together. 4008975: Once the shelves were empty, people brought the books down to the tram stop together. 3630820: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 1693326 9759267 3980140 4929019 9470497 7077826 3969480 3727622 672416 104714 8740230 7091307 7324240 4409792 103637 9716987"
        },
        {
          "id": "para-e5c9c6588b934c84bbd47a99b22a7254",
          "text": "The register lists site-36775000-03. 8424744: A month earlier, these changes would have seemed impossible to everyone in the room. 1327491: Older visitors wanted a bench beside the water so they could rest during the walk. 7319517: The manager cancelled the appointment and put the newspapers back on their original shelf. 701880: Once the shelves were empty, people brought the books down to the tram stop together. 1639504 9743264"
        },
        {
          "id": "para-9ed4894f4765ff0121f75f3edc725729",
          "text": "The register lists site-36775000-04. 9831775: Once the shelves were empty, people brought the books down to the tram stop together. 9733971: The manager cancelled the appointment and put the newspapers back on their original shelf. 6139863: Once the shelves were empty, people brought the books down to the tram stop together. 6357828 674010 214179 5497649 4033510 9436950 1790779 3694969 5976526 8001484 9727031 4406342 2159627 260926 5342848 585323 6717669"
        },
        {
          "id": "para-47c8bdf933592c4c7ea48f75ef29716e",
          "text": "The register lists site-36775000-05. 5098059: Older visitors wanted a bench beside the water so they could rest during the walk. 2039207: One director worried that changing the entrance would make the building harder to find. 6454775: The new assistant was patient with callers and always let them explain what had happened. 7840473 292490 8966237 4343529 94823 9984795 2156910 6812257 1262801 277520 4281782 1751806 8682796 8250004 2535277 3616344 6547303"
        },
        {
          "id": "para-54af853e964e53c5f63f699ab1469b19",
          "text": "The register lists site-36775000-06. 986543: A month earlier, these changes would have seemed impossible to everyone in the room. 9946849: The manager cancelled the appointment and put the newspapers back on their original shelf. 4873389: Several neighbours hoped to share the equipment, although the old timetable made that hard. 129121: People agreed to keep detailed records and come back before the end of the month. 7566666 4460541 9261867"
        },
        {
          "id": "para-1d9148d7485db920ef7170be96601f64",
          "text": "The register lists site-36775000-07. 4090972: The manager cancelled the appointment and put the newspapers back on their original shelf. 2369811: The group met without a formal chair, since nobody had offered to lead the discussion. 1036235: The group met without a formal chair, since nobody had offered to lead the discussion. 9625199 4240967 7197035 4908954 2650948 4984227 612082 676660 3158333 6675784 7094366 6308070 7957738 5958489 3397148 9722798 8077938"
        },
        {
          "id": "para-e053cb0c7fc8d987945ec906456cd5a0",
          "text": "The register lists site-36775000-08. 8964543: One director worried that changing the entrance would make the building harder to find. 3153946: People agreed to keep detailed records and come back before the end of the month. 1613803: The new assistant was patient with callers and always let them explain what had happened. 7179333 2712280 2625054 9242457 5209136 2705518 1991521 3191478 8885701 8066252 6797701 2237424 3752757 7454104 861504 1715074 4194324"
        },
        {
          "id": "para-c740d8e1c5bdf0aa2ca566c2925b70f4",
          "text": "The register lists site-36775000-09. 6091539: Once the shelves were empty, people brought the books down to the tram stop together. 4717458: People agreed to keep detailed records and come back before the end of the month. 1211895: A month earlier, these changes would have seemed impossible to everyone in the room. 5963126 1498071 5890008 850241 3650725 2515237 9890270 7718478 2607742 9375785 8136885 4715050 4874744 1021048 5901008 6030190 1085347"
        },
        {
          "id": "para-9efdea968072eb40a0673e9a429d9cac",
          "text": "The register lists site-36775000-10. 4902935: Before the holidays, the committee asked residents to write one observation on a postcard. 9867589: Several neighbours hoped to share the equipment, although the old timetable made that hard. 2685157: A month earlier, these changes would have seemed impossible to everyone in the room. 4722644: The new assistant was patient with callers and always let them explain what had happened. 6730152 2107371 1649703"
        }
      ]
    }
  ],
  "allocation_slots": {
    "q-a-1": {
      "question_id": "unit-f26f505d7ce079ec2e67db73dc103f81",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-2": {
      "question_id": "unit-a63f926568ec523016a2d3afb557a40b",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-3": {
      "question_id": "unit-9d9b4da36f3a15b4eea4d238cfb63325",
      "reading_operation": "Use surrounding language to determine the intended sense of a word or phrase."
    },
    "q-a-4": {
      "question_id": "unit-e1186d1b515e5ab79e12d3e08ead3051",
      "reading_operation": "Resolve a referring expression or interpret a cohesive link."
    },
    "q-a-5": {
      "question_id": "unit-267652f1241de514c2b5f7c3182bce8b",
      "reading_operation": "Identify the main message or summarize the text as a whole."
    },
    "q-a-6": {
      "question_id": "unit-e49f091e4c1d2e006f3ce700c431d5c2",
      "reading_operation": "Derive a warranted implication from textual clues."
    },
    "q-a-7": {
      "question_id": "unit-2012b795ab4e67a101a980861f23239d",
      "reading_operation": "Explain the relationship between a claim, reason, and evidence using the text."
    },
    "q-a-8": {
      "question_id": "unit-ab2999d793cfe6db59aa50f3ebac1565",
      "reading_operation": "Identify the function, order, or relationship of parts of the discourse."
    },
    "q-a-9": {
      "question_id": "unit-2e8d3ce02d200bcc2dc96eb275fad262",
      "reading_operation": "Identify the author's position or communicative intent from textual evidence."
    },
    "q-a-10": {
      "question_id": "unit-ba3e7fbc703ca06eae5f9c69a301144f",
      "reading_operation": "Integrate information from separated parts of the same passage into a single supported interpretation."
    }
  }
}
```

### 2026-12-31 04:08:06 +0330 · reference_resolution · reference-spans

[Event 94](events/000094-20261231-040806+0330-reference_resolution-reference-spans.json)

```
{
  "slot": "q-a-4",
  "opportunity_id": "o-04",
  "target_span_id": "s-04cd007b91b656a60a503d554f51bf",
  "options": {
    "a": {
      "span_id": "s-0b135cbdb9c3fe1db7130f8f8067e2",
      "paragraph": "b",
      "text": "The register",
      "sentence_id": "b1",
      "context": null,
      "start": 0,
      "end": 12
    },
    "b": {
      "span_id": "s-36ce5963d407671ef6edbebf6b016e",
      "paragraph": "b",
      "text": "The cabinet",
      "sentence_id": "b3",
      "context": null,
      "start": 49,
      "end": 60
    },
    "c": {
      "span_id": "s-fc6190a4a4081dc685439d35b71551",
      "paragraph": "b",
      "text": "the ledger",
      "sentence_id": "b3",
      "context": null,
      "start": 65,
      "end": 75
    },
    "d": {
      "span_id": "s-ed7d9a261aa24c6bbd74954a44bb51",
      "paragraph": "b",
      "text": "the noticeboard",
      "sentence_id": "b3",
      "context": null,
      "start": 92,
      "end": 107
    }
  }
}
```

### 2026-12-31 04:08:06 +0330 · questions · candidate-validated

[Event 95](events/000095-20261231-040806+0330-questions-candidate-validated.json)

```
{
  "questions": [
    {
      "difficulty": "A2",
      "id": "unit-f26f505d7ce079ec2e67db73dc103f81",
      "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
      "target_band": "B2",
      "competency": "R02",
      "prompt": "Which auxiliary record is listed? Give the full detail on attempt 2.",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 12
      }
    },
    {
      "difficulty": "B2",
      "id": "unit-a63f926568ec523016a2d3afb557a40b",
      "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
      "target_band": "B2",
      "competency": "R02",
      "prompt": "What site-36775000 detail appears at number 2?",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 12
      }
    },
    {
      "difficulty": "A2",
      "id": "unit-9d9b4da36f3a15b4eea4d238cfb63325",
      "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
      "target_band": "B2",
      "competency": "R03",
      "prompt": "What site-36775000 detail appears at number 3?",
      "family": "VOCABULARY_IN_CONTEXT",
      "response": {
        "options": [
          {
            "id": "option-3b3d9f4018582293fa69a8409031fa30",
            "text": "Detail 3 choice c"
          },
          {
            "id": "option-4e432dfe3ff7d31c52a8920ef30a73cc",
            "text": "Detail 3 choice b"
          },
          {
            "id": "option-74656e8441a2291dfe9ebdb8a5fe3b5d",
            "text": "Detail 3 choice d"
          },
          {
            "id": "option-85d8061ece3f5f9ac77cff8affa0281a",
            "text": "Detail 3 choice a"
          }
        ]
      }
    },
    {
      "difficulty": "A2",
      "id": "unit-e1186d1b515e5ab79e12d3e08ead3051",
      "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
      "target_band": "B2",
      "competency": "R06",
      "prompt": "In paragraph B, what does “It” refer to?",
      "family": "REFERENCE_IDENTIFICATION",
      "response": {
        "options": [
          {
            "id": "option-7259de72f81e8f5d1098bac58d7c1acd",
            "text": "The cabinet"
          },
          {
            "id": "option-77a49b8b335f4d228fc2c1c449ec626a",
            "text": "The register"
          },
          {
            "id": "option-dbed22517eddfb9b9928afa14044f0ad",
            "text": "the noticeboard"
          },
          {
            "id": "option-f3afab91e4947d6f1193c71998c5671c",
            "text": "the ledger"
          }
        ],
        "expression": {
          "id": "expression-387011f3a8e63e97063cdae13daa1067",
          "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
          "paragraph_id": "para-821130f1c64be3eadf2b58686944fe3e",
          "start": 37,
          "end": 39,
          "text": "It"
        }
      }
    },
    {
      "difficulty": "B1",
      "id": "unit-267652f1241de514c2b5f7c3182bce8b",
      "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
      "target_band": "B2",
      "competency": "R01",
      "prompt": "What site-36775000 detail appears at number 5?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-6d9059c3f5497d36e109704674ca474f",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-ad6032c876b27b995ef9f24cebe1936e",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-b0b3e3469f4284306fc51f41c472e808",
            "text": "Detail 5 choice d"
          },
          {
            "id": "option-cbfa20885cddb7ca503ef6298833a320",
            "text": "Detail 5 choice a"
          }
        ]
      }
    },
    {
      "difficulty": "B1",
      "task_id": "group-d42735685aca645bb483d1a80078dcab",
      "id": "unit-e49f091e4c1d2e006f3ce700c431d5c2",
      "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
      "target_band": "B2",
      "competency": "R04",
      "prompt": "What site-36775000 detail appears at number 6?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-d42735685aca645bb483d1a80078dcab"
      }
    },
    {
      "difficulty": "B2",
      "task_id": "group-d42735685aca645bb483d1a80078dcab",
      "id": "unit-2012b795ab4e67a101a980861f23239d",
      "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
      "target_band": "B2",
      "competency": "R08",
      "prompt": "What site-36775000 detail appears at number 7?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-d42735685aca645bb483d1a80078dcab"
      }
    },
    {
      "difficulty": "C2",
      "task_id": "group-d42735685aca645bb483d1a80078dcab",
      "id": "unit-ab2999d793cfe6db59aa50f3ebac1565",
      "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
      "target_band": "B2",
      "competency": "R05",
      "prompt": "What site-36775000 detail appears at number 8?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-d42735685aca645bb483d1a80078dcab"
      }
    },
    {
      "difficulty": "C1",
      "id": "unit-2e8d3ce02d200bcc2dc96eb275fad262",
      "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
      "target_band": "B2",
      "competency": "R07",
      "prompt": "What site-36775000 detail appears at number 9?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-2ac4da638dbe1b68d791ecd2ac25aedd",
            "text": "Detail 9 choice a"
          },
          {
            "id": "option-475d7ea2f0ec75de76a3f5194f0345fa",
            "text": "Detail 9 choice b"
          },
          {
            "id": "option-4e47bb16fa0c8b91a57c7f0a88cfb5be",
            "text": "Detail 9 choice c"
          },
          {
            "id": "option-f4746215a141272a667ce78d1fd65b0e",
            "text": "Detail 9 choice d"
          }
        ]
      }
    },
    {
      "difficulty": "C2",
      "id": "unit-ba3e7fbc703ca06eae5f9c69a301144f",
      "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
      "target_band": "B2",
      "competency": "R09",
      "prompt": "What site-36775000 detail appears at number 10?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-889a7bccbabd700d5f82ab8f87e8513e",
            "text": "Detail 10 choice c"
          },
          {
            "id": "option-a8543fa4f8223f18e48ac57cf6b60a50",
            "text": "Detail 10 choice a"
          },
          {
            "id": "option-bf9868eaf99f8d6c9dd267d94ffaa065",
            "text": "Detail 10 choice d"
          },
          {
            "id": "option-e73d6a6c74e0220aaeec54ea568e3ed8",
            "text": "Detail 10 choice b"
          }
        ]
      }
    }
  ],
  "author_answers": [
    {
      "unit_id": "unit-f26f505d7ce079ec2e67db73dc103f81",
      "answer": [
        "site-36775000-alternate"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-b03fe32a139c2f4cfbdcadf9e35f2151",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-a05450d08a00f04cd1a7d04b4fdac30b",
            "start": 55,
            "end": 78,
            "text": "site-36775000-alternate"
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
      "unit_id": "unit-a63f926568ec523016a2d3afb557a40b",
      "answer": [
        "site-36775000-01"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-a2bb04642b6b270a27dc6d46d28b162d",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-a05450d08a00f04cd1a7d04b4fdac30b",
            "start": 37,
            "end": 53,
            "text": "site-36775000-01"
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
      "unit_id": "unit-9d9b4da36f3a15b4eea4d238cfb63325",
      "answer": "option-85d8061ece3f5f9ac77cff8affa0281a",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-4ada91455222c418747cfed7620c78e1",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-c7a9bd3b69ec10f3d00186b63482905e",
            "start": 19,
            "end": 35,
            "text": "site-36775000-02"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-e1186d1b515e5ab79e12d3e08ead3051",
      "answer": "option-77a49b8b335f4d228fc2c1c449ec626a",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "expression-387011f3a8e63e97063cdae13daa1067",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-821130f1c64be3eadf2b58686944fe3e",
            "start": 37,
            "end": 39,
            "text": "It"
          },
          {
            "id": "option-77a49b8b335f4d228fc2c1c449ec626a",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-821130f1c64be3eadf2b58686944fe3e",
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
      "unit_id": "unit-267652f1241de514c2b5f7c3182bce8b",
      "answer": "option-cbfa20885cddb7ca503ef6298833a320",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-48a3b11e92996281c96412ecb85c5777",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-9ed4894f4765ff0121f75f3edc725729",
            "start": 19,
            "end": 35,
            "text": "site-36775000-04"
          },
          {
            "id": "span-2bf30b8fe6d70f7f79e43f60b42e06c1",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-54af853e964e53c5f63f699ab1469b19",
            "start": 0,
            "end": 35,
            "text": "The register lists site-36775000-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-e49f091e4c1d2e006f3ce700c431d5c2",
      "answer": "option-f662d4112497420ffc635dd168777083",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-8107d4eb8bbb277c6568d72a72becf2b",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-47c8bdf933592c4c7ea48f75ef29716e",
            "start": 19,
            "end": 35,
            "text": "site-36775000-05"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-2012b795ab4e67a101a980861f23239d",
      "answer": "option-f43dfaedc10c54240bed1a2732be671f",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-7b3c045d3d9a988c58d431a8a3613226",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-54af853e964e53c5f63f699ab1469b19",
            "start": 19,
            "end": 35,
            "text": "site-36775000-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-ab2999d793cfe6db59aa50f3ebac1565",
      "answer": "option-c22c254c13b66d36ec15ad2830222af0",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-6455cc97602e1f6163f01b58d9e56179",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-1d9148d7485db920ef7170be96601f64",
            "start": 19,
            "end": 35,
            "text": "site-36775000-07"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-2e8d3ce02d200bcc2dc96eb275fad262",
      "answer": "option-2ac4da638dbe1b68d791ecd2ac25aedd",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-6f7fd192bec5f4a6084c8b1da16ed63f",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-e053cb0c7fc8d987945ec906456cd5a0",
            "start": 19,
            "end": 35,
            "text": "site-36775000-08"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-ba3e7fbc703ca06eae5f9c69a301144f",
      "answer": "option-a8543fa4f8223f18e48ac57cf6b60a50",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-170af629688b7a24032e9029d3ceaef2",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-c740d8e1c5bdf0aa2ca566c2925b70f4",
            "start": 19,
            "end": 35,
            "text": "site-36775000-09"
          },
          {
            "id": "span-4daac85429d20b7d186adce7b1685f60",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-a05450d08a00f04cd1a7d04b4fdac30b",
            "start": 0,
            "end": 78,
            "text": "The register lists site-36775000-00, site-36775000-01, site-36775000-alternate"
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
      "id": "passage-39b614e98f08b1d46aea59099f676dc1",
      "ordinal": 1,
      "target_band": "B2",
      "genre": "opinion_article",
      "topic": "public services",
      "reading_purpose": "information_and_argument",
      "title": "site-36775000",
      "word_count": 748,
      "paragraphs": [
        {
          "id": "para-a05450d08a00f04cd1a7d04b4fdac30b",
          "text": "The register lists site-36775000-00, site-36775000-01, site-36775000-alternate. 4680157: During the second visit, each child received a card with a picture of the garden. 4479196: The group met without a formal chair, since nobody had offered to lead the discussion. 5311688: People agreed to keep detailed records and come back before the end of the month. 365800 314597 3903869 8813074 885797 6815724 7128584 5597613 4120915 6513455 3953454 6945810 3087678 1156746"
        },
        {
          "id": "para-821130f1c64be3eadf2b58686944fe3e",
          "text": "The register lists site-36775000-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 9342555: At first, the application arrived in a sealed envelope that someone left by the main door. 2249045: During the second visit, each child received a card with a picture of the garden. 3971280 8069111 5543819 4874233 2897974 9806635 7654504 2087975 3236591 5847038 9915397 6899619 9349768 4700507 8389579 7829232"
        },
        {
          "id": "para-c7a9bd3b69ec10f3d00186b63482905e",
          "text": "The register lists site-36775000-02. 4329818: Once the shelves were empty, people brought the books down to the tram stop together. 4008975: Once the shelves were empty, people brought the books down to the tram stop together. 3630820: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 1693326 9759267 3980140 4929019 9470497 7077826 3969480 3727622 672416 104714 8740230 7091307 7324240 4409792 103637 9716987"
        },
        {
          "id": "para-e5c9c6588b934c84bbd47a99b22a7254",
          "text": "The register lists site-36775000-03. 8424744: A month earlier, these changes would have seemed impossible to everyone in the room. 1327491: Older visitors wanted a bench beside the water so they could rest during the walk. 7319517: The manager cancelled the appointment and put the newspapers back on their original shelf. 701880: Once the shelves were empty, people brought the books down to the tram stop together. 1639504 9743264"
        },
        {
          "id": "para-9ed4894f4765ff0121f75f3edc725729",
          "text": "The register lists site-36775000-04. 9831775: Once the shelves were empty, people brought the books down to the tram stop together. 9733971: The manager cancelled the appointment and put the newspapers back on their original shelf. 6139863: Once the shelves were empty, people brought the books down to the tram stop together. 6357828 674010 214179 5497649 4033510 9436950 1790779 3694969 5976526 8001484 9727031 4406342 2159627 260926 5342848 585323 6717669"
        },
        {
          "id": "para-47c8bdf933592c4c7ea48f75ef29716e",
          "text": "The register lists site-36775000-05. 5098059: Older visitors wanted a bench beside the water so they could rest during the walk. 2039207: One director worried that changing the entrance would make the building harder to find. 6454775: The new assistant was patient with callers and always let them explain what had happened. 7840473 292490 8966237 4343529 94823 9984795 2156910 6812257 1262801 277520 4281782 1751806 8682796 8250004 2535277 3616344 6547303"
        },
        {
          "id": "para-54af853e964e53c5f63f699ab1469b19",
          "text": "The register lists site-36775000-06. 986543: A month earlier, these changes would have seemed impossible to everyone in the room. 9946849: The manager cancelled the appointment and put the newspapers back on their original shelf. 4873389: Several neighbours hoped to share the equipment, although the old timetable made that hard. 129121: People agreed to keep detailed records and come back before the end of the month. 7566666 4460541 9261867"
        },
        {
          "id": "para-1d9148d7485db920ef7170be96601f64",
          "text": "The register lists site-36775000-07. 4090972: The manager cancelled the appointment and put the newspapers back on their original shelf. 2369811: The group met without a formal chair, since nobody had offered to lead the discussion. 1036235: The group met without a formal chair, since nobody had offered to lead the discussion. 9625199 4240967 7197035 4908954 2650948 4984227 612082 676660 3158333 6675784 7094366 6308070 7957738 5958489 3397148 9722798 8077938"
        },
        {
          "id": "para-e053cb0c7fc8d987945ec906456cd5a0",
          "text": "The register lists site-36775000-08. 8964543: One director worried that changing the entrance would make the building harder to find. 3153946: People agreed to keep detailed records and come back before the end of the month. 1613803: The new assistant was patient with callers and always let them explain what had happened. 7179333 2712280 2625054 9242457 5209136 2705518 1991521 3191478 8885701 8066252 6797701 2237424 3752757 7454104 861504 1715074 4194324"
        },
        {
          "id": "para-c740d8e1c5bdf0aa2ca566c2925b70f4",
          "text": "The register lists site-36775000-09. 6091539: Once the shelves were empty, people brought the books down to the tram stop together. 4717458: People agreed to keep detailed records and come back before the end of the month. 1211895: A month earlier, these changes would have seemed impossible to everyone in the room. 5963126 1498071 5890008 850241 3650725 2515237 9890270 7718478 2607742 9375785 8136885 4715050 4874744 1021048 5901008 6030190 1085347"
        },
        {
          "id": "para-9efdea968072eb40a0673e9a429d9cac",
          "text": "The register lists site-36775000-10. 4902935: Before the holidays, the committee asked residents to write one observation on a postcard. 9867589: Several neighbours hoped to share the equipment, although the old timetable made that hard. 2685157: A month earlier, these changes would have seemed impossible to everyone in the room. 4722644: The new assistant was patient with callers and always let them explain what had happened. 6730152 2107371 1649703"
        }
      ]
    }
  ],
  "allocation_slots": {
    "q-a-1": {
      "question_id": "unit-f26f505d7ce079ec2e67db73dc103f81",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-2": {
      "question_id": "unit-a63f926568ec523016a2d3afb557a40b",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-3": {
      "question_id": "unit-9d9b4da36f3a15b4eea4d238cfb63325",
      "reading_operation": "Use surrounding language to determine the intended sense of a word or phrase."
    },
    "q-a-4": {
      "question_id": "unit-e1186d1b515e5ab79e12d3e08ead3051",
      "reading_operation": "Resolve a referring expression or interpret a cohesive link."
    },
    "q-a-5": {
      "question_id": "unit-267652f1241de514c2b5f7c3182bce8b",
      "reading_operation": "Identify the main message or summarize the text as a whole."
    },
    "q-a-6": {
      "question_id": "unit-e49f091e4c1d2e006f3ce700c431d5c2",
      "reading_operation": "Derive a warranted implication from textual clues."
    },
    "q-a-7": {
      "question_id": "unit-2012b795ab4e67a101a980861f23239d",
      "reading_operation": "Explain the relationship between a claim, reason, and evidence using the text."
    },
    "q-a-8": {
      "question_id": "unit-ab2999d793cfe6db59aa50f3ebac1565",
      "reading_operation": "Identify the function, order, or relationship of parts of the discourse."
    },
    "q-a-9": {
      "question_id": "unit-2e8d3ce02d200bcc2dc96eb275fad262",
      "reading_operation": "Identify the author's position or communicative intent from textual evidence."
    },
    "q-a-10": {
      "question_id": "unit-ba3e7fbc703ca06eae5f9c69a301144f",
      "reading_operation": "Integrate information from separated parts of the same passage into a single supported interpretation."
    }
  }
}
```

## Independent answers

### 2026-12-31 04:08:04 +0330 · review · independent-answers

[Event 53](events/000053-20261231-040804+0330-review-independent-answers.json)

```
[
  {
    "unit_id": "unit-f26f505d7ce079ec2e67db73dc103f81",
    "answer": null,
    "evidence": null,
    "explanation": "Two details could satisfy the stem.",
    "confidence": null,
    "unsolved_reason": "ambiguous",
    "ambiguous": true,
    "unanswerable": false,
    "external_knowledge": false,
    "option_evaluations": [],
    "synthesis": null,
    "author_answer": [
      "site-36775000-00"
    ],
    "key_agreement": false,
    "evidence_validation": "unavailable"
  },
  {
    "unit_id": "unit-a63f926568ec523016a2d3afb557a40b",
    "answer": "site-36775000-01",
    "evidence": {
      "anchors": [
        {
          "id": "span-41547fc1899cfc3d7bd77a1ff5bd54ae",
          "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
          "paragraph_id": "para-a05450d08a00f04cd1a7d04b4fdac30b",
          "start": 37,
          "end": 53,
          "text": "site-36775000-01"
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
      "site-36775000-01"
    ],
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-9d9b4da36f3a15b4eea4d238cfb63325",
    "answer": "option-85d8061ece3f5f9ac77cff8affa0281a",
    "evidence": {
      "anchors": [
        {
          "id": "span-83dc9947434c92c17fb056fd59148127",
          "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
          "paragraph_id": "para-c7a9bd3b69ec10f3d00186b63482905e",
          "start": 19,
          "end": 35,
          "text": "site-36775000-02"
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
        "option": "option-85d8061ece3f5f9ac77cff8affa0281a",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a.",
        "distractor_check": null
      },
      {
        "option": "option-4e432dfe3ff7d31c52a8920ef30a73cc",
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
        "option": "option-3b3d9f4018582293fa69a8409031fa30",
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
        "option": "option-74656e8441a2291dfe9ebdb8a5fe3b5d",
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
    "author_answer": "option-85d8061ece3f5f9ac77cff8affa0281a",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-e1186d1b515e5ab79e12d3e08ead3051",
    "answer": "option-77a49b8b335f4d228fc2c1c449ec626a",
    "evidence": {
      "anchors": [
        {
          "id": "expression-387011f3a8e63e97063cdae13daa1067",
          "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
          "paragraph_id": "para-821130f1c64be3eadf2b58686944fe3e",
          "start": 37,
          "end": 39,
          "text": "It"
        },
        {
          "id": "option-77a49b8b335f4d228fc2c1c449ec626a",
          "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
          "paragraph_id": "para-821130f1c64be3eadf2b58686944fe3e",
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
        "option": "option-77a49b8b335f4d228fc2c1c449ec626a",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a.",
        "distractor_check": null
      },
      {
        "option": "option-7259de72f81e8f5d1098bac58d7c1acd",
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
        "option": "option-f3afab91e4947d6f1193c71998c5671c",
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
        "option": "option-dbed22517eddfb9b9928afa14044f0ad",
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
    "author_answer": "option-77a49b8b335f4d228fc2c1c449ec626a",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-267652f1241de514c2b5f7c3182bce8b",
    "answer": "option-cbfa20885cddb7ca503ef6298833a320",
    "evidence": {
      "anchors": [
        {
          "id": "span-914b1572d526efef4a7004584ebb5d8f",
          "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
          "paragraph_id": "para-9ed4894f4765ff0121f75f3edc725729",
          "start": 19,
          "end": 35,
          "text": "site-36775000-04"
        },
        {
          "id": "span-206b9598b4d079c5079c733e803b074c",
          "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
          "paragraph_id": "para-54af853e964e53c5f63f699ab1469b19",
          "start": 0,
          "end": 35,
          "text": "The register lists site-36775000-06"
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
        "option": "option-cbfa20885cddb7ca503ef6298833a320",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a.",
        "distractor_check": null
      },
      {
        "option": "option-ad6032c876b27b995ef9f24cebe1936e",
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
        "option": "option-6d9059c3f5497d36e109704674ca474f",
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
        "option": "option-b0b3e3469f4284306fc51f41c472e808",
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
    "author_answer": "option-cbfa20885cddb7ca503ef6298833a320",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-e49f091e4c1d2e006f3ce700c431d5c2",
    "answer": "option-f662d4112497420ffc635dd168777083",
    "evidence": {
      "anchors": [
        {
          "id": "span-eb9cc2535e834cb065e145c98fa95d50",
          "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
          "paragraph_id": "para-47c8bdf933592c4c7ea48f75ef29716e",
          "start": 19,
          "end": 35,
          "text": "site-36775000-05"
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
        "option": "option-a697cf82a25a451ac541e57d881dd242",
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
        "option": "option-f662d4112497420ffc635dd168777083",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b.",
        "distractor_check": null
      },
      {
        "option": "option-f43dfaedc10c54240bed1a2732be671f",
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
        "option": "option-c22c254c13b66d36ec15ad2830222af0",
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
    "author_answer": "option-f662d4112497420ffc635dd168777083",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-2012b795ab4e67a101a980861f23239d",
    "answer": "option-f43dfaedc10c54240bed1a2732be671f",
    "evidence": {
      "anchors": [
        {
          "id": "span-e0cd4a4fa3c4316e93f77380d068bfc5",
          "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
          "paragraph_id": "para-54af853e964e53c5f63f699ab1469b19",
          "start": 19,
          "end": 35,
          "text": "site-36775000-06"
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
        "option": "option-a697cf82a25a451ac541e57d881dd242",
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
        "option": "option-f662d4112497420ffc635dd168777083",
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
        "option": "option-f43dfaedc10c54240bed1a2732be671f",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c.",
        "distractor_check": null
      },
      {
        "option": "option-c22c254c13b66d36ec15ad2830222af0",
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
    "author_answer": "option-f43dfaedc10c54240bed1a2732be671f",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-ab2999d793cfe6db59aa50f3ebac1565",
    "answer": "option-c22c254c13b66d36ec15ad2830222af0",
    "evidence": {
      "anchors": [
        {
          "id": "span-0ba8f9f55313a4b3dd66d66d87f6d913",
          "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
          "paragraph_id": "para-1d9148d7485db920ef7170be96601f64",
          "start": 19,
          "end": 35,
          "text": "site-36775000-07"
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
        "option": "option-a697cf82a25a451ac541e57d881dd242",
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
        "option": "option-f662d4112497420ffc635dd168777083",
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
        "option": "option-f43dfaedc10c54240bed1a2732be671f",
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
        "option": "option-c22c254c13b66d36ec15ad2830222af0",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d.",
        "distractor_check": null
      }
    ],
    "synthesis": null,
    "author_answer": "option-c22c254c13b66d36ec15ad2830222af0",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-2e8d3ce02d200bcc2dc96eb275fad262",
    "answer": "option-2ac4da638dbe1b68d791ecd2ac25aedd",
    "evidence": {
      "anchors": [
        {
          "id": "span-c2d086899a3daaa5af66f657cc508c4a",
          "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
          "paragraph_id": "para-e053cb0c7fc8d987945ec906456cd5a0",
          "start": 19,
          "end": 35,
          "text": "site-36775000-08"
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
        "option": "option-2ac4da638dbe1b68d791ecd2ac25aedd",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a.",
        "distractor_check": null
      },
      {
        "option": "option-475d7ea2f0ec75de76a3f5194f0345fa",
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
        "option": "option-4e47bb16fa0c8b91a57c7f0a88cfb5be",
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
        "option": "option-f4746215a141272a667ce78d1fd65b0e",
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
    "author_answer": "option-2ac4da638dbe1b68d791ecd2ac25aedd",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-ba3e7fbc703ca06eae5f9c69a301144f",
    "answer": "option-a8543fa4f8223f18e48ac57cf6b60a50",
    "evidence": {
      "anchors": [
        {
          "id": "span-12d7cdae98299c4b030f116684ba9730",
          "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
          "paragraph_id": "para-c740d8e1c5bdf0aa2ca566c2925b70f4",
          "start": 19,
          "end": 35,
          "text": "site-36775000-09"
        },
        {
          "id": "span-4c5dd9b6efc50ba7c2a5e75b0f4389c7",
          "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
          "paragraph_id": "para-a05450d08a00f04cd1a7d04b4fdac30b",
          "start": 0,
          "end": 78,
          "text": "The register lists site-36775000-00, site-36775000-01, site-36775000-alternate"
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
        "option": "option-a8543fa4f8223f18e48ac57cf6b60a50",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a.",
        "distractor_check": null
      },
      {
        "option": "option-e73d6a6c74e0220aaeec54ea568e3ed8",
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
        "option": "option-889a7bccbabd700d5f82ab8f87e8513e",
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
        "option": "option-bf9868eaf99f8d6c9dd267d94ffaa065",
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
          "paragraph": "para-c740d8e1c5bdf0aa2ca566c2925b70f4",
          "contribution": "Synthetic contribution from j."
        },
        {
          "paragraph": "para-a05450d08a00f04cd1a7d04b4fdac30b",
          "contribution": "Synthetic contribution from a."
        }
      ],
      "explanation": "Synthetic fixture combines the specified contributions."
    },
    "author_answer": "option-a8543fa4f8223f18e48ac57cf6b60a50",
    "key_agreement": true,
    "evidence_validation": "passed"
  }
]
```

### 2026-12-31 04:08:05 +0330 · review · independent-answers

[Event 80](events/000080-20261231-040805+0330-review-independent-answers.json)

```
[
  {
    "unit_id": "unit-f26f505d7ce079ec2e67db73dc103f81",
    "answer": null,
    "evidence": null,
    "explanation": "Two details could satisfy the stem.",
    "confidence": null,
    "unsolved_reason": "ambiguous",
    "ambiguous": true,
    "unanswerable": false,
    "external_knowledge": false,
    "option_evaluations": [],
    "synthesis": null,
    "author_answer": [
      "site-36775000-00"
    ],
    "key_agreement": false,
    "evidence_validation": "unavailable"
  },
  {
    "unit_id": "unit-a63f926568ec523016a2d3afb557a40b",
    "answer": "site-36775000-01",
    "evidence": {
      "anchors": [
        {
          "id": "span-489e49753cdbbc82f04272ba16602b43",
          "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
          "paragraph_id": "para-a05450d08a00f04cd1a7d04b4fdac30b",
          "start": 37,
          "end": 53,
          "text": "site-36775000-01"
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
      "site-36775000-01"
    ],
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-9d9b4da36f3a15b4eea4d238cfb63325",
    "answer": "option-85d8061ece3f5f9ac77cff8affa0281a",
    "evidence": {
      "anchors": [
        {
          "id": "span-e3eace938986a44e42315a3095c37c1c",
          "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
          "paragraph_id": "para-c7a9bd3b69ec10f3d00186b63482905e",
          "start": 19,
          "end": 35,
          "text": "site-36775000-02"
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
        "option": "option-85d8061ece3f5f9ac77cff8affa0281a",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a.",
        "distractor_check": null
      },
      {
        "option": "option-4e432dfe3ff7d31c52a8920ef30a73cc",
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
        "option": "option-3b3d9f4018582293fa69a8409031fa30",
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
        "option": "option-74656e8441a2291dfe9ebdb8a5fe3b5d",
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
    "author_answer": "option-85d8061ece3f5f9ac77cff8affa0281a",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-e1186d1b515e5ab79e12d3e08ead3051",
    "answer": "option-77a49b8b335f4d228fc2c1c449ec626a",
    "evidence": {
      "anchors": [
        {
          "id": "expression-387011f3a8e63e97063cdae13daa1067",
          "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
          "paragraph_id": "para-821130f1c64be3eadf2b58686944fe3e",
          "start": 37,
          "end": 39,
          "text": "It"
        },
        {
          "id": "option-77a49b8b335f4d228fc2c1c449ec626a",
          "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
          "paragraph_id": "para-821130f1c64be3eadf2b58686944fe3e",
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
        "option": "option-77a49b8b335f4d228fc2c1c449ec626a",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a.",
        "distractor_check": null
      },
      {
        "option": "option-7259de72f81e8f5d1098bac58d7c1acd",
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
        "option": "option-f3afab91e4947d6f1193c71998c5671c",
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
        "option": "option-dbed22517eddfb9b9928afa14044f0ad",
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
    "author_answer": "option-77a49b8b335f4d228fc2c1c449ec626a",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-267652f1241de514c2b5f7c3182bce8b",
    "answer": "option-cbfa20885cddb7ca503ef6298833a320",
    "evidence": {
      "anchors": [
        {
          "id": "span-53083a15ac489769cf65a87d6bcdd31e",
          "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
          "paragraph_id": "para-9ed4894f4765ff0121f75f3edc725729",
          "start": 19,
          "end": 35,
          "text": "site-36775000-04"
        },
        {
          "id": "span-7e0fd9508e019a0f4fc875307a3a46de",
          "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
          "paragraph_id": "para-54af853e964e53c5f63f699ab1469b19",
          "start": 0,
          "end": 35,
          "text": "The register lists site-36775000-06"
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
        "option": "option-cbfa20885cddb7ca503ef6298833a320",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a.",
        "distractor_check": null
      },
      {
        "option": "option-ad6032c876b27b995ef9f24cebe1936e",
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
        "option": "option-6d9059c3f5497d36e109704674ca474f",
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
        "option": "option-b0b3e3469f4284306fc51f41c472e808",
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
    "author_answer": "option-cbfa20885cddb7ca503ef6298833a320",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-e49f091e4c1d2e006f3ce700c431d5c2",
    "answer": "option-f662d4112497420ffc635dd168777083",
    "evidence": {
      "anchors": [
        {
          "id": "span-8d6a76f6aace96c264bf5dcadfb54447",
          "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
          "paragraph_id": "para-47c8bdf933592c4c7ea48f75ef29716e",
          "start": 19,
          "end": 35,
          "text": "site-36775000-05"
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
        "option": "option-a697cf82a25a451ac541e57d881dd242",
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
        "option": "option-f662d4112497420ffc635dd168777083",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b.",
        "distractor_check": null
      },
      {
        "option": "option-f43dfaedc10c54240bed1a2732be671f",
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
        "option": "option-c22c254c13b66d36ec15ad2830222af0",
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
    "author_answer": "option-f662d4112497420ffc635dd168777083",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-2012b795ab4e67a101a980861f23239d",
    "answer": "option-f43dfaedc10c54240bed1a2732be671f",
    "evidence": {
      "anchors": [
        {
          "id": "span-a778d0bdf7e930f54d558fa8732e6684",
          "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
          "paragraph_id": "para-54af853e964e53c5f63f699ab1469b19",
          "start": 19,
          "end": 35,
          "text": "site-36775000-06"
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
        "option": "option-a697cf82a25a451ac541e57d881dd242",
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
        "option": "option-f662d4112497420ffc635dd168777083",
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
        "option": "option-f43dfaedc10c54240bed1a2732be671f",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c.",
        "distractor_check": null
      },
      {
        "option": "option-c22c254c13b66d36ec15ad2830222af0",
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
    "author_answer": "option-f43dfaedc10c54240bed1a2732be671f",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-ab2999d793cfe6db59aa50f3ebac1565",
    "answer": "option-c22c254c13b66d36ec15ad2830222af0",
    "evidence": {
      "anchors": [
        {
          "id": "span-a975c9c5012c525274020bd0ff43389f",
          "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
          "paragraph_id": "para-1d9148d7485db920ef7170be96601f64",
          "start": 19,
          "end": 35,
          "text": "site-36775000-07"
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
        "option": "option-a697cf82a25a451ac541e57d881dd242",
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
        "option": "option-f662d4112497420ffc635dd168777083",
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
        "option": "option-f43dfaedc10c54240bed1a2732be671f",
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
        "option": "option-c22c254c13b66d36ec15ad2830222af0",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d.",
        "distractor_check": null
      }
    ],
    "synthesis": null,
    "author_answer": "option-c22c254c13b66d36ec15ad2830222af0",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-2e8d3ce02d200bcc2dc96eb275fad262",
    "answer": "option-2ac4da638dbe1b68d791ecd2ac25aedd",
    "evidence": {
      "anchors": [
        {
          "id": "span-ba83fa5b97b53f7289de084a1f955fc3",
          "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
          "paragraph_id": "para-e053cb0c7fc8d987945ec906456cd5a0",
          "start": 19,
          "end": 35,
          "text": "site-36775000-08"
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
        "option": "option-2ac4da638dbe1b68d791ecd2ac25aedd",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a.",
        "distractor_check": null
      },
      {
        "option": "option-475d7ea2f0ec75de76a3f5194f0345fa",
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
        "option": "option-4e47bb16fa0c8b91a57c7f0a88cfb5be",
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
        "option": "option-f4746215a141272a667ce78d1fd65b0e",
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
    "author_answer": "option-2ac4da638dbe1b68d791ecd2ac25aedd",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-ba3e7fbc703ca06eae5f9c69a301144f",
    "answer": "option-a8543fa4f8223f18e48ac57cf6b60a50",
    "evidence": {
      "anchors": [
        {
          "id": "span-375138782307c76455a5b4b8f623a6d1",
          "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
          "paragraph_id": "para-c740d8e1c5bdf0aa2ca566c2925b70f4",
          "start": 19,
          "end": 35,
          "text": "site-36775000-09"
        },
        {
          "id": "span-a22b60050085cd2926e83dc9d6c05aea",
          "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
          "paragraph_id": "para-a05450d08a00f04cd1a7d04b4fdac30b",
          "start": 0,
          "end": 78,
          "text": "The register lists site-36775000-00, site-36775000-01, site-36775000-alternate"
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
        "option": "option-a8543fa4f8223f18e48ac57cf6b60a50",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a.",
        "distractor_check": null
      },
      {
        "option": "option-e73d6a6c74e0220aaeec54ea568e3ed8",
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
        "option": "option-889a7bccbabd700d5f82ab8f87e8513e",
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
        "option": "option-bf9868eaf99f8d6c9dd267d94ffaa065",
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
          "paragraph": "para-c740d8e1c5bdf0aa2ca566c2925b70f4",
          "contribution": "Synthetic contribution from j."
        },
        {
          "paragraph": "para-a05450d08a00f04cd1a7d04b4fdac30b",
          "contribution": "Synthetic contribution from a."
        }
      ],
      "explanation": "Synthetic fixture combines the specified contributions."
    },
    "author_answer": "option-a8543fa4f8223f18e48ac57cf6b60a50",
    "key_agreement": true,
    "evidence_validation": "passed"
  }
]
```

### 2026-12-31 04:08:07 +0330 · review · independent-answers

[Event 109](events/000109-20261231-040807+0330-review-independent-answers.json)

```
[
  {
    "unit_id": "unit-f26f505d7ce079ec2e67db73dc103f81",
    "answer": "site-36775000-alternate",
    "evidence": {
      "anchors": [
        {
          "id": "span-be37b70c88e30eff9f9ef86722fe0e07",
          "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
          "paragraph_id": "para-a05450d08a00f04cd1a7d04b4fdac30b",
          "start": 55,
          "end": 78,
          "text": "site-36775000-alternate"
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
      "site-36775000-alternate"
    ],
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-a63f926568ec523016a2d3afb557a40b",
    "answer": "site-36775000-01",
    "evidence": {
      "anchors": [
        {
          "id": "span-e67eb64e970fbbfdeb7993442a56c1d7",
          "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
          "paragraph_id": "para-a05450d08a00f04cd1a7d04b4fdac30b",
          "start": 37,
          "end": 53,
          "text": "site-36775000-01"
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
      "site-36775000-01"
    ],
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-9d9b4da36f3a15b4eea4d238cfb63325",
    "answer": "option-85d8061ece3f5f9ac77cff8affa0281a",
    "evidence": {
      "anchors": [
        {
          "id": "span-c1027999b76a91aacf081310fb4c3b1a",
          "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
          "paragraph_id": "para-c7a9bd3b69ec10f3d00186b63482905e",
          "start": 19,
          "end": 35,
          "text": "site-36775000-02"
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
        "option": "option-85d8061ece3f5f9ac77cff8affa0281a",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a.",
        "distractor_check": null
      },
      {
        "option": "option-4e432dfe3ff7d31c52a8920ef30a73cc",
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
        "option": "option-3b3d9f4018582293fa69a8409031fa30",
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
        "option": "option-74656e8441a2291dfe9ebdb8a5fe3b5d",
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
    "author_answer": "option-85d8061ece3f5f9ac77cff8affa0281a",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-e1186d1b515e5ab79e12d3e08ead3051",
    "answer": "option-77a49b8b335f4d228fc2c1c449ec626a",
    "evidence": {
      "anchors": [
        {
          "id": "expression-387011f3a8e63e97063cdae13daa1067",
          "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
          "paragraph_id": "para-821130f1c64be3eadf2b58686944fe3e",
          "start": 37,
          "end": 39,
          "text": "It"
        },
        {
          "id": "option-77a49b8b335f4d228fc2c1c449ec626a",
          "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
          "paragraph_id": "para-821130f1c64be3eadf2b58686944fe3e",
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
        "option": "option-77a49b8b335f4d228fc2c1c449ec626a",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a.",
        "distractor_check": null
      },
      {
        "option": "option-7259de72f81e8f5d1098bac58d7c1acd",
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
        "option": "option-f3afab91e4947d6f1193c71998c5671c",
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
        "option": "option-dbed22517eddfb9b9928afa14044f0ad",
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
    "author_answer": "option-77a49b8b335f4d228fc2c1c449ec626a",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-267652f1241de514c2b5f7c3182bce8b",
    "answer": "option-cbfa20885cddb7ca503ef6298833a320",
    "evidence": {
      "anchors": [
        {
          "id": "span-d6e5498e9b8fc67fe6c7198043b11778",
          "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
          "paragraph_id": "para-9ed4894f4765ff0121f75f3edc725729",
          "start": 19,
          "end": 35,
          "text": "site-36775000-04"
        },
        {
          "id": "span-e7fe0c737f1f5459219b7fd036ad912f",
          "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
          "paragraph_id": "para-54af853e964e53c5f63f699ab1469b19",
          "start": 0,
          "end": 35,
          "text": "The register lists site-36775000-06"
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
        "option": "option-cbfa20885cddb7ca503ef6298833a320",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a.",
        "distractor_check": null
      },
      {
        "option": "option-ad6032c876b27b995ef9f24cebe1936e",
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
        "option": "option-6d9059c3f5497d36e109704674ca474f",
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
        "option": "option-b0b3e3469f4284306fc51f41c472e808",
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
    "author_answer": "option-cbfa20885cddb7ca503ef6298833a320",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-e49f091e4c1d2e006f3ce700c431d5c2",
    "answer": "option-f662d4112497420ffc635dd168777083",
    "evidence": {
      "anchors": [
        {
          "id": "span-01ad356a69aff6526838c5b69358b3c8",
          "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
          "paragraph_id": "para-47c8bdf933592c4c7ea48f75ef29716e",
          "start": 19,
          "end": 35,
          "text": "site-36775000-05"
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
        "option": "option-a697cf82a25a451ac541e57d881dd242",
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
        "option": "option-f662d4112497420ffc635dd168777083",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b.",
        "distractor_check": null
      },
      {
        "option": "option-f43dfaedc10c54240bed1a2732be671f",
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
        "option": "option-c22c254c13b66d36ec15ad2830222af0",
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
    "author_answer": "option-f662d4112497420ffc635dd168777083",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-2012b795ab4e67a101a980861f23239d",
    "answer": "option-f43dfaedc10c54240bed1a2732be671f",
    "evidence": {
      "anchors": [
        {
          "id": "span-380b2cc219e711487f0d1149d9ebabd5",
          "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
          "paragraph_id": "para-54af853e964e53c5f63f699ab1469b19",
          "start": 19,
          "end": 35,
          "text": "site-36775000-06"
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
        "option": "option-a697cf82a25a451ac541e57d881dd242",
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
        "option": "option-f662d4112497420ffc635dd168777083",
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
        "option": "option-f43dfaedc10c54240bed1a2732be671f",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c.",
        "distractor_check": null
      },
      {
        "option": "option-c22c254c13b66d36ec15ad2830222af0",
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
    "author_answer": "option-f43dfaedc10c54240bed1a2732be671f",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-ab2999d793cfe6db59aa50f3ebac1565",
    "answer": "option-c22c254c13b66d36ec15ad2830222af0",
    "evidence": {
      "anchors": [
        {
          "id": "span-6f257730ab20804f3202769cc6df8e8e",
          "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
          "paragraph_id": "para-1d9148d7485db920ef7170be96601f64",
          "start": 19,
          "end": 35,
          "text": "site-36775000-07"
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
        "option": "option-a697cf82a25a451ac541e57d881dd242",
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
        "option": "option-f662d4112497420ffc635dd168777083",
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
        "option": "option-f43dfaedc10c54240bed1a2732be671f",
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
        "option": "option-c22c254c13b66d36ec15ad2830222af0",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d.",
        "distractor_check": null
      }
    ],
    "synthesis": null,
    "author_answer": "option-c22c254c13b66d36ec15ad2830222af0",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-2e8d3ce02d200bcc2dc96eb275fad262",
    "answer": "option-2ac4da638dbe1b68d791ecd2ac25aedd",
    "evidence": {
      "anchors": [
        {
          "id": "span-4fa85be7b0ab94135eea3e2b0935bb32",
          "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
          "paragraph_id": "para-e053cb0c7fc8d987945ec906456cd5a0",
          "start": 19,
          "end": 35,
          "text": "site-36775000-08"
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
        "option": "option-2ac4da638dbe1b68d791ecd2ac25aedd",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a.",
        "distractor_check": null
      },
      {
        "option": "option-475d7ea2f0ec75de76a3f5194f0345fa",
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
        "option": "option-4e47bb16fa0c8b91a57c7f0a88cfb5be",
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
        "option": "option-f4746215a141272a667ce78d1fd65b0e",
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
    "author_answer": "option-2ac4da638dbe1b68d791ecd2ac25aedd",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-ba3e7fbc703ca06eae5f9c69a301144f",
    "answer": "option-a8543fa4f8223f18e48ac57cf6b60a50",
    "evidence": {
      "anchors": [
        {
          "id": "span-1dd4149185bf5f60952d78b74db148c7",
          "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
          "paragraph_id": "para-c740d8e1c5bdf0aa2ca566c2925b70f4",
          "start": 19,
          "end": 35,
          "text": "site-36775000-09"
        },
        {
          "id": "span-b911e3f9a9cf1b187c1d9047c3259403",
          "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
          "paragraph_id": "para-a05450d08a00f04cd1a7d04b4fdac30b",
          "start": 0,
          "end": 78,
          "text": "The register lists site-36775000-00, site-36775000-01, site-36775000-alternate"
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
        "option": "option-a8543fa4f8223f18e48ac57cf6b60a50",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a.",
        "distractor_check": null
      },
      {
        "option": "option-e73d6a6c74e0220aaeec54ea568e3ed8",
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
        "option": "option-889a7bccbabd700d5f82ab8f87e8513e",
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
        "option": "option-bf9868eaf99f8d6c9dd267d94ffaa065",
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
          "paragraph": "para-c740d8e1c5bdf0aa2ca566c2925b70f4",
          "contribution": "Synthetic contribution from j."
        },
        {
          "paragraph": "para-a05450d08a00f04cd1a7d04b4fdac30b",
          "contribution": "Synthetic contribution from a."
        }
      ],
      "explanation": "Synthetic fixture combines the specified contributions."
    },
    "author_answer": "option-a8543fa4f8223f18e48ac57cf6b60a50",
    "key_agreement": true,
    "evidence_validation": "passed"
  }
]
```

## Reviews

### 2026-12-31 04:08:04 +0330 · review · operation-started

[Event 48](events/000048-20261231-040804+0330-review-operation-started.json)

```
{
  "module_id": "1310a7e9-79c5-46cf-aa00-4d9e0bd31657",
  "operation": "review",
  "request": {
    "public": {
      "passages": [
        {
          "id": "passage-39b614e98f08b1d46aea59099f676dc1",
          "slot": "passage-a",
          "band": "B2",
          "genre": "opinion_article",
          "topic": "public services",
          "purpose": "information_and_argument",
          "title": "site-36775000",
          "paragraphs": [
            {
              "id": "para-a05450d08a00f04cd1a7d04b4fdac30b",
              "ref": "a",
              "text": "The register lists site-36775000-00, site-36775000-01, site-36775000-alternate. 4680157: During the second visit, each child received a card with a picture of the garden. 4479196: The group met without a formal chair, since nobody had offered to lead the discussion. 5311688: People agreed to keep detailed records and come back before the end of the month. 365800 314597 3903869 8813074 885797 6815724 7128584 5597613 4120915 6513455 3953454 6945810 3087678 1156746"
            },
            {
              "id": "para-821130f1c64be3eadf2b58686944fe3e",
              "ref": "b",
              "text": "The register lists site-36775000-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 9342555: At first, the application arrived in a sealed envelope that someone left by the main door. 2249045: During the second visit, each child received a card with a picture of the garden. 3971280 8069111 5543819 4874233 2897974 9806635 7654504 2087975 3236591 5847038 9915397 6899619 9349768 4700507 8389579 7829232"
            },
            {
              "id": "para-c7a9bd3b69ec10f3d00186b63482905e",
              "ref": "c",
              "text": "The register lists site-36775000-02. 4329818: Once the shelves were empty, people brought the books down to the tram stop together. 4008975: Once the shelves were empty, people brought the books down to the tram stop together. 3630820: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 1693326 9759267 3980140 4929019 9470497 7077826 3969480 3727622 672416 104714 8740230 7091307 7324240 4409792 103637 9716987"
            },
            {
              "id": "para-e5c9c6588b934c84bbd47a99b22a7254",
              "ref": "d",
              "text": "The register lists site-36775000-03. 8424744: A month earlier, these changes would have seemed impossible to everyone in the room. 1327491: Older visitors wanted a bench beside the water so they could rest during the walk. 7319517: The manager cancelled the appointment and put the newspapers back on their original shelf. 701880: Once the shelves were empty, people brought the books down to the tram stop together. 1639504 9743264"
            },
            {
              "id": "para-9ed4894f4765ff0121f75f3edc725729",
              "ref": "e",
              "text": "The register lists site-36775000-04. 9831775: Once the shelves were empty, people brought the books down to the tram stop together. 9733971: The manager cancelled the appointment and put the newspapers back on their original shelf. 6139863: Once the shelves were empty, people brought the books down to the tram stop together. 6357828 674010 214179 5497649 4033510 9436950 1790779 3694969 5976526 8001484 9727031 4406342 2159627 260926 5342848 585323 6717669"
            },
            {
              "id": "para-47c8bdf933592c4c7ea48f75ef29716e",
              "ref": "f",
              "text": "The register lists site-36775000-05. 5098059: Older visitors wanted a bench beside the water so they could rest during the walk. 2039207: One director worried that changing the entrance would make the building harder to find. 6454775: The new assistant was patient with callers and always let them explain what had happened. 7840473 292490 8966237 4343529 94823 9984795 2156910 6812257 1262801 277520 4281782 1751806 8682796 8250004 2535277 3616344 6547303"
            },
            {
              "id": "para-54af853e964e53c5f63f699ab1469b19",
              "ref": "g",
              "text": "The register lists site-36775000-06. 986543: A month earlier, these changes would have seemed impossible to everyone in the room. 9946849: The manager cancelled the appointment and put the newspapers back on their original shelf. 4873389: Several neighbours hoped to share the equipment, although the old timetable made that hard. 129121: People agreed to keep detailed records and come back before the end of the month. 7566666 4460541 9261867"
            },
            {
              "id": "para-1d9148d7485db920ef7170be96601f64",
              "ref": "h",
              "text": "The register lists site-36775000-07. 4090972: The manager cancelled the appointment and put the newspapers back on their original shelf. 2369811: The group met without a formal chair, since nobody had offered to lead the discussion. 1036235: The group met without a formal chair, since nobody had offered to lead the discussion. 9625199 4240967 7197035 4908954 2650948 4984227 612082 676660 3158333 6675784 7094366 6308070 7957738 5958489 3397148 9722798 8077938"
            },
            {
              "id": "para-e053cb0c7fc8d987945ec906456cd5a0",
              "ref": "i",
              "text": "The register lists site-36775000-08. 8964543: One director worried that changing the entrance would make the building harder to find. 3153946: People agreed to keep detailed records and come back before the end of the month. 1613803: The new assistant was patient with callers and always let them explain what had happened. 7179333 2712280 2625054 9242457 5209136 2705518 1991521 3191478 8885701 8066252 6797701 2237424 3752757 7454104 861504 1715074 4194324"
            },
            {
              "id": "para-c740d8e1c5bdf0aa2ca566c2925b70f4",
              "ref": "j",
              "text": "The register lists site-36775000-09. 6091539: Once the shelves were empty, people brought the books down to the tram stop together. 4717458: People agreed to keep detailed records and come back before the end of the month. 1211895: A month earlier, these changes would have seemed impossible to everyone in the room. 5963126 1498071 5890008 850241 3650725 2515237 9890270 7718478 2607742 9375785 8136885 4715050 4874744 1021048 5901008 6030190 1085347"
            },
            {
              "id": "para-9efdea968072eb40a0673e9a429d9cac",
              "ref": "k",
              "text": "The register lists site-36775000-10. 4902935: Before the holidays, the committee asked residents to write one observation on a postcard. 9867589: Several neighbours hoped to share the equipment, although the old timetable made that hard. 2685157: A month earlier, these changes would have seemed impossible to everyone in the room. 4722644: The new assistant was patient with callers and always let them explain what had happened. 6730152 2107371 1649703"
            }
          ],
          "groups": [
            {
              "ref": "g-a",
              "reuse": false,
              "options": [
                {
                  "ref": "a",
                  "text": "Endings option a"
                },
                {
                  "ref": "d",
                  "text": "Endings option d"
                },
                {
                  "ref": "c",
                  "text": "Endings option c"
                },
                {
                  "ref": "b",
                  "text": "Endings option b"
                }
              ],
              "instructions": "Complete the task.",
              "headers": "[redacted]"
            }
          ],
          "sentences": [
            {
              "ref": "a",
              "text": "[a1] The register lists site-36775000-00, site-36775000-01, site-36775000-alternate. [a2] 4680157: During the second visit, each child received a card with a picture of the garden. [a3] 4479196: The group met without a formal chair, since nobody had offered to lead the discussion. [a4] 5311688: People agreed to keep detailed records and come back before the end of the month. [a5] 365800 314597 3903869 8813074 885797 6815724 7128584 5597613 4120915 6513455 3953454 6945810 3087678 1156746"
            },
            {
              "ref": "b",
              "text": "[b1] The register lists site-36775000-03. [b2] It is open. [b3] The cabinet and the ledger are locked, and the noticeboard is covered. [b4] 9342555: At first, the application arrived in a sealed envelope that someone left by the main door. [b5] 2249045: During the second visit, each child received a card with a picture of the garden. [b6] 3971280 8069111 5543819 4874233 2897974 9806635 7654504 2087975 3236591 5847038 9915397 6899619 9349768 4700507 8389579 7829232"
            },
            {
              "ref": "c",
              "text": "[c1] The register lists site-36775000-02. [c2] 4329818: Once the shelves were empty, people brought the books down to the tram stop together. [c3] 4008975: Once the shelves were empty, people brought the books down to the tram stop together. [c4] 3630820: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. [c5] 1693326 9759267 3980140 4929019 9470497 7077826 3969480 3727622 672416 104714 8740230 7091307 7324240 4409792 103637 9716987"
            },
            {
              "ref": "d",
              "text": "[d1] The register lists site-36775000-03. [d2] 8424744: A month earlier, these changes would have seemed impossible to everyone in the room. [d3] 1327491: Older visitors wanted a bench beside the water so they could rest during the walk. [d4] 7319517: The manager cancelled the appointment and put the newspapers back on their original shelf. [d5] 701880: Once the shelves were empty, people brought the books down to the tram stop together. [d6] 1639504 9743264"
            },
            {
              "ref": "e",
              "text": "[e1] The register lists site-36775000-04. [e2] 9831775: Once the shelves were empty, people brought the books down to the tram stop together. [e3] 9733971: The manager cancelled the appointment and put the newspapers back on their original shelf. [e4] 6139863: Once the shelves were empty, people brought the books down to the tram stop together. [e5] 6357828 674010 214179 5497649 4033510 9436950 1790779 3694969 5976526 8001484 9727031 4406342 2159627 260926 5342848 585323 6717669"
            },
            {
              "ref": "f",
              "text": "[f1] The register lists site-36775000-05. [f2] 5098059: Older visitors wanted a bench beside the water so they could rest during the walk. [f3] 2039207: One director worried that changing the entrance would make the building harder to find. [f4] 6454775: The new assistant was patient with callers and always let them explain what had happened. [f5] 7840473 292490 8966237 4343529 94823 9984795 2156910 6812257 1262801 277520 4281782 1751806 8682796 8250004 2535277 3616344 6547303"
            },
            {
              "ref": "g",
              "text": "[g1] The register lists site-36775000-06. [g2] 986543: A month earlier, these changes would have seemed impossible to everyone in the room. [g3] 9946849: The manager cancelled the appointment and put the newspapers back on their original shelf. [g4] 4873389: Several neighbours hoped to share the equipment, although the old timetable made that hard. [g5] 129121: People agreed to keep detailed records and come back before the end of the month. [g6] 7566666 4460541 9261867"
            },
            {
              "ref": "h",
              "text": "[h1] The register lists site-36775000-07. [h2] 4090972: The manager cancelled the appointment and put the newspapers back on their original shelf. [h3] 2369811: The group met without a formal chair, since nobody had offered to lead the discussion. [h4] 1036235: The group met without a formal chair, since nobody had offered to lead the discussion. [h5] 9625199 4240967 7197035 4908954 2650948 4984227 612082 676660 3158333 6675784 7094366 6308070 7957738 5958489 3397148 9722798 8077938"
            },
            {
              "ref": "i",
              "text": "[i1] The register lists site-36775000-08. [i2] 8964543: One director worried that changing the entrance would make the building harder to find. [i3] 3153946: People agreed to keep detailed records and come back before the end of the month. [i4] 1613803: The new assistant was patient with callers and always let them explain what had happened. [i5] 7179333 2712280 2625054 9242457 5209136 2705518 1991521 3191478 8885701 8066252 6797701 2237424 3752757 7454104 861504 1715074 4194324"
            },
            {
              "ref": "j",
              "text": "[j1] The register lists site-36775000-09. [j2] 6091539: Once the shelves were empty, people brought the books down to the tram stop together. [j3] 4717458: People agreed to keep detailed records and come back before the end of the month. [j4] 1211895: A month earlier, these changes would have seemed impossible to everyone in the room. [j5] 5963126 1498071 5890008 850241 3650725 2515237 9890270 7718478 2607742 9375785 8136885 4715050 4874744 1021048 5901008 6030190 1085347"
            },
            {
              "ref": "k",
              "text": "[k1] The register lists site-36775000-10. [k2] 4902935: Before the holidays, the committee asked residents to write one observation on a postcard. [k3] 9867589: Several neighbours hoped to share the equipment, although the old timetable made that hard. [k4] 2685157: A month earlier, these changes would have seemed impossible to everyone in the room. [k5] 4722644: The new assistant was patient with callers and always let them explain what had happened. [k6] 6730152 2107371 1649703"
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
            "c1",
            "c2",
            "c3",
            "c4",
            "c5",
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
            "k1",
            "k2",
            "k3",
            "k4",
            "k5",
            "k6"
          ],
          "passage_version": "210b81972fd92564e2985f2c0284162d643c5fc46e10a7595afe063f5e3fc5e7"
        }
      ],
      "questions": [
        {
          "id": "unit-f26f505d7ce079ec2e67db73dc103f81",
          "slot": "q-a-1",
          "family": "SHORT_ANSWER",
          "prompt": "What site-36775000 detail appears at number 1?",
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
          "id": "unit-a63f926568ec523016a2d3afb557a40b",
          "slot": "q-a-2",
          "family": "SHORT_ANSWER",
          "prompt": "What site-36775000 detail appears at number 2?",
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
          "id": "unit-9d9b4da36f3a15b4eea4d238cfb63325",
          "slot": "q-a-3",
          "family": "VOCABULARY_IN_CONTEXT",
          "prompt": "What site-36775000 detail appears at number 3?",
          "competency": "R03",
          "passage": "passage-a",
          "difficulty": "A2",
          "options": [
            {
              "ref": "c",
              "text": "Detail 3 choice c"
            },
            {
              "ref": "b",
              "text": "Detail 3 choice b"
            },
            {
              "ref": "d",
              "text": "Detail 3 choice d"
            },
            {
              "ref": "a",
              "text": "Detail 3 choice a"
            }
          ],
          "reading_scope": {
            "mode": "contextual",
            "paragraph_refs": []
          }
        },
        {
          "id": "unit-e1186d1b515e5ab79e12d3e08ead3051",
          "slot": "q-a-4",
          "family": "REFERENCE_IDENTIFICATION",
          "prompt": "In paragraph B, what does “It” refer to?",
          "competency": "R06",
          "passage": "passage-a",
          "difficulty": "A2",
          "options": [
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
            },
            {
              "ref": "c",
              "text": "the ledger"
            }
          ],
          "expression": {
            "paragraph": "b",
            "text": "It",
            "highlighted_paragraph": "The register lists site-36775000-03. <u>It</u> is open. The cabinet and the ledger are locked, and the noticeboard is covered. 9342555: At first, the application arrived in a sealed envelope that someone left by the main door. 2249045: During the second visit, each child received a card with a picture of the garden. 3971280 8069111 5543819 4874233 2897974 9806635 7654504 2087975 3236591 5847038 9915397 6899619 9349768 4700507 8389579 7829232"
          },
          "reading_scope": {
            "mode": "target_and_antecedent",
            "paragraph_refs": []
          }
        },
        {
          "id": "unit-267652f1241de514c2b5f7c3182bce8b",
          "slot": "q-a-5",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-36775000 detail appears at number 5?",
          "competency": "R01",
          "passage": "passage-a",
          "difficulty": "B1",
          "options": [
            {
              "ref": "c",
              "text": "Detail 5 choice c"
            },
            {
              "ref": "b",
              "text": "Detail 5 choice b"
            },
            {
              "ref": "d",
              "text": "Detail 5 choice d"
            },
            {
              "ref": "a",
              "text": "Detail 5 choice a"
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
          "id": "unit-e49f091e4c1d2e006f3ce700c431d5c2",
          "slot": "q-a-6",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-36775000 detail appears at number 6?",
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
          "id": "unit-2012b795ab4e67a101a980861f23239d",
          "slot": "q-a-7",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-36775000 detail appears at number 7?",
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
          "id": "unit-ab2999d793cfe6db59aa50f3ebac1565",
          "slot": "q-a-8",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-36775000 detail appears at number 8?",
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
          "id": "unit-2e8d3ce02d200bcc2dc96eb275fad262",
          "slot": "q-a-9",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-36775000 detail appears at number 9?",
          "competency": "R07",
          "passage": "passage-a",
          "difficulty": "C1",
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
          "id": "unit-ba3e7fbc703ca06eae5f9c69a301144f",
          "slot": "q-a-10",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-36775000 detail appears at number 10?",
          "competency": "R09",
          "passage": "passage-a",
          "difficulty": "C2",
          "options": [
            {
              "ref": "c",
              "text": "Detail 10 choice c"
            },
            {
              "ref": "a",
              "text": "Detail 10 choice a"
            },
            {
              "ref": "d",
              "text": "Detail 10 choice d"
            },
            {
              "ref": "b",
              "text": "Detail 10 choice b"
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

### 2026-12-31 04:08:04 +0330 · review · decoded-response

[Event 49](events/000049-20261231-040804+0330-review-decoded-response.json)

```
{
  "units": [
    {
      "question": "q-a-1",
      "family": "UNSOLVED",
      "reason": "ambiguous",
      "explanation": "Two details could satisfy the stem."
    },
    {
      "family": "SHORT_ANSWER",
      "question": "q-a-2",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "site-36775000-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-36775000-01",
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
            "text": "site-36775000-02",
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
            "text": "site-36775000-04",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "g",
            "text": "The register lists site-36775000-06",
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
            "text": "site-36775000-05",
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
            "text": "site-36775000-06",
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
            "text": "site-36775000-07",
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
            "text": "site-36775000-08",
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
            "text": "site-36775000-09",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "a",
            "text": "The register lists site-36775000-00, site-36775000-01, site-36775000-alternate",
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

### 2026-12-31 04:08:04 +0330 · review · normalized-response

[Event 50](events/000050-20261231-040804+0330-review-normalized-response.json)

```
{
  "units": [
    {
      "question": "q-a-1",
      "family": "UNSOLVED",
      "reason": "ambiguous",
      "explanation": "Two details could satisfy the stem."
    },
    {
      "family": "SHORT_ANSWER",
      "question": "q-a-2",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "site-36775000-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-36775000-01",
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
            "text": "site-36775000-02",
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
            "text": "site-36775000-04",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "g",
            "text": "The register lists site-36775000-06",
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
            "text": "site-36775000-05",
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
            "text": "site-36775000-06",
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
            "text": "site-36775000-07",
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
            "text": "site-36775000-08",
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
            "text": "site-36775000-09",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "a",
            "text": "The register lists site-36775000-00, site-36775000-01, site-36775000-alternate",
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

### 2026-12-31 04:08:04 +0330 · review · validated-response

[Event 51](events/000051-20261231-040804+0330-review-validated-response.json)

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
      "explanation": "Two details could satisfy the stem.",
      "confidence": null,
      "option_evaluations": [],
      "synthesis": null,
      "family": "UNSOLVED",
      "question": "q-a-1",
      "reason": "ambiguous"
    },
    {
      "explanation": "Synthetic fixture evidence supports this response.",
      "confidence": null,
      "option_evaluations": [],
      "synthesis": null,
      "family": "SHORT_ANSWER",
      "question": "q-a-2",
      "answer": "site-36775000-01",
      "equivalent_answers": [],
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-36775000-01",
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
            "text": "site-36775000-02",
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
            "text": "site-36775000-04",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "g",
            "text": "The register lists site-36775000-06",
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
            "text": "site-36775000-05",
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
            "text": "site-36775000-06",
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
            "text": "site-36775000-07",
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
            "text": "site-36775000-08",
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
            "text": "site-36775000-09",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "a",
            "text": "The register lists site-36775000-00, site-36775000-01, site-36775000-alternate",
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

### 2026-12-31 04:08:04 +0330 · review · canonical-review

[Event 54](events/000054-20261231-040804+0330-review-canonical-review.json)

```
{
  "contract_id": "reading-module-review",
  "contract_version": "2.6.0",
  "units": [
    {
      "unit_id": "unit-f26f505d7ce079ec2e67db73dc103f81",
      "answer": null,
      "evidence": null,
      "explanation": "Two details could satisfy the stem.",
      "confidence": null,
      "unsolved_reason": "ambiguous",
      "ambiguous": true,
      "unanswerable": false,
      "external_knowledge": false,
      "option_evaluations": [],
      "synthesis": null
    },
    {
      "unit_id": "unit-a63f926568ec523016a2d3afb557a40b",
      "answer": "site-36775000-01",
      "evidence": {
        "anchors": [
          {
            "id": "span-41547fc1899cfc3d7bd77a1ff5bd54ae",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-a05450d08a00f04cd1a7d04b4fdac30b",
            "start": 37,
            "end": 53,
            "text": "site-36775000-01"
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
      "unit_id": "unit-9d9b4da36f3a15b4eea4d238cfb63325",
      "answer": "option-85d8061ece3f5f9ac77cff8affa0281a",
      "evidence": {
        "anchors": [
          {
            "id": "span-83dc9947434c92c17fb056fd59148127",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-c7a9bd3b69ec10f3d00186b63482905e",
            "start": 19,
            "end": 35,
            "text": "site-36775000-02"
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
          "option": "option-85d8061ece3f5f9ac77cff8affa0281a",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a.",
          "distractor_check": null
        },
        {
          "option": "option-4e432dfe3ff7d31c52a8920ef30a73cc",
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
          "option": "option-3b3d9f4018582293fa69a8409031fa30",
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
          "option": "option-74656e8441a2291dfe9ebdb8a5fe3b5d",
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
      "unit_id": "unit-e1186d1b515e5ab79e12d3e08ead3051",
      "answer": "option-77a49b8b335f4d228fc2c1c449ec626a",
      "evidence": {
        "anchors": [
          {
            "id": "expression-387011f3a8e63e97063cdae13daa1067",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-821130f1c64be3eadf2b58686944fe3e",
            "start": 37,
            "end": 39,
            "text": "It"
          },
          {
            "id": "option-77a49b8b335f4d228fc2c1c449ec626a",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-821130f1c64be3eadf2b58686944fe3e",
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
          "option": "option-77a49b8b335f4d228fc2c1c449ec626a",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a.",
          "distractor_check": null
        },
        {
          "option": "option-7259de72f81e8f5d1098bac58d7c1acd",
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
          "option": "option-f3afab91e4947d6f1193c71998c5671c",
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
          "option": "option-dbed22517eddfb9b9928afa14044f0ad",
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
      "unit_id": "unit-267652f1241de514c2b5f7c3182bce8b",
      "answer": "option-cbfa20885cddb7ca503ef6298833a320",
      "evidence": {
        "anchors": [
          {
            "id": "span-914b1572d526efef4a7004584ebb5d8f",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-9ed4894f4765ff0121f75f3edc725729",
            "start": 19,
            "end": 35,
            "text": "site-36775000-04"
          },
          {
            "id": "span-206b9598b4d079c5079c733e803b074c",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-54af853e964e53c5f63f699ab1469b19",
            "start": 0,
            "end": 35,
            "text": "The register lists site-36775000-06"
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
          "option": "option-cbfa20885cddb7ca503ef6298833a320",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a.",
          "distractor_check": null
        },
        {
          "option": "option-ad6032c876b27b995ef9f24cebe1936e",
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
          "option": "option-6d9059c3f5497d36e109704674ca474f",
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
          "option": "option-b0b3e3469f4284306fc51f41c472e808",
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
      "unit_id": "unit-e49f091e4c1d2e006f3ce700c431d5c2",
      "answer": "option-f662d4112497420ffc635dd168777083",
      "evidence": {
        "anchors": [
          {
            "id": "span-eb9cc2535e834cb065e145c98fa95d50",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-47c8bdf933592c4c7ea48f75ef29716e",
            "start": 19,
            "end": 35,
            "text": "site-36775000-05"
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
          "option": "option-a697cf82a25a451ac541e57d881dd242",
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
          "option": "option-f662d4112497420ffc635dd168777083",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b.",
          "distractor_check": null
        },
        {
          "option": "option-f43dfaedc10c54240bed1a2732be671f",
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
          "option": "option-c22c254c13b66d36ec15ad2830222af0",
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
      "unit_id": "unit-2012b795ab4e67a101a980861f23239d",
      "answer": "option-f43dfaedc10c54240bed1a2732be671f",
      "evidence": {
        "anchors": [
          {
            "id": "span-e0cd4a4fa3c4316e93f77380d068bfc5",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-54af853e964e53c5f63f699ab1469b19",
            "start": 19,
            "end": 35,
            "text": "site-36775000-06"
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
          "option": "option-a697cf82a25a451ac541e57d881dd242",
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
          "option": "option-f662d4112497420ffc635dd168777083",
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
          "option": "option-f43dfaedc10c54240bed1a2732be671f",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c.",
          "distractor_check": null
        },
        {
          "option": "option-c22c254c13b66d36ec15ad2830222af0",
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
      "unit_id": "unit-ab2999d793cfe6db59aa50f3ebac1565",
      "answer": "option-c22c254c13b66d36ec15ad2830222af0",
      "evidence": {
        "anchors": [
          {
            "id": "span-0ba8f9f55313a4b3dd66d66d87f6d913",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-1d9148d7485db920ef7170be96601f64",
            "start": 19,
            "end": 35,
            "text": "site-36775000-07"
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
          "option": "option-a697cf82a25a451ac541e57d881dd242",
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
          "option": "option-f662d4112497420ffc635dd168777083",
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
          "option": "option-f43dfaedc10c54240bed1a2732be671f",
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
          "option": "option-c22c254c13b66d36ec15ad2830222af0",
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
      "unit_id": "unit-2e8d3ce02d200bcc2dc96eb275fad262",
      "answer": "option-2ac4da638dbe1b68d791ecd2ac25aedd",
      "evidence": {
        "anchors": [
          {
            "id": "span-c2d086899a3daaa5af66f657cc508c4a",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-e053cb0c7fc8d987945ec906456cd5a0",
            "start": 19,
            "end": 35,
            "text": "site-36775000-08"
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
          "option": "option-2ac4da638dbe1b68d791ecd2ac25aedd",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a.",
          "distractor_check": null
        },
        {
          "option": "option-475d7ea2f0ec75de76a3f5194f0345fa",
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
          "option": "option-4e47bb16fa0c8b91a57c7f0a88cfb5be",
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
          "option": "option-f4746215a141272a667ce78d1fd65b0e",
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
      "unit_id": "unit-ba3e7fbc703ca06eae5f9c69a301144f",
      "answer": "option-a8543fa4f8223f18e48ac57cf6b60a50",
      "evidence": {
        "anchors": [
          {
            "id": "span-12d7cdae98299c4b030f116684ba9730",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-c740d8e1c5bdf0aa2ca566c2925b70f4",
            "start": 19,
            "end": 35,
            "text": "site-36775000-09"
          },
          {
            "id": "span-4c5dd9b6efc50ba7c2a5e75b0f4389c7",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-a05450d08a00f04cd1a7d04b4fdac30b",
            "start": 0,
            "end": 78,
            "text": "The register lists site-36775000-00, site-36775000-01, site-36775000-alternate"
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
          "option": "option-a8543fa4f8223f18e48ac57cf6b60a50",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a.",
          "distractor_check": null
        },
        {
          "option": "option-e73d6a6c74e0220aaeec54ea568e3ed8",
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
          "option": "option-889a7bccbabd700d5f82ab8f87e8513e",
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
          "option": "option-bf9868eaf99f8d6c9dd267d94ffaa065",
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
            "paragraph": "para-c740d8e1c5bdf0aa2ca566c2925b70f4",
            "contribution": "Synthetic contribution from j."
          },
          {
            "paragraph": "para-a05450d08a00f04cd1a7d04b4fdac30b",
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
      "unit_id": "unit-f26f505d7ce079ec2e67db73dc103f81",
      "source": "unavailable"
    },
    {
      "unit_id": "unit-a63f926568ec523016a2d3afb557a40b",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-9d9b4da36f3a15b4eea4d238cfb63325",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-e1186d1b515e5ab79e12d3e08ead3051",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-267652f1241de514c2b5f7c3182bce8b",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-e49f091e4c1d2e006f3ce700c431d5c2",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-2012b795ab4e67a101a980861f23239d",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-ab2999d793cfe6db59aa50f3ebac1565",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-2e8d3ce02d200bcc2dc96eb275fad262",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-ba3e7fbc703ca06eae5f9c69a301144f",
      "source": "reviewer_selected"
    }
  ]
}
```

### 2026-12-31 04:08:04 +0330 · review · question-dependencies

[Event 55](events/000055-20261231-040804+0330-review-question-dependencies.json)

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

### 2026-12-31 04:08:05 +0330 · review · operation-started

[Event 75](events/000075-20261231-040805+0330-review-operation-started.json)

```
{
  "module_id": "ceed66ec-7892-470e-ad01-17c838c35074",
  "operation": "review",
  "request": {
    "public": {
      "passages": [
        {
          "id": "passage-39b614e98f08b1d46aea59099f676dc1",
          "slot": "passage-a",
          "band": "B2",
          "genre": "opinion_article",
          "topic": "public services",
          "purpose": "information_and_argument",
          "title": "site-36775000",
          "paragraphs": [
            {
              "id": "para-a05450d08a00f04cd1a7d04b4fdac30b",
              "ref": "a",
              "text": "The register lists site-36775000-00, site-36775000-01, site-36775000-alternate. 4680157: During the second visit, each child received a card with a picture of the garden. 4479196: The group met without a formal chair, since nobody had offered to lead the discussion. 5311688: People agreed to keep detailed records and come back before the end of the month. 365800 314597 3903869 8813074 885797 6815724 7128584 5597613 4120915 6513455 3953454 6945810 3087678 1156746"
            },
            {
              "id": "para-821130f1c64be3eadf2b58686944fe3e",
              "ref": "b",
              "text": "The register lists site-36775000-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 9342555: At first, the application arrived in a sealed envelope that someone left by the main door. 2249045: During the second visit, each child received a card with a picture of the garden. 3971280 8069111 5543819 4874233 2897974 9806635 7654504 2087975 3236591 5847038 9915397 6899619 9349768 4700507 8389579 7829232"
            },
            {
              "id": "para-c7a9bd3b69ec10f3d00186b63482905e",
              "ref": "c",
              "text": "The register lists site-36775000-02. 4329818: Once the shelves were empty, people brought the books down to the tram stop together. 4008975: Once the shelves were empty, people brought the books down to the tram stop together. 3630820: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 1693326 9759267 3980140 4929019 9470497 7077826 3969480 3727622 672416 104714 8740230 7091307 7324240 4409792 103637 9716987"
            },
            {
              "id": "para-e5c9c6588b934c84bbd47a99b22a7254",
              "ref": "d",
              "text": "The register lists site-36775000-03. 8424744: A month earlier, these changes would have seemed impossible to everyone in the room. 1327491: Older visitors wanted a bench beside the water so they could rest during the walk. 7319517: The manager cancelled the appointment and put the newspapers back on their original shelf. 701880: Once the shelves were empty, people brought the books down to the tram stop together. 1639504 9743264"
            },
            {
              "id": "para-9ed4894f4765ff0121f75f3edc725729",
              "ref": "e",
              "text": "The register lists site-36775000-04. 9831775: Once the shelves were empty, people brought the books down to the tram stop together. 9733971: The manager cancelled the appointment and put the newspapers back on their original shelf. 6139863: Once the shelves were empty, people brought the books down to the tram stop together. 6357828 674010 214179 5497649 4033510 9436950 1790779 3694969 5976526 8001484 9727031 4406342 2159627 260926 5342848 585323 6717669"
            },
            {
              "id": "para-47c8bdf933592c4c7ea48f75ef29716e",
              "ref": "f",
              "text": "The register lists site-36775000-05. 5098059: Older visitors wanted a bench beside the water so they could rest during the walk. 2039207: One director worried that changing the entrance would make the building harder to find. 6454775: The new assistant was patient with callers and always let them explain what had happened. 7840473 292490 8966237 4343529 94823 9984795 2156910 6812257 1262801 277520 4281782 1751806 8682796 8250004 2535277 3616344 6547303"
            },
            {
              "id": "para-54af853e964e53c5f63f699ab1469b19",
              "ref": "g",
              "text": "The register lists site-36775000-06. 986543: A month earlier, these changes would have seemed impossible to everyone in the room. 9946849: The manager cancelled the appointment and put the newspapers back on their original shelf. 4873389: Several neighbours hoped to share the equipment, although the old timetable made that hard. 129121: People agreed to keep detailed records and come back before the end of the month. 7566666 4460541 9261867"
            },
            {
              "id": "para-1d9148d7485db920ef7170be96601f64",
              "ref": "h",
              "text": "The register lists site-36775000-07. 4090972: The manager cancelled the appointment and put the newspapers back on their original shelf. 2369811: The group met without a formal chair, since nobody had offered to lead the discussion. 1036235: The group met without a formal chair, since nobody had offered to lead the discussion. 9625199 4240967 7197035 4908954 2650948 4984227 612082 676660 3158333 6675784 7094366 6308070 7957738 5958489 3397148 9722798 8077938"
            },
            {
              "id": "para-e053cb0c7fc8d987945ec906456cd5a0",
              "ref": "i",
              "text": "The register lists site-36775000-08. 8964543: One director worried that changing the entrance would make the building harder to find. 3153946: People agreed to keep detailed records and come back before the end of the month. 1613803: The new assistant was patient with callers and always let them explain what had happened. 7179333 2712280 2625054 9242457 5209136 2705518 1991521 3191478 8885701 8066252 6797701 2237424 3752757 7454104 861504 1715074 4194324"
            },
            {
              "id": "para-c740d8e1c5bdf0aa2ca566c2925b70f4",
              "ref": "j",
              "text": "The register lists site-36775000-09. 6091539: Once the shelves were empty, people brought the books down to the tram stop together. 4717458: People agreed to keep detailed records and come back before the end of the month. 1211895: A month earlier, these changes would have seemed impossible to everyone in the room. 5963126 1498071 5890008 850241 3650725 2515237 9890270 7718478 2607742 9375785 8136885 4715050 4874744 1021048 5901008 6030190 1085347"
            },
            {
              "id": "para-9efdea968072eb40a0673e9a429d9cac",
              "ref": "k",
              "text": "The register lists site-36775000-10. 4902935: Before the holidays, the committee asked residents to write one observation on a postcard. 9867589: Several neighbours hoped to share the equipment, although the old timetable made that hard. 2685157: A month earlier, these changes would have seemed impossible to everyone in the room. 4722644: The new assistant was patient with callers and always let them explain what had happened. 6730152 2107371 1649703"
            }
          ],
          "groups": [
            {
              "ref": "g-a",
              "reuse": false,
              "options": [
                {
                  "ref": "a",
                  "text": "Endings option a"
                },
                {
                  "ref": "d",
                  "text": "Endings option d"
                },
                {
                  "ref": "c",
                  "text": "Endings option c"
                },
                {
                  "ref": "b",
                  "text": "Endings option b"
                }
              ],
              "instructions": "Complete the task.",
              "headers": "[redacted]"
            }
          ],
          "sentences": [
            {
              "ref": "a",
              "text": "[a1] The register lists site-36775000-00, site-36775000-01, site-36775000-alternate. [a2] 4680157: During the second visit, each child received a card with a picture of the garden. [a3] 4479196: The group met without a formal chair, since nobody had offered to lead the discussion. [a4] 5311688: People agreed to keep detailed records and come back before the end of the month. [a5] 365800 314597 3903869 8813074 885797 6815724 7128584 5597613 4120915 6513455 3953454 6945810 3087678 1156746"
            },
            {
              "ref": "b",
              "text": "[b1] The register lists site-36775000-03. [b2] It is open. [b3] The cabinet and the ledger are locked, and the noticeboard is covered. [b4] 9342555: At first, the application arrived in a sealed envelope that someone left by the main door. [b5] 2249045: During the second visit, each child received a card with a picture of the garden. [b6] 3971280 8069111 5543819 4874233 2897974 9806635 7654504 2087975 3236591 5847038 9915397 6899619 9349768 4700507 8389579 7829232"
            },
            {
              "ref": "c",
              "text": "[c1] The register lists site-36775000-02. [c2] 4329818: Once the shelves were empty, people brought the books down to the tram stop together. [c3] 4008975: Once the shelves were empty, people brought the books down to the tram stop together. [c4] 3630820: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. [c5] 1693326 9759267 3980140 4929019 9470497 7077826 3969480 3727622 672416 104714 8740230 7091307 7324240 4409792 103637 9716987"
            },
            {
              "ref": "d",
              "text": "[d1] The register lists site-36775000-03. [d2] 8424744: A month earlier, these changes would have seemed impossible to everyone in the room. [d3] 1327491: Older visitors wanted a bench beside the water so they could rest during the walk. [d4] 7319517: The manager cancelled the appointment and put the newspapers back on their original shelf. [d5] 701880: Once the shelves were empty, people brought the books down to the tram stop together. [d6] 1639504 9743264"
            },
            {
              "ref": "e",
              "text": "[e1] The register lists site-36775000-04. [e2] 9831775: Once the shelves were empty, people brought the books down to the tram stop together. [e3] 9733971: The manager cancelled the appointment and put the newspapers back on their original shelf. [e4] 6139863: Once the shelves were empty, people brought the books down to the tram stop together. [e5] 6357828 674010 214179 5497649 4033510 9436950 1790779 3694969 5976526 8001484 9727031 4406342 2159627 260926 5342848 585323 6717669"
            },
            {
              "ref": "f",
              "text": "[f1] The register lists site-36775000-05. [f2] 5098059: Older visitors wanted a bench beside the water so they could rest during the walk. [f3] 2039207: One director worried that changing the entrance would make the building harder to find. [f4] 6454775: The new assistant was patient with callers and always let them explain what had happened. [f5] 7840473 292490 8966237 4343529 94823 9984795 2156910 6812257 1262801 277520 4281782 1751806 8682796 8250004 2535277 3616344 6547303"
            },
            {
              "ref": "g",
              "text": "[g1] The register lists site-36775000-06. [g2] 986543: A month earlier, these changes would have seemed impossible to everyone in the room. [g3] 9946849: The manager cancelled the appointment and put the newspapers back on their original shelf. [g4] 4873389: Several neighbours hoped to share the equipment, although the old timetable made that hard. [g5] 129121: People agreed to keep detailed records and come back before the end of the month. [g6] 7566666 4460541 9261867"
            },
            {
              "ref": "h",
              "text": "[h1] The register lists site-36775000-07. [h2] 4090972: The manager cancelled the appointment and put the newspapers back on their original shelf. [h3] 2369811: The group met without a formal chair, since nobody had offered to lead the discussion. [h4] 1036235: The group met without a formal chair, since nobody had offered to lead the discussion. [h5] 9625199 4240967 7197035 4908954 2650948 4984227 612082 676660 3158333 6675784 7094366 6308070 7957738 5958489 3397148 9722798 8077938"
            },
            {
              "ref": "i",
              "text": "[i1] The register lists site-36775000-08. [i2] 8964543: One director worried that changing the entrance would make the building harder to find. [i3] 3153946: People agreed to keep detailed records and come back before the end of the month. [i4] 1613803: The new assistant was patient with callers and always let them explain what had happened. [i5] 7179333 2712280 2625054 9242457 5209136 2705518 1991521 3191478 8885701 8066252 6797701 2237424 3752757 7454104 861504 1715074 4194324"
            },
            {
              "ref": "j",
              "text": "[j1] The register lists site-36775000-09. [j2] 6091539: Once the shelves were empty, people brought the books down to the tram stop together. [j3] 4717458: People agreed to keep detailed records and come back before the end of the month. [j4] 1211895: A month earlier, these changes would have seemed impossible to everyone in the room. [j5] 5963126 1498071 5890008 850241 3650725 2515237 9890270 7718478 2607742 9375785 8136885 4715050 4874744 1021048 5901008 6030190 1085347"
            },
            {
              "ref": "k",
              "text": "[k1] The register lists site-36775000-10. [k2] 4902935: Before the holidays, the committee asked residents to write one observation on a postcard. [k3] 9867589: Several neighbours hoped to share the equipment, although the old timetable made that hard. [k4] 2685157: A month earlier, these changes would have seemed impossible to everyone in the room. [k5] 4722644: The new assistant was patient with callers and always let them explain what had happened. [k6] 6730152 2107371 1649703"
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
            "c1",
            "c2",
            "c3",
            "c4",
            "c5",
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
            "k1",
            "k2",
            "k3",
            "k4",
            "k5",
            "k6"
          ],
          "passage_version": "210b81972fd92564e2985f2c0284162d643c5fc46e10a7595afe063f5e3fc5e7"
        }
      ],
      "questions": [
        {
          "id": "unit-f26f505d7ce079ec2e67db73dc103f81",
          "slot": "q-a-1",
          "family": "SHORT_ANSWER",
          "prompt": "What site-36775000 detail appears at number 1? Give the full detail on attempt 1.",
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
          "id": "unit-a63f926568ec523016a2d3afb557a40b",
          "slot": "q-a-2",
          "family": "SHORT_ANSWER",
          "prompt": "What site-36775000 detail appears at number 2?",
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
          "id": "unit-9d9b4da36f3a15b4eea4d238cfb63325",
          "slot": "q-a-3",
          "family": "VOCABULARY_IN_CONTEXT",
          "prompt": "What site-36775000 detail appears at number 3?",
          "competency": "R03",
          "passage": "passage-a",
          "difficulty": "A2",
          "options": [
            {
              "ref": "c",
              "text": "Detail 3 choice c"
            },
            {
              "ref": "b",
              "text": "Detail 3 choice b"
            },
            {
              "ref": "d",
              "text": "Detail 3 choice d"
            },
            {
              "ref": "a",
              "text": "Detail 3 choice a"
            }
          ],
          "reading_scope": {
            "mode": "contextual",
            "paragraph_refs": []
          }
        },
        {
          "id": "unit-e1186d1b515e5ab79e12d3e08ead3051",
          "slot": "q-a-4",
          "family": "REFERENCE_IDENTIFICATION",
          "prompt": "In paragraph B, what does “It” refer to?",
          "competency": "R06",
          "passage": "passage-a",
          "difficulty": "A2",
          "options": [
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
            },
            {
              "ref": "c",
              "text": "the ledger"
            }
          ],
          "expression": {
            "paragraph": "b",
            "text": "It",
            "highlighted_paragraph": "The register lists site-36775000-03. <u>It</u> is open. The cabinet and the ledger are locked, and the noticeboard is covered. 9342555: At first, the application arrived in a sealed envelope that someone left by the main door. 2249045: During the second visit, each child received a card with a picture of the garden. 3971280 8069111 5543819 4874233 2897974 9806635 7654504 2087975 3236591 5847038 9915397 6899619 9349768 4700507 8389579 7829232"
          },
          "reading_scope": {
            "mode": "target_and_antecedent",
            "paragraph_refs": []
          }
        },
        {
          "id": "unit-267652f1241de514c2b5f7c3182bce8b",
          "slot": "q-a-5",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-36775000 detail appears at number 5?",
          "competency": "R01",
          "passage": "passage-a",
          "difficulty": "B1",
          "options": [
            {
              "ref": "c",
              "text": "Detail 5 choice c"
            },
            {
              "ref": "b",
              "text": "Detail 5 choice b"
            },
            {
              "ref": "d",
              "text": "Detail 5 choice d"
            },
            {
              "ref": "a",
              "text": "Detail 5 choice a"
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
          "id": "unit-e49f091e4c1d2e006f3ce700c431d5c2",
          "slot": "q-a-6",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-36775000 detail appears at number 6?",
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
          "id": "unit-2012b795ab4e67a101a980861f23239d",
          "slot": "q-a-7",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-36775000 detail appears at number 7?",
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
          "id": "unit-ab2999d793cfe6db59aa50f3ebac1565",
          "slot": "q-a-8",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-36775000 detail appears at number 8?",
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
          "id": "unit-2e8d3ce02d200bcc2dc96eb275fad262",
          "slot": "q-a-9",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-36775000 detail appears at number 9?",
          "competency": "R07",
          "passage": "passage-a",
          "difficulty": "C1",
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
          "id": "unit-ba3e7fbc703ca06eae5f9c69a301144f",
          "slot": "q-a-10",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-36775000 detail appears at number 10?",
          "competency": "R09",
          "passage": "passage-a",
          "difficulty": "C2",
          "options": [
            {
              "ref": "c",
              "text": "Detail 10 choice c"
            },
            {
              "ref": "a",
              "text": "Detail 10 choice a"
            },
            {
              "ref": "d",
              "text": "Detail 10 choice d"
            },
            {
              "ref": "b",
              "text": "Detail 10 choice b"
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

### 2026-12-31 04:08:05 +0330 · review · decoded-response

[Event 76](events/000076-20261231-040805+0330-review-decoded-response.json)

```
{
  "units": [
    {
      "question": "q-a-1",
      "family": "UNSOLVED",
      "reason": "ambiguous",
      "explanation": "Two details could satisfy the stem."
    },
    {
      "family": "SHORT_ANSWER",
      "question": "q-a-2",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "site-36775000-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-36775000-01",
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
            "text": "site-36775000-02",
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
            "text": "site-36775000-04",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "g",
            "text": "The register lists site-36775000-06",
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
            "text": "site-36775000-05",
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
            "text": "site-36775000-06",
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
            "text": "site-36775000-07",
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
            "text": "site-36775000-08",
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
            "text": "site-36775000-09",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "a",
            "text": "The register lists site-36775000-00, site-36775000-01, site-36775000-alternate",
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

### 2026-12-31 04:08:05 +0330 · review · normalized-response

[Event 77](events/000077-20261231-040805+0330-review-normalized-response.json)

```
{
  "units": [
    {
      "question": "q-a-1",
      "family": "UNSOLVED",
      "reason": "ambiguous",
      "explanation": "Two details could satisfy the stem."
    },
    {
      "family": "SHORT_ANSWER",
      "question": "q-a-2",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "site-36775000-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-36775000-01",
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
            "text": "site-36775000-02",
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
            "text": "site-36775000-04",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "g",
            "text": "The register lists site-36775000-06",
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
            "text": "site-36775000-05",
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
            "text": "site-36775000-06",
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
            "text": "site-36775000-07",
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
            "text": "site-36775000-08",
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
            "text": "site-36775000-09",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "a",
            "text": "The register lists site-36775000-00, site-36775000-01, site-36775000-alternate",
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

### 2026-12-31 04:08:05 +0330 · review · validated-response

[Event 78](events/000078-20261231-040805+0330-review-validated-response.json)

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
      "explanation": "Two details could satisfy the stem.",
      "confidence": null,
      "option_evaluations": [],
      "synthesis": null,
      "family": "UNSOLVED",
      "question": "q-a-1",
      "reason": "ambiguous"
    },
    {
      "explanation": "Synthetic fixture evidence supports this response.",
      "confidence": null,
      "option_evaluations": [],
      "synthesis": null,
      "family": "SHORT_ANSWER",
      "question": "q-a-2",
      "answer": "site-36775000-01",
      "equivalent_answers": [],
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-36775000-01",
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
            "text": "site-36775000-02",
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
            "text": "site-36775000-04",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "g",
            "text": "The register lists site-36775000-06",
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
            "text": "site-36775000-05",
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
            "text": "site-36775000-06",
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
            "text": "site-36775000-07",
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
            "text": "site-36775000-08",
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
            "text": "site-36775000-09",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "a",
            "text": "The register lists site-36775000-00, site-36775000-01, site-36775000-alternate",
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

### 2026-12-31 04:08:05 +0330 · review · canonical-review

[Event 81](events/000081-20261231-040805+0330-review-canonical-review.json)

```
{
  "contract_id": "reading-module-review",
  "contract_version": "2.6.0",
  "units": [
    {
      "unit_id": "unit-f26f505d7ce079ec2e67db73dc103f81",
      "answer": null,
      "evidence": null,
      "explanation": "Two details could satisfy the stem.",
      "confidence": null,
      "unsolved_reason": "ambiguous",
      "ambiguous": true,
      "unanswerable": false,
      "external_knowledge": false,
      "option_evaluations": [],
      "synthesis": null
    },
    {
      "unit_id": "unit-a63f926568ec523016a2d3afb557a40b",
      "answer": "site-36775000-01",
      "evidence": {
        "anchors": [
          {
            "id": "span-489e49753cdbbc82f04272ba16602b43",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-a05450d08a00f04cd1a7d04b4fdac30b",
            "start": 37,
            "end": 53,
            "text": "site-36775000-01"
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
      "unit_id": "unit-9d9b4da36f3a15b4eea4d238cfb63325",
      "answer": "option-85d8061ece3f5f9ac77cff8affa0281a",
      "evidence": {
        "anchors": [
          {
            "id": "span-e3eace938986a44e42315a3095c37c1c",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-c7a9bd3b69ec10f3d00186b63482905e",
            "start": 19,
            "end": 35,
            "text": "site-36775000-02"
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
          "option": "option-85d8061ece3f5f9ac77cff8affa0281a",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a.",
          "distractor_check": null
        },
        {
          "option": "option-4e432dfe3ff7d31c52a8920ef30a73cc",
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
          "option": "option-3b3d9f4018582293fa69a8409031fa30",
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
          "option": "option-74656e8441a2291dfe9ebdb8a5fe3b5d",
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
      "unit_id": "unit-e1186d1b515e5ab79e12d3e08ead3051",
      "answer": "option-77a49b8b335f4d228fc2c1c449ec626a",
      "evidence": {
        "anchors": [
          {
            "id": "expression-387011f3a8e63e97063cdae13daa1067",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-821130f1c64be3eadf2b58686944fe3e",
            "start": 37,
            "end": 39,
            "text": "It"
          },
          {
            "id": "option-77a49b8b335f4d228fc2c1c449ec626a",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-821130f1c64be3eadf2b58686944fe3e",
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
          "option": "option-77a49b8b335f4d228fc2c1c449ec626a",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a.",
          "distractor_check": null
        },
        {
          "option": "option-7259de72f81e8f5d1098bac58d7c1acd",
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
          "option": "option-f3afab91e4947d6f1193c71998c5671c",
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
          "option": "option-dbed22517eddfb9b9928afa14044f0ad",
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
      "unit_id": "unit-267652f1241de514c2b5f7c3182bce8b",
      "answer": "option-cbfa20885cddb7ca503ef6298833a320",
      "evidence": {
        "anchors": [
          {
            "id": "span-53083a15ac489769cf65a87d6bcdd31e",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-9ed4894f4765ff0121f75f3edc725729",
            "start": 19,
            "end": 35,
            "text": "site-36775000-04"
          },
          {
            "id": "span-7e0fd9508e019a0f4fc875307a3a46de",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-54af853e964e53c5f63f699ab1469b19",
            "start": 0,
            "end": 35,
            "text": "The register lists site-36775000-06"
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
          "option": "option-cbfa20885cddb7ca503ef6298833a320",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a.",
          "distractor_check": null
        },
        {
          "option": "option-ad6032c876b27b995ef9f24cebe1936e",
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
          "option": "option-6d9059c3f5497d36e109704674ca474f",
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
          "option": "option-b0b3e3469f4284306fc51f41c472e808",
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
      "unit_id": "unit-e49f091e4c1d2e006f3ce700c431d5c2",
      "answer": "option-f662d4112497420ffc635dd168777083",
      "evidence": {
        "anchors": [
          {
            "id": "span-8d6a76f6aace96c264bf5dcadfb54447",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-47c8bdf933592c4c7ea48f75ef29716e",
            "start": 19,
            "end": 35,
            "text": "site-36775000-05"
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
          "option": "option-a697cf82a25a451ac541e57d881dd242",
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
          "option": "option-f662d4112497420ffc635dd168777083",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b.",
          "distractor_check": null
        },
        {
          "option": "option-f43dfaedc10c54240bed1a2732be671f",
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
          "option": "option-c22c254c13b66d36ec15ad2830222af0",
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
      "unit_id": "unit-2012b795ab4e67a101a980861f23239d",
      "answer": "option-f43dfaedc10c54240bed1a2732be671f",
      "evidence": {
        "anchors": [
          {
            "id": "span-a778d0bdf7e930f54d558fa8732e6684",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-54af853e964e53c5f63f699ab1469b19",
            "start": 19,
            "end": 35,
            "text": "site-36775000-06"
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
          "option": "option-a697cf82a25a451ac541e57d881dd242",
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
          "option": "option-f662d4112497420ffc635dd168777083",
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
          "option": "option-f43dfaedc10c54240bed1a2732be671f",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c.",
          "distractor_check": null
        },
        {
          "option": "option-c22c254c13b66d36ec15ad2830222af0",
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
      "unit_id": "unit-ab2999d793cfe6db59aa50f3ebac1565",
      "answer": "option-c22c254c13b66d36ec15ad2830222af0",
      "evidence": {
        "anchors": [
          {
            "id": "span-a975c9c5012c525274020bd0ff43389f",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-1d9148d7485db920ef7170be96601f64",
            "start": 19,
            "end": 35,
            "text": "site-36775000-07"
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
          "option": "option-a697cf82a25a451ac541e57d881dd242",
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
          "option": "option-f662d4112497420ffc635dd168777083",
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
          "option": "option-f43dfaedc10c54240bed1a2732be671f",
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
          "option": "option-c22c254c13b66d36ec15ad2830222af0",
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
      "unit_id": "unit-2e8d3ce02d200bcc2dc96eb275fad262",
      "answer": "option-2ac4da638dbe1b68d791ecd2ac25aedd",
      "evidence": {
        "anchors": [
          {
            "id": "span-ba83fa5b97b53f7289de084a1f955fc3",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-e053cb0c7fc8d987945ec906456cd5a0",
            "start": 19,
            "end": 35,
            "text": "site-36775000-08"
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
          "option": "option-2ac4da638dbe1b68d791ecd2ac25aedd",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a.",
          "distractor_check": null
        },
        {
          "option": "option-475d7ea2f0ec75de76a3f5194f0345fa",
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
          "option": "option-4e47bb16fa0c8b91a57c7f0a88cfb5be",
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
          "option": "option-f4746215a141272a667ce78d1fd65b0e",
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
      "unit_id": "unit-ba3e7fbc703ca06eae5f9c69a301144f",
      "answer": "option-a8543fa4f8223f18e48ac57cf6b60a50",
      "evidence": {
        "anchors": [
          {
            "id": "span-375138782307c76455a5b4b8f623a6d1",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-c740d8e1c5bdf0aa2ca566c2925b70f4",
            "start": 19,
            "end": 35,
            "text": "site-36775000-09"
          },
          {
            "id": "span-a22b60050085cd2926e83dc9d6c05aea",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-a05450d08a00f04cd1a7d04b4fdac30b",
            "start": 0,
            "end": 78,
            "text": "The register lists site-36775000-00, site-36775000-01, site-36775000-alternate"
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
          "option": "option-a8543fa4f8223f18e48ac57cf6b60a50",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a.",
          "distractor_check": null
        },
        {
          "option": "option-e73d6a6c74e0220aaeec54ea568e3ed8",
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
          "option": "option-889a7bccbabd700d5f82ab8f87e8513e",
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
          "option": "option-bf9868eaf99f8d6c9dd267d94ffaa065",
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
            "paragraph": "para-c740d8e1c5bdf0aa2ca566c2925b70f4",
            "contribution": "Synthetic contribution from j."
          },
          {
            "paragraph": "para-a05450d08a00f04cd1a7d04b4fdac30b",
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
      "unit_id": "unit-f26f505d7ce079ec2e67db73dc103f81",
      "source": "unavailable"
    },
    {
      "unit_id": "unit-a63f926568ec523016a2d3afb557a40b",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-9d9b4da36f3a15b4eea4d238cfb63325",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-e1186d1b515e5ab79e12d3e08ead3051",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-267652f1241de514c2b5f7c3182bce8b",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-e49f091e4c1d2e006f3ce700c431d5c2",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-2012b795ab4e67a101a980861f23239d",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-ab2999d793cfe6db59aa50f3ebac1565",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-2e8d3ce02d200bcc2dc96eb275fad262",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-ba3e7fbc703ca06eae5f9c69a301144f",
      "source": "reviewer_selected"
    }
  ]
}
```

### 2026-12-31 04:08:05 +0330 · review · question-dependencies

[Event 82](events/000082-20261231-040805+0330-review-question-dependencies.json)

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

### 2026-12-31 04:08:06 +0330 · review · operation-started

[Event 104](events/000104-20261231-040806+0330-review-operation-started.json)

```
{
  "module_id": "86d08005-3f50-4969-bf01-a4aff100cf0d",
  "operation": "review",
  "request": {
    "public": {
      "passages": [
        {
          "id": "passage-39b614e98f08b1d46aea59099f676dc1",
          "slot": "passage-a",
          "band": "B2",
          "genre": "opinion_article",
          "topic": "public services",
          "purpose": "information_and_argument",
          "title": "site-36775000",
          "paragraphs": [
            {
              "id": "para-a05450d08a00f04cd1a7d04b4fdac30b",
              "ref": "a",
              "text": "The register lists site-36775000-00, site-36775000-01, site-36775000-alternate. 4680157: During the second visit, each child received a card with a picture of the garden. 4479196: The group met without a formal chair, since nobody had offered to lead the discussion. 5311688: People agreed to keep detailed records and come back before the end of the month. 365800 314597 3903869 8813074 885797 6815724 7128584 5597613 4120915 6513455 3953454 6945810 3087678 1156746"
            },
            {
              "id": "para-821130f1c64be3eadf2b58686944fe3e",
              "ref": "b",
              "text": "The register lists site-36775000-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 9342555: At first, the application arrived in a sealed envelope that someone left by the main door. 2249045: During the second visit, each child received a card with a picture of the garden. 3971280 8069111 5543819 4874233 2897974 9806635 7654504 2087975 3236591 5847038 9915397 6899619 9349768 4700507 8389579 7829232"
            },
            {
              "id": "para-c7a9bd3b69ec10f3d00186b63482905e",
              "ref": "c",
              "text": "The register lists site-36775000-02. 4329818: Once the shelves were empty, people brought the books down to the tram stop together. 4008975: Once the shelves were empty, people brought the books down to the tram stop together. 3630820: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 1693326 9759267 3980140 4929019 9470497 7077826 3969480 3727622 672416 104714 8740230 7091307 7324240 4409792 103637 9716987"
            },
            {
              "id": "para-e5c9c6588b934c84bbd47a99b22a7254",
              "ref": "d",
              "text": "The register lists site-36775000-03. 8424744: A month earlier, these changes would have seemed impossible to everyone in the room. 1327491: Older visitors wanted a bench beside the water so they could rest during the walk. 7319517: The manager cancelled the appointment and put the newspapers back on their original shelf. 701880: Once the shelves were empty, people brought the books down to the tram stop together. 1639504 9743264"
            },
            {
              "id": "para-9ed4894f4765ff0121f75f3edc725729",
              "ref": "e",
              "text": "The register lists site-36775000-04. 9831775: Once the shelves were empty, people brought the books down to the tram stop together. 9733971: The manager cancelled the appointment and put the newspapers back on their original shelf. 6139863: Once the shelves were empty, people brought the books down to the tram stop together. 6357828 674010 214179 5497649 4033510 9436950 1790779 3694969 5976526 8001484 9727031 4406342 2159627 260926 5342848 585323 6717669"
            },
            {
              "id": "para-47c8bdf933592c4c7ea48f75ef29716e",
              "ref": "f",
              "text": "The register lists site-36775000-05. 5098059: Older visitors wanted a bench beside the water so they could rest during the walk. 2039207: One director worried that changing the entrance would make the building harder to find. 6454775: The new assistant was patient with callers and always let them explain what had happened. 7840473 292490 8966237 4343529 94823 9984795 2156910 6812257 1262801 277520 4281782 1751806 8682796 8250004 2535277 3616344 6547303"
            },
            {
              "id": "para-54af853e964e53c5f63f699ab1469b19",
              "ref": "g",
              "text": "The register lists site-36775000-06. 986543: A month earlier, these changes would have seemed impossible to everyone in the room. 9946849: The manager cancelled the appointment and put the newspapers back on their original shelf. 4873389: Several neighbours hoped to share the equipment, although the old timetable made that hard. 129121: People agreed to keep detailed records and come back before the end of the month. 7566666 4460541 9261867"
            },
            {
              "id": "para-1d9148d7485db920ef7170be96601f64",
              "ref": "h",
              "text": "The register lists site-36775000-07. 4090972: The manager cancelled the appointment and put the newspapers back on their original shelf. 2369811: The group met without a formal chair, since nobody had offered to lead the discussion. 1036235: The group met without a formal chair, since nobody had offered to lead the discussion. 9625199 4240967 7197035 4908954 2650948 4984227 612082 676660 3158333 6675784 7094366 6308070 7957738 5958489 3397148 9722798 8077938"
            },
            {
              "id": "para-e053cb0c7fc8d987945ec906456cd5a0",
              "ref": "i",
              "text": "The register lists site-36775000-08. 8964543: One director worried that changing the entrance would make the building harder to find. 3153946: People agreed to keep detailed records and come back before the end of the month. 1613803: The new assistant was patient with callers and always let them explain what had happened. 7179333 2712280 2625054 9242457 5209136 2705518 1991521 3191478 8885701 8066252 6797701 2237424 3752757 7454104 861504 1715074 4194324"
            },
            {
              "id": "para-c740d8e1c5bdf0aa2ca566c2925b70f4",
              "ref": "j",
              "text": "The register lists site-36775000-09. 6091539: Once the shelves were empty, people brought the books down to the tram stop together. 4717458: People agreed to keep detailed records and come back before the end of the month. 1211895: A month earlier, these changes would have seemed impossible to everyone in the room. 5963126 1498071 5890008 850241 3650725 2515237 9890270 7718478 2607742 9375785 8136885 4715050 4874744 1021048 5901008 6030190 1085347"
            },
            {
              "id": "para-9efdea968072eb40a0673e9a429d9cac",
              "ref": "k",
              "text": "The register lists site-36775000-10. 4902935: Before the holidays, the committee asked residents to write one observation on a postcard. 9867589: Several neighbours hoped to share the equipment, although the old timetable made that hard. 2685157: A month earlier, these changes would have seemed impossible to everyone in the room. 4722644: The new assistant was patient with callers and always let them explain what had happened. 6730152 2107371 1649703"
            }
          ],
          "groups": [
            {
              "ref": "g-a",
              "reuse": false,
              "options": [
                {
                  "ref": "a",
                  "text": "Endings option a"
                },
                {
                  "ref": "d",
                  "text": "Endings option d"
                },
                {
                  "ref": "c",
                  "text": "Endings option c"
                },
                {
                  "ref": "b",
                  "text": "Endings option b"
                }
              ],
              "instructions": "Complete the task.",
              "headers": "[redacted]"
            }
          ],
          "sentences": [
            {
              "ref": "a",
              "text": "[a1] The register lists site-36775000-00, site-36775000-01, site-36775000-alternate. [a2] 4680157: During the second visit, each child received a card with a picture of the garden. [a3] 4479196: The group met without a formal chair, since nobody had offered to lead the discussion. [a4] 5311688: People agreed to keep detailed records and come back before the end of the month. [a5] 365800 314597 3903869 8813074 885797 6815724 7128584 5597613 4120915 6513455 3953454 6945810 3087678 1156746"
            },
            {
              "ref": "b",
              "text": "[b1] The register lists site-36775000-03. [b2] It is open. [b3] The cabinet and the ledger are locked, and the noticeboard is covered. [b4] 9342555: At first, the application arrived in a sealed envelope that someone left by the main door. [b5] 2249045: During the second visit, each child received a card with a picture of the garden. [b6] 3971280 8069111 5543819 4874233 2897974 9806635 7654504 2087975 3236591 5847038 9915397 6899619 9349768 4700507 8389579 7829232"
            },
            {
              "ref": "c",
              "text": "[c1] The register lists site-36775000-02. [c2] 4329818: Once the shelves were empty, people brought the books down to the tram stop together. [c3] 4008975: Once the shelves were empty, people brought the books down to the tram stop together. [c4] 3630820: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. [c5] 1693326 9759267 3980140 4929019 9470497 7077826 3969480 3727622 672416 104714 8740230 7091307 7324240 4409792 103637 9716987"
            },
            {
              "ref": "d",
              "text": "[d1] The register lists site-36775000-03. [d2] 8424744: A month earlier, these changes would have seemed impossible to everyone in the room. [d3] 1327491: Older visitors wanted a bench beside the water so they could rest during the walk. [d4] 7319517: The manager cancelled the appointment and put the newspapers back on their original shelf. [d5] 701880: Once the shelves were empty, people brought the books down to the tram stop together. [d6] 1639504 9743264"
            },
            {
              "ref": "e",
              "text": "[e1] The register lists site-36775000-04. [e2] 9831775: Once the shelves were empty, people brought the books down to the tram stop together. [e3] 9733971: The manager cancelled the appointment and put the newspapers back on their original shelf. [e4] 6139863: Once the shelves were empty, people brought the books down to the tram stop together. [e5] 6357828 674010 214179 5497649 4033510 9436950 1790779 3694969 5976526 8001484 9727031 4406342 2159627 260926 5342848 585323 6717669"
            },
            {
              "ref": "f",
              "text": "[f1] The register lists site-36775000-05. [f2] 5098059: Older visitors wanted a bench beside the water so they could rest during the walk. [f3] 2039207: One director worried that changing the entrance would make the building harder to find. [f4] 6454775: The new assistant was patient with callers and always let them explain what had happened. [f5] 7840473 292490 8966237 4343529 94823 9984795 2156910 6812257 1262801 277520 4281782 1751806 8682796 8250004 2535277 3616344 6547303"
            },
            {
              "ref": "g",
              "text": "[g1] The register lists site-36775000-06. [g2] 986543: A month earlier, these changes would have seemed impossible to everyone in the room. [g3] 9946849: The manager cancelled the appointment and put the newspapers back on their original shelf. [g4] 4873389: Several neighbours hoped to share the equipment, although the old timetable made that hard. [g5] 129121: People agreed to keep detailed records and come back before the end of the month. [g6] 7566666 4460541 9261867"
            },
            {
              "ref": "h",
              "text": "[h1] The register lists site-36775000-07. [h2] 4090972: The manager cancelled the appointment and put the newspapers back on their original shelf. [h3] 2369811: The group met without a formal chair, since nobody had offered to lead the discussion. [h4] 1036235: The group met without a formal chair, since nobody had offered to lead the discussion. [h5] 9625199 4240967 7197035 4908954 2650948 4984227 612082 676660 3158333 6675784 7094366 6308070 7957738 5958489 3397148 9722798 8077938"
            },
            {
              "ref": "i",
              "text": "[i1] The register lists site-36775000-08. [i2] 8964543: One director worried that changing the entrance would make the building harder to find. [i3] 3153946: People agreed to keep detailed records and come back before the end of the month. [i4] 1613803: The new assistant was patient with callers and always let them explain what had happened. [i5] 7179333 2712280 2625054 9242457 5209136 2705518 1991521 3191478 8885701 8066252 6797701 2237424 3752757 7454104 861504 1715074 4194324"
            },
            {
              "ref": "j",
              "text": "[j1] The register lists site-36775000-09. [j2] 6091539: Once the shelves were empty, people brought the books down to the tram stop together. [j3] 4717458: People agreed to keep detailed records and come back before the end of the month. [j4] 1211895: A month earlier, these changes would have seemed impossible to everyone in the room. [j5] 5963126 1498071 5890008 850241 3650725 2515237 9890270 7718478 2607742 9375785 8136885 4715050 4874744 1021048 5901008 6030190 1085347"
            },
            {
              "ref": "k",
              "text": "[k1] The register lists site-36775000-10. [k2] 4902935: Before the holidays, the committee asked residents to write one observation on a postcard. [k3] 9867589: Several neighbours hoped to share the equipment, although the old timetable made that hard. [k4] 2685157: A month earlier, these changes would have seemed impossible to everyone in the room. [k5] 4722644: The new assistant was patient with callers and always let them explain what had happened. [k6] 6730152 2107371 1649703"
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
            "c1",
            "c2",
            "c3",
            "c4",
            "c5",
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
            "k1",
            "k2",
            "k3",
            "k4",
            "k5",
            "k6"
          ],
          "passage_version": "210b81972fd92564e2985f2c0284162d643c5fc46e10a7595afe063f5e3fc5e7"
        }
      ],
      "questions": [
        {
          "id": "unit-f26f505d7ce079ec2e67db73dc103f81",
          "slot": "q-a-1",
          "family": "SHORT_ANSWER",
          "prompt": "Which auxiliary record is listed? Give the full detail on attempt 2.",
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
          "id": "unit-a63f926568ec523016a2d3afb557a40b",
          "slot": "q-a-2",
          "family": "SHORT_ANSWER",
          "prompt": "What site-36775000 detail appears at number 2?",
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
          "id": "unit-9d9b4da36f3a15b4eea4d238cfb63325",
          "slot": "q-a-3",
          "family": "VOCABULARY_IN_CONTEXT",
          "prompt": "What site-36775000 detail appears at number 3?",
          "competency": "R03",
          "passage": "passage-a",
          "difficulty": "A2",
          "options": [
            {
              "ref": "c",
              "text": "Detail 3 choice c"
            },
            {
              "ref": "b",
              "text": "Detail 3 choice b"
            },
            {
              "ref": "d",
              "text": "Detail 3 choice d"
            },
            {
              "ref": "a",
              "text": "Detail 3 choice a"
            }
          ],
          "reading_scope": {
            "mode": "contextual",
            "paragraph_refs": []
          }
        },
        {
          "id": "unit-e1186d1b515e5ab79e12d3e08ead3051",
          "slot": "q-a-4",
          "family": "REFERENCE_IDENTIFICATION",
          "prompt": "In paragraph B, what does “It” refer to?",
          "competency": "R06",
          "passage": "passage-a",
          "difficulty": "A2",
          "options": [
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
            },
            {
              "ref": "c",
              "text": "the ledger"
            }
          ],
          "expression": {
            "paragraph": "b",
            "text": "It",
            "highlighted_paragraph": "The register lists site-36775000-03. <u>It</u> is open. The cabinet and the ledger are locked, and the noticeboard is covered. 9342555: At first, the application arrived in a sealed envelope that someone left by the main door. 2249045: During the second visit, each child received a card with a picture of the garden. 3971280 8069111 5543819 4874233 2897974 9806635 7654504 2087975 3236591 5847038 9915397 6899619 9349768 4700507 8389579 7829232"
          },
          "reading_scope": {
            "mode": "target_and_antecedent",
            "paragraph_refs": []
          }
        },
        {
          "id": "unit-267652f1241de514c2b5f7c3182bce8b",
          "slot": "q-a-5",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-36775000 detail appears at number 5?",
          "competency": "R01",
          "passage": "passage-a",
          "difficulty": "B1",
          "options": [
            {
              "ref": "c",
              "text": "Detail 5 choice c"
            },
            {
              "ref": "b",
              "text": "Detail 5 choice b"
            },
            {
              "ref": "d",
              "text": "Detail 5 choice d"
            },
            {
              "ref": "a",
              "text": "Detail 5 choice a"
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
          "id": "unit-e49f091e4c1d2e006f3ce700c431d5c2",
          "slot": "q-a-6",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-36775000 detail appears at number 6?",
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
          "id": "unit-2012b795ab4e67a101a980861f23239d",
          "slot": "q-a-7",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-36775000 detail appears at number 7?",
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
          "id": "unit-ab2999d793cfe6db59aa50f3ebac1565",
          "slot": "q-a-8",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-36775000 detail appears at number 8?",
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
          "id": "unit-2e8d3ce02d200bcc2dc96eb275fad262",
          "slot": "q-a-9",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-36775000 detail appears at number 9?",
          "competency": "R07",
          "passage": "passage-a",
          "difficulty": "C1",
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
          "id": "unit-ba3e7fbc703ca06eae5f9c69a301144f",
          "slot": "q-a-10",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-36775000 detail appears at number 10?",
          "competency": "R09",
          "passage": "passage-a",
          "difficulty": "C2",
          "options": [
            {
              "ref": "c",
              "text": "Detail 10 choice c"
            },
            {
              "ref": "a",
              "text": "Detail 10 choice a"
            },
            {
              "ref": "d",
              "text": "Detail 10 choice d"
            },
            {
              "ref": "b",
              "text": "Detail 10 choice b"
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

### 2026-12-31 04:08:06 +0330 · review · decoded-response

[Event 105](events/000105-20261231-040806+0330-review-decoded-response.json)

```
{
  "units": [
    {
      "family": "SHORT_ANSWER",
      "question": "q-a-1",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "site-36775000-alternate",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-36775000-alternate",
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
      "answer": "site-36775000-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-36775000-01",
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
            "text": "site-36775000-02",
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
            "text": "site-36775000-04",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "g",
            "text": "The register lists site-36775000-06",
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
            "text": "site-36775000-05",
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
            "text": "site-36775000-06",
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
            "text": "site-36775000-07",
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
            "text": "site-36775000-08",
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
            "text": "site-36775000-09",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "a",
            "text": "The register lists site-36775000-00, site-36775000-01, site-36775000-alternate",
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

### 2026-12-31 04:08:07 +0330 · review · normalized-response

[Event 106](events/000106-20261231-040807+0330-review-normalized-response.json)

```
{
  "units": [
    {
      "family": "SHORT_ANSWER",
      "question": "q-a-1",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "site-36775000-alternate",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-36775000-alternate",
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
      "answer": "site-36775000-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-36775000-01",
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
            "text": "site-36775000-02",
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
            "text": "site-36775000-04",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "g",
            "text": "The register lists site-36775000-06",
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
            "text": "site-36775000-05",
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
            "text": "site-36775000-06",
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
            "text": "site-36775000-07",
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
            "text": "site-36775000-08",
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
            "text": "site-36775000-09",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "a",
            "text": "The register lists site-36775000-00, site-36775000-01, site-36775000-alternate",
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

### 2026-12-31 04:08:07 +0330 · review · validated-response

[Event 107](events/000107-20261231-040807+0330-review-validated-response.json)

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
      "answer": "site-36775000-alternate",
      "equivalent_answers": [],
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-36775000-alternate",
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
      "answer": "site-36775000-01",
      "equivalent_answers": [],
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-36775000-01",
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
            "text": "site-36775000-02",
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
            "text": "site-36775000-04",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "g",
            "text": "The register lists site-36775000-06",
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
            "text": "site-36775000-05",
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
            "text": "site-36775000-06",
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
            "text": "site-36775000-07",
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
            "text": "site-36775000-08",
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
            "text": "site-36775000-09",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "a",
            "text": "The register lists site-36775000-00, site-36775000-01, site-36775000-alternate",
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

### 2026-12-31 04:08:07 +0330 · review · canonical-review

[Event 110](events/000110-20261231-040807+0330-review-canonical-review.json)

```
{
  "contract_id": "reading-module-review",
  "contract_version": "2.6.0",
  "units": [
    {
      "unit_id": "unit-f26f505d7ce079ec2e67db73dc103f81",
      "answer": "site-36775000-alternate",
      "evidence": {
        "anchors": [
          {
            "id": "span-be37b70c88e30eff9f9ef86722fe0e07",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-a05450d08a00f04cd1a7d04b4fdac30b",
            "start": 55,
            "end": 78,
            "text": "site-36775000-alternate"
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
      "unit_id": "unit-a63f926568ec523016a2d3afb557a40b",
      "answer": "site-36775000-01",
      "evidence": {
        "anchors": [
          {
            "id": "span-e67eb64e970fbbfdeb7993442a56c1d7",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-a05450d08a00f04cd1a7d04b4fdac30b",
            "start": 37,
            "end": 53,
            "text": "site-36775000-01"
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
      "unit_id": "unit-9d9b4da36f3a15b4eea4d238cfb63325",
      "answer": "option-85d8061ece3f5f9ac77cff8affa0281a",
      "evidence": {
        "anchors": [
          {
            "id": "span-c1027999b76a91aacf081310fb4c3b1a",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-c7a9bd3b69ec10f3d00186b63482905e",
            "start": 19,
            "end": 35,
            "text": "site-36775000-02"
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
          "option": "option-85d8061ece3f5f9ac77cff8affa0281a",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a.",
          "distractor_check": null
        },
        {
          "option": "option-4e432dfe3ff7d31c52a8920ef30a73cc",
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
          "option": "option-3b3d9f4018582293fa69a8409031fa30",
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
          "option": "option-74656e8441a2291dfe9ebdb8a5fe3b5d",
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
      "unit_id": "unit-e1186d1b515e5ab79e12d3e08ead3051",
      "answer": "option-77a49b8b335f4d228fc2c1c449ec626a",
      "evidence": {
        "anchors": [
          {
            "id": "expression-387011f3a8e63e97063cdae13daa1067",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-821130f1c64be3eadf2b58686944fe3e",
            "start": 37,
            "end": 39,
            "text": "It"
          },
          {
            "id": "option-77a49b8b335f4d228fc2c1c449ec626a",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-821130f1c64be3eadf2b58686944fe3e",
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
          "option": "option-77a49b8b335f4d228fc2c1c449ec626a",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a.",
          "distractor_check": null
        },
        {
          "option": "option-7259de72f81e8f5d1098bac58d7c1acd",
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
          "option": "option-f3afab91e4947d6f1193c71998c5671c",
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
          "option": "option-dbed22517eddfb9b9928afa14044f0ad",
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
      "unit_id": "unit-267652f1241de514c2b5f7c3182bce8b",
      "answer": "option-cbfa20885cddb7ca503ef6298833a320",
      "evidence": {
        "anchors": [
          {
            "id": "span-d6e5498e9b8fc67fe6c7198043b11778",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-9ed4894f4765ff0121f75f3edc725729",
            "start": 19,
            "end": 35,
            "text": "site-36775000-04"
          },
          {
            "id": "span-e7fe0c737f1f5459219b7fd036ad912f",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-54af853e964e53c5f63f699ab1469b19",
            "start": 0,
            "end": 35,
            "text": "The register lists site-36775000-06"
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
          "option": "option-cbfa20885cddb7ca503ef6298833a320",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a.",
          "distractor_check": null
        },
        {
          "option": "option-ad6032c876b27b995ef9f24cebe1936e",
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
          "option": "option-6d9059c3f5497d36e109704674ca474f",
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
          "option": "option-b0b3e3469f4284306fc51f41c472e808",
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
      "unit_id": "unit-e49f091e4c1d2e006f3ce700c431d5c2",
      "answer": "option-f662d4112497420ffc635dd168777083",
      "evidence": {
        "anchors": [
          {
            "id": "span-01ad356a69aff6526838c5b69358b3c8",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-47c8bdf933592c4c7ea48f75ef29716e",
            "start": 19,
            "end": 35,
            "text": "site-36775000-05"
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
          "option": "option-a697cf82a25a451ac541e57d881dd242",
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
          "option": "option-f662d4112497420ffc635dd168777083",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b.",
          "distractor_check": null
        },
        {
          "option": "option-f43dfaedc10c54240bed1a2732be671f",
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
          "option": "option-c22c254c13b66d36ec15ad2830222af0",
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
      "unit_id": "unit-2012b795ab4e67a101a980861f23239d",
      "answer": "option-f43dfaedc10c54240bed1a2732be671f",
      "evidence": {
        "anchors": [
          {
            "id": "span-380b2cc219e711487f0d1149d9ebabd5",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-54af853e964e53c5f63f699ab1469b19",
            "start": 19,
            "end": 35,
            "text": "site-36775000-06"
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
          "option": "option-a697cf82a25a451ac541e57d881dd242",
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
          "option": "option-f662d4112497420ffc635dd168777083",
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
          "option": "option-f43dfaedc10c54240bed1a2732be671f",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c.",
          "distractor_check": null
        },
        {
          "option": "option-c22c254c13b66d36ec15ad2830222af0",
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
      "unit_id": "unit-ab2999d793cfe6db59aa50f3ebac1565",
      "answer": "option-c22c254c13b66d36ec15ad2830222af0",
      "evidence": {
        "anchors": [
          {
            "id": "span-6f257730ab20804f3202769cc6df8e8e",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-1d9148d7485db920ef7170be96601f64",
            "start": 19,
            "end": 35,
            "text": "site-36775000-07"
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
          "option": "option-a697cf82a25a451ac541e57d881dd242",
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
          "option": "option-f662d4112497420ffc635dd168777083",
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
          "option": "option-f43dfaedc10c54240bed1a2732be671f",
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
          "option": "option-c22c254c13b66d36ec15ad2830222af0",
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
      "unit_id": "unit-2e8d3ce02d200bcc2dc96eb275fad262",
      "answer": "option-2ac4da638dbe1b68d791ecd2ac25aedd",
      "evidence": {
        "anchors": [
          {
            "id": "span-4fa85be7b0ab94135eea3e2b0935bb32",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-e053cb0c7fc8d987945ec906456cd5a0",
            "start": 19,
            "end": 35,
            "text": "site-36775000-08"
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
          "option": "option-2ac4da638dbe1b68d791ecd2ac25aedd",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a.",
          "distractor_check": null
        },
        {
          "option": "option-475d7ea2f0ec75de76a3f5194f0345fa",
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
          "option": "option-4e47bb16fa0c8b91a57c7f0a88cfb5be",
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
          "option": "option-f4746215a141272a667ce78d1fd65b0e",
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
      "unit_id": "unit-ba3e7fbc703ca06eae5f9c69a301144f",
      "answer": "option-a8543fa4f8223f18e48ac57cf6b60a50",
      "evidence": {
        "anchors": [
          {
            "id": "span-1dd4149185bf5f60952d78b74db148c7",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-c740d8e1c5bdf0aa2ca566c2925b70f4",
            "start": 19,
            "end": 35,
            "text": "site-36775000-09"
          },
          {
            "id": "span-b911e3f9a9cf1b187c1d9047c3259403",
            "passage_id": "passage-39b614e98f08b1d46aea59099f676dc1",
            "paragraph_id": "para-a05450d08a00f04cd1a7d04b4fdac30b",
            "start": 0,
            "end": 78,
            "text": "The register lists site-36775000-00, site-36775000-01, site-36775000-alternate"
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
          "option": "option-a8543fa4f8223f18e48ac57cf6b60a50",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a.",
          "distractor_check": null
        },
        {
          "option": "option-e73d6a6c74e0220aaeec54ea568e3ed8",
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
          "option": "option-889a7bccbabd700d5f82ab8f87e8513e",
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
          "option": "option-bf9868eaf99f8d6c9dd267d94ffaa065",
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
            "paragraph": "para-c740d8e1c5bdf0aa2ca566c2925b70f4",
            "contribution": "Synthetic contribution from j."
          },
          {
            "paragraph": "para-a05450d08a00f04cd1a7d04b4fdac30b",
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
      "unit_id": "unit-f26f505d7ce079ec2e67db73dc103f81",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-a63f926568ec523016a2d3afb557a40b",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-9d9b4da36f3a15b4eea4d238cfb63325",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-e1186d1b515e5ab79e12d3e08ead3051",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-267652f1241de514c2b5f7c3182bce8b",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-e49f091e4c1d2e006f3ce700c431d5c2",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-2012b795ab4e67a101a980861f23239d",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-ab2999d793cfe6db59aa50f3ebac1565",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-2e8d3ce02d200bcc2dc96eb275fad262",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-ba3e7fbc703ca06eae5f9c69a301144f",
      "source": "reviewer_selected"
    }
  ]
}
```

### 2026-12-31 04:08:07 +0330 · review · question-dependencies

[Event 111](events/000111-20261231-040807+0330-review-question-dependencies.json)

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

### 2026-12-31 04:08:04 +0330 · review · validation-rejected

[Event 56](events/000056-20261231-040804+0330-review-validation-rejected.json)

```
{
  "defects": [
    {
      "stage": "review",
      "code": "review_ambiguous",
      "entity": "q-a-1",
      "path": [
        "questions",
        "q-a-1",
        "prompt"
      ],
      "observed": "Two details could satisfy the stem.",
      "category": "educational",
      "severity": "blocking",
      "expected": "Revise the item so only one answer is defensible.",
      "original": null,
      "actual": "Two details could satisfy the stem.",
      "rejection_code": "review_ambiguous",
      "competency": null,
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
        "c1",
        "c2",
        "c3",
        "c4",
        "c5",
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
        "k1",
        "k2",
        "k3",
        "k4",
        "k5",
        "k6"
      ],
      "passage_context": {
        "passage": "passage-a",
        "question_prompt": "What site-36775000 detail appears at number 1?",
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

### 2026-12-31 04:08:05 +0330 · review · validation-rejected

[Event 84](events/000084-20261231-040805+0330-review-validation-rejected.json)

```
{
  "defects": [
    {
      "stage": "review",
      "code": "review_ambiguous",
      "entity": "q-a-1",
      "path": [
        "questions",
        "q-a-1",
        "prompt"
      ],
      "observed": "Two details could satisfy the stem.",
      "category": "educational",
      "severity": "blocking",
      "expected": "Revise the item so only one answer is defensible.",
      "original": null,
      "actual": "Two details could satisfy the stem.",
      "rejection_code": "review_ambiguous",
      "competency": null,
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
        "c1",
        "c2",
        "c3",
        "c4",
        "c5",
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
        "k1",
        "k2",
        "k3",
        "k4",
        "k5",
        "k6"
      ],
      "passage_context": {
        "passage": "passage-a",
        "question_prompt": "What site-36775000 detail appears at number 1? Give the full detail on attempt 1.",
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

### 2026-12-31 04:08:04 +0330 · refine · before-refinement

[Event 60](events/000060-20261231-040804+0330-refine-before-refinement.json)

```
{
  "draft": {
    "passages": [
      {
        "slot": "passage-a",
        "title": "site-36775000",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-36775000-00, site-36775000-01, site-36775000-alternate. 4680157: During the second visit, each child received a card with a picture of the garden. 4479196: The group met without a formal chair, since nobody had offered to lead the discussion. 5311688: People agreed to keep detailed records and come back before the end of the month. 365800 314597 3903869 8813074 885797 6815724 7128584 5597613 4120915 6513455 3953454 6945810 3087678 1156746"
          },
          {
            "ref": "b",
            "text": "The register lists site-36775000-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 9342555: At first, the application arrived in a sealed envelope that someone left by the main door. 2249045: During the second visit, each child received a card with a picture of the garden. 3971280 8069111 5543819 4874233 2897974 9806635 7654504 2087975 3236591 5847038 9915397 6899619 9349768 4700507 8389579 7829232"
          },
          {
            "ref": "c",
            "text": "The register lists site-36775000-02. 4329818: Once the shelves were empty, people brought the books down to the tram stop together. 4008975: Once the shelves were empty, people brought the books down to the tram stop together. 3630820: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 1693326 9759267 3980140 4929019 9470497 7077826 3969480 3727622 672416 104714 8740230 7091307 7324240 4409792 103637 9716987"
          },
          {
            "ref": "d",
            "text": "The register lists site-36775000-03. 8424744: A month earlier, these changes would have seemed impossible to everyone in the room. 1327491: Older visitors wanted a bench beside the water so they could rest during the walk. 7319517: The manager cancelled the appointment and put the newspapers back on their original shelf. 701880: Once the shelves were empty, people brought the books down to the tram stop together. 1639504 9743264"
          },
          {
            "ref": "e",
            "text": "The register lists site-36775000-04. 9831775: Once the shelves were empty, people brought the books down to the tram stop together. 9733971: The manager cancelled the appointment and put the newspapers back on their original shelf. 6139863: Once the shelves were empty, people brought the books down to the tram stop together. 6357828 674010 214179 5497649 4033510 9436950 1790779 3694969 5976526 8001484 9727031 4406342 2159627 260926 5342848 585323 6717669"
          },
          {
            "ref": "f",
            "text": "The register lists site-36775000-05. 5098059: Older visitors wanted a bench beside the water so they could rest during the walk. 2039207: One director worried that changing the entrance would make the building harder to find. 6454775: The new assistant was patient with callers and always let them explain what had happened. 7840473 292490 8966237 4343529 94823 9984795 2156910 6812257 1262801 277520 4281782 1751806 8682796 8250004 2535277 3616344 6547303"
          },
          {
            "ref": "g",
            "text": "The register lists site-36775000-06. 986543: A month earlier, these changes would have seemed impossible to everyone in the room. 9946849: The manager cancelled the appointment and put the newspapers back on their original shelf. 4873389: Several neighbours hoped to share the equipment, although the old timetable made that hard. 129121: People agreed to keep detailed records and come back before the end of the month. 7566666 4460541 9261867"
          },
          {
            "ref": "h",
            "text": "The register lists site-36775000-07. 4090972: The manager cancelled the appointment and put the newspapers back on their original shelf. 2369811: The group met without a formal chair, since nobody had offered to lead the discussion. 1036235: The group met without a formal chair, since nobody had offered to lead the discussion. 9625199 4240967 7197035 4908954 2650948 4984227 612082 676660 3158333 6675784 7094366 6308070 7957738 5958489 3397148 9722798 8077938"
          },
          {
            "ref": "i",
            "text": "The register lists site-36775000-08. 8964543: One director worried that changing the entrance would make the building harder to find. 3153946: People agreed to keep detailed records and come back before the end of the month. 1613803: The new assistant was patient with callers and always let them explain what had happened. 7179333 2712280 2625054 9242457 5209136 2705518 1991521 3191478 8885701 8066252 6797701 2237424 3752757 7454104 861504 1715074 4194324"
          },
          {
            "ref": "j",
            "text": "The register lists site-36775000-09. 6091539: Once the shelves were empty, people brought the books down to the tram stop together. 4717458: People agreed to keep detailed records and come back before the end of the month. 1211895: A month earlier, these changes would have seemed impossible to everyone in the room. 5963126 1498071 5890008 850241 3650725 2515237 9890270 7718478 2607742 9375785 8136885 4715050 4874744 1021048 5901008 6030190 1085347"
          },
          {
            "ref": "k",
            "text": "The register lists site-36775000-10. 4902935: Before the holidays, the committee asked residents to write one observation on a postcard. 9867589: Several neighbours hoped to share the equipment, although the old timetable made that hard. 2685157: A month earlier, these changes would have seemed impossible to everyone in the room. 4722644: The new assistant was patient with callers and always let them explain what had happened. 6730152 2107371 1649703"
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
        "prompt": "What site-36775000 detail appears at number 1?",
        "justification": "Fixture",
        "family": "SHORT_ANSWER",
        "answer": [
          "site-36775000-00"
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
              "text": "site-36775000-00",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-2",
        "prompt": "What site-36775000 detail appears at number 2?",
        "justification": "Fixture",
        "family": "SHORT_ANSWER",
        "answer": [
          "site-36775000-01"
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
              "text": "site-36775000-01",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-3",
        "prompt": "What site-36775000 detail appears at number 3?",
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
              "text": "site-36775000-02",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-4",
        "prompt": "What site-36775000 detail appears at number 4?",
        "justification": "Fixture",
        "family": "REFERENCE_IDENTIFICATION",
        "candidate_id": "s-04cd007b91b656a60a503d554f51bf",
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
        "prompt": "What site-36775000 detail appears at number 5?",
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
              "text": "site-36775000-04",
              "sentence_id": null,
              "context": null
            },
            {
              "paragraph": "g",
              "text": "The register lists site-36775000-06",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-6",
        "prompt": "What site-36775000 detail appears at number 6?",
        "justification": "Fixture",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "group": "g-a",
        "answer": "b",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "f",
              "text": "site-36775000-05",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-7",
        "prompt": "What site-36775000 detail appears at number 7?",
        "justification": "Fixture",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "group": "g-a",
        "answer": "c",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "g",
              "text": "site-36775000-06",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-8",
        "prompt": "What site-36775000 detail appears at number 8?",
        "justification": "Fixture",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "group": "g-a",
        "answer": "d",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "h",
              "text": "site-36775000-07",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-9",
        "prompt": "What site-36775000 detail appears at number 9?",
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
              "text": "site-36775000-08",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-10",
        "prompt": "What site-36775000 detail appears at number 10?",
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
              "text": "site-36775000-09",
              "sentence_id": null,
              "context": null
            },
            {
              "paragraph": "a",
              "text": "The register lists site-36775000-00, site-36775000-01, site-36775000-alternate",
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
    "q-a-1"
  ],
  "defects": [
    {
      "stage": "review",
      "code": "review_ambiguous",
      "entity": "q-a-1",
      "path": [
        "questions",
        "q-a-1",
        "prompt"
      ],
      "observed": "Two details could satisfy the stem.",
      "category": "educational",
      "severity": "blocking",
      "expected": "Revise the item so only one answer is defensible.",
      "original": null,
      "actual": "Two details could satisfy the stem.",
      "rejection_code": "review_ambiguous",
      "competency": "R02",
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
        "blueprint_version",
        "blueprint_hash",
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
        "c1",
        "c2",
        "c3",
        "c4",
        "c5",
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
        "k1",
        "k2",
        "k3",
        "k4",
        "k5",
        "k6"
      ],
      "passage_context": {
        "passage": "passage-a",
        "question_prompt": "What site-36775000 detail appears at number 1?",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-36775000-00, site-36775000-01, site-36775000-alternate. 4680157: During the second visit, each child received a card with a picture of the garden. 4479196: The group met without a formal chair, since nobody had offered to lead the discussion. 5311688: People agreed to keep detailed records and come back before the end of the month. 365800 314597 3903869 8813074 885797 6815724 7128584 5597613 4120915 6513455 3953454 6945810 3087678 1156746"
          }
        ],
        "sentence_ids": [
          "a1",
          "a2",
          "a3",
          "a4",
          "a5"
        ],
        "full_passage_in_packet": true
      },
      "recoverability": "refine_question",
      "question_id": "unit-f26f505d7ce079ec2e67db73dc103f81",
      "slot_id": "q-a-1",
      "family": "SHORT_ANSWER",
      "difficulty": "A2",
      "defective_field": [
        "prompt"
      ],
      "reviewer_explanation": "Two details could satisfy the stem.",
      "supporting_evidence": {
        "author": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "a",
              "text": "site-36775000-00",
              "sentence_id": null,
              "context": null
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
      ],
      "rejected_content": "What site-36775000 detail appears at number 1?",
      "opportunity_id": "o-01",
      "alternative_opportunities": [
        {
          "id": "o-11",
          "concept": "Alternate opening detail",
          "families": [
            "SHORT_ANSWER"
          ]
        }
      ]
    }
  ],
  "frozen_passage_fingerprint": "b045021432887c816b2bd6361587f858bfe18ca6429ea8f0a773dac1be34101e"
}
```

### 2026-12-31 04:08:04 +0330 · refine · operation-started

[Event 61](events/000061-20261231-040804+0330-refine-operation-started.json)

```
{
  "module_id": "ceed66ec-7892-470e-ad01-17c838c35074",
  "operation": "refine",
  "request": {
    "_candidate_id": "ceed66ec-7892-470e-ad01-17c838c35074",
    "slots": [
      {
        "slot": "passage-a",
        "band": "B2",
        "genre": "opinion_article",
        "topic": "public services",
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
        "stage": "review",
        "code": "review_ambiguous",
        "entity": "q-a-1",
        "path": [
          "questions",
          "q-a-1",
          "prompt"
        ],
        "observed": "Two details could satisfy the stem.",
        "category": "educational",
        "severity": "blocking",
        "expected": "Revise the item so only one answer is defensible.",
        "original": null,
        "actual": "Two details could satisfy the stem.",
        "rejection_code": "review_ambiguous",
        "competency": "R02",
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
          "blueprint_version",
          "blueprint_hash",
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
          "c1",
          "c2",
          "c3",
          "c4",
          "c5",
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
          "k1",
          "k2",
          "k3",
          "k4",
          "k5",
          "k6"
        ],
        "passage_context": {
          "passage": "passage-a",
          "question_prompt": "What site-36775000 detail appears at number 1?",
          "paragraphs": [
            {
              "ref": "a",
              "text": "The register lists site-36775000-00, site-36775000-01, site-36775000-alternate. 4680157: During the second visit, each child received a card with a picture of the garden. 4479196: The group met without a formal chair, since nobody had offered to lead the discussion. 5311688: People agreed to keep detailed records and come back before the end of the month. 365800 314597 3903869 8813074 885797 6815724 7128584 5597613 4120915 6513455 3953454 6945810 3087678 1156746"
            }
          ],
          "sentence_ids": [
            "a1",
            "a2",
            "a3",
            "a4",
            "a5"
          ],
          "full_passage_in_packet": true
        },
        "recoverability": "refine_question",
        "question_id": "unit-f26f505d7ce079ec2e67db73dc103f81",
        "slot_id": "q-a-1",
        "family": "SHORT_ANSWER",
        "difficulty": "A2",
        "defective_field": [
          "prompt"
        ],
        "reviewer_explanation": "Two details could satisfy the stem.",
        "supporting_evidence": {
          "author": {
            "kind": "text",
            "anchors": [
              {
                "paragraph": "a",
                "text": "site-36775000-00",
                "sentence_id": null,
                "context": null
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
        ],
        "rejected_content": "What site-36775000 detail appears at number 1?",
        "opportunity_id": "o-01",
        "alternative_opportunities": [
          {
            "id": "o-11",
            "concept": "Alternate opening detail",
            "families": [
              "SHORT_ANSWER"
            ]
          }
        ]
      }
    ],
    "previous_draft": {
      "passages": [
        {
          "slot": "passage-a",
          "title": "site-36775000",
          "paragraphs": [
            {
              "ref": "a",
              "text": "The register lists site-36775000-00, site-36775000-01, site-36775000-alternate. 4680157: During the second visit, each child received a card with a picture of the garden. 4479196: The group met without a formal chair, since nobody had offered to lead the discussion. 5311688: People agreed to keep detailed records and come back before the end of the month. 365800 314597 3903869 8813074 885797 6815724 7128584 5597613 4120915 6513455 3953454 6945810 3087678 1156746"
            },
            {
              "ref": "b",
              "text": "The register lists site-36775000-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 9342555: At first, the application arrived in a sealed envelope that someone left by the main door. 2249045: During the second visit, each child received a card with a picture of the garden. 3971280 8069111 5543819 4874233 2897974 9806635 7654504 2087975 3236591 5847038 9915397 6899619 9349768 4700507 8389579 7829232"
            },
            {
              "ref": "c",
              "text": "The register lists site-36775000-02. 4329818: Once the shelves were empty, people brought the books down to the tram stop together. 4008975: Once the shelves were empty, people brought the books down to the tram stop together. 3630820: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 1693326 9759267 3980140 4929019 9470497 7077826 3969480 3727622 672416 104714 8740230 7091307 7324240 4409792 103637 9716987"
            },
            {
              "ref": "d",
              "text": "The register lists site-36775000-03. 8424744: A month earlier, these changes would have seemed impossible to everyone in the room. 1327491: Older visitors wanted a bench beside the water so they could rest during the walk. 7319517: The manager cancelled the appointment and put the newspapers back on their original shelf. 701880: Once the shelves were empty, people brought the books down to the tram stop together. 1639504 9743264"
            },
            {
              "ref": "e",
              "text": "The register lists site-36775000-04. 9831775: Once the shelves were empty, people brought the books down to the tram stop together. 9733971: The manager cancelled the appointment and put the newspapers back on their original shelf. 6139863: Once the shelves were empty, people brought the books down to the tram stop together. 6357828 674010 214179 5497649 4033510 9436950 1790779 3694969 5976526 8001484 9727031 4406342 2159627 260926 5342848 585323 6717669"
            },
            {
              "ref": "f",
              "text": "The register lists site-36775000-05. 5098059: Older visitors wanted a bench beside the water so they could rest during the walk. 2039207: One director worried that changing the entrance would make the building harder to find. 6454775: The new assistant was patient with callers and always let them explain what had happened. 7840473 292490 8966237 4343529 94823 9984795 2156910 6812257 1262801 277520 4281782 1751806 8682796 8250004 2535277 3616344 6547303"
            },
            {
              "ref": "g",
              "text": "The register lists site-36775000-06. 986543: A month earlier, these changes would have seemed impossible to everyone in the room. 9946849: The manager cancelled the appointment and put the newspapers back on their original shelf. 4873389: Several neighbours hoped to share the equipment, although the old timetable made that hard. 129121: People agreed to keep detailed records and come back before the end of the month. 7566666 4460541 9261867"
            },
            {
              "ref": "h",
              "text": "The register lists site-36775000-07. 4090972: The manager cancelled the appointment and put the newspapers back on their original shelf. 2369811: The group met without a formal chair, since nobody had offered to lead the discussion. 1036235: The group met without a formal chair, since nobody had offered to lead the discussion. 9625199 4240967 7197035 4908954 2650948 4984227 612082 676660 3158333 6675784 7094366 6308070 7957738 5958489 3397148 9722798 8077938"
            },
            {
              "ref": "i",
              "text": "The register lists site-36775000-08. 8964543: One director worried that changing the entrance would make the building harder to find. 3153946: People agreed to keep detailed records and come back before the end of the month. 1613803: The new assistant was patient with callers and always let them explain what had happened. 7179333 2712280 2625054 9242457 5209136 2705518 1991521 3191478 8885701 8066252 6797701 2237424 3752757 7454104 861504 1715074 4194324"
            },
            {
              "ref": "j",
              "text": "The register lists site-36775000-09. 6091539: Once the shelves were empty, people brought the books down to the tram stop together. 4717458: People agreed to keep detailed records and come back before the end of the month. 1211895: A month earlier, these changes would have seemed impossible to everyone in the room. 5963126 1498071 5890008 850241 3650725 2515237 9890270 7718478 2607742 9375785 8136885 4715050 4874744 1021048 5901008 6030190 1085347"
            },
            {
              "ref": "k",
              "text": "The register lists site-36775000-10. 4902935: Before the holidays, the committee asked residents to write one observation on a postcard. 9867589: Several neighbours hoped to share the equipment, although the old timetable made that hard. 2685157: A month earlier, these changes would have seemed impossible to everyone in the room. 4722644: The new assistant was patient with callers and always let them explain what had happened. 6730152 2107371 1649703"
            }
          ],
          "groups": []
        }
      ],
      "questions": [
        {
          "slot": "q-a-1",
          "prompt": "What site-36775000 detail appears at number 1?",
          "justification": "Fixture",
          "family": "SHORT_ANSWER",
          "answer": [
            "site-36775000-00"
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
                "text": "site-36775000-00",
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
      "q-a-1"
    ],
    "question_dependencies": [],
    "question_blueprints": [
      {
        "slot": "q-a-1",
        "opportunity_id": "o-01",
        "family": "SHORT_ANSWER",
        "competency": "R02",
        "difficulty": "A2",
        "tested_concept": "Fixture concept for o-01",
        "required_reasoning": "Fixture reading operation for o-01",
        "correct_answer": "site-36775000-00",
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
      }
    ],
    "approved_references": [],
    "sentences": [
      {
        "ref": "a",
        "text": "[a1] The register lists site-36775000-00, site-36775000-01, site-36775000-alternate. [a2] 4680157: During the second visit, each child received a card with a picture of the garden. [a3] 4479196: The group met without a formal chair, since nobody had offered to lead the discussion. [a4] 5311688: People agreed to keep detailed records and come back before the end of the month. [a5] 365800 314597 3903869 8813074 885797 6815724 7128584 5597613 4120915 6513455 3953454 6945810 3087678 1156746"
      },
      {
        "ref": "b",
        "text": "[b1] The register lists site-36775000-03. [b2] It is open. [b3] The cabinet and the ledger are locked, and the noticeboard is covered. [b4] 9342555: At first, the application arrived in a sealed envelope that someone left by the main door. [b5] 2249045: During the second visit, each child received a card with a picture of the garden. [b6] 3971280 8069111 5543819 4874233 2897974 9806635 7654504 2087975 3236591 5847038 9915397 6899619 9349768 4700507 8389579 7829232"
      },
      {
        "ref": "c",
        "text": "[c1] The register lists site-36775000-02. [c2] 4329818: Once the shelves were empty, people brought the books down to the tram stop together. [c3] 4008975: Once the shelves were empty, people brought the books down to the tram stop together. [c4] 3630820: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. [c5] 1693326 9759267 3980140 4929019 9470497 7077826 3969480 3727622 672416 104714 8740230 7091307 7324240 4409792 103637 9716987"
      },
      {
        "ref": "d",
        "text": "[d1] The register lists site-36775000-03. [d2] 8424744: A month earlier, these changes would have seemed impossible to everyone in the room. [d3] 1327491: Older visitors wanted a bench beside the water so they could rest during the walk. [d4] 7319517: The manager cancelled the appointment and put the newspapers back on their original shelf. [d5] 701880: Once the shelves were empty, people brought the books down to the tram stop together. [d6] 1639504 9743264"
      },
      {
        "ref": "e",
        "text": "[e1] The register lists site-36775000-04. [e2] 9831775: Once the shelves were empty, people brought the books down to the tram stop together. [e3] 9733971: The manager cancelled the appointment and put the newspapers back on their original shelf. [e4] 6139863: Once the shelves were empty, people brought the books down to the tram stop together. [e5] 6357828 674010 214179 5497649 4033510 9436950 1790779 3694969 5976526 8001484 9727031 4406342 2159627 260926 5342848 585323 6717669"
      },
      {
        "ref": "f",
        "text": "[f1] The register lists site-36775000-05. [f2] 5098059: Older visitors wanted a bench beside the water so they could rest during the walk. [f3] 2039207: One director worried that changing the entrance would make the building harder to find. [f4] 6454775: The new assistant was patient with callers and always let them explain what had happened. [f5] 7840473 292490 8966237 4343529 94823 9984795 2156910 6812257 1262801 277520 4281782 1751806 8682796 8250004 2535277 3616344 6547303"
      },
      {
        "ref": "g",
        "text": "[g1] The register lists site-36775000-06. [g2] 986543: A month earlier, these changes would have seemed impossible to everyone in the room. [g3] 9946849: The manager cancelled the appointment and put the newspapers back on their original shelf. [g4] 4873389: Several neighbours hoped to share the equipment, although the old timetable made that hard. [g5] 129121: People agreed to keep detailed records and come back before the end of the month. [g6] 7566666 4460541 9261867"
      },
      {
        "ref": "h",
        "text": "[h1] The register lists site-36775000-07. [h2] 4090972: The manager cancelled the appointment and put the newspapers back on their original shelf. [h3] 2369811: The group met without a formal chair, since nobody had offered to lead the discussion. [h4] 1036235: The group met without a formal chair, since nobody had offered to lead the discussion. [h5] 9625199 4240967 7197035 4908954 2650948 4984227 612082 676660 3158333 6675784 7094366 6308070 7957738 5958489 3397148 9722798 8077938"
      },
      {
        "ref": "i",
        "text": "[i1] The register lists site-36775000-08. [i2] 8964543: One director worried that changing the entrance would make the building harder to find. [i3] 3153946: People agreed to keep detailed records and come back before the end of the month. [i4] 1613803: The new assistant was patient with callers and always let them explain what had happened. [i5] 7179333 2712280 2625054 9242457 5209136 2705518 1991521 3191478 8885701 8066252 6797701 2237424 3752757 7454104 861504 1715074 4194324"
      },
      {
        "ref": "j",
        "text": "[j1] The register lists site-36775000-09. [j2] 6091539: Once the shelves were empty, people brought the books down to the tram stop together. [j3] 4717458: People agreed to keep detailed records and come back before the end of the month. [j4] 1211895: A month earlier, these changes would have seemed impossible to everyone in the room. [j5] 5963126 1498071 5890008 850241 3650725 2515237 9890270 7718478 2607742 9375785 8136885 4715050 4874744 1021048 5901008 6030190 1085347"
      },
      {
        "ref": "k",
        "text": "[k1] The register lists site-36775000-10. [k2] 4902935: Before the holidays, the committee asked residents to write one observation on a postcard. [k3] 9867589: Several neighbours hoped to share the equipment, although the old timetable made that hard. [k4] 2685157: A month earlier, these changes would have seemed impossible to everyone in the room. [k5] 4722644: The new assistant was patient with callers and always let them explain what had happened. [k6] 6730152 2107371 1649703"
      }
    ],
    "passage_version": "210b81972fd92564e2985f2c0284162d643c5fc46e10a7595afe063f5e3fc5e7",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 79,
        "text": "The register lists site-36775000-00, site-36775000-01, site-36775000-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 80,
        "end": 170,
        "text": "4680157: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 171,
        "end": 266,
        "text": "4479196: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 267,
        "end": 357,
        "text": "5311688: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 358,
        "end": 466,
        "text": "365800 314597 3903869 8813074 885797 6815724 7128584 5597613 4120915 6513455 3953454 6945810 3087678 1156746"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 36,
        "text": "The register lists site-36775000-03."
      },
      {
        "id": "b2",
        "paragraph": "b",
        "start": 37,
        "end": 48,
        "text": "It is open."
      },
      {
        "id": "b3",
        "paragraph": "b",
        "start": 49,
        "end": 119,
        "text": "The cabinet and the ledger are locked, and the noticeboard is covered."
      },
      {
        "id": "b4",
        "paragraph": "b",
        "start": 120,
        "end": 219,
        "text": "9342555: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 220,
        "end": 310,
        "text": "2249045: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 311,
        "end": 438,
        "text": "3971280 8069111 5543819 4874233 2897974 9806635 7654504 2087975 3236591 5847038 9915397 6899619 9349768 4700507 8389579 7829232"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 36,
        "text": "The register lists site-36775000-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 37,
        "end": 131,
        "text": "4329818: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 132,
        "end": 226,
        "text": "4008975: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 227,
        "end": 325,
        "text": "3630820: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 326,
        "end": 450,
        "text": "1693326 9759267 3980140 4929019 9470497 7077826 3969480 3727622 672416 104714 8740230 7091307 7324240 4409792 103637 9716987"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 36,
        "text": "The register lists site-36775000-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 37,
        "end": 130,
        "text": "8424744: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 131,
        "end": 222,
        "text": "1327491: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 223,
        "end": 322,
        "text": "7319517: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 323,
        "end": 416,
        "text": "701880: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "d6",
        "paragraph": "d",
        "start": 417,
        "end": 432,
        "text": "1639504 9743264"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 36,
        "text": "The register lists site-36775000-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 37,
        "end": 131,
        "text": "9831775: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 132,
        "end": 231,
        "text": "9733971: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 232,
        "end": 326,
        "text": "6139863: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 327,
        "end": 458,
        "text": "6357828 674010 214179 5497649 4033510 9436950 1790779 3694969 5976526 8001484 9727031 4406342 2159627 260926 5342848 585323 6717669"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 36,
        "text": "The register lists site-36775000-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 37,
        "end": 128,
        "text": "5098059: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 129,
        "end": 225,
        "text": "2039207: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 226,
        "end": 324,
        "text": "6454775: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 325,
        "end": 456,
        "text": "7840473 292490 8966237 4343529 94823 9984795 2156910 6812257 1262801 277520 4281782 1751806 8682796 8250004 2535277 3616344 6547303"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 36,
        "text": "The register lists site-36775000-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 37,
        "end": 129,
        "text": "986543: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 130,
        "end": 229,
        "text": "9946849: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 230,
        "end": 330,
        "text": "4873389: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 331,
        "end": 420,
        "text": "129121: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "start": 421,
        "end": 444,
        "text": "7566666 4460541 9261867"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 36,
        "text": "The register lists site-36775000-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 37,
        "end": 136,
        "text": "4090972: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 137,
        "end": 232,
        "text": "2369811: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 233,
        "end": 328,
        "text": "1036235: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 329,
        "end": 462,
        "text": "9625199 4240967 7197035 4908954 2650948 4984227 612082 676660 3158333 6675784 7094366 6308070 7957738 5958489 3397148 9722798 8077938"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 36,
        "text": "The register lists site-36775000-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 37,
        "end": 133,
        "text": "8964543: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 134,
        "end": 224,
        "text": "3153946: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 225,
        "end": 323,
        "text": "1613803: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 324,
        "end": 458,
        "text": "7179333 2712280 2625054 9242457 5209136 2705518 1991521 3191478 8885701 8066252 6797701 2237424 3752757 7454104 861504 1715074 4194324"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "start": 0,
        "end": 36,
        "text": "The register lists site-36775000-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "start": 37,
        "end": 131,
        "text": "6091539: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "start": 132,
        "end": 222,
        "text": "4717458: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "start": 223,
        "end": 316,
        "text": "1211895: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "start": 317,
        "end": 451,
        "text": "5963126 1498071 5890008 850241 3650725 2515237 9890270 7718478 2607742 9375785 8136885 4715050 4874744 1021048 5901008 6030190 1085347"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "start": 0,
        "end": 36,
        "text": "The register lists site-36775000-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "start": 37,
        "end": 136,
        "text": "4902935: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "start": 137,
        "end": 237,
        "text": "9867589: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "start": 238,
        "end": 331,
        "text": "2685157: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "start": 332,
        "end": 430,
        "text": "4722644: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "k6",
        "paragraph": "k",
        "start": 431,
        "end": 454,
        "text": "6730152 2107371 1649703"
      }
    ],
    "fixed_visible_text": [
      "What site-36775000 detail appears at number 2?",
      "What site-36775000 detail appears at number 3?",
      "What site-36775000 detail appears at number 4?",
      "What site-36775000 detail appears at number 5?",
      "What site-36775000 detail appears at number 6?",
      "What site-36775000 detail appears at number 7?",
      "What site-36775000 detail appears at number 8?",
      "What site-36775000 detail appears at number 9?",
      "What site-36775000 detail appears at number 10?",
      "Detail 3 choice a",
      "Detail 3 choice b",
      "Detail 3 choice c",
      "Detail 3 choice d",
      "The register",
      "The cabinet",
      "the ledger",
      "the noticeboard",
      "Detail 5 choice a",
      "Detail 5 choice b",
      "Detail 5 choice c",
      "Detail 5 choice d",
      "Detail 9 choice a",
      "Detail 9 choice b",
      "Detail 9 choice c",
      "Detail 9 choice d",
      "Detail 10 choice a",
      "Detail 10 choice b",
      "Detail 10 choice c",
      "Detail 10 choice d",
      "Complete the task.",
      "Endings option a",
      "Endings option b",
      "Endings option c",
      "Endings option d"
    ]
  }
}
```

### 2026-12-31 04:08:04 +0330 · refine · decoded-response

[Event 62](events/000062-20261231-040804+0330-refine-decoded-response.json)

```
{
  "questions": {
    "q-a-1": {
      "slot": "q-a-1",
      "prompt": "What site-36775000 detail appears at number 1? Give the full detail on attempt 1.",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-36775000-00"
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
            "text": "site-36775000-00",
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

### 2026-12-31 04:08:05 +0330 · refine · validated-response

[Event 63](events/000063-20261231-040805+0330-refine-validated-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "site-36775000",
      "paragraphs": [
        {
          "ref": "a",
          "text": "The register lists site-36775000-00, site-36775000-01, site-36775000-alternate. 4680157: During the second visit, each child received a card with a picture of the garden. 4479196: The group met without a formal chair, since nobody had offered to lead the discussion. 5311688: People agreed to keep detailed records and come back before the end of the month. 365800 314597 3903869 8813074 885797 6815724 7128584 5597613 4120915 6513455 3953454 6945810 3087678 1156746"
        },
        {
          "ref": "b",
          "text": "The register lists site-36775000-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 9342555: At first, the application arrived in a sealed envelope that someone left by the main door. 2249045: During the second visit, each child received a card with a picture of the garden. 3971280 8069111 5543819 4874233 2897974 9806635 7654504 2087975 3236591 5847038 9915397 6899619 9349768 4700507 8389579 7829232"
        },
        {
          "ref": "c",
          "text": "The register lists site-36775000-02. 4329818: Once the shelves were empty, people brought the books down to the tram stop together. 4008975: Once the shelves were empty, people brought the books down to the tram stop together. 3630820: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 1693326 9759267 3980140 4929019 9470497 7077826 3969480 3727622 672416 104714 8740230 7091307 7324240 4409792 103637 9716987"
        },
        {
          "ref": "d",
          "text": "The register lists site-36775000-03. 8424744: A month earlier, these changes would have seemed impossible to everyone in the room. 1327491: Older visitors wanted a bench beside the water so they could rest during the walk. 7319517: The manager cancelled the appointment and put the newspapers back on their original shelf. 701880: Once the shelves were empty, people brought the books down to the tram stop together. 1639504 9743264"
        },
        {
          "ref": "e",
          "text": "The register lists site-36775000-04. 9831775: Once the shelves were empty, people brought the books down to the tram stop together. 9733971: The manager cancelled the appointment and put the newspapers back on their original shelf. 6139863: Once the shelves were empty, people brought the books down to the tram stop together. 6357828 674010 214179 5497649 4033510 9436950 1790779 3694969 5976526 8001484 9727031 4406342 2159627 260926 5342848 585323 6717669"
        },
        {
          "ref": "f",
          "text": "The register lists site-36775000-05. 5098059: Older visitors wanted a bench beside the water so they could rest during the walk. 2039207: One director worried that changing the entrance would make the building harder to find. 6454775: The new assistant was patient with callers and always let them explain what had happened. 7840473 292490 8966237 4343529 94823 9984795 2156910 6812257 1262801 277520 4281782 1751806 8682796 8250004 2535277 3616344 6547303"
        },
        {
          "ref": "g",
          "text": "The register lists site-36775000-06. 986543: A month earlier, these changes would have seemed impossible to everyone in the room. 9946849: The manager cancelled the appointment and put the newspapers back on their original shelf. 4873389: Several neighbours hoped to share the equipment, although the old timetable made that hard. 129121: People agreed to keep detailed records and come back before the end of the month. 7566666 4460541 9261867"
        },
        {
          "ref": "h",
          "text": "The register lists site-36775000-07. 4090972: The manager cancelled the appointment and put the newspapers back on their original shelf. 2369811: The group met without a formal chair, since nobody had offered to lead the discussion. 1036235: The group met without a formal chair, since nobody had offered to lead the discussion. 9625199 4240967 7197035 4908954 2650948 4984227 612082 676660 3158333 6675784 7094366 6308070 7957738 5958489 3397148 9722798 8077938"
        },
        {
          "ref": "i",
          "text": "The register lists site-36775000-08. 8964543: One director worried that changing the entrance would make the building harder to find. 3153946: People agreed to keep detailed records and come back before the end of the month. 1613803: The new assistant was patient with callers and always let them explain what had happened. 7179333 2712280 2625054 9242457 5209136 2705518 1991521 3191478 8885701 8066252 6797701 2237424 3752757 7454104 861504 1715074 4194324"
        },
        {
          "ref": "j",
          "text": "The register lists site-36775000-09. 6091539: Once the shelves were empty, people brought the books down to the tram stop together. 4717458: People agreed to keep detailed records and come back before the end of the month. 1211895: A month earlier, these changes would have seemed impossible to everyone in the room. 5963126 1498071 5890008 850241 3650725 2515237 9890270 7718478 2607742 9375785 8136885 4715050 4874744 1021048 5901008 6030190 1085347"
        },
        {
          "ref": "k",
          "text": "The register lists site-36775000-10. 4902935: Before the holidays, the committee asked residents to write one observation on a postcard. 9867589: Several neighbours hoped to share the equipment, although the old timetable made that hard. 2685157: A month earlier, these changes would have seemed impossible to everyone in the room. 4722644: The new assistant was patient with callers and always let them explain what had happened. 6730152 2107371 1649703"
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
      "prompt": "What site-36775000 detail appears at number 1? Give the full detail on attempt 1.",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-36775000-00"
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
            "text": "site-36775000-00",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-2",
      "prompt": "What site-36775000 detail appears at number 2?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-36775000-01"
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
            "text": "site-36775000-01",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-3",
      "prompt": "What site-36775000 detail appears at number 3?",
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
            "text": "site-36775000-02",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-4",
      "prompt": "What site-36775000 detail appears at number 4?",
      "justification": "Fixture",
      "family": "REFERENCE_IDENTIFICATION",
      "candidate_id": "s-04cd007b91b656a60a503d554f51bf",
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
      "prompt": "What site-36775000 detail appears at number 5?",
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
            "text": "site-36775000-04",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "g",
            "text": "The register lists site-36775000-06",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-6",
      "prompt": "What site-36775000 detail appears at number 6?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "site-36775000-05",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-7",
      "prompt": "What site-36775000 detail appears at number 7?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-36775000-06",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-8",
      "prompt": "What site-36775000 detail appears at number 8?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-36775000-07",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-9",
      "prompt": "What site-36775000 detail appears at number 9?",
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
            "text": "site-36775000-08",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-10",
      "prompt": "What site-36775000 detail appears at number 10?",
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
            "text": "site-36775000-09",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "a",
            "text": "The register lists site-36775000-00, site-36775000-01, site-36775000-alternate",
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

### 2026-12-31 04:08:05 +0330 · refine · refinement-validated

[Event 67](events/000067-20261231-040805+0330-refine-refinement-validated.json)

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
        "prompt": "What site-36775000 detail appears at number 1?",
        "justification": "Fixture",
        "family": "SHORT_ANSWER",
        "answer": [
          "site-36775000-00"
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
              "text": "site-36775000-00",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      "after": {
        "slot": "q-a-1",
        "prompt": "What site-36775000 detail appears at number 1? Give the full detail on attempt 1.",
        "justification": "Fixture",
        "family": "SHORT_ANSWER",
        "answer": [
          "site-36775000-00"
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
              "text": "site-36775000-00",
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
  "frozen_passage_fingerprint": "c5798e7c7e04d7b6993dfecb46642789fafcdfe986c87d80472e6e8583b271f4",
  "requires_fresh_review": true
}
```

### 2026-12-31 04:08:05 +0330 · refine · fresh-review-decision

[Event 83](events/000083-20261231-040805+0330-refine-fresh-review-decision.json)

```
{
  "original_defects_resolved": false,
  "remaining_original_defects": [
    {
      "stage": "review",
      "code": "review_ambiguous",
      "entity": "q-a-1",
      "path": [
        "questions",
        "q-a-1",
        "prompt"
      ],
      "observed": "Two details could satisfy the stem.",
      "category": "educational",
      "severity": "blocking",
      "expected": "Revise the item so only one answer is defensible.",
      "original": null,
      "actual": "Two details could satisfy the stem.",
      "rejection_code": "review_ambiguous",
      "competency": "R02",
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
        "blueprint_version",
        "blueprint_hash",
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
        "c1",
        "c2",
        "c3",
        "c4",
        "c5",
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
        "k1",
        "k2",
        "k3",
        "k4",
        "k5",
        "k6"
      ],
      "passage_context": {
        "passage": "passage-a",
        "question_prompt": "What site-36775000 detail appears at number 1?",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-36775000-00, site-36775000-01, site-36775000-alternate. 4680157: During the second visit, each child received a card with a picture of the garden. 4479196: The group met without a formal chair, since nobody had offered to lead the discussion. 5311688: People agreed to keep detailed records and come back before the end of the month. 365800 314597 3903869 8813074 885797 6815724 7128584 5597613 4120915 6513455 3953454 6945810 3087678 1156746"
          }
        ],
        "sentence_ids": [
          "a1",
          "a2",
          "a3",
          "a4",
          "a5"
        ],
        "full_passage_in_packet": true
      },
      "recoverability": "refine_question",
      "question_id": "unit-f26f505d7ce079ec2e67db73dc103f81",
      "slot_id": "q-a-1",
      "family": "SHORT_ANSWER",
      "difficulty": "A2",
      "defective_field": [
        "prompt"
      ],
      "reviewer_explanation": "Two details could satisfy the stem.",
      "supporting_evidence": {
        "author": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "a",
              "text": "site-36775000-00",
              "sentence_id": null,
              "context": null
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
      ],
      "rejected_content": "What site-36775000 detail appears at number 1?",
      "opportunity_id": "o-01",
      "alternative_opportunities": [
        {
          "id": "o-11",
          "concept": "Alternate opening detail",
          "families": [
            "SHORT_ANSWER"
          ]
        }
      ]
    }
  ],
  "new_blocking_defects": []
}
```

### 2026-12-31 04:08:06 +0330 · refine · before-refinement

[Event 89](events/000089-20261231-040806+0330-refine-before-refinement.json)

```
{
  "draft": {
    "passages": [
      {
        "slot": "passage-a",
        "title": "site-36775000",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-36775000-00, site-36775000-01, site-36775000-alternate. 4680157: During the second visit, each child received a card with a picture of the garden. 4479196: The group met without a formal chair, since nobody had offered to lead the discussion. 5311688: People agreed to keep detailed records and come back before the end of the month. 365800 314597 3903869 8813074 885797 6815724 7128584 5597613 4120915 6513455 3953454 6945810 3087678 1156746"
          },
          {
            "ref": "b",
            "text": "The register lists site-36775000-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 9342555: At first, the application arrived in a sealed envelope that someone left by the main door. 2249045: During the second visit, each child received a card with a picture of the garden. 3971280 8069111 5543819 4874233 2897974 9806635 7654504 2087975 3236591 5847038 9915397 6899619 9349768 4700507 8389579 7829232"
          },
          {
            "ref": "c",
            "text": "The register lists site-36775000-02. 4329818: Once the shelves were empty, people brought the books down to the tram stop together. 4008975: Once the shelves were empty, people brought the books down to the tram stop together. 3630820: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 1693326 9759267 3980140 4929019 9470497 7077826 3969480 3727622 672416 104714 8740230 7091307 7324240 4409792 103637 9716987"
          },
          {
            "ref": "d",
            "text": "The register lists site-36775000-03. 8424744: A month earlier, these changes would have seemed impossible to everyone in the room. 1327491: Older visitors wanted a bench beside the water so they could rest during the walk. 7319517: The manager cancelled the appointment and put the newspapers back on their original shelf. 701880: Once the shelves were empty, people brought the books down to the tram stop together. 1639504 9743264"
          },
          {
            "ref": "e",
            "text": "The register lists site-36775000-04. 9831775: Once the shelves were empty, people brought the books down to the tram stop together. 9733971: The manager cancelled the appointment and put the newspapers back on their original shelf. 6139863: Once the shelves were empty, people brought the books down to the tram stop together. 6357828 674010 214179 5497649 4033510 9436950 1790779 3694969 5976526 8001484 9727031 4406342 2159627 260926 5342848 585323 6717669"
          },
          {
            "ref": "f",
            "text": "The register lists site-36775000-05. 5098059: Older visitors wanted a bench beside the water so they could rest during the walk. 2039207: One director worried that changing the entrance would make the building harder to find. 6454775: The new assistant was patient with callers and always let them explain what had happened. 7840473 292490 8966237 4343529 94823 9984795 2156910 6812257 1262801 277520 4281782 1751806 8682796 8250004 2535277 3616344 6547303"
          },
          {
            "ref": "g",
            "text": "The register lists site-36775000-06. 986543: A month earlier, these changes would have seemed impossible to everyone in the room. 9946849: The manager cancelled the appointment and put the newspapers back on their original shelf. 4873389: Several neighbours hoped to share the equipment, although the old timetable made that hard. 129121: People agreed to keep detailed records and come back before the end of the month. 7566666 4460541 9261867"
          },
          {
            "ref": "h",
            "text": "The register lists site-36775000-07. 4090972: The manager cancelled the appointment and put the newspapers back on their original shelf. 2369811: The group met without a formal chair, since nobody had offered to lead the discussion. 1036235: The group met without a formal chair, since nobody had offered to lead the discussion. 9625199 4240967 7197035 4908954 2650948 4984227 612082 676660 3158333 6675784 7094366 6308070 7957738 5958489 3397148 9722798 8077938"
          },
          {
            "ref": "i",
            "text": "The register lists site-36775000-08. 8964543: One director worried that changing the entrance would make the building harder to find. 3153946: People agreed to keep detailed records and come back before the end of the month. 1613803: The new assistant was patient with callers and always let them explain what had happened. 7179333 2712280 2625054 9242457 5209136 2705518 1991521 3191478 8885701 8066252 6797701 2237424 3752757 7454104 861504 1715074 4194324"
          },
          {
            "ref": "j",
            "text": "The register lists site-36775000-09. 6091539: Once the shelves were empty, people brought the books down to the tram stop together. 4717458: People agreed to keep detailed records and come back before the end of the month. 1211895: A month earlier, these changes would have seemed impossible to everyone in the room. 5963126 1498071 5890008 850241 3650725 2515237 9890270 7718478 2607742 9375785 8136885 4715050 4874744 1021048 5901008 6030190 1085347"
          },
          {
            "ref": "k",
            "text": "The register lists site-36775000-10. 4902935: Before the holidays, the committee asked residents to write one observation on a postcard. 9867589: Several neighbours hoped to share the equipment, although the old timetable made that hard. 2685157: A month earlier, these changes would have seemed impossible to everyone in the room. 4722644: The new assistant was patient with callers and always let them explain what had happened. 6730152 2107371 1649703"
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
        "prompt": "What site-36775000 detail appears at number 1? Give the full detail on attempt 1.",
        "justification": "Fixture",
        "family": "SHORT_ANSWER",
        "answer": [
          "site-36775000-00"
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
              "text": "site-36775000-00",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-2",
        "prompt": "What site-36775000 detail appears at number 2?",
        "justification": "Fixture",
        "family": "SHORT_ANSWER",
        "answer": [
          "site-36775000-01"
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
              "text": "site-36775000-01",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-3",
        "prompt": "What site-36775000 detail appears at number 3?",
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
              "text": "site-36775000-02",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-4",
        "prompt": "What site-36775000 detail appears at number 4?",
        "justification": "Fixture",
        "family": "REFERENCE_IDENTIFICATION",
        "candidate_id": "s-04cd007b91b656a60a503d554f51bf",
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
        "prompt": "What site-36775000 detail appears at number 5?",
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
              "text": "site-36775000-04",
              "sentence_id": null,
              "context": null
            },
            {
              "paragraph": "g",
              "text": "The register lists site-36775000-06",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-6",
        "prompt": "What site-36775000 detail appears at number 6?",
        "justification": "Fixture",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "group": "g-a",
        "answer": "b",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "f",
              "text": "site-36775000-05",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-7",
        "prompt": "What site-36775000 detail appears at number 7?",
        "justification": "Fixture",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "group": "g-a",
        "answer": "c",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "g",
              "text": "site-36775000-06",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-8",
        "prompt": "What site-36775000 detail appears at number 8?",
        "justification": "Fixture",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "group": "g-a",
        "answer": "d",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "h",
              "text": "site-36775000-07",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-9",
        "prompt": "What site-36775000 detail appears at number 9?",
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
              "text": "site-36775000-08",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-10",
        "prompt": "What site-36775000 detail appears at number 10?",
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
              "text": "site-36775000-09",
              "sentence_id": null,
              "context": null
            },
            {
              "paragraph": "a",
              "text": "The register lists site-36775000-00, site-36775000-01, site-36775000-alternate",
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
    "q-a-1"
  ],
  "defects": [
    {
      "stage": "review",
      "code": "review_ambiguous",
      "entity": "q-a-1",
      "path": [
        "questions",
        "q-a-1",
        "prompt"
      ],
      "observed": "Two details could satisfy the stem.",
      "category": "educational",
      "severity": "blocking",
      "expected": "Revise the item so only one answer is defensible.",
      "original": null,
      "actual": "Two details could satisfy the stem.",
      "rejection_code": "review_ambiguous",
      "competency": "R02",
      "required_correction": "Revise the item so only one answer is defensible.",
      "immutable_fields": [
        "passage",
        "paragraph_ids",
        "sentence_ids",
        "group_banks",
        "question_ids",
        "unaffected_slots",
        "passage_version",
        "blueprint_version",
        "blueprint_hash",
        "competency",
        "difficulty",
        "unaffected_keys",
        "unaffected_evidence",
        "difficulty_ranges",
        "minimum_distinct_competencies"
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
        "c1",
        "c2",
        "c3",
        "c4",
        "c5",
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
        "k1",
        "k2",
        "k3",
        "k4",
        "k5",
        "k6"
      ],
      "passage_context": {
        "passage": "passage-a",
        "question_prompt": "What site-36775000 detail appears at number 1? Give the full detail on attempt 1.",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-36775000-00, site-36775000-01, site-36775000-alternate. 4680157: During the second visit, each child received a card with a picture of the garden. 4479196: The group met without a formal chair, since nobody had offered to lead the discussion. 5311688: People agreed to keep detailed records and come back before the end of the month. 365800 314597 3903869 8813074 885797 6815724 7128584 5597613 4120915 6513455 3953454 6945810 3087678 1156746"
          }
        ],
        "sentence_ids": [
          "a1",
          "a2",
          "a3",
          "a4",
          "a5"
        ],
        "full_passage_in_packet": true
      },
      "recoverability": "refine_question",
      "question_id": "unit-f26f505d7ce079ec2e67db73dc103f81",
      "slot_id": "q-a-1",
      "family": "SHORT_ANSWER",
      "difficulty": "A2",
      "defective_field": [
        "prompt"
      ],
      "reviewer_explanation": "Two details could satisfy the stem.",
      "supporting_evidence": {
        "author": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "a",
              "text": "site-36775000-00",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        },
        "independent": []
      },
      "repair_action": "replace_opportunity",
      "editable_fields": null,
      "repair_scope": [
        "q-a-1"
      ],
      "rejected_content": "What site-36775000 detail appears at number 1? Give the full detail on attempt 1.",
      "opportunity_id": "o-01",
      "alternative_opportunities": [
        {
          "id": "o-11",
          "concept": "Alternate opening detail",
          "families": [
            "SHORT_ANSWER"
          ]
        }
      ],
      "replacement_opportunity_id": "o-11",
      "replacement_family": "SHORT_ANSWER"
    }
  ],
  "frozen_passage_fingerprint": "b045021432887c816b2bd6361587f858bfe18ca6429ea8f0a773dac1be34101e"
}
```

### 2026-12-31 04:08:06 +0330 · refine · operation-started

[Event 90](events/000090-20261231-040806+0330-refine-operation-started.json)

```
{
  "module_id": "86d08005-3f50-4969-bf01-a4aff100cf0d",
  "operation": "refine",
  "request": {
    "_candidate_id": "86d08005-3f50-4969-bf01-a4aff100cf0d",
    "slots": [
      {
        "slot": "passage-a",
        "band": "B2",
        "genre": "opinion_article",
        "topic": "public services",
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
            "opportunity_id": "o-11",
            "max_words": 12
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
        "stage": "review",
        "code": "review_ambiguous",
        "entity": "q-a-1",
        "path": [
          "questions",
          "q-a-1",
          "prompt"
        ],
        "observed": "Two details could satisfy the stem.",
        "category": "educational",
        "severity": "blocking",
        "expected": "Revise the item so only one answer is defensible.",
        "original": null,
        "actual": "Two details could satisfy the stem.",
        "rejection_code": "review_ambiguous",
        "competency": "R02",
        "required_correction": "Revise the item so only one answer is defensible.",
        "immutable_fields": [
          "passage",
          "paragraph_ids",
          "sentence_ids",
          "group_banks",
          "question_ids",
          "unaffected_slots",
          "passage_version",
          "blueprint_version",
          "blueprint_hash",
          "competency",
          "difficulty",
          "unaffected_keys",
          "unaffected_evidence",
          "difficulty_ranges",
          "minimum_distinct_competencies"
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
          "c1",
          "c2",
          "c3",
          "c4",
          "c5",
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
          "k1",
          "k2",
          "k3",
          "k4",
          "k5",
          "k6"
        ],
        "passage_context": {
          "passage": "passage-a",
          "question_prompt": "What site-36775000 detail appears at number 1? Give the full detail on attempt 1.",
          "paragraphs": [
            {
              "ref": "a",
              "text": "The register lists site-36775000-00, site-36775000-01, site-36775000-alternate. 4680157: During the second visit, each child received a card with a picture of the garden. 4479196: The group met without a formal chair, since nobody had offered to lead the discussion. 5311688: People agreed to keep detailed records and come back before the end of the month. 365800 314597 3903869 8813074 885797 6815724 7128584 5597613 4120915 6513455 3953454 6945810 3087678 1156746"
            }
          ],
          "sentence_ids": [
            "a1",
            "a2",
            "a3",
            "a4",
            "a5"
          ],
          "full_passage_in_packet": true
        },
        "recoverability": "refine_question",
        "question_id": "unit-f26f505d7ce079ec2e67db73dc103f81",
        "slot_id": "q-a-1",
        "family": "SHORT_ANSWER",
        "difficulty": "A2",
        "defective_field": [
          "prompt"
        ],
        "reviewer_explanation": "Two details could satisfy the stem.",
        "supporting_evidence": {
          "author": {
            "kind": "text",
            "anchors": [
              {
                "paragraph": "a",
                "text": "site-36775000-00",
                "sentence_id": null,
                "context": null
              }
            ],
            "sentence_ids": []
          },
          "independent": []
        },
        "repair_action": "replace_opportunity",
        "editable_fields": null,
        "repair_scope": [
          "q-a-1"
        ],
        "rejected_content": "What site-36775000 detail appears at number 1? Give the full detail on attempt 1.",
        "opportunity_id": "o-01",
        "alternative_opportunities": [
          {
            "id": "o-11",
            "concept": "Alternate opening detail",
            "families": [
              "SHORT_ANSWER"
            ]
          }
        ],
        "replacement_opportunity_id": "o-11",
        "replacement_family": "SHORT_ANSWER"
      }
    ],
    "previous_draft": {
      "passages": [
        {
          "slot": "passage-a",
          "title": "site-36775000",
          "paragraphs": [
            {
              "ref": "a",
              "text": "The register lists site-36775000-00, site-36775000-01, site-36775000-alternate. 4680157: During the second visit, each child received a card with a picture of the garden. 4479196: The group met without a formal chair, since nobody had offered to lead the discussion. 5311688: People agreed to keep detailed records and come back before the end of the month. 365800 314597 3903869 8813074 885797 6815724 7128584 5597613 4120915 6513455 3953454 6945810 3087678 1156746"
            },
            {
              "ref": "b",
              "text": "The register lists site-36775000-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 9342555: At first, the application arrived in a sealed envelope that someone left by the main door. 2249045: During the second visit, each child received a card with a picture of the garden. 3971280 8069111 5543819 4874233 2897974 9806635 7654504 2087975 3236591 5847038 9915397 6899619 9349768 4700507 8389579 7829232"
            },
            {
              "ref": "c",
              "text": "The register lists site-36775000-02. 4329818: Once the shelves were empty, people brought the books down to the tram stop together. 4008975: Once the shelves were empty, people brought the books down to the tram stop together. 3630820: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 1693326 9759267 3980140 4929019 9470497 7077826 3969480 3727622 672416 104714 8740230 7091307 7324240 4409792 103637 9716987"
            },
            {
              "ref": "d",
              "text": "The register lists site-36775000-03. 8424744: A month earlier, these changes would have seemed impossible to everyone in the room. 1327491: Older visitors wanted a bench beside the water so they could rest during the walk. 7319517: The manager cancelled the appointment and put the newspapers back on their original shelf. 701880: Once the shelves were empty, people brought the books down to the tram stop together. 1639504 9743264"
            },
            {
              "ref": "e",
              "text": "The register lists site-36775000-04. 9831775: Once the shelves were empty, people brought the books down to the tram stop together. 9733971: The manager cancelled the appointment and put the newspapers back on their original shelf. 6139863: Once the shelves were empty, people brought the books down to the tram stop together. 6357828 674010 214179 5497649 4033510 9436950 1790779 3694969 5976526 8001484 9727031 4406342 2159627 260926 5342848 585323 6717669"
            },
            {
              "ref": "f",
              "text": "The register lists site-36775000-05. 5098059: Older visitors wanted a bench beside the water so they could rest during the walk. 2039207: One director worried that changing the entrance would make the building harder to find. 6454775: The new assistant was patient with callers and always let them explain what had happened. 7840473 292490 8966237 4343529 94823 9984795 2156910 6812257 1262801 277520 4281782 1751806 8682796 8250004 2535277 3616344 6547303"
            },
            {
              "ref": "g",
              "text": "The register lists site-36775000-06. 986543: A month earlier, these changes would have seemed impossible to everyone in the room. 9946849: The manager cancelled the appointment and put the newspapers back on their original shelf. 4873389: Several neighbours hoped to share the equipment, although the old timetable made that hard. 129121: People agreed to keep detailed records and come back before the end of the month. 7566666 4460541 9261867"
            },
            {
              "ref": "h",
              "text": "The register lists site-36775000-07. 4090972: The manager cancelled the appointment and put the newspapers back on their original shelf. 2369811: The group met without a formal chair, since nobody had offered to lead the discussion. 1036235: The group met without a formal chair, since nobody had offered to lead the discussion. 9625199 4240967 7197035 4908954 2650948 4984227 612082 676660 3158333 6675784 7094366 6308070 7957738 5958489 3397148 9722798 8077938"
            },
            {
              "ref": "i",
              "text": "The register lists site-36775000-08. 8964543: One director worried that changing the entrance would make the building harder to find. 3153946: People agreed to keep detailed records and come back before the end of the month. 1613803: The new assistant was patient with callers and always let them explain what had happened. 7179333 2712280 2625054 9242457 5209136 2705518 1991521 3191478 8885701 8066252 6797701 2237424 3752757 7454104 861504 1715074 4194324"
            },
            {
              "ref": "j",
              "text": "The register lists site-36775000-09. 6091539: Once the shelves were empty, people brought the books down to the tram stop together. 4717458: People agreed to keep detailed records and come back before the end of the month. 1211895: A month earlier, these changes would have seemed impossible to everyone in the room. 5963126 1498071 5890008 850241 3650725 2515237 9890270 7718478 2607742 9375785 8136885 4715050 4874744 1021048 5901008 6030190 1085347"
            },
            {
              "ref": "k",
              "text": "The register lists site-36775000-10. 4902935: Before the holidays, the committee asked residents to write one observation on a postcard. 9867589: Several neighbours hoped to share the equipment, although the old timetable made that hard. 2685157: A month earlier, these changes would have seemed impossible to everyone in the room. 4722644: The new assistant was patient with callers and always let them explain what had happened. 6730152 2107371 1649703"
            }
          ],
          "groups": []
        }
      ],
      "questions": [
        {
          "slot": "q-a-1",
          "prompt": "What site-36775000 detail appears at number 1? Give the full detail on attempt 1.",
          "justification": "Fixture",
          "family": "SHORT_ANSWER",
          "answer": [
            "site-36775000-00"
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
                "text": "site-36775000-00",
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
      "q-a-1"
    ],
    "question_dependencies": [],
    "question_blueprints": [
      {
        "slot": "q-a-1",
        "opportunity_id": "o-11",
        "family": "SHORT_ANSWER",
        "competency": "R02",
        "difficulty": "A2",
        "tested_concept": "Alternate opening detail",
        "required_reasoning": "Fixture reading operation for o-01",
        "correct_answer": "site-36775000-alternate",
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
      }
    ],
    "approved_references": [],
    "sentences": [
      {
        "ref": "a",
        "text": "[a1] The register lists site-36775000-00, site-36775000-01, site-36775000-alternate. [a2] 4680157: During the second visit, each child received a card with a picture of the garden. [a3] 4479196: The group met without a formal chair, since nobody had offered to lead the discussion. [a4] 5311688: People agreed to keep detailed records and come back before the end of the month. [a5] 365800 314597 3903869 8813074 885797 6815724 7128584 5597613 4120915 6513455 3953454 6945810 3087678 1156746"
      },
      {
        "ref": "b",
        "text": "[b1] The register lists site-36775000-03. [b2] It is open. [b3] The cabinet and the ledger are locked, and the noticeboard is covered. [b4] 9342555: At first, the application arrived in a sealed envelope that someone left by the main door. [b5] 2249045: During the second visit, each child received a card with a picture of the garden. [b6] 3971280 8069111 5543819 4874233 2897974 9806635 7654504 2087975 3236591 5847038 9915397 6899619 9349768 4700507 8389579 7829232"
      },
      {
        "ref": "c",
        "text": "[c1] The register lists site-36775000-02. [c2] 4329818: Once the shelves were empty, people brought the books down to the tram stop together. [c3] 4008975: Once the shelves were empty, people brought the books down to the tram stop together. [c4] 3630820: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. [c5] 1693326 9759267 3980140 4929019 9470497 7077826 3969480 3727622 672416 104714 8740230 7091307 7324240 4409792 103637 9716987"
      },
      {
        "ref": "d",
        "text": "[d1] The register lists site-36775000-03. [d2] 8424744: A month earlier, these changes would have seemed impossible to everyone in the room. [d3] 1327491: Older visitors wanted a bench beside the water so they could rest during the walk. [d4] 7319517: The manager cancelled the appointment and put the newspapers back on their original shelf. [d5] 701880: Once the shelves were empty, people brought the books down to the tram stop together. [d6] 1639504 9743264"
      },
      {
        "ref": "e",
        "text": "[e1] The register lists site-36775000-04. [e2] 9831775: Once the shelves were empty, people brought the books down to the tram stop together. [e3] 9733971: The manager cancelled the appointment and put the newspapers back on their original shelf. [e4] 6139863: Once the shelves were empty, people brought the books down to the tram stop together. [e5] 6357828 674010 214179 5497649 4033510 9436950 1790779 3694969 5976526 8001484 9727031 4406342 2159627 260926 5342848 585323 6717669"
      },
      {
        "ref": "f",
        "text": "[f1] The register lists site-36775000-05. [f2] 5098059: Older visitors wanted a bench beside the water so they could rest during the walk. [f3] 2039207: One director worried that changing the entrance would make the building harder to find. [f4] 6454775: The new assistant was patient with callers and always let them explain what had happened. [f5] 7840473 292490 8966237 4343529 94823 9984795 2156910 6812257 1262801 277520 4281782 1751806 8682796 8250004 2535277 3616344 6547303"
      },
      {
        "ref": "g",
        "text": "[g1] The register lists site-36775000-06. [g2] 986543: A month earlier, these changes would have seemed impossible to everyone in the room. [g3] 9946849: The manager cancelled the appointment and put the newspapers back on their original shelf. [g4] 4873389: Several neighbours hoped to share the equipment, although the old timetable made that hard. [g5] 129121: People agreed to keep detailed records and come back before the end of the month. [g6] 7566666 4460541 9261867"
      },
      {
        "ref": "h",
        "text": "[h1] The register lists site-36775000-07. [h2] 4090972: The manager cancelled the appointment and put the newspapers back on their original shelf. [h3] 2369811: The group met without a formal chair, since nobody had offered to lead the discussion. [h4] 1036235: The group met without a formal chair, since nobody had offered to lead the discussion. [h5] 9625199 4240967 7197035 4908954 2650948 4984227 612082 676660 3158333 6675784 7094366 6308070 7957738 5958489 3397148 9722798 8077938"
      },
      {
        "ref": "i",
        "text": "[i1] The register lists site-36775000-08. [i2] 8964543: One director worried that changing the entrance would make the building harder to find. [i3] 3153946: People agreed to keep detailed records and come back before the end of the month. [i4] 1613803: The new assistant was patient with callers and always let them explain what had happened. [i5] 7179333 2712280 2625054 9242457 5209136 2705518 1991521 3191478 8885701 8066252 6797701 2237424 3752757 7454104 861504 1715074 4194324"
      },
      {
        "ref": "j",
        "text": "[j1] The register lists site-36775000-09. [j2] 6091539: Once the shelves were empty, people brought the books down to the tram stop together. [j3] 4717458: People agreed to keep detailed records and come back before the end of the month. [j4] 1211895: A month earlier, these changes would have seemed impossible to everyone in the room. [j5] 5963126 1498071 5890008 850241 3650725 2515237 9890270 7718478 2607742 9375785 8136885 4715050 4874744 1021048 5901008 6030190 1085347"
      },
      {
        "ref": "k",
        "text": "[k1] The register lists site-36775000-10. [k2] 4902935: Before the holidays, the committee asked residents to write one observation on a postcard. [k3] 9867589: Several neighbours hoped to share the equipment, although the old timetable made that hard. [k4] 2685157: A month earlier, these changes would have seemed impossible to everyone in the room. [k5] 4722644: The new assistant was patient with callers and always let them explain what had happened. [k6] 6730152 2107371 1649703"
      }
    ],
    "passage_version": "210b81972fd92564e2985f2c0284162d643c5fc46e10a7595afe063f5e3fc5e7",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 79,
        "text": "The register lists site-36775000-00, site-36775000-01, site-36775000-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 80,
        "end": 170,
        "text": "4680157: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 171,
        "end": 266,
        "text": "4479196: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 267,
        "end": 357,
        "text": "5311688: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 358,
        "end": 466,
        "text": "365800 314597 3903869 8813074 885797 6815724 7128584 5597613 4120915 6513455 3953454 6945810 3087678 1156746"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 36,
        "text": "The register lists site-36775000-03."
      },
      {
        "id": "b2",
        "paragraph": "b",
        "start": 37,
        "end": 48,
        "text": "It is open."
      },
      {
        "id": "b3",
        "paragraph": "b",
        "start": 49,
        "end": 119,
        "text": "The cabinet and the ledger are locked, and the noticeboard is covered."
      },
      {
        "id": "b4",
        "paragraph": "b",
        "start": 120,
        "end": 219,
        "text": "9342555: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 220,
        "end": 310,
        "text": "2249045: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 311,
        "end": 438,
        "text": "3971280 8069111 5543819 4874233 2897974 9806635 7654504 2087975 3236591 5847038 9915397 6899619 9349768 4700507 8389579 7829232"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 36,
        "text": "The register lists site-36775000-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 37,
        "end": 131,
        "text": "4329818: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 132,
        "end": 226,
        "text": "4008975: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 227,
        "end": 325,
        "text": "3630820: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 326,
        "end": 450,
        "text": "1693326 9759267 3980140 4929019 9470497 7077826 3969480 3727622 672416 104714 8740230 7091307 7324240 4409792 103637 9716987"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 36,
        "text": "The register lists site-36775000-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 37,
        "end": 130,
        "text": "8424744: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 131,
        "end": 222,
        "text": "1327491: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 223,
        "end": 322,
        "text": "7319517: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 323,
        "end": 416,
        "text": "701880: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "d6",
        "paragraph": "d",
        "start": 417,
        "end": 432,
        "text": "1639504 9743264"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 36,
        "text": "The register lists site-36775000-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 37,
        "end": 131,
        "text": "9831775: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 132,
        "end": 231,
        "text": "9733971: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 232,
        "end": 326,
        "text": "6139863: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 327,
        "end": 458,
        "text": "6357828 674010 214179 5497649 4033510 9436950 1790779 3694969 5976526 8001484 9727031 4406342 2159627 260926 5342848 585323 6717669"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 36,
        "text": "The register lists site-36775000-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 37,
        "end": 128,
        "text": "5098059: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 129,
        "end": 225,
        "text": "2039207: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 226,
        "end": 324,
        "text": "6454775: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 325,
        "end": 456,
        "text": "7840473 292490 8966237 4343529 94823 9984795 2156910 6812257 1262801 277520 4281782 1751806 8682796 8250004 2535277 3616344 6547303"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 36,
        "text": "The register lists site-36775000-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 37,
        "end": 129,
        "text": "986543: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 130,
        "end": 229,
        "text": "9946849: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 230,
        "end": 330,
        "text": "4873389: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 331,
        "end": 420,
        "text": "129121: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "start": 421,
        "end": 444,
        "text": "7566666 4460541 9261867"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 36,
        "text": "The register lists site-36775000-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 37,
        "end": 136,
        "text": "4090972: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 137,
        "end": 232,
        "text": "2369811: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 233,
        "end": 328,
        "text": "1036235: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 329,
        "end": 462,
        "text": "9625199 4240967 7197035 4908954 2650948 4984227 612082 676660 3158333 6675784 7094366 6308070 7957738 5958489 3397148 9722798 8077938"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 36,
        "text": "The register lists site-36775000-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 37,
        "end": 133,
        "text": "8964543: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 134,
        "end": 224,
        "text": "3153946: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 225,
        "end": 323,
        "text": "1613803: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 324,
        "end": 458,
        "text": "7179333 2712280 2625054 9242457 5209136 2705518 1991521 3191478 8885701 8066252 6797701 2237424 3752757 7454104 861504 1715074 4194324"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "start": 0,
        "end": 36,
        "text": "The register lists site-36775000-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "start": 37,
        "end": 131,
        "text": "6091539: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "start": 132,
        "end": 222,
        "text": "4717458: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "start": 223,
        "end": 316,
        "text": "1211895: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "start": 317,
        "end": 451,
        "text": "5963126 1498071 5890008 850241 3650725 2515237 9890270 7718478 2607742 9375785 8136885 4715050 4874744 1021048 5901008 6030190 1085347"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "start": 0,
        "end": 36,
        "text": "The register lists site-36775000-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "start": 37,
        "end": 136,
        "text": "4902935: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "start": 137,
        "end": 237,
        "text": "9867589: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "start": 238,
        "end": 331,
        "text": "2685157: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "start": 332,
        "end": 430,
        "text": "4722644: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "k6",
        "paragraph": "k",
        "start": 431,
        "end": 454,
        "text": "6730152 2107371 1649703"
      }
    ],
    "fixed_visible_text": [
      "What site-36775000 detail appears at number 2?",
      "What site-36775000 detail appears at number 3?",
      "What site-36775000 detail appears at number 4?",
      "What site-36775000 detail appears at number 5?",
      "What site-36775000 detail appears at number 6?",
      "What site-36775000 detail appears at number 7?",
      "What site-36775000 detail appears at number 8?",
      "What site-36775000 detail appears at number 9?",
      "What site-36775000 detail appears at number 10?",
      "Detail 3 choice a",
      "Detail 3 choice b",
      "Detail 3 choice c",
      "Detail 3 choice d",
      "The register",
      "The cabinet",
      "the ledger",
      "the noticeboard",
      "Detail 5 choice a",
      "Detail 5 choice b",
      "Detail 5 choice c",
      "Detail 5 choice d",
      "Detail 9 choice a",
      "Detail 9 choice b",
      "Detail 9 choice c",
      "Detail 9 choice d",
      "Detail 10 choice a",
      "Detail 10 choice b",
      "Detail 10 choice c",
      "Detail 10 choice d",
      "Complete the task.",
      "Endings option a",
      "Endings option b",
      "Endings option c",
      "Endings option d"
    ]
  }
}
```

### 2026-12-31 04:08:06 +0330 · refine · decoded-response

[Event 91](events/000091-20261231-040806+0330-refine-decoded-response.json)

```
{
  "questions": {
    "q-a-1": {
      "slot": "q-a-1",
      "prompt": "Which auxiliary record is listed? Give the full detail on attempt 2.",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-36775000-alternate"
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
            "text": "site-36775000-alternate"
          }
        ]
      }
    }
  }
}
```

### 2026-12-31 04:08:06 +0330 · refine · validated-response

[Event 92](events/000092-20261231-040806+0330-refine-validated-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "site-36775000",
      "paragraphs": [
        {
          "ref": "a",
          "text": "The register lists site-36775000-00, site-36775000-01, site-36775000-alternate. 4680157: During the second visit, each child received a card with a picture of the garden. 4479196: The group met without a formal chair, since nobody had offered to lead the discussion. 5311688: People agreed to keep detailed records and come back before the end of the month. 365800 314597 3903869 8813074 885797 6815724 7128584 5597613 4120915 6513455 3953454 6945810 3087678 1156746"
        },
        {
          "ref": "b",
          "text": "The register lists site-36775000-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 9342555: At first, the application arrived in a sealed envelope that someone left by the main door. 2249045: During the second visit, each child received a card with a picture of the garden. 3971280 8069111 5543819 4874233 2897974 9806635 7654504 2087975 3236591 5847038 9915397 6899619 9349768 4700507 8389579 7829232"
        },
        {
          "ref": "c",
          "text": "The register lists site-36775000-02. 4329818: Once the shelves were empty, people brought the books down to the tram stop together. 4008975: Once the shelves were empty, people brought the books down to the tram stop together. 3630820: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 1693326 9759267 3980140 4929019 9470497 7077826 3969480 3727622 672416 104714 8740230 7091307 7324240 4409792 103637 9716987"
        },
        {
          "ref": "d",
          "text": "The register lists site-36775000-03. 8424744: A month earlier, these changes would have seemed impossible to everyone in the room. 1327491: Older visitors wanted a bench beside the water so they could rest during the walk. 7319517: The manager cancelled the appointment and put the newspapers back on their original shelf. 701880: Once the shelves were empty, people brought the books down to the tram stop together. 1639504 9743264"
        },
        {
          "ref": "e",
          "text": "The register lists site-36775000-04. 9831775: Once the shelves were empty, people brought the books down to the tram stop together. 9733971: The manager cancelled the appointment and put the newspapers back on their original shelf. 6139863: Once the shelves were empty, people brought the books down to the tram stop together. 6357828 674010 214179 5497649 4033510 9436950 1790779 3694969 5976526 8001484 9727031 4406342 2159627 260926 5342848 585323 6717669"
        },
        {
          "ref": "f",
          "text": "The register lists site-36775000-05. 5098059: Older visitors wanted a bench beside the water so they could rest during the walk. 2039207: One director worried that changing the entrance would make the building harder to find. 6454775: The new assistant was patient with callers and always let them explain what had happened. 7840473 292490 8966237 4343529 94823 9984795 2156910 6812257 1262801 277520 4281782 1751806 8682796 8250004 2535277 3616344 6547303"
        },
        {
          "ref": "g",
          "text": "The register lists site-36775000-06. 986543: A month earlier, these changes would have seemed impossible to everyone in the room. 9946849: The manager cancelled the appointment and put the newspapers back on their original shelf. 4873389: Several neighbours hoped to share the equipment, although the old timetable made that hard. 129121: People agreed to keep detailed records and come back before the end of the month. 7566666 4460541 9261867"
        },
        {
          "ref": "h",
          "text": "The register lists site-36775000-07. 4090972: The manager cancelled the appointment and put the newspapers back on their original shelf. 2369811: The group met without a formal chair, since nobody had offered to lead the discussion. 1036235: The group met without a formal chair, since nobody had offered to lead the discussion. 9625199 4240967 7197035 4908954 2650948 4984227 612082 676660 3158333 6675784 7094366 6308070 7957738 5958489 3397148 9722798 8077938"
        },
        {
          "ref": "i",
          "text": "The register lists site-36775000-08. 8964543: One director worried that changing the entrance would make the building harder to find. 3153946: People agreed to keep detailed records and come back before the end of the month. 1613803: The new assistant was patient with callers and always let them explain what had happened. 7179333 2712280 2625054 9242457 5209136 2705518 1991521 3191478 8885701 8066252 6797701 2237424 3752757 7454104 861504 1715074 4194324"
        },
        {
          "ref": "j",
          "text": "The register lists site-36775000-09. 6091539: Once the shelves were empty, people brought the books down to the tram stop together. 4717458: People agreed to keep detailed records and come back before the end of the month. 1211895: A month earlier, these changes would have seemed impossible to everyone in the room. 5963126 1498071 5890008 850241 3650725 2515237 9890270 7718478 2607742 9375785 8136885 4715050 4874744 1021048 5901008 6030190 1085347"
        },
        {
          "ref": "k",
          "text": "The register lists site-36775000-10. 4902935: Before the holidays, the committee asked residents to write one observation on a postcard. 9867589: Several neighbours hoped to share the equipment, although the old timetable made that hard. 2685157: A month earlier, these changes would have seemed impossible to everyone in the room. 4722644: The new assistant was patient with callers and always let them explain what had happened. 6730152 2107371 1649703"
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
      "prompt": "Which auxiliary record is listed? Give the full detail on attempt 2.",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-36775000-alternate"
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
            "text": "site-36775000-alternate",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-2",
      "prompt": "What site-36775000 detail appears at number 2?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-36775000-01"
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
            "text": "site-36775000-01",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-3",
      "prompt": "What site-36775000 detail appears at number 3?",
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
            "text": "site-36775000-02",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-4",
      "prompt": "What site-36775000 detail appears at number 4?",
      "justification": "Fixture",
      "family": "REFERENCE_IDENTIFICATION",
      "candidate_id": "s-04cd007b91b656a60a503d554f51bf",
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
      "prompt": "What site-36775000 detail appears at number 5?",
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
            "text": "site-36775000-04",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "g",
            "text": "The register lists site-36775000-06",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-6",
      "prompt": "What site-36775000 detail appears at number 6?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "site-36775000-05",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-7",
      "prompt": "What site-36775000 detail appears at number 7?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-36775000-06",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-8",
      "prompt": "What site-36775000 detail appears at number 8?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-36775000-07",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-9",
      "prompt": "What site-36775000 detail appears at number 9?",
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
            "text": "site-36775000-08",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-10",
      "prompt": "What site-36775000 detail appears at number 10?",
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
            "text": "site-36775000-09",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "a",
            "text": "The register lists site-36775000-00, site-36775000-01, site-36775000-alternate",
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

### 2026-12-31 04:08:06 +0330 · refine · refinement-validated

[Event 96](events/000096-20261231-040806+0330-refine-refinement-validated.json)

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
        "prompt": "What site-36775000 detail appears at number 1? Give the full detail on attempt 1.",
        "justification": "Fixture",
        "family": "SHORT_ANSWER",
        "answer": [
          "site-36775000-00"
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
              "text": "site-36775000-00",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      "after": {
        "slot": "q-a-1",
        "prompt": "Which auxiliary record is listed? Give the full detail on attempt 2.",
        "justification": "Fixture",
        "family": "SHORT_ANSWER",
        "answer": [
          "site-36775000-alternate"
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
              "text": "site-36775000-alternate",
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
  "frozen_passage_fingerprint": "c5798e7c7e04d7b6993dfecb46642789fafcdfe986c87d80472e6e8583b271f4",
  "requires_fresh_review": true
}
```

### 2026-12-31 04:08:07 +0330 · refine · fresh-review-decision

[Event 112](events/000112-20261231-040807+0330-refine-fresh-review-decision.json)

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
  "blueprint_hash": "daa98d62b2df40e601e7099f0b3b4416a98a096ff0612846ae99b0d13a3c22f8",
  "completed": "2026-12-31 04:08:07 +0330",
  "last_completed_stage": "approval",
  "final_rejection_reason": "Not available",
  "retry_number": 0,
  "recovery_count": 0,
  "inference_operations_started": 10,
  "generation_started_at": "2026-12-31T00:38:02.359839Z",
  "generation_completed_at": "2026-12-31T00:38:07.494570Z",
  "generation_duration_ms": 5124,
  "generation_duration_seconds": 5.124,
  "reason": null,
  "chain_operations": 10,
  "elapsed_ms": 5299,
  "usage": {
    "operations": 10,
    "requests_attempted": 0,
    "responses_received": 0,
    "validation_failures": 0,
    "total_tokens": {
      "sum": 100,
      "observations": 10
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
    "review_draft": "passed",
    "review_assembly": "passed",
    "review": "passed",
    "duplicate_check": "passed",
    "bank_acceptance": "passed"
  },
  "adjudication_by_rule": {},
  "adjudication_outcomes": {},
  "reported_cost": "Not available"
}
```
