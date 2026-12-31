# Reading attempt

## Attempt overview

Created 2026-12-31 04:29:27 +0330 (Asia/Tehran). Noted status: approved.

```
{
  "logging_schema_version": 1,
  "attempt_id": "f868f97e-4a79-465e-85a9-169f962ecf73",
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
  "session_id": "732e29f8-1f54-496d-a884-013ce6859c19",
  "provider_and_model": {
    "provider": "injected"
  }
}
```

[Timeline](timeline.md) · [Attempt metadata](attempt.json)

## Generation configuration

### 2026-12-31 04:29:27 +0330 · configuration · assessment-contract

[Event 2](events/000002-20261231-042927+0330-configuration-assessment-contract.json)

```
{
  "module_id": "db052287-577b-4d16-8bb4-07582c4f0ffe",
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
    "deadline_at": "2026-12-31T01:14:27.336000+00:00"
  }
}
```

### 2026-12-31 04:29:29 +0330 · configuration · assessment-contract

[Event 62](events/000062-20261231-042929+0330-configuration-assessment-contract.json)

```
{
  "module_id": "e05bb915-1948-484f-a3d8-25876809de50",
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
    "deadline_at": "2026-12-31T01:14:27.336000+00:00"
  }
}
```

### 2026-12-31 04:29:30 +0330 · configuration · assessment-contract

[Event 92](events/000092-20261231-042930+0330-configuration-assessment-contract.json)

```
{
  "module_id": "6068c0b4-2603-4bc0-a1de-f131a5ff575b",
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
    "deadline_at": "2026-12-31T01:14:27.336000+00:00"
  }
}
```

## Passage generation

### 2026-12-31 04:29:27 +0330 · passage · operation-started

[Event 5](events/000005-20261231-042927+0330-passage-operation-started.json)

```
{
  "module_id": "db052287-577b-4d16-8bb4-07582c4f0ffe",
  "operation": "generate",
  "request": {
    "_candidate_id": "db052287-577b-4d16-8bb4-07582c4f0ffe",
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

### 2026-12-31 04:29:27 +0330 · passage · decoded-response

[Event 6](events/000006-20261231-042927+0330-passage-decoded-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "site-56984822",
      "paragraphs": [
        {
          "ref": "a",
          "text": "The register lists site-56984822-00, site-56984822-01, site-56984822-alternate. 5418709: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 7969275: People agreed to keep detailed records and come back before the end of the month. 5629225: Before the holidays, the committee asked residents to write one observation on a postcard. 1486194 4455491 8297626 8013215 5103002 1473106 3630318 4786314 4845261 7600024 4581726 4430520 8874489 2854528 7243155"
        },
        {
          "ref": "b",
          "text": "The register lists site-56984822-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 8558900: A month earlier, these changes would have seemed impossible to everyone in the room. 8364670: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9571227: After lunch, visitors could examine the notes next to the window near the staircase. 7813968 7887265 6685705 5882540"
        },
        {
          "ref": "c",
          "text": "The register lists site-56984822-02. 4742866: When the rain stopped, the younger volunteers carried every box back inside. 8837938: Before the holidays, the committee asked residents to write one observation on a postcard. 8242111: The manager cancelled the appointment and put the newspapers back on their original shelf. 7869067: During the second visit, each child received a card with a picture of the garden. 7072591 2634786 8878490 9506364 9184885"
        },
        {
          "ref": "d",
          "text": "The register lists site-56984822-03. 3380002: Once the shelves were empty, people brought the books down to the tram stop together. 8969515: The night staff disagreed with the decision and asked the director to leave the gate open. 4678201: The group met without a formal chair, since nobody had offered to lead the discussion. 8688997 4395764 9650753 425898 1982830 9911393 9765857 6494315 6855193 4554396 2298965 6833738 1872130 3473604 4195372"
        },
        {
          "ref": "e",
          "text": "The register lists site-56984822-04. 3923366: At first, the application arrived in a sealed envelope that someone left by the main door. 5252191: Older visitors wanted a bench beside the water so they could rest during the walk. 2808890: At first, the application arrived in a sealed envelope that someone left by the main door. 746723 149131 3937263 1016266 7978373 2485690 1536308 3993321 2356483 9193932 3136968 1301410 5837015 5179343"
        },
        {
          "ref": "f",
          "text": "The register lists site-56984822-05. 5379454: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 8576459: After lunch, visitors could examine the notes next to the window near the staircase. 2371850: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 5896740 6825265 4533899 1590897 852842 5061257 1109568 9439373 7728397 6719695 1156338 4955884 1413866 5572442 8784706 8480682 7235493"
        },
        {
          "ref": "g",
          "text": "The register lists site-56984822-06. 5805719: The night staff disagreed with the decision and asked the director to leave the gate open. 2784201: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3407764: People agreed to keep detailed records and come back before the end of the month. 7865085 9107293 9766618 6411550 2330783 6461908 446368 7924320 5070253 5122240 7346936 4902635 7566996 1704109 2400104 4077104"
        },
        {
          "ref": "h",
          "text": "The register lists site-56984822-07. 3010424: After lunch, visitors could examine the notes next to the window near the staircase. 8945763: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 5461484: A month earlier, these changes would have seemed impossible to everyone in the room. 7813003: Older visitors wanted a bench beside the water so they could rest during the walk. 8770936 3610835"
        },
        {
          "ref": "i",
          "text": "The register lists site-56984822-08. 2305133: The night staff disagreed with the decision and asked the director to leave the gate open. 4404705: Several neighbours hoped to share the equipment, although the old timetable made that hard. 1912990: The manager cancelled the appointment and put the newspapers back on their original shelf. 4723442 7256605 4386626 6228250 4424233 1380654 1067224 6687134 154579 7677568 8596842 4915246 7201747 1411026 5977478 141832 8152784"
        },
        {
          "ref": "j",
          "text": "The register lists site-56984822-09. 4416237: The group met without a formal chair, since nobody had offered to lead the discussion. 370245: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3289274: The night staff disagreed with the decision and asked the director to leave the gate open. 3519805 5537555 4602211 1129861 1875803 202970 8779732 5726125 9928100 5659849 758985 6771632 7769705 9151003 9655626 1806903"
        },
        {
          "ref": "k",
          "text": "The register lists site-56984822-10. 7493719: After lunch, visitors could examine the notes next to the window near the staircase. 7931055: The new assistant was patient with callers and always let them explain what had happened. 731594: At first, the application arrived in a sealed envelope that someone left by the main door. 3722226 761055 2577386 8491873 6296386 5165966 121344 7233076 4421533 3596079 737788 8726107 2561122 9644082 7324141 4378089"
        }
      ]
    }
  ]
}
```

### 2026-12-31 04:29:27 +0330 · passage · validated-response

[Event 7](events/000007-20261231-042927+0330-passage-validated-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "site-56984822",
      "paragraphs": [
        {
          "ref": "a",
          "text": "The register lists site-56984822-00, site-56984822-01, site-56984822-alternate. 5418709: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 7969275: People agreed to keep detailed records and come back before the end of the month. 5629225: Before the holidays, the committee asked residents to write one observation on a postcard. 1486194 4455491 8297626 8013215 5103002 1473106 3630318 4786314 4845261 7600024 4581726 4430520 8874489 2854528 7243155"
        },
        {
          "ref": "b",
          "text": "The register lists site-56984822-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 8558900: A month earlier, these changes would have seemed impossible to everyone in the room. 8364670: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9571227: After lunch, visitors could examine the notes next to the window near the staircase. 7813968 7887265 6685705 5882540"
        },
        {
          "ref": "c",
          "text": "The register lists site-56984822-02. 4742866: When the rain stopped, the younger volunteers carried every box back inside. 8837938: Before the holidays, the committee asked residents to write one observation on a postcard. 8242111: The manager cancelled the appointment and put the newspapers back on their original shelf. 7869067: During the second visit, each child received a card with a picture of the garden. 7072591 2634786 8878490 9506364 9184885"
        },
        {
          "ref": "d",
          "text": "The register lists site-56984822-03. 3380002: Once the shelves were empty, people brought the books down to the tram stop together. 8969515: The night staff disagreed with the decision and asked the director to leave the gate open. 4678201: The group met without a formal chair, since nobody had offered to lead the discussion. 8688997 4395764 9650753 425898 1982830 9911393 9765857 6494315 6855193 4554396 2298965 6833738 1872130 3473604 4195372"
        },
        {
          "ref": "e",
          "text": "The register lists site-56984822-04. 3923366: At first, the application arrived in a sealed envelope that someone left by the main door. 5252191: Older visitors wanted a bench beside the water so they could rest during the walk. 2808890: At first, the application arrived in a sealed envelope that someone left by the main door. 746723 149131 3937263 1016266 7978373 2485690 1536308 3993321 2356483 9193932 3136968 1301410 5837015 5179343"
        },
        {
          "ref": "f",
          "text": "The register lists site-56984822-05. 5379454: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 8576459: After lunch, visitors could examine the notes next to the window near the staircase. 2371850: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 5896740 6825265 4533899 1590897 852842 5061257 1109568 9439373 7728397 6719695 1156338 4955884 1413866 5572442 8784706 8480682 7235493"
        },
        {
          "ref": "g",
          "text": "The register lists site-56984822-06. 5805719: The night staff disagreed with the decision and asked the director to leave the gate open. 2784201: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3407764: People agreed to keep detailed records and come back before the end of the month. 7865085 9107293 9766618 6411550 2330783 6461908 446368 7924320 5070253 5122240 7346936 4902635 7566996 1704109 2400104 4077104"
        },
        {
          "ref": "h",
          "text": "The register lists site-56984822-07. 3010424: After lunch, visitors could examine the notes next to the window near the staircase. 8945763: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 5461484: A month earlier, these changes would have seemed impossible to everyone in the room. 7813003: Older visitors wanted a bench beside the water so they could rest during the walk. 8770936 3610835"
        },
        {
          "ref": "i",
          "text": "The register lists site-56984822-08. 2305133: The night staff disagreed with the decision and asked the director to leave the gate open. 4404705: Several neighbours hoped to share the equipment, although the old timetable made that hard. 1912990: The manager cancelled the appointment and put the newspapers back on their original shelf. 4723442 7256605 4386626 6228250 4424233 1380654 1067224 6687134 154579 7677568 8596842 4915246 7201747 1411026 5977478 141832 8152784"
        },
        {
          "ref": "j",
          "text": "The register lists site-56984822-09. 4416237: The group met without a formal chair, since nobody had offered to lead the discussion. 370245: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3289274: The night staff disagreed with the decision and asked the director to leave the gate open. 3519805 5537555 4602211 1129861 1875803 202970 8779732 5726125 9928100 5659849 758985 6771632 7769705 9151003 9655626 1806903"
        },
        {
          "ref": "k",
          "text": "The register lists site-56984822-10. 7493719: After lunch, visitors could examine the notes next to the window near the staircase. 7931055: The new assistant was patient with callers and always let them explain what had happened. 731594: At first, the application arrived in a sealed envelope that someone left by the main door. 3722226 761055 2577386 8491873 6296386 5165966 121344 7233076 4421533 3596079 737788 8726107 2561122 9644082 7324141 4378089"
        }
      ]
    }
  ]
}
```

### 2026-12-31 04:29:27 +0330 · passage · passage-validation

[Event 9](events/000009-20261231-042927+0330-passage-passage-validation.json)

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

### 2026-12-31 04:29:27 +0330 · passage_suitability · operation-started

[Event 11](events/000011-20261231-042927+0330-passage_suitability-operation-started.json)

```
{
  "module_id": "db052287-577b-4d16-8bb4-07582c4f0ffe",
  "operation": "generate",
  "request": {
    "passage_version": "2685210c123f633fbed89d8d059e34d9c1410efc355b63772c3eb1945f202fa1",
    "title": "site-56984822",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "text": "The register lists site-56984822-00, site-56984822-01, site-56984822-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "text": "5418709: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "text": "7969275: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "text": "5629225: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "text": "1486194 4455491 8297626 8013215 5103002 1473106 3630318 4786314 4845261 7600024 4581726 4430520 8874489 2854528 7243155"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "text": "The register lists site-56984822-03."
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
        "text": "8558900: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "text": "8364670: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "text": "9571227: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "text": "7813968 7887265 6685705 5882540"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "text": "The register lists site-56984822-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "text": "4742866: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "text": "8837938: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "text": "8242111: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "text": "7869067: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "text": "7072591 2634786 8878490 9506364 9184885"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "text": "The register lists site-56984822-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "text": "3380002: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "text": "8969515: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "text": "4678201: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "text": "8688997 4395764 9650753 425898 1982830 9911393 9765857 6494315 6855193 4554396 2298965 6833738 1872130 3473604 4195372"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "text": "The register lists site-56984822-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "text": "3923366: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "text": "5252191: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "text": "2808890: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "text": "746723 149131 3937263 1016266 7978373 2485690 1536308 3993321 2356483 9193932 3136968 1301410 5837015 5179343"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "text": "The register lists site-56984822-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "text": "5379454: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "text": "8576459: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "text": "2371850: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "text": "5896740 6825265 4533899 1590897 852842 5061257 1109568 9439373 7728397 6719695 1156338 4955884 1413866 5572442 8784706 8480682 7235493"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "text": "The register lists site-56984822-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "text": "5805719: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "text": "2784201: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "text": "3407764: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "text": "7865085 9107293 9766618 6411550 2330783 6461908 446368 7924320 5070253 5122240 7346936 4902635 7566996 1704109 2400104 4077104"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "text": "The register lists site-56984822-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "text": "3010424: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "text": "8945763: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "text": "5461484: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "text": "7813003: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "text": "8770936 3610835"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "text": "The register lists site-56984822-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "text": "2305133: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "text": "4404705: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "text": "1912990: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "text": "4723442 7256605 4386626 6228250 4424233 1380654 1067224 6687134 154579 7677568 8596842 4915246 7201747 1411026 5977478 141832 8152784"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "text": "The register lists site-56984822-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "text": "4416237: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "text": "370245: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "text": "3289274: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "text": "3519805 5537555 4602211 1129861 1875803 202970 8779732 5726125 9928100 5659849 758985 6771632 7769705 9151003 9655626 1806903"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "text": "The register lists site-56984822-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "text": "7493719: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "text": "7931055: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "text": "731594: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "text": "3722226 761055 2577386 8491873 6296386 5165966 121344 7233076 4421533 3596079 737788 8726107 2561122 9644082 7324141 4378089"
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
        "title": "site-56984822",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-56984822-00, site-56984822-01, site-56984822-alternate. 5418709: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 7969275: People agreed to keep detailed records and come back before the end of the month. 5629225: Before the holidays, the committee asked residents to write one observation on a postcard. 1486194 4455491 8297626 8013215 5103002 1473106 3630318 4786314 4845261 7600024 4581726 4430520 8874489 2854528 7243155"
          },
          {
            "ref": "b",
            "text": "The register lists site-56984822-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 8558900: A month earlier, these changes would have seemed impossible to everyone in the room. 8364670: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9571227: After lunch, visitors could examine the notes next to the window near the staircase. 7813968 7887265 6685705 5882540"
          },
          {
            "ref": "c",
            "text": "The register lists site-56984822-02. 4742866: When the rain stopped, the younger volunteers carried every box back inside. 8837938: Before the holidays, the committee asked residents to write one observation on a postcard. 8242111: The manager cancelled the appointment and put the newspapers back on their original shelf. 7869067: During the second visit, each child received a card with a picture of the garden. 7072591 2634786 8878490 9506364 9184885"
          },
          {
            "ref": "d",
            "text": "The register lists site-56984822-03. 3380002: Once the shelves were empty, people brought the books down to the tram stop together. 8969515: The night staff disagreed with the decision and asked the director to leave the gate open. 4678201: The group met without a formal chair, since nobody had offered to lead the discussion. 8688997 4395764 9650753 425898 1982830 9911393 9765857 6494315 6855193 4554396 2298965 6833738 1872130 3473604 4195372"
          },
          {
            "ref": "e",
            "text": "The register lists site-56984822-04. 3923366: At first, the application arrived in a sealed envelope that someone left by the main door. 5252191: Older visitors wanted a bench beside the water so they could rest during the walk. 2808890: At first, the application arrived in a sealed envelope that someone left by the main door. 746723 149131 3937263 1016266 7978373 2485690 1536308 3993321 2356483 9193932 3136968 1301410 5837015 5179343"
          },
          {
            "ref": "f",
            "text": "The register lists site-56984822-05. 5379454: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 8576459: After lunch, visitors could examine the notes next to the window near the staircase. 2371850: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 5896740 6825265 4533899 1590897 852842 5061257 1109568 9439373 7728397 6719695 1156338 4955884 1413866 5572442 8784706 8480682 7235493"
          },
          {
            "ref": "g",
            "text": "The register lists site-56984822-06. 5805719: The night staff disagreed with the decision and asked the director to leave the gate open. 2784201: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3407764: People agreed to keep detailed records and come back before the end of the month. 7865085 9107293 9766618 6411550 2330783 6461908 446368 7924320 5070253 5122240 7346936 4902635 7566996 1704109 2400104 4077104"
          },
          {
            "ref": "h",
            "text": "The register lists site-56984822-07. 3010424: After lunch, visitors could examine the notes next to the window near the staircase. 8945763: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 5461484: A month earlier, these changes would have seemed impossible to everyone in the room. 7813003: Older visitors wanted a bench beside the water so they could rest during the walk. 8770936 3610835"
          },
          {
            "ref": "i",
            "text": "The register lists site-56984822-08. 2305133: The night staff disagreed with the decision and asked the director to leave the gate open. 4404705: Several neighbours hoped to share the equipment, although the old timetable made that hard. 1912990: The manager cancelled the appointment and put the newspapers back on their original shelf. 4723442 7256605 4386626 6228250 4424233 1380654 1067224 6687134 154579 7677568 8596842 4915246 7201747 1411026 5977478 141832 8152784"
          },
          {
            "ref": "j",
            "text": "The register lists site-56984822-09. 4416237: The group met without a formal chair, since nobody had offered to lead the discussion. 370245: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3289274: The night staff disagreed with the decision and asked the director to leave the gate open. 3519805 5537555 4602211 1129861 1875803 202970 8779732 5726125 9928100 5659849 758985 6771632 7769705 9151003 9655626 1806903"
          },
          {
            "ref": "k",
            "text": "The register lists site-56984822-10. 7493719: After lunch, visitors could examine the notes next to the window near the staircase. 7931055: The new assistant was patient with callers and always let them explain what had happened. 731594: At first, the application arrived in a sealed envelope that someone left by the main door. 3722226 761055 2577386 8491873 6296386 5165966 121344 7233076 4421533 3596079 737788 8726107 2561122 9644082 7324141 4378089"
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

### 2026-12-31 04:29:27 +0330 · passage_suitability · decoded-response

[Event 12](events/000012-20261231-042927+0330-passage_suitability-decoded-response.json)

```
{
  "passage_version": "2685210c123f633fbed89d8d059e34d9c1410efc355b63772c3eb1945f202fa1",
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

### 2026-12-31 04:29:27 +0330 · passage_suitability · validated-response

[Event 13](events/000013-20261231-042927+0330-passage_suitability-validated-response.json)

```
{
  "passage_version": "2685210c123f633fbed89d8d059e34d9c1410efc355b63772c3eb1945f202fa1",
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

### 2026-12-31 04:29:27 +0330 · passage_suitability · suitability-record-validation

[Event 15](events/000015-20261231-042927+0330-passage_suitability-suitability-record-validation.json)

```
{
  "attempt": 1,
  "passage_version": "2685210c123f633fbed89d8d059e34d9c1410efc355b63772c3eb1945f202fa1",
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

### 2026-12-31 04:29:27 +0330 · passage_suitability · suitability-disposition

[Event 16](events/000016-20261231-042927+0330-passage_suitability-suitability-disposition.json)

```
{
  "passage_version": "2685210c123f633fbed89d8d059e34d9c1410efc355b63772c3eb1945f202fa1",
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

### 2026-12-31 04:29:28 +0330 · passage · passage-retained

[Event 31](events/000031-20261231-042928+0330-passage-passage-retained.json)

```
{
  "passage_version": "2685210c123f633fbed89d8d059e34d9c1410efc355b63772c3eb1945f202fa1",
  "reason": "approved_opportunities_satisfy_blueprint"
}
```

### 2026-12-31 04:29:28 +0330 · passage · passage-frozen

[Event 33](events/000033-20261231-042928+0330-passage-passage-frozen.json)

```
[
  {
    "slot": "passage-a",
    "title": "site-56984822",
    "paragraphs": [
      {
        "ref": "a",
        "text": "The register lists site-56984822-00, site-56984822-01, site-56984822-alternate. 5418709: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 7969275: People agreed to keep detailed records and come back before the end of the month. 5629225: Before the holidays, the committee asked residents to write one observation on a postcard. 1486194 4455491 8297626 8013215 5103002 1473106 3630318 4786314 4845261 7600024 4581726 4430520 8874489 2854528 7243155"
      },
      {
        "ref": "b",
        "text": "The register lists site-56984822-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 8558900: A month earlier, these changes would have seemed impossible to everyone in the room. 8364670: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9571227: After lunch, visitors could examine the notes next to the window near the staircase. 7813968 7887265 6685705 5882540"
      },
      {
        "ref": "c",
        "text": "The register lists site-56984822-02. 4742866: When the rain stopped, the younger volunteers carried every box back inside. 8837938: Before the holidays, the committee asked residents to write one observation on a postcard. 8242111: The manager cancelled the appointment and put the newspapers back on their original shelf. 7869067: During the second visit, each child received a card with a picture of the garden. 7072591 2634786 8878490 9506364 9184885"
      },
      {
        "ref": "d",
        "text": "The register lists site-56984822-03. 3380002: Once the shelves were empty, people brought the books down to the tram stop together. 8969515: The night staff disagreed with the decision and asked the director to leave the gate open. 4678201: The group met without a formal chair, since nobody had offered to lead the discussion. 8688997 4395764 9650753 425898 1982830 9911393 9765857 6494315 6855193 4554396 2298965 6833738 1872130 3473604 4195372"
      },
      {
        "ref": "e",
        "text": "The register lists site-56984822-04. 3923366: At first, the application arrived in a sealed envelope that someone left by the main door. 5252191: Older visitors wanted a bench beside the water so they could rest during the walk. 2808890: At first, the application arrived in a sealed envelope that someone left by the main door. 746723 149131 3937263 1016266 7978373 2485690 1536308 3993321 2356483 9193932 3136968 1301410 5837015 5179343"
      },
      {
        "ref": "f",
        "text": "The register lists site-56984822-05. 5379454: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 8576459: After lunch, visitors could examine the notes next to the window near the staircase. 2371850: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 5896740 6825265 4533899 1590897 852842 5061257 1109568 9439373 7728397 6719695 1156338 4955884 1413866 5572442 8784706 8480682 7235493"
      },
      {
        "ref": "g",
        "text": "The register lists site-56984822-06. 5805719: The night staff disagreed with the decision and asked the director to leave the gate open. 2784201: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3407764: People agreed to keep detailed records and come back before the end of the month. 7865085 9107293 9766618 6411550 2330783 6461908 446368 7924320 5070253 5122240 7346936 4902635 7566996 1704109 2400104 4077104"
      },
      {
        "ref": "h",
        "text": "The register lists site-56984822-07. 3010424: After lunch, visitors could examine the notes next to the window near the staircase. 8945763: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 5461484: A month earlier, these changes would have seemed impossible to everyone in the room. 7813003: Older visitors wanted a bench beside the water so they could rest during the walk. 8770936 3610835"
      },
      {
        "ref": "i",
        "text": "The register lists site-56984822-08. 2305133: The night staff disagreed with the decision and asked the director to leave the gate open. 4404705: Several neighbours hoped to share the equipment, although the old timetable made that hard. 1912990: The manager cancelled the appointment and put the newspapers back on their original shelf. 4723442 7256605 4386626 6228250 4424233 1380654 1067224 6687134 154579 7677568 8596842 4915246 7201747 1411026 5977478 141832 8152784"
      },
      {
        "ref": "j",
        "text": "The register lists site-56984822-09. 4416237: The group met without a formal chair, since nobody had offered to lead the discussion. 370245: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3289274: The night staff disagreed with the decision and asked the director to leave the gate open. 3519805 5537555 4602211 1129861 1875803 202970 8779732 5726125 9928100 5659849 758985 6771632 7769705 9151003 9655626 1806903"
      },
      {
        "ref": "k",
        "text": "The register lists site-56984822-10. 7493719: After lunch, visitors could examine the notes next to the window near the staircase. 7931055: The new assistant was patient with callers and always let them explain what had happened. 731594: At first, the application arrived in a sealed envelope that someone left by the main door. 3722226 761055 2577386 8491873 6296386 5165966 121344 7233076 4421533 3596079 737788 8726107 2561122 9644082 7324141 4378089"
      }
    ]
  }
]
```

## Question generation

### 2026-12-31 04:29:27 +0330 · question_feasibility · operation-started

[Event 18](events/000018-20261231-042927+0330-question_feasibility-operation-started.json)

```
{
  "module_id": "db052287-577b-4d16-8bb4-07582c4f0ffe",
  "operation": "generate",
  "request": {
    "passage_version": "2685210c123f633fbed89d8d059e34d9c1410efc355b63772c3eb1945f202fa1",
    "title": "site-56984822",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "text": "The register lists site-56984822-00, site-56984822-01, site-56984822-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "text": "5418709: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "text": "7969275: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "text": "5629225: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "text": "1486194 4455491 8297626 8013215 5103002 1473106 3630318 4786314 4845261 7600024 4581726 4430520 8874489 2854528 7243155"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "text": "The register lists site-56984822-03."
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
        "text": "8558900: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "text": "8364670: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "text": "9571227: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "text": "7813968 7887265 6685705 5882540"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "text": "The register lists site-56984822-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "text": "4742866: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "text": "8837938: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "text": "8242111: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "text": "7869067: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "text": "7072591 2634786 8878490 9506364 9184885"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "text": "The register lists site-56984822-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "text": "3380002: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "text": "8969515: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "text": "4678201: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "text": "8688997 4395764 9650753 425898 1982830 9911393 9765857 6494315 6855193 4554396 2298965 6833738 1872130 3473604 4195372"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "text": "The register lists site-56984822-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "text": "3923366: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "text": "5252191: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "text": "2808890: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "text": "746723 149131 3937263 1016266 7978373 2485690 1536308 3993321 2356483 9193932 3136968 1301410 5837015 5179343"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "text": "The register lists site-56984822-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "text": "5379454: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "text": "8576459: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "text": "2371850: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "text": "5896740 6825265 4533899 1590897 852842 5061257 1109568 9439373 7728397 6719695 1156338 4955884 1413866 5572442 8784706 8480682 7235493"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "text": "The register lists site-56984822-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "text": "5805719: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "text": "2784201: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "text": "3407764: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "text": "7865085 9107293 9766618 6411550 2330783 6461908 446368 7924320 5070253 5122240 7346936 4902635 7566996 1704109 2400104 4077104"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "text": "The register lists site-56984822-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "text": "3010424: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "text": "8945763: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "text": "5461484: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "text": "7813003: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "text": "8770936 3610835"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "text": "The register lists site-56984822-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "text": "2305133: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "text": "4404705: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "text": "1912990: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "text": "4723442 7256605 4386626 6228250 4424233 1380654 1067224 6687134 154579 7677568 8596842 4915246 7201747 1411026 5977478 141832 8152784"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "text": "The register lists site-56984822-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "text": "4416237: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "text": "370245: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "text": "3289274: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "text": "3519805 5537555 4602211 1129861 1875803 202970 8779732 5726125 9928100 5659849 758985 6771632 7769705 9151003 9655626 1806903"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "text": "The register lists site-56984822-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "text": "7493719: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "text": "7931055: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "text": "731594: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "text": "3722226 761055 2577386 8491873 6296386 5165966 121344 7233076 4421533 3596079 737788 8726107 2561122 9644082 7324141 4378089"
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
        "title": "site-56984822",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-56984822-00, site-56984822-01, site-56984822-alternate. 5418709: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 7969275: People agreed to keep detailed records and come back before the end of the month. 5629225: Before the holidays, the committee asked residents to write one observation on a postcard. 1486194 4455491 8297626 8013215 5103002 1473106 3630318 4786314 4845261 7600024 4581726 4430520 8874489 2854528 7243155"
          },
          {
            "ref": "b",
            "text": "The register lists site-56984822-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 8558900: A month earlier, these changes would have seemed impossible to everyone in the room. 8364670: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9571227: After lunch, visitors could examine the notes next to the window near the staircase. 7813968 7887265 6685705 5882540"
          },
          {
            "ref": "c",
            "text": "The register lists site-56984822-02. 4742866: When the rain stopped, the younger volunteers carried every box back inside. 8837938: Before the holidays, the committee asked residents to write one observation on a postcard. 8242111: The manager cancelled the appointment and put the newspapers back on their original shelf. 7869067: During the second visit, each child received a card with a picture of the garden. 7072591 2634786 8878490 9506364 9184885"
          },
          {
            "ref": "d",
            "text": "The register lists site-56984822-03. 3380002: Once the shelves were empty, people brought the books down to the tram stop together. 8969515: The night staff disagreed with the decision and asked the director to leave the gate open. 4678201: The group met without a formal chair, since nobody had offered to lead the discussion. 8688997 4395764 9650753 425898 1982830 9911393 9765857 6494315 6855193 4554396 2298965 6833738 1872130 3473604 4195372"
          },
          {
            "ref": "e",
            "text": "The register lists site-56984822-04. 3923366: At first, the application arrived in a sealed envelope that someone left by the main door. 5252191: Older visitors wanted a bench beside the water so they could rest during the walk. 2808890: At first, the application arrived in a sealed envelope that someone left by the main door. 746723 149131 3937263 1016266 7978373 2485690 1536308 3993321 2356483 9193932 3136968 1301410 5837015 5179343"
          },
          {
            "ref": "f",
            "text": "The register lists site-56984822-05. 5379454: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 8576459: After lunch, visitors could examine the notes next to the window near the staircase. 2371850: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 5896740 6825265 4533899 1590897 852842 5061257 1109568 9439373 7728397 6719695 1156338 4955884 1413866 5572442 8784706 8480682 7235493"
          },
          {
            "ref": "g",
            "text": "The register lists site-56984822-06. 5805719: The night staff disagreed with the decision and asked the director to leave the gate open. 2784201: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3407764: People agreed to keep detailed records and come back before the end of the month. 7865085 9107293 9766618 6411550 2330783 6461908 446368 7924320 5070253 5122240 7346936 4902635 7566996 1704109 2400104 4077104"
          },
          {
            "ref": "h",
            "text": "The register lists site-56984822-07. 3010424: After lunch, visitors could examine the notes next to the window near the staircase. 8945763: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 5461484: A month earlier, these changes would have seemed impossible to everyone in the room. 7813003: Older visitors wanted a bench beside the water so they could rest during the walk. 8770936 3610835"
          },
          {
            "ref": "i",
            "text": "The register lists site-56984822-08. 2305133: The night staff disagreed with the decision and asked the director to leave the gate open. 4404705: Several neighbours hoped to share the equipment, although the old timetable made that hard. 1912990: The manager cancelled the appointment and put the newspapers back on their original shelf. 4723442 7256605 4386626 6228250 4424233 1380654 1067224 6687134 154579 7677568 8596842 4915246 7201747 1411026 5977478 141832 8152784"
          },
          {
            "ref": "j",
            "text": "The register lists site-56984822-09. 4416237: The group met without a formal chair, since nobody had offered to lead the discussion. 370245: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3289274: The night staff disagreed with the decision and asked the director to leave the gate open. 3519805 5537555 4602211 1129861 1875803 202970 8779732 5726125 9928100 5659849 758985 6771632 7769705 9151003 9655626 1806903"
          },
          {
            "ref": "k",
            "text": "The register lists site-56984822-10. 7493719: After lunch, visitors could examine the notes next to the window near the staircase. 7931055: The new assistant was patient with callers and always let them explain what had happened. 731594: At first, the application arrived in a sealed envelope that someone left by the main door. 3722226 761055 2577386 8491873 6296386 5165966 121344 7233076 4421533 3596079 737788 8726107 2561122 9644082 7324141 4378089"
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

### 2026-12-31 04:29:28 +0330 · question_feasibility · decoded-response

[Event 19](events/000019-20261231-042928+0330-question_feasibility-decoded-response.json)

```
{
  "passage_version": "2685210c123f633fbed89d8d059e34d9c1410efc355b63772c3eb1945f202fa1",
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

### 2026-12-31 04:29:28 +0330 · question_feasibility · validated-response

[Event 20](events/000020-20261231-042928+0330-question_feasibility-validated-response.json)

```
{
  "passage_version": "2685210c123f633fbed89d8d059e34d9c1410efc355b63772c3eb1945f202fa1",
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

### 2026-12-31 04:29:28 +0330 · questions · opportunities-discovered

[Event 22](events/000022-20261231-042928+0330-questions-opportunities-discovered.json)

```
{
  "passage_version": "2685210c123f633fbed89d8d059e34d9c1410efc355b63772c3eb1945f202fa1",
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

### 2026-12-31 04:29:28 +0330 · opportunity_review · operation-started

[Event 24](events/000024-20261231-042928+0330-opportunity_review-operation-started.json)

```
{
  "module_id": "db052287-577b-4d16-8bb4-07582c4f0ffe",
  "operation": "generate",
  "request": {
    "passage_version": "2685210c123f633fbed89d8d059e34d9c1410efc355b63772c3eb1945f202fa1",
    "title": "site-56984822",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "text": "The register lists site-56984822-00, site-56984822-01, site-56984822-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "text": "5418709: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "text": "7969275: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "text": "5629225: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "text": "1486194 4455491 8297626 8013215 5103002 1473106 3630318 4786314 4845261 7600024 4581726 4430520 8874489 2854528 7243155"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "text": "The register lists site-56984822-03."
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
        "text": "8558900: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "text": "8364670: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "text": "9571227: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "text": "7813968 7887265 6685705 5882540"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "text": "The register lists site-56984822-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "text": "4742866: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "text": "8837938: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "text": "8242111: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "text": "7869067: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "text": "7072591 2634786 8878490 9506364 9184885"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "text": "The register lists site-56984822-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "text": "3380002: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "text": "8969515: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "text": "4678201: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "text": "8688997 4395764 9650753 425898 1982830 9911393 9765857 6494315 6855193 4554396 2298965 6833738 1872130 3473604 4195372"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "text": "The register lists site-56984822-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "text": "3923366: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "text": "5252191: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "text": "2808890: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "text": "746723 149131 3937263 1016266 7978373 2485690 1536308 3993321 2356483 9193932 3136968 1301410 5837015 5179343"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "text": "The register lists site-56984822-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "text": "5379454: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "text": "8576459: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "text": "2371850: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "text": "5896740 6825265 4533899 1590897 852842 5061257 1109568 9439373 7728397 6719695 1156338 4955884 1413866 5572442 8784706 8480682 7235493"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "text": "The register lists site-56984822-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "text": "5805719: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "text": "2784201: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "text": "3407764: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "text": "7865085 9107293 9766618 6411550 2330783 6461908 446368 7924320 5070253 5122240 7346936 4902635 7566996 1704109 2400104 4077104"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "text": "The register lists site-56984822-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "text": "3010424: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "text": "8945763: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "text": "5461484: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "text": "7813003: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "text": "8770936 3610835"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "text": "The register lists site-56984822-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "text": "2305133: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "text": "4404705: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "text": "1912990: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "text": "4723442 7256605 4386626 6228250 4424233 1380654 1067224 6687134 154579 7677568 8596842 4915246 7201747 1411026 5977478 141832 8152784"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "text": "The register lists site-56984822-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "text": "4416237: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "text": "370245: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "text": "3289274: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "text": "3519805 5537555 4602211 1129861 1875803 202970 8779732 5726125 9928100 5659849 758985 6771632 7769705 9151003 9655626 1806903"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "text": "The register lists site-56984822-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "text": "7493719: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "text": "7931055: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "text": "731594: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "text": "3722226 761055 2577386 8491873 6296386 5165966 121344 7233076 4421533 3596079 737788 8726107 2561122 9644082 7324141 4378089"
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

### 2026-12-31 04:29:28 +0330 · opportunity_review · decoded-response

[Event 25](events/000025-20261231-042928+0330-opportunity_review-decoded-response.json)

```
{
  "passage_version": "2685210c123f633fbed89d8d059e34d9c1410efc355b63772c3eb1945f202fa1",
  "verdicts": [
    {
      "id": "o-01",
      "answer": "site-56984822-00",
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
      "answer": "site-56984822-01",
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
      "answer": "site-56984822-alternate",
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

### 2026-12-31 04:29:28 +0330 · opportunity_review · validated-response

[Event 26](events/000026-20261231-042928+0330-opportunity_review-validated-response.json)

```
{
  "passage_version": "2685210c123f633fbed89d8d059e34d9c1410efc355b63772c3eb1945f202fa1",
  "opportunities": [],
  "verdicts": [
    {
      "id": "o-01",
      "answer": "site-56984822-00",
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
      "answer": "site-56984822-01",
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
      "answer": "site-56984822-alternate",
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

### 2026-12-31 04:29:28 +0330 · questions · opportunity-review

[Event 28](events/000028-20261231-042928+0330-questions-opportunity-review.json)

```
{
  "passage_version": "2685210c123f633fbed89d8d059e34d9c1410efc355b63772c3eb1945f202fa1",
  "verdicts": [
    {
      "id": "o-01",
      "answer": "site-56984822-00",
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
      "answer": "site-56984822-01",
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
      "answer": "site-56984822-alternate",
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

### 2026-12-31 04:29:28 +0330 · questions · opportunities-qualified

[Event 29](events/000029-20261231-042928+0330-questions-opportunities-qualified.json)

```
{
  "passage_version": "2685210c123f633fbed89d8d059e34d9c1410efc355b63772c3eb1945f202fa1",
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
        "answer": "site-56984822-00",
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
        "answer": "site-56984822-01",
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
        "answer": "site-56984822-alternate",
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

### 2026-12-31 04:29:28 +0330 · questions · allocation-succeeded

[Event 30](events/000030-20261231-042928+0330-questions-allocation-succeeded.json)

```
{
  "passage_version": "2685210c123f633fbed89d8d059e34d9c1410efc355b63772c3eb1945f202fa1",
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

### 2026-12-31 04:29:28 +0330 · questions · operation-started

[Event 35](events/000035-20261231-042928+0330-questions-operation-started.json)

```
{
  "module_id": "db052287-577b-4d16-8bb4-07582c4f0ffe",
  "operation": "generate",
  "request": {
    "_candidate_id": "db052287-577b-4d16-8bb4-07582c4f0ffe",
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
        "title": "site-56984822",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-56984822-00, site-56984822-01, site-56984822-alternate. 5418709: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 7969275: People agreed to keep detailed records and come back before the end of the month. 5629225: Before the holidays, the committee asked residents to write one observation on a postcard. 1486194 4455491 8297626 8013215 5103002 1473106 3630318 4786314 4845261 7600024 4581726 4430520 8874489 2854528 7243155"
          },
          {
            "ref": "b",
            "text": "The register lists site-56984822-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 8558900: A month earlier, these changes would have seemed impossible to everyone in the room. 8364670: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9571227: After lunch, visitors could examine the notes next to the window near the staircase. 7813968 7887265 6685705 5882540"
          },
          {
            "ref": "c",
            "text": "The register lists site-56984822-02. 4742866: When the rain stopped, the younger volunteers carried every box back inside. 8837938: Before the holidays, the committee asked residents to write one observation on a postcard. 8242111: The manager cancelled the appointment and put the newspapers back on their original shelf. 7869067: During the second visit, each child received a card with a picture of the garden. 7072591 2634786 8878490 9506364 9184885"
          },
          {
            "ref": "d",
            "text": "The register lists site-56984822-03. 3380002: Once the shelves were empty, people brought the books down to the tram stop together. 8969515: The night staff disagreed with the decision and asked the director to leave the gate open. 4678201: The group met without a formal chair, since nobody had offered to lead the discussion. 8688997 4395764 9650753 425898 1982830 9911393 9765857 6494315 6855193 4554396 2298965 6833738 1872130 3473604 4195372"
          },
          {
            "ref": "e",
            "text": "The register lists site-56984822-04. 3923366: At first, the application arrived in a sealed envelope that someone left by the main door. 5252191: Older visitors wanted a bench beside the water so they could rest during the walk. 2808890: At first, the application arrived in a sealed envelope that someone left by the main door. 746723 149131 3937263 1016266 7978373 2485690 1536308 3993321 2356483 9193932 3136968 1301410 5837015 5179343"
          },
          {
            "ref": "f",
            "text": "The register lists site-56984822-05. 5379454: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 8576459: After lunch, visitors could examine the notes next to the window near the staircase. 2371850: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 5896740 6825265 4533899 1590897 852842 5061257 1109568 9439373 7728397 6719695 1156338 4955884 1413866 5572442 8784706 8480682 7235493"
          },
          {
            "ref": "g",
            "text": "The register lists site-56984822-06. 5805719: The night staff disagreed with the decision and asked the director to leave the gate open. 2784201: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3407764: People agreed to keep detailed records and come back before the end of the month. 7865085 9107293 9766618 6411550 2330783 6461908 446368 7924320 5070253 5122240 7346936 4902635 7566996 1704109 2400104 4077104"
          },
          {
            "ref": "h",
            "text": "The register lists site-56984822-07. 3010424: After lunch, visitors could examine the notes next to the window near the staircase. 8945763: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 5461484: A month earlier, these changes would have seemed impossible to everyone in the room. 7813003: Older visitors wanted a bench beside the water so they could rest during the walk. 8770936 3610835"
          },
          {
            "ref": "i",
            "text": "The register lists site-56984822-08. 2305133: The night staff disagreed with the decision and asked the director to leave the gate open. 4404705: Several neighbours hoped to share the equipment, although the old timetable made that hard. 1912990: The manager cancelled the appointment and put the newspapers back on their original shelf. 4723442 7256605 4386626 6228250 4424233 1380654 1067224 6687134 154579 7677568 8596842 4915246 7201747 1411026 5977478 141832 8152784"
          },
          {
            "ref": "j",
            "text": "The register lists site-56984822-09. 4416237: The group met without a formal chair, since nobody had offered to lead the discussion. 370245: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3289274: The night staff disagreed with the decision and asked the director to leave the gate open. 3519805 5537555 4602211 1129861 1875803 202970 8779732 5726125 9928100 5659849 758985 6771632 7769705 9151003 9655626 1806903"
          },
          {
            "ref": "k",
            "text": "The register lists site-56984822-10. 7493719: After lunch, visitors could examine the notes next to the window near the staircase. 7931055: The new assistant was patient with callers and always let them explain what had happened. 731594: At first, the application arrived in a sealed envelope that someone left by the main door. 3722226 761055 2577386 8491873 6296386 5165966 121344 7233076 4421533 3596079 737788 8726107 2561122 9644082 7324141 4378089"
          }
        ]
      }
    ],
    "passage_version": "2685210c123f633fbed89d8d059e34d9c1410efc355b63772c3eb1945f202fa1",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 79,
        "text": "The register lists site-56984822-00, site-56984822-01, site-56984822-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 80,
        "end": 178,
        "text": "5418709: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 179,
        "end": 269,
        "text": "7969275: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 270,
        "end": 369,
        "text": "5629225: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 370,
        "end": 489,
        "text": "1486194 4455491 8297626 8013215 5103002 1473106 3630318 4786314 4845261 7600024 4581726 4430520 8874489 2854528 7243155"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-03."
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
        "end": 213,
        "text": "8558900: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 214,
        "end": 314,
        "text": "8364670: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 315,
        "end": 408,
        "text": "9571227: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 409,
        "end": 440,
        "text": "7813968 7887265 6685705 5882540"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 37,
        "end": 122,
        "text": "4742866: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 123,
        "end": 222,
        "text": "8837938: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 223,
        "end": 322,
        "text": "8242111: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 323,
        "end": 413,
        "text": "7869067: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 414,
        "end": 453,
        "text": "7072591 2634786 8878490 9506364 9184885"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 37,
        "end": 131,
        "text": "3380002: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 132,
        "end": 231,
        "text": "8969515: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 232,
        "end": 327,
        "text": "4678201: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 328,
        "end": 446,
        "text": "8688997 4395764 9650753 425898 1982830 9911393 9765857 6494315 6855193 4554396 2298965 6833738 1872130 3473604 4195372"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 37,
        "end": 136,
        "text": "3923366: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 137,
        "end": 228,
        "text": "5252191: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 229,
        "end": 328,
        "text": "2808890: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 329,
        "end": 438,
        "text": "746723 149131 3937263 1016266 7978373 2485690 1536308 3993321 2356483 9193932 3136968 1301410 5837015 5179343"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 37,
        "end": 135,
        "text": "5379454: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 136,
        "end": 229,
        "text": "8576459: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 230,
        "end": 328,
        "text": "2371850: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 329,
        "end": 463,
        "text": "5896740 6825265 4533899 1590897 852842 5061257 1109568 9439373 7728397 6719695 1156338 4955884 1413866 5572442 8784706 8480682 7235493"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 37,
        "end": 136,
        "text": "5805719: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 137,
        "end": 237,
        "text": "2784201: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 238,
        "end": 328,
        "text": "3407764: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 329,
        "end": 455,
        "text": "7865085 9107293 9766618 6411550 2330783 6461908 446368 7924320 5070253 5122240 7346936 4902635 7566996 1704109 2400104 4077104"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 37,
        "end": 130,
        "text": "3010424: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 131,
        "end": 229,
        "text": "8945763: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 230,
        "end": 323,
        "text": "5461484: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 324,
        "end": 415,
        "text": "7813003: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "start": 416,
        "end": 431,
        "text": "8770936 3610835"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 37,
        "end": 136,
        "text": "2305133: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 137,
        "end": 237,
        "text": "4404705: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 238,
        "end": 337,
        "text": "1912990: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 338,
        "end": 471,
        "text": "4723442 7256605 4386626 6228250 4424233 1380654 1067224 6687134 154579 7677568 8596842 4915246 7201747 1411026 5977478 141832 8152784"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "start": 37,
        "end": 132,
        "text": "4416237: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "start": 133,
        "end": 232,
        "text": "370245: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "start": 233,
        "end": 332,
        "text": "3289274: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "start": 333,
        "end": 458,
        "text": "3519805 5537555 4602211 1129861 1875803 202970 8779732 5726125 9928100 5659849 758985 6771632 7769705 9151003 9655626 1806903"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "start": 37,
        "end": 130,
        "text": "7493719: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "start": 131,
        "end": 229,
        "text": "7931055: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "start": 230,
        "end": 328,
        "text": "731594: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "start": 329,
        "end": 453,
        "text": "3722226 761055 2577386 8491873 6296386 5165966 121344 7233076 4421533 3596079 737788 8726107 2561122 9644082 7324141 4378089"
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
        "correct_answer": "site-56984822-00",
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
        "correct_answer": "site-56984822-01",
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
        "id": "s-83fec51e905c968f4da63643f0b106",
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

### 2026-12-31 04:29:28 +0330 · questions · decoded-response

[Event 36](events/000036-20261231-042928+0330-questions-decoded-response.json)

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
      "prompt": "What site-56984822 detail appears at number 1?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-56984822-00"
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
            "text": "site-56984822-00",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-2",
      "prompt": "What site-56984822 detail appears at number 2?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-56984822-01"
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
            "text": "site-56984822-01",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-3",
      "prompt": "What site-56984822 detail appears at number 3?",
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
            "text": "site-56984822-02",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-4",
      "prompt": "What site-56984822 detail appears at number 4?",
      "justification": "Fixture",
      "family": "REFERENCE_IDENTIFICATION",
      "candidate_id": "s-83fec51e905c968f4da63643f0b106",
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
      "prompt": "What site-56984822 detail appears at number 5?",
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
            "text": "site-56984822-04",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "g",
            "text": "The register lists site-56984822-06",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-6",
      "prompt": "What site-56984822 detail appears at number 6?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "site-56984822-05",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-7",
      "prompt": "What site-56984822 detail appears at number 7?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-56984822-06",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-8",
      "prompt": "What site-56984822 detail appears at number 8?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-56984822-07",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-9",
      "prompt": "What site-56984822 detail appears at number 9?",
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
            "text": "site-56984822-08",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-10",
      "prompt": "What site-56984822 detail appears at number 10?",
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
            "text": "site-56984822-09",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "a",
            "text": "The register lists site-56984822-00, site-56984822-01, site-56984822-alternate",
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

### 2026-12-31 04:29:28 +0330 · questions · validated-response

[Event 37](events/000037-20261231-042928+0330-questions-validated-response.json)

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
      "prompt": "What site-56984822 detail appears at number 1?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-56984822-00"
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
            "text": "site-56984822-00",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-2",
      "prompt": "What site-56984822 detail appears at number 2?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-56984822-01"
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
            "text": "site-56984822-01",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-3",
      "prompt": "What site-56984822 detail appears at number 3?",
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
            "text": "site-56984822-02",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-4",
      "prompt": "What site-56984822 detail appears at number 4?",
      "justification": "Fixture",
      "family": "REFERENCE_IDENTIFICATION",
      "candidate_id": "s-83fec51e905c968f4da63643f0b106",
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
      "prompt": "What site-56984822 detail appears at number 5?",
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
            "text": "site-56984822-04",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "g",
            "text": "The register lists site-56984822-06",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-6",
      "prompt": "What site-56984822 detail appears at number 6?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "site-56984822-05",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-7",
      "prompt": "What site-56984822 detail appears at number 7?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-56984822-06",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-8",
      "prompt": "What site-56984822 detail appears at number 8?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-56984822-07",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-9",
      "prompt": "What site-56984822 detail appears at number 9?",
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
            "text": "site-56984822-08",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-10",
      "prompt": "What site-56984822 detail appears at number 10?",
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
            "text": "site-56984822-09",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "a",
            "text": "The register lists site-56984822-00, site-56984822-01, site-56984822-alternate",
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

### 2026-12-31 04:29:28 +0330 · reference_resolution · reference-spans

[Event 39](events/000039-20261231-042928+0330-reference_resolution-reference-spans.json)

```
{
  "slot": "q-a-4",
  "opportunity_id": "o-04",
  "target_span_id": "s-83fec51e905c968f4da63643f0b106",
  "options": {
    "a": {
      "span_id": "s-29fd3c58eb01329c7bcede92a143f9",
      "paragraph": "b",
      "text": "The register",
      "sentence_id": "b1",
      "context": null,
      "start": 0,
      "end": 12
    },
    "b": {
      "span_id": "s-65d3ec7131fd88ad9ac57996a0c31e",
      "paragraph": "b",
      "text": "The cabinet",
      "sentence_id": "b3",
      "context": null,
      "start": 49,
      "end": 60
    },
    "c": {
      "span_id": "s-f921211badb6c9ad1a69e147d48fda",
      "paragraph": "b",
      "text": "the ledger",
      "sentence_id": "b3",
      "context": null,
      "start": 65,
      "end": 75
    },
    "d": {
      "span_id": "s-eacc54e6959a5aca407b4b033a2cac",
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

### 2026-12-31 04:29:28 +0330 · questions · candidate-validated

[Event 40](events/000040-20261231-042928+0330-questions-candidate-validated.json)

```
{
  "questions": [
    {
      "difficulty": "A2",
      "id": "unit-e16f0e4f207df3e70306ffc3d669905e",
      "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
      "target_band": "B2",
      "competency": "R02",
      "prompt": "What site-56984822 detail appears at number 1?",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 12
      }
    },
    {
      "difficulty": "B2",
      "id": "unit-4dff5f54518c9deb6319714c5c87122d",
      "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
      "target_band": "B2",
      "competency": "R02",
      "prompt": "What site-56984822 detail appears at number 2?",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 12
      }
    },
    {
      "difficulty": "A2",
      "id": "unit-7ad4c8bbe13590e5645ac2a6d2ee44a1",
      "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
      "target_band": "B2",
      "competency": "R03",
      "prompt": "What site-56984822 detail appears at number 3?",
      "family": "VOCABULARY_IN_CONTEXT",
      "response": {
        "options": [
          {
            "id": "option-823c5a1e4ed5d12c1bfeb39bb3f0845f",
            "text": "Detail 3 choice a"
          },
          {
            "id": "option-956d48d89ac34a3b948a9208f97d6a3b",
            "text": "Detail 3 choice b"
          },
          {
            "id": "option-dc3215983f1ebe1c6827b9223fde637d",
            "text": "Detail 3 choice d"
          },
          {
            "id": "option-f78aab55e2172e6dccb10b597f1bf56c",
            "text": "Detail 3 choice c"
          }
        ]
      }
    },
    {
      "difficulty": "A2",
      "id": "unit-60eb489953d95789ee26b5de5772672d",
      "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
      "target_band": "B2",
      "competency": "R06",
      "prompt": "In paragraph B, what does “It” refer to?",
      "family": "REFERENCE_IDENTIFICATION",
      "response": {
        "options": [
          {
            "id": "option-4e58d731d8e11a164a8d11f7aff228cf",
            "text": "The cabinet"
          },
          {
            "id": "option-87c8ae1e0faa84d37ea2c1501bf63519",
            "text": "the noticeboard"
          },
          {
            "id": "option-94c5019d2a2f69003475dacaffd9f034",
            "text": "The register"
          },
          {
            "id": "option-bbc08d1d5ce1de5b8172ab06cc6cfcec",
            "text": "the ledger"
          }
        ],
        "expression": {
          "id": "expression-9f7ca089e8d22ca59055c37bd262482c",
          "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
          "paragraph_id": "para-b71cc9233a2d01d4bacfe4b5b488270b",
          "start": 37,
          "end": 39,
          "text": "It"
        }
      }
    },
    {
      "difficulty": "B1",
      "id": "unit-73fbffa112dd963e3b026e4e5bc0a6eb",
      "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
      "target_band": "B2",
      "competency": "R01",
      "prompt": "What site-56984822 detail appears at number 5?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-05867b3e6a2dfc0347af9c6864813508",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
            "text": "Detail 5 choice a with different wording"
          },
          {
            "id": "option-57f78101cbf775f351bf46fcbdd370dc",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-b9d8dc2188f11e28092e805137929db9",
            "text": "Detail 5 choice d"
          }
        ]
      }
    },
    {
      "difficulty": "B1",
      "task_id": "group-8745670d3aad4b27aa9cb4b74d9b6ba7",
      "id": "unit-998600244976dd98fef49f00301ef569",
      "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
      "target_band": "B2",
      "competency": "R04",
      "prompt": "What site-56984822 detail appears at number 6?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-8745670d3aad4b27aa9cb4b74d9b6ba7"
      }
    },
    {
      "difficulty": "B2",
      "task_id": "group-8745670d3aad4b27aa9cb4b74d9b6ba7",
      "id": "unit-570b21438b9330c67927b5eaf126d9fb",
      "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
      "target_band": "B2",
      "competency": "R08",
      "prompt": "What site-56984822 detail appears at number 7?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-8745670d3aad4b27aa9cb4b74d9b6ba7"
      }
    },
    {
      "difficulty": "C2",
      "task_id": "group-8745670d3aad4b27aa9cb4b74d9b6ba7",
      "id": "unit-9837a6bd2ccb61c8c523c29a77055921",
      "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
      "target_band": "B2",
      "competency": "R05",
      "prompt": "What site-56984822 detail appears at number 8?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-8745670d3aad4b27aa9cb4b74d9b6ba7"
      }
    },
    {
      "difficulty": "C1",
      "id": "unit-b69c51186d4c7d35cb15958e3c57b286",
      "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
      "target_band": "B2",
      "competency": "R07",
      "prompt": "What site-56984822 detail appears at number 9?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-6a49c13a1136ffb098113eb1ee25c9e0",
            "text": "Detail 9 choice a"
          },
          {
            "id": "option-bde27d9054837f647a68d475ab559422",
            "text": "Detail 9 choice b"
          },
          {
            "id": "option-bf344c9e0aa848d8ba953d8fb4512744",
            "text": "Detail 9 choice c"
          },
          {
            "id": "option-d58c13f53971b154e88002e4e91fe0eb",
            "text": "Detail 9 choice d"
          }
        ]
      }
    },
    {
      "difficulty": "C2",
      "id": "unit-ec2a98518e9f48d820396fc353415207",
      "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
      "target_band": "B2",
      "competency": "R09",
      "prompt": "What site-56984822 detail appears at number 10?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-31645af37ba5fea44edad7644ca92f5a",
            "text": "Detail 10 choice a"
          },
          {
            "id": "option-5b8a66bd0f68f7f440b4d2770a7681a1",
            "text": "Detail 10 choice c"
          },
          {
            "id": "option-d12e1f0e698b81e554dfc7fb0165814c",
            "text": "Detail 10 choice b"
          },
          {
            "id": "option-daea8f6e8424ce588d0815b5b7a57cc6",
            "text": "Detail 10 choice d"
          }
        ]
      }
    }
  ],
  "author_answers": [
    {
      "unit_id": "unit-e16f0e4f207df3e70306ffc3d669905e",
      "answer": [
        "site-56984822-00"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-44b63d4a717f41dd2d609e32285d02d8",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-ba77a2e18c9bedc0dbddb1eacd530fb7",
            "start": 19,
            "end": 35,
            "text": "site-56984822-00"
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
      "unit_id": "unit-4dff5f54518c9deb6319714c5c87122d",
      "answer": [
        "site-56984822-01"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-1ed8d923360af62dfe1e609c9ba62c62",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-ba77a2e18c9bedc0dbddb1eacd530fb7",
            "start": 37,
            "end": 53,
            "text": "site-56984822-01"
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
      "unit_id": "unit-7ad4c8bbe13590e5645ac2a6d2ee44a1",
      "answer": "option-823c5a1e4ed5d12c1bfeb39bb3f0845f",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-a1f3e5ce8f6fef69a2f824c147e85896",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-02831be9b0c5b5dbfed47c08054440d6",
            "start": 19,
            "end": 35,
            "text": "site-56984822-02"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-60eb489953d95789ee26b5de5772672d",
      "answer": "option-94c5019d2a2f69003475dacaffd9f034",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "expression-9f7ca089e8d22ca59055c37bd262482c",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-b71cc9233a2d01d4bacfe4b5b488270b",
            "start": 37,
            "end": 39,
            "text": "It"
          },
          {
            "id": "option-94c5019d2a2f69003475dacaffd9f034",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-b71cc9233a2d01d4bacfe4b5b488270b",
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
      "unit_id": "unit-73fbffa112dd963e3b026e4e5bc0a6eb",
      "answer": "option-0d6d8bdff1e0508580047efa1d9db2c4",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-1fa35e22117bce7c2632916b611d7424",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-f9187bb90359bb45dd9e64d21b43cc40",
            "start": 19,
            "end": 35,
            "text": "site-56984822-04"
          },
          {
            "id": "span-c572c23d0a92d5243e23009ebd667bd1",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-f5f2116980beeaca6a3a65ac092ed3fb",
            "start": 0,
            "end": 35,
            "text": "The register lists site-56984822-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-998600244976dd98fef49f00301ef569",
      "answer": "option-8e927f1c4688d98014a5d84b97f90f1a",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-b15614bb0aad7a3ffc22970b137a6c39",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-9f14ab7344a7ae36a9df68c790db17ad",
            "start": 19,
            "end": 35,
            "text": "site-56984822-05"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-570b21438b9330c67927b5eaf126d9fb",
      "answer": "option-04572206cc42eaf7e7c6f6ea67a7c0b2",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-9c5421d0aa9eef609dfe6960fc1154a4",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-f5f2116980beeaca6a3a65ac092ed3fb",
            "start": 19,
            "end": 35,
            "text": "site-56984822-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-9837a6bd2ccb61c8c523c29a77055921",
      "answer": "option-77f6fcf7e1ed16cb67db26036b09feb3",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-e6c2fb2a23f10da532bccb4d530f93e3",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-bc396277912be1e84b9e5825335415d5",
            "start": 19,
            "end": 35,
            "text": "site-56984822-07"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-b69c51186d4c7d35cb15958e3c57b286",
      "answer": "option-6a49c13a1136ffb098113eb1ee25c9e0",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-51f3039f73257dc44dcd3e0083fa492c",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-0a51c39f13a3dfa06249448630703f8c",
            "start": 19,
            "end": 35,
            "text": "site-56984822-08"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-ec2a98518e9f48d820396fc353415207",
      "answer": "option-31645af37ba5fea44edad7644ca92f5a",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-5069017b2e0f74d445e3c53e80e3fdda",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-5657c34520f927e0a213a4d0c9266fd4",
            "start": 19,
            "end": 35,
            "text": "site-56984822-09"
          },
          {
            "id": "span-6d986996f4c826b882752a2d433ba44f",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-ba77a2e18c9bedc0dbddb1eacd530fb7",
            "start": 0,
            "end": 78,
            "text": "The register lists site-56984822-00, site-56984822-01, site-56984822-alternate"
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
      "id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
      "ordinal": 1,
      "target_band": "B2",
      "genre": "opinion_article",
      "topic": "technology in daily life",
      "reading_purpose": "information_and_argument",
      "title": "site-56984822",
      "word_count": 748,
      "paragraphs": [
        {
          "id": "para-ba77a2e18c9bedc0dbddb1eacd530fb7",
          "text": "The register lists site-56984822-00, site-56984822-01, site-56984822-alternate. 5418709: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 7969275: People agreed to keep detailed records and come back before the end of the month. 5629225: Before the holidays, the committee asked residents to write one observation on a postcard. 1486194 4455491 8297626 8013215 5103002 1473106 3630318 4786314 4845261 7600024 4581726 4430520 8874489 2854528 7243155"
        },
        {
          "id": "para-b71cc9233a2d01d4bacfe4b5b488270b",
          "text": "The register lists site-56984822-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 8558900: A month earlier, these changes would have seemed impossible to everyone in the room. 8364670: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9571227: After lunch, visitors could examine the notes next to the window near the staircase. 7813968 7887265 6685705 5882540"
        },
        {
          "id": "para-02831be9b0c5b5dbfed47c08054440d6",
          "text": "The register lists site-56984822-02. 4742866: When the rain stopped, the younger volunteers carried every box back inside. 8837938: Before the holidays, the committee asked residents to write one observation on a postcard. 8242111: The manager cancelled the appointment and put the newspapers back on their original shelf. 7869067: During the second visit, each child received a card with a picture of the garden. 7072591 2634786 8878490 9506364 9184885"
        },
        {
          "id": "para-7886e850274b7b7fcabce22f98a327f3",
          "text": "The register lists site-56984822-03. 3380002: Once the shelves were empty, people brought the books down to the tram stop together. 8969515: The night staff disagreed with the decision and asked the director to leave the gate open. 4678201: The group met without a formal chair, since nobody had offered to lead the discussion. 8688997 4395764 9650753 425898 1982830 9911393 9765857 6494315 6855193 4554396 2298965 6833738 1872130 3473604 4195372"
        },
        {
          "id": "para-f9187bb90359bb45dd9e64d21b43cc40",
          "text": "The register lists site-56984822-04. 3923366: At first, the application arrived in a sealed envelope that someone left by the main door. 5252191: Older visitors wanted a bench beside the water so they could rest during the walk. 2808890: At first, the application arrived in a sealed envelope that someone left by the main door. 746723 149131 3937263 1016266 7978373 2485690 1536308 3993321 2356483 9193932 3136968 1301410 5837015 5179343"
        },
        {
          "id": "para-9f14ab7344a7ae36a9df68c790db17ad",
          "text": "The register lists site-56984822-05. 5379454: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 8576459: After lunch, visitors could examine the notes next to the window near the staircase. 2371850: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 5896740 6825265 4533899 1590897 852842 5061257 1109568 9439373 7728397 6719695 1156338 4955884 1413866 5572442 8784706 8480682 7235493"
        },
        {
          "id": "para-f5f2116980beeaca6a3a65ac092ed3fb",
          "text": "The register lists site-56984822-06. 5805719: The night staff disagreed with the decision and asked the director to leave the gate open. 2784201: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3407764: People agreed to keep detailed records and come back before the end of the month. 7865085 9107293 9766618 6411550 2330783 6461908 446368 7924320 5070253 5122240 7346936 4902635 7566996 1704109 2400104 4077104"
        },
        {
          "id": "para-bc396277912be1e84b9e5825335415d5",
          "text": "The register lists site-56984822-07. 3010424: After lunch, visitors could examine the notes next to the window near the staircase. 8945763: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 5461484: A month earlier, these changes would have seemed impossible to everyone in the room. 7813003: Older visitors wanted a bench beside the water so they could rest during the walk. 8770936 3610835"
        },
        {
          "id": "para-0a51c39f13a3dfa06249448630703f8c",
          "text": "The register lists site-56984822-08. 2305133: The night staff disagreed with the decision and asked the director to leave the gate open. 4404705: Several neighbours hoped to share the equipment, although the old timetable made that hard. 1912990: The manager cancelled the appointment and put the newspapers back on their original shelf. 4723442 7256605 4386626 6228250 4424233 1380654 1067224 6687134 154579 7677568 8596842 4915246 7201747 1411026 5977478 141832 8152784"
        },
        {
          "id": "para-5657c34520f927e0a213a4d0c9266fd4",
          "text": "The register lists site-56984822-09. 4416237: The group met without a formal chair, since nobody had offered to lead the discussion. 370245: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3289274: The night staff disagreed with the decision and asked the director to leave the gate open. 3519805 5537555 4602211 1129861 1875803 202970 8779732 5726125 9928100 5659849 758985 6771632 7769705 9151003 9655626 1806903"
        },
        {
          "id": "para-1b7f7c3a634a74a3b6b6d2d71e13d047",
          "text": "The register lists site-56984822-10. 7493719: After lunch, visitors could examine the notes next to the window near the staircase. 7931055: The new assistant was patient with callers and always let them explain what had happened. 731594: At first, the application arrived in a sealed envelope that someone left by the main door. 3722226 761055 2577386 8491873 6296386 5165966 121344 7233076 4421533 3596079 737788 8726107 2561122 9644082 7324141 4378089"
        }
      ]
    }
  ],
  "allocation_slots": {
    "q-a-1": {
      "question_id": "unit-e16f0e4f207df3e70306ffc3d669905e",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-2": {
      "question_id": "unit-4dff5f54518c9deb6319714c5c87122d",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-3": {
      "question_id": "unit-7ad4c8bbe13590e5645ac2a6d2ee44a1",
      "reading_operation": "Use surrounding language to determine the intended sense of a word or phrase."
    },
    "q-a-4": {
      "question_id": "unit-60eb489953d95789ee26b5de5772672d",
      "reading_operation": "Resolve a referring expression or interpret a cohesive link."
    },
    "q-a-5": {
      "question_id": "unit-73fbffa112dd963e3b026e4e5bc0a6eb",
      "reading_operation": "Identify the main message or summarize the text as a whole."
    },
    "q-a-6": {
      "question_id": "unit-998600244976dd98fef49f00301ef569",
      "reading_operation": "Derive a warranted implication from textual clues."
    },
    "q-a-7": {
      "question_id": "unit-570b21438b9330c67927b5eaf126d9fb",
      "reading_operation": "Explain the relationship between a claim, reason, and evidence using the text."
    },
    "q-a-8": {
      "question_id": "unit-9837a6bd2ccb61c8c523c29a77055921",
      "reading_operation": "Identify the function, order, or relationship of parts of the discourse."
    },
    "q-a-9": {
      "question_id": "unit-b69c51186d4c7d35cb15958e3c57b286",
      "reading_operation": "Identify the author's position or communicative intent from textual evidence."
    },
    "q-a-10": {
      "question_id": "unit-ec2a98518e9f48d820396fc353415207",
      "reading_operation": "Integrate information from separated parts of the same passage into a single supported interpretation."
    }
  }
}
```

### 2026-12-31 04:29:29 +0330 · reference_resolution · reference-spans

[Event 68](events/000068-20261231-042929+0330-reference_resolution-reference-spans.json)

```
{
  "slot": "q-a-4",
  "opportunity_id": "o-04",
  "target_span_id": "s-83fec51e905c968f4da63643f0b106",
  "options": {
    "a": {
      "span_id": "s-29fd3c58eb01329c7bcede92a143f9",
      "paragraph": "b",
      "text": "The register",
      "sentence_id": "b1",
      "context": null,
      "start": 0,
      "end": 12
    },
    "b": {
      "span_id": "s-65d3ec7131fd88ad9ac57996a0c31e",
      "paragraph": "b",
      "text": "The cabinet",
      "sentence_id": "b3",
      "context": null,
      "start": 49,
      "end": 60
    },
    "c": {
      "span_id": "s-f921211badb6c9ad1a69e147d48fda",
      "paragraph": "b",
      "text": "the ledger",
      "sentence_id": "b3",
      "context": null,
      "start": 65,
      "end": 75
    },
    "d": {
      "span_id": "s-eacc54e6959a5aca407b4b033a2cac",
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

### 2026-12-31 04:29:29 +0330 · questions · candidate-validated

[Event 69](events/000069-20261231-042929+0330-questions-candidate-validated.json)

```
{
  "questions": [
    {
      "difficulty": "A2",
      "id": "unit-e16f0e4f207df3e70306ffc3d669905e",
      "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
      "target_band": "B2",
      "competency": "R02",
      "prompt": "What site-56984822 detail appears at number 1?",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 12
      }
    },
    {
      "difficulty": "B2",
      "id": "unit-4dff5f54518c9deb6319714c5c87122d",
      "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
      "target_band": "B2",
      "competency": "R02",
      "prompt": "What site-56984822 detail appears at number 2?",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 12
      }
    },
    {
      "difficulty": "A2",
      "id": "unit-7ad4c8bbe13590e5645ac2a6d2ee44a1",
      "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
      "target_band": "B2",
      "competency": "R03",
      "prompt": "What site-56984822 detail appears at number 3?",
      "family": "VOCABULARY_IN_CONTEXT",
      "response": {
        "options": [
          {
            "id": "option-823c5a1e4ed5d12c1bfeb39bb3f0845f",
            "text": "Detail 3 choice a"
          },
          {
            "id": "option-956d48d89ac34a3b948a9208f97d6a3b",
            "text": "Detail 3 choice b"
          },
          {
            "id": "option-dc3215983f1ebe1c6827b9223fde637d",
            "text": "Detail 3 choice d"
          },
          {
            "id": "option-f78aab55e2172e6dccb10b597f1bf56c",
            "text": "Detail 3 choice c"
          }
        ]
      }
    },
    {
      "difficulty": "A2",
      "id": "unit-60eb489953d95789ee26b5de5772672d",
      "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
      "target_band": "B2",
      "competency": "R06",
      "prompt": "In paragraph B, what does “It” refer to?",
      "family": "REFERENCE_IDENTIFICATION",
      "response": {
        "options": [
          {
            "id": "option-4e58d731d8e11a164a8d11f7aff228cf",
            "text": "The cabinet"
          },
          {
            "id": "option-87c8ae1e0faa84d37ea2c1501bf63519",
            "text": "the noticeboard"
          },
          {
            "id": "option-94c5019d2a2f69003475dacaffd9f034",
            "text": "The register"
          },
          {
            "id": "option-bbc08d1d5ce1de5b8172ab06cc6cfcec",
            "text": "the ledger"
          }
        ],
        "expression": {
          "id": "expression-9f7ca089e8d22ca59055c37bd262482c",
          "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
          "paragraph_id": "para-b71cc9233a2d01d4bacfe4b5b488270b",
          "start": 37,
          "end": 39,
          "text": "It"
        }
      }
    },
    {
      "difficulty": "B1",
      "id": "unit-73fbffa112dd963e3b026e4e5bc0a6eb",
      "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
      "target_band": "B2",
      "competency": "R01",
      "prompt": "What site-56984822 detail appears at number 5?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-05867b3e6a2dfc0347af9c6864813508",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
            "text": "Detail 5 choice a with different wording again"
          },
          {
            "id": "option-57f78101cbf775f351bf46fcbdd370dc",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-b9d8dc2188f11e28092e805137929db9",
            "text": "Detail 5 choice d"
          }
        ]
      }
    },
    {
      "difficulty": "B1",
      "task_id": "group-8745670d3aad4b27aa9cb4b74d9b6ba7",
      "id": "unit-998600244976dd98fef49f00301ef569",
      "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
      "target_band": "B2",
      "competency": "R04",
      "prompt": "What site-56984822 detail appears at number 6?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-8745670d3aad4b27aa9cb4b74d9b6ba7"
      }
    },
    {
      "difficulty": "B2",
      "task_id": "group-8745670d3aad4b27aa9cb4b74d9b6ba7",
      "id": "unit-570b21438b9330c67927b5eaf126d9fb",
      "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
      "target_band": "B2",
      "competency": "R08",
      "prompt": "What site-56984822 detail appears at number 7?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-8745670d3aad4b27aa9cb4b74d9b6ba7"
      }
    },
    {
      "difficulty": "C2",
      "task_id": "group-8745670d3aad4b27aa9cb4b74d9b6ba7",
      "id": "unit-9837a6bd2ccb61c8c523c29a77055921",
      "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
      "target_band": "B2",
      "competency": "R05",
      "prompt": "What site-56984822 detail appears at number 8?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-8745670d3aad4b27aa9cb4b74d9b6ba7"
      }
    },
    {
      "difficulty": "C1",
      "id": "unit-b69c51186d4c7d35cb15958e3c57b286",
      "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
      "target_band": "B2",
      "competency": "R07",
      "prompt": "What site-56984822 detail appears at number 9?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-6a49c13a1136ffb098113eb1ee25c9e0",
            "text": "Detail 9 choice a"
          },
          {
            "id": "option-bde27d9054837f647a68d475ab559422",
            "text": "Detail 9 choice b"
          },
          {
            "id": "option-bf344c9e0aa848d8ba953d8fb4512744",
            "text": "Detail 9 choice c"
          },
          {
            "id": "option-d58c13f53971b154e88002e4e91fe0eb",
            "text": "Detail 9 choice d"
          }
        ]
      }
    },
    {
      "difficulty": "C2",
      "id": "unit-ec2a98518e9f48d820396fc353415207",
      "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
      "target_band": "B2",
      "competency": "R09",
      "prompt": "What site-56984822 detail appears at number 10?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-31645af37ba5fea44edad7644ca92f5a",
            "text": "Detail 10 choice a"
          },
          {
            "id": "option-5b8a66bd0f68f7f440b4d2770a7681a1",
            "text": "Detail 10 choice c"
          },
          {
            "id": "option-d12e1f0e698b81e554dfc7fb0165814c",
            "text": "Detail 10 choice b"
          },
          {
            "id": "option-daea8f6e8424ce588d0815b5b7a57cc6",
            "text": "Detail 10 choice d"
          }
        ]
      }
    }
  ],
  "author_answers": [
    {
      "unit_id": "unit-e16f0e4f207df3e70306ffc3d669905e",
      "answer": [
        "site-56984822-00"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-44b63d4a717f41dd2d609e32285d02d8",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-ba77a2e18c9bedc0dbddb1eacd530fb7",
            "start": 19,
            "end": 35,
            "text": "site-56984822-00"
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
      "unit_id": "unit-4dff5f54518c9deb6319714c5c87122d",
      "answer": [
        "site-56984822-01"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-1ed8d923360af62dfe1e609c9ba62c62",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-ba77a2e18c9bedc0dbddb1eacd530fb7",
            "start": 37,
            "end": 53,
            "text": "site-56984822-01"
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
      "unit_id": "unit-7ad4c8bbe13590e5645ac2a6d2ee44a1",
      "answer": "option-823c5a1e4ed5d12c1bfeb39bb3f0845f",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-a1f3e5ce8f6fef69a2f824c147e85896",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-02831be9b0c5b5dbfed47c08054440d6",
            "start": 19,
            "end": 35,
            "text": "site-56984822-02"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-60eb489953d95789ee26b5de5772672d",
      "answer": "option-94c5019d2a2f69003475dacaffd9f034",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "expression-9f7ca089e8d22ca59055c37bd262482c",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-b71cc9233a2d01d4bacfe4b5b488270b",
            "start": 37,
            "end": 39,
            "text": "It"
          },
          {
            "id": "option-94c5019d2a2f69003475dacaffd9f034",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-b71cc9233a2d01d4bacfe4b5b488270b",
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
      "unit_id": "unit-73fbffa112dd963e3b026e4e5bc0a6eb",
      "answer": "option-0d6d8bdff1e0508580047efa1d9db2c4",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-1fa35e22117bce7c2632916b611d7424",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-f9187bb90359bb45dd9e64d21b43cc40",
            "start": 19,
            "end": 35,
            "text": "site-56984822-04"
          },
          {
            "id": "span-c572c23d0a92d5243e23009ebd667bd1",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-f5f2116980beeaca6a3a65ac092ed3fb",
            "start": 0,
            "end": 35,
            "text": "The register lists site-56984822-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-998600244976dd98fef49f00301ef569",
      "answer": "option-8e927f1c4688d98014a5d84b97f90f1a",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-b15614bb0aad7a3ffc22970b137a6c39",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-9f14ab7344a7ae36a9df68c790db17ad",
            "start": 19,
            "end": 35,
            "text": "site-56984822-05"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-570b21438b9330c67927b5eaf126d9fb",
      "answer": "option-04572206cc42eaf7e7c6f6ea67a7c0b2",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-9c5421d0aa9eef609dfe6960fc1154a4",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-f5f2116980beeaca6a3a65ac092ed3fb",
            "start": 19,
            "end": 35,
            "text": "site-56984822-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-9837a6bd2ccb61c8c523c29a77055921",
      "answer": "option-77f6fcf7e1ed16cb67db26036b09feb3",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-e6c2fb2a23f10da532bccb4d530f93e3",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-bc396277912be1e84b9e5825335415d5",
            "start": 19,
            "end": 35,
            "text": "site-56984822-07"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-b69c51186d4c7d35cb15958e3c57b286",
      "answer": "option-6a49c13a1136ffb098113eb1ee25c9e0",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-51f3039f73257dc44dcd3e0083fa492c",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-0a51c39f13a3dfa06249448630703f8c",
            "start": 19,
            "end": 35,
            "text": "site-56984822-08"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-ec2a98518e9f48d820396fc353415207",
      "answer": "option-31645af37ba5fea44edad7644ca92f5a",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-5069017b2e0f74d445e3c53e80e3fdda",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-5657c34520f927e0a213a4d0c9266fd4",
            "start": 19,
            "end": 35,
            "text": "site-56984822-09"
          },
          {
            "id": "span-6d986996f4c826b882752a2d433ba44f",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-ba77a2e18c9bedc0dbddb1eacd530fb7",
            "start": 0,
            "end": 78,
            "text": "The register lists site-56984822-00, site-56984822-01, site-56984822-alternate"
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
      "id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
      "ordinal": 1,
      "target_band": "B2",
      "genre": "opinion_article",
      "topic": "technology in daily life",
      "reading_purpose": "information_and_argument",
      "title": "site-56984822",
      "word_count": 748,
      "paragraphs": [
        {
          "id": "para-ba77a2e18c9bedc0dbddb1eacd530fb7",
          "text": "The register lists site-56984822-00, site-56984822-01, site-56984822-alternate. 5418709: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 7969275: People agreed to keep detailed records and come back before the end of the month. 5629225: Before the holidays, the committee asked residents to write one observation on a postcard. 1486194 4455491 8297626 8013215 5103002 1473106 3630318 4786314 4845261 7600024 4581726 4430520 8874489 2854528 7243155"
        },
        {
          "id": "para-b71cc9233a2d01d4bacfe4b5b488270b",
          "text": "The register lists site-56984822-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 8558900: A month earlier, these changes would have seemed impossible to everyone in the room. 8364670: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9571227: After lunch, visitors could examine the notes next to the window near the staircase. 7813968 7887265 6685705 5882540"
        },
        {
          "id": "para-02831be9b0c5b5dbfed47c08054440d6",
          "text": "The register lists site-56984822-02. 4742866: When the rain stopped, the younger volunteers carried every box back inside. 8837938: Before the holidays, the committee asked residents to write one observation on a postcard. 8242111: The manager cancelled the appointment and put the newspapers back on their original shelf. 7869067: During the second visit, each child received a card with a picture of the garden. 7072591 2634786 8878490 9506364 9184885"
        },
        {
          "id": "para-7886e850274b7b7fcabce22f98a327f3",
          "text": "The register lists site-56984822-03. 3380002: Once the shelves were empty, people brought the books down to the tram stop together. 8969515: The night staff disagreed with the decision and asked the director to leave the gate open. 4678201: The group met without a formal chair, since nobody had offered to lead the discussion. 8688997 4395764 9650753 425898 1982830 9911393 9765857 6494315 6855193 4554396 2298965 6833738 1872130 3473604 4195372"
        },
        {
          "id": "para-f9187bb90359bb45dd9e64d21b43cc40",
          "text": "The register lists site-56984822-04. 3923366: At first, the application arrived in a sealed envelope that someone left by the main door. 5252191: Older visitors wanted a bench beside the water so they could rest during the walk. 2808890: At first, the application arrived in a sealed envelope that someone left by the main door. 746723 149131 3937263 1016266 7978373 2485690 1536308 3993321 2356483 9193932 3136968 1301410 5837015 5179343"
        },
        {
          "id": "para-9f14ab7344a7ae36a9df68c790db17ad",
          "text": "The register lists site-56984822-05. 5379454: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 8576459: After lunch, visitors could examine the notes next to the window near the staircase. 2371850: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 5896740 6825265 4533899 1590897 852842 5061257 1109568 9439373 7728397 6719695 1156338 4955884 1413866 5572442 8784706 8480682 7235493"
        },
        {
          "id": "para-f5f2116980beeaca6a3a65ac092ed3fb",
          "text": "The register lists site-56984822-06. 5805719: The night staff disagreed with the decision and asked the director to leave the gate open. 2784201: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3407764: People agreed to keep detailed records and come back before the end of the month. 7865085 9107293 9766618 6411550 2330783 6461908 446368 7924320 5070253 5122240 7346936 4902635 7566996 1704109 2400104 4077104"
        },
        {
          "id": "para-bc396277912be1e84b9e5825335415d5",
          "text": "The register lists site-56984822-07. 3010424: After lunch, visitors could examine the notes next to the window near the staircase. 8945763: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 5461484: A month earlier, these changes would have seemed impossible to everyone in the room. 7813003: Older visitors wanted a bench beside the water so they could rest during the walk. 8770936 3610835"
        },
        {
          "id": "para-0a51c39f13a3dfa06249448630703f8c",
          "text": "The register lists site-56984822-08. 2305133: The night staff disagreed with the decision and asked the director to leave the gate open. 4404705: Several neighbours hoped to share the equipment, although the old timetable made that hard. 1912990: The manager cancelled the appointment and put the newspapers back on their original shelf. 4723442 7256605 4386626 6228250 4424233 1380654 1067224 6687134 154579 7677568 8596842 4915246 7201747 1411026 5977478 141832 8152784"
        },
        {
          "id": "para-5657c34520f927e0a213a4d0c9266fd4",
          "text": "The register lists site-56984822-09. 4416237: The group met without a formal chair, since nobody had offered to lead the discussion. 370245: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3289274: The night staff disagreed with the decision and asked the director to leave the gate open. 3519805 5537555 4602211 1129861 1875803 202970 8779732 5726125 9928100 5659849 758985 6771632 7769705 9151003 9655626 1806903"
        },
        {
          "id": "para-1b7f7c3a634a74a3b6b6d2d71e13d047",
          "text": "The register lists site-56984822-10. 7493719: After lunch, visitors could examine the notes next to the window near the staircase. 7931055: The new assistant was patient with callers and always let them explain what had happened. 731594: At first, the application arrived in a sealed envelope that someone left by the main door. 3722226 761055 2577386 8491873 6296386 5165966 121344 7233076 4421533 3596079 737788 8726107 2561122 9644082 7324141 4378089"
        }
      ]
    }
  ],
  "allocation_slots": {
    "q-a-1": {
      "question_id": "unit-e16f0e4f207df3e70306ffc3d669905e",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-2": {
      "question_id": "unit-4dff5f54518c9deb6319714c5c87122d",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-3": {
      "question_id": "unit-7ad4c8bbe13590e5645ac2a6d2ee44a1",
      "reading_operation": "Use surrounding language to determine the intended sense of a word or phrase."
    },
    "q-a-4": {
      "question_id": "unit-60eb489953d95789ee26b5de5772672d",
      "reading_operation": "Resolve a referring expression or interpret a cohesive link."
    },
    "q-a-5": {
      "question_id": "unit-73fbffa112dd963e3b026e4e5bc0a6eb",
      "reading_operation": "Identify the main message or summarize the text as a whole."
    },
    "q-a-6": {
      "question_id": "unit-998600244976dd98fef49f00301ef569",
      "reading_operation": "Derive a warranted implication from textual clues."
    },
    "q-a-7": {
      "question_id": "unit-570b21438b9330c67927b5eaf126d9fb",
      "reading_operation": "Explain the relationship between a claim, reason, and evidence using the text."
    },
    "q-a-8": {
      "question_id": "unit-9837a6bd2ccb61c8c523c29a77055921",
      "reading_operation": "Identify the function, order, or relationship of parts of the discourse."
    },
    "q-a-9": {
      "question_id": "unit-b69c51186d4c7d35cb15958e3c57b286",
      "reading_operation": "Identify the author's position or communicative intent from textual evidence."
    },
    "q-a-10": {
      "question_id": "unit-ec2a98518e9f48d820396fc353415207",
      "reading_operation": "Integrate information from separated parts of the same passage into a single supported interpretation."
    }
  }
}
```

### 2026-12-31 04:29:31 +0330 · reference_resolution · reference-spans

[Event 98](events/000098-20261231-042931+0330-reference_resolution-reference-spans.json)

```
{
  "slot": "q-a-4",
  "opportunity_id": "o-04",
  "target_span_id": "s-83fec51e905c968f4da63643f0b106",
  "options": {
    "a": {
      "span_id": "s-29fd3c58eb01329c7bcede92a143f9",
      "paragraph": "b",
      "text": "The register",
      "sentence_id": "b1",
      "context": null,
      "start": 0,
      "end": 12
    },
    "b": {
      "span_id": "s-65d3ec7131fd88ad9ac57996a0c31e",
      "paragraph": "b",
      "text": "The cabinet",
      "sentence_id": "b3",
      "context": null,
      "start": 49,
      "end": 60
    },
    "c": {
      "span_id": "s-f921211badb6c9ad1a69e147d48fda",
      "paragraph": "b",
      "text": "the ledger",
      "sentence_id": "b3",
      "context": null,
      "start": 65,
      "end": 75
    },
    "d": {
      "span_id": "s-eacc54e6959a5aca407b4b033a2cac",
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

### 2026-12-31 04:29:31 +0330 · questions · candidate-validated

[Event 99](events/000099-20261231-042931+0330-questions-candidate-validated.json)

```
{
  "questions": [
    {
      "difficulty": "A2",
      "id": "unit-e16f0e4f207df3e70306ffc3d669905e",
      "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
      "target_band": "B2",
      "competency": "R02",
      "prompt": "What site-56984822 detail appears at number 1?",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 12
      }
    },
    {
      "difficulty": "B2",
      "id": "unit-4dff5f54518c9deb6319714c5c87122d",
      "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
      "target_band": "B2",
      "competency": "R02",
      "prompt": "What site-56984822 detail appears at number 2?",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 12
      }
    },
    {
      "difficulty": "A2",
      "id": "unit-7ad4c8bbe13590e5645ac2a6d2ee44a1",
      "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
      "target_band": "B2",
      "competency": "R03",
      "prompt": "What site-56984822 detail appears at number 3?",
      "family": "VOCABULARY_IN_CONTEXT",
      "response": {
        "options": [
          {
            "id": "option-823c5a1e4ed5d12c1bfeb39bb3f0845f",
            "text": "Detail 3 choice a"
          },
          {
            "id": "option-956d48d89ac34a3b948a9208f97d6a3b",
            "text": "Detail 3 choice b"
          },
          {
            "id": "option-dc3215983f1ebe1c6827b9223fde637d",
            "text": "Detail 3 choice d"
          },
          {
            "id": "option-f78aab55e2172e6dccb10b597f1bf56c",
            "text": "Detail 3 choice c"
          }
        ]
      }
    },
    {
      "difficulty": "A2",
      "id": "unit-60eb489953d95789ee26b5de5772672d",
      "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
      "target_band": "B2",
      "competency": "R06",
      "prompt": "In paragraph B, what does “It” refer to?",
      "family": "REFERENCE_IDENTIFICATION",
      "response": {
        "options": [
          {
            "id": "option-4e58d731d8e11a164a8d11f7aff228cf",
            "text": "The cabinet"
          },
          {
            "id": "option-87c8ae1e0faa84d37ea2c1501bf63519",
            "text": "the noticeboard"
          },
          {
            "id": "option-94c5019d2a2f69003475dacaffd9f034",
            "text": "The register"
          },
          {
            "id": "option-bbc08d1d5ce1de5b8172ab06cc6cfcec",
            "text": "the ledger"
          }
        ],
        "expression": {
          "id": "expression-9f7ca089e8d22ca59055c37bd262482c",
          "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
          "paragraph_id": "para-b71cc9233a2d01d4bacfe4b5b488270b",
          "start": 37,
          "end": 39,
          "text": "It"
        }
      }
    },
    {
      "difficulty": "B1",
      "id": "unit-73fbffa112dd963e3b026e4e5bc0a6eb",
      "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
      "target_band": "B2",
      "competency": "R01",
      "prompt": "What site-56984822 detail appears at number 5?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-05867b3e6a2dfc0347af9c6864813508",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
            "text": "Detail 5 choice a"
          },
          {
            "id": "option-57f78101cbf775f351bf46fcbdd370dc",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-b9d8dc2188f11e28092e805137929db9",
            "text": "Detail 5 choice d"
          }
        ]
      }
    },
    {
      "difficulty": "B1",
      "task_id": "group-8745670d3aad4b27aa9cb4b74d9b6ba7",
      "id": "unit-998600244976dd98fef49f00301ef569",
      "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
      "target_band": "B2",
      "competency": "R04",
      "prompt": "What site-56984822 detail appears at number 6?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-8745670d3aad4b27aa9cb4b74d9b6ba7"
      }
    },
    {
      "difficulty": "B2",
      "task_id": "group-8745670d3aad4b27aa9cb4b74d9b6ba7",
      "id": "unit-570b21438b9330c67927b5eaf126d9fb",
      "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
      "target_band": "B2",
      "competency": "R08",
      "prompt": "What site-56984822 detail appears at number 7?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-8745670d3aad4b27aa9cb4b74d9b6ba7"
      }
    },
    {
      "difficulty": "C2",
      "task_id": "group-8745670d3aad4b27aa9cb4b74d9b6ba7",
      "id": "unit-9837a6bd2ccb61c8c523c29a77055921",
      "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
      "target_band": "B2",
      "competency": "R05",
      "prompt": "What site-56984822 detail appears at number 8?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-8745670d3aad4b27aa9cb4b74d9b6ba7"
      }
    },
    {
      "difficulty": "C1",
      "id": "unit-b69c51186d4c7d35cb15958e3c57b286",
      "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
      "target_band": "B2",
      "competency": "R07",
      "prompt": "What site-56984822 detail appears at number 9?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-6a49c13a1136ffb098113eb1ee25c9e0",
            "text": "Detail 9 choice a"
          },
          {
            "id": "option-bde27d9054837f647a68d475ab559422",
            "text": "Detail 9 choice b"
          },
          {
            "id": "option-bf344c9e0aa848d8ba953d8fb4512744",
            "text": "Detail 9 choice c"
          },
          {
            "id": "option-d58c13f53971b154e88002e4e91fe0eb",
            "text": "Detail 9 choice d"
          }
        ]
      }
    },
    {
      "difficulty": "C2",
      "id": "unit-ec2a98518e9f48d820396fc353415207",
      "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
      "target_band": "B2",
      "competency": "R09",
      "prompt": "What site-56984822 detail appears at number 10?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-31645af37ba5fea44edad7644ca92f5a",
            "text": "Detail 10 choice a"
          },
          {
            "id": "option-5b8a66bd0f68f7f440b4d2770a7681a1",
            "text": "Detail 10 choice c"
          },
          {
            "id": "option-d12e1f0e698b81e554dfc7fb0165814c",
            "text": "Detail 10 choice b"
          },
          {
            "id": "option-daea8f6e8424ce588d0815b5b7a57cc6",
            "text": "Detail 10 choice d"
          }
        ]
      }
    }
  ],
  "author_answers": [
    {
      "unit_id": "unit-e16f0e4f207df3e70306ffc3d669905e",
      "answer": [
        "site-56984822-00"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-44b63d4a717f41dd2d609e32285d02d8",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-ba77a2e18c9bedc0dbddb1eacd530fb7",
            "start": 19,
            "end": 35,
            "text": "site-56984822-00"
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
      "unit_id": "unit-4dff5f54518c9deb6319714c5c87122d",
      "answer": [
        "site-56984822-01"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-1ed8d923360af62dfe1e609c9ba62c62",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-ba77a2e18c9bedc0dbddb1eacd530fb7",
            "start": 37,
            "end": 53,
            "text": "site-56984822-01"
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
      "unit_id": "unit-7ad4c8bbe13590e5645ac2a6d2ee44a1",
      "answer": "option-823c5a1e4ed5d12c1bfeb39bb3f0845f",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-a1f3e5ce8f6fef69a2f824c147e85896",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-02831be9b0c5b5dbfed47c08054440d6",
            "start": 19,
            "end": 35,
            "text": "site-56984822-02"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-60eb489953d95789ee26b5de5772672d",
      "answer": "option-94c5019d2a2f69003475dacaffd9f034",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "expression-9f7ca089e8d22ca59055c37bd262482c",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-b71cc9233a2d01d4bacfe4b5b488270b",
            "start": 37,
            "end": 39,
            "text": "It"
          },
          {
            "id": "option-94c5019d2a2f69003475dacaffd9f034",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-b71cc9233a2d01d4bacfe4b5b488270b",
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
      "unit_id": "unit-73fbffa112dd963e3b026e4e5bc0a6eb",
      "answer": "option-0d6d8bdff1e0508580047efa1d9db2c4",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-1fa35e22117bce7c2632916b611d7424",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-f9187bb90359bb45dd9e64d21b43cc40",
            "start": 19,
            "end": 35,
            "text": "site-56984822-04"
          },
          {
            "id": "span-c572c23d0a92d5243e23009ebd667bd1",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-f5f2116980beeaca6a3a65ac092ed3fb",
            "start": 0,
            "end": 35,
            "text": "The register lists site-56984822-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-998600244976dd98fef49f00301ef569",
      "answer": "option-8e927f1c4688d98014a5d84b97f90f1a",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-b15614bb0aad7a3ffc22970b137a6c39",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-9f14ab7344a7ae36a9df68c790db17ad",
            "start": 19,
            "end": 35,
            "text": "site-56984822-05"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-570b21438b9330c67927b5eaf126d9fb",
      "answer": "option-04572206cc42eaf7e7c6f6ea67a7c0b2",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-9c5421d0aa9eef609dfe6960fc1154a4",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-f5f2116980beeaca6a3a65ac092ed3fb",
            "start": 19,
            "end": 35,
            "text": "site-56984822-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-9837a6bd2ccb61c8c523c29a77055921",
      "answer": "option-77f6fcf7e1ed16cb67db26036b09feb3",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-e6c2fb2a23f10da532bccb4d530f93e3",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-bc396277912be1e84b9e5825335415d5",
            "start": 19,
            "end": 35,
            "text": "site-56984822-07"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-b69c51186d4c7d35cb15958e3c57b286",
      "answer": "option-6a49c13a1136ffb098113eb1ee25c9e0",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-51f3039f73257dc44dcd3e0083fa492c",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-0a51c39f13a3dfa06249448630703f8c",
            "start": 19,
            "end": 35,
            "text": "site-56984822-08"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-ec2a98518e9f48d820396fc353415207",
      "answer": "option-31645af37ba5fea44edad7644ca92f5a",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-5069017b2e0f74d445e3c53e80e3fdda",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-5657c34520f927e0a213a4d0c9266fd4",
            "start": 19,
            "end": 35,
            "text": "site-56984822-09"
          },
          {
            "id": "span-6d986996f4c826b882752a2d433ba44f",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-ba77a2e18c9bedc0dbddb1eacd530fb7",
            "start": 0,
            "end": 78,
            "text": "The register lists site-56984822-00, site-56984822-01, site-56984822-alternate"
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
      "id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
      "ordinal": 1,
      "target_band": "B2",
      "genre": "opinion_article",
      "topic": "technology in daily life",
      "reading_purpose": "information_and_argument",
      "title": "site-56984822",
      "word_count": 748,
      "paragraphs": [
        {
          "id": "para-ba77a2e18c9bedc0dbddb1eacd530fb7",
          "text": "The register lists site-56984822-00, site-56984822-01, site-56984822-alternate. 5418709: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 7969275: People agreed to keep detailed records and come back before the end of the month. 5629225: Before the holidays, the committee asked residents to write one observation on a postcard. 1486194 4455491 8297626 8013215 5103002 1473106 3630318 4786314 4845261 7600024 4581726 4430520 8874489 2854528 7243155"
        },
        {
          "id": "para-b71cc9233a2d01d4bacfe4b5b488270b",
          "text": "The register lists site-56984822-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 8558900: A month earlier, these changes would have seemed impossible to everyone in the room. 8364670: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9571227: After lunch, visitors could examine the notes next to the window near the staircase. 7813968 7887265 6685705 5882540"
        },
        {
          "id": "para-02831be9b0c5b5dbfed47c08054440d6",
          "text": "The register lists site-56984822-02. 4742866: When the rain stopped, the younger volunteers carried every box back inside. 8837938: Before the holidays, the committee asked residents to write one observation on a postcard. 8242111: The manager cancelled the appointment and put the newspapers back on their original shelf. 7869067: During the second visit, each child received a card with a picture of the garden. 7072591 2634786 8878490 9506364 9184885"
        },
        {
          "id": "para-7886e850274b7b7fcabce22f98a327f3",
          "text": "The register lists site-56984822-03. 3380002: Once the shelves were empty, people brought the books down to the tram stop together. 8969515: The night staff disagreed with the decision and asked the director to leave the gate open. 4678201: The group met without a formal chair, since nobody had offered to lead the discussion. 8688997 4395764 9650753 425898 1982830 9911393 9765857 6494315 6855193 4554396 2298965 6833738 1872130 3473604 4195372"
        },
        {
          "id": "para-f9187bb90359bb45dd9e64d21b43cc40",
          "text": "The register lists site-56984822-04. 3923366: At first, the application arrived in a sealed envelope that someone left by the main door. 5252191: Older visitors wanted a bench beside the water so they could rest during the walk. 2808890: At first, the application arrived in a sealed envelope that someone left by the main door. 746723 149131 3937263 1016266 7978373 2485690 1536308 3993321 2356483 9193932 3136968 1301410 5837015 5179343"
        },
        {
          "id": "para-9f14ab7344a7ae36a9df68c790db17ad",
          "text": "The register lists site-56984822-05. 5379454: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 8576459: After lunch, visitors could examine the notes next to the window near the staircase. 2371850: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 5896740 6825265 4533899 1590897 852842 5061257 1109568 9439373 7728397 6719695 1156338 4955884 1413866 5572442 8784706 8480682 7235493"
        },
        {
          "id": "para-f5f2116980beeaca6a3a65ac092ed3fb",
          "text": "The register lists site-56984822-06. 5805719: The night staff disagreed with the decision and asked the director to leave the gate open. 2784201: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3407764: People agreed to keep detailed records and come back before the end of the month. 7865085 9107293 9766618 6411550 2330783 6461908 446368 7924320 5070253 5122240 7346936 4902635 7566996 1704109 2400104 4077104"
        },
        {
          "id": "para-bc396277912be1e84b9e5825335415d5",
          "text": "The register lists site-56984822-07. 3010424: After lunch, visitors could examine the notes next to the window near the staircase. 8945763: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 5461484: A month earlier, these changes would have seemed impossible to everyone in the room. 7813003: Older visitors wanted a bench beside the water so they could rest during the walk. 8770936 3610835"
        },
        {
          "id": "para-0a51c39f13a3dfa06249448630703f8c",
          "text": "The register lists site-56984822-08. 2305133: The night staff disagreed with the decision and asked the director to leave the gate open. 4404705: Several neighbours hoped to share the equipment, although the old timetable made that hard. 1912990: The manager cancelled the appointment and put the newspapers back on their original shelf. 4723442 7256605 4386626 6228250 4424233 1380654 1067224 6687134 154579 7677568 8596842 4915246 7201747 1411026 5977478 141832 8152784"
        },
        {
          "id": "para-5657c34520f927e0a213a4d0c9266fd4",
          "text": "The register lists site-56984822-09. 4416237: The group met without a formal chair, since nobody had offered to lead the discussion. 370245: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3289274: The night staff disagreed with the decision and asked the director to leave the gate open. 3519805 5537555 4602211 1129861 1875803 202970 8779732 5726125 9928100 5659849 758985 6771632 7769705 9151003 9655626 1806903"
        },
        {
          "id": "para-1b7f7c3a634a74a3b6b6d2d71e13d047",
          "text": "The register lists site-56984822-10. 7493719: After lunch, visitors could examine the notes next to the window near the staircase. 7931055: The new assistant was patient with callers and always let them explain what had happened. 731594: At first, the application arrived in a sealed envelope that someone left by the main door. 3722226 761055 2577386 8491873 6296386 5165966 121344 7233076 4421533 3596079 737788 8726107 2561122 9644082 7324141 4378089"
        }
      ]
    }
  ],
  "allocation_slots": {
    "q-a-1": {
      "question_id": "unit-e16f0e4f207df3e70306ffc3d669905e",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-2": {
      "question_id": "unit-4dff5f54518c9deb6319714c5c87122d",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-3": {
      "question_id": "unit-7ad4c8bbe13590e5645ac2a6d2ee44a1",
      "reading_operation": "Use surrounding language to determine the intended sense of a word or phrase."
    },
    "q-a-4": {
      "question_id": "unit-60eb489953d95789ee26b5de5772672d",
      "reading_operation": "Resolve a referring expression or interpret a cohesive link."
    },
    "q-a-5": {
      "question_id": "unit-73fbffa112dd963e3b026e4e5bc0a6eb",
      "reading_operation": "Identify the main message or summarize the text as a whole."
    },
    "q-a-6": {
      "question_id": "unit-998600244976dd98fef49f00301ef569",
      "reading_operation": "Derive a warranted implication from textual clues."
    },
    "q-a-7": {
      "question_id": "unit-570b21438b9330c67927b5eaf126d9fb",
      "reading_operation": "Explain the relationship between a claim, reason, and evidence using the text."
    },
    "q-a-8": {
      "question_id": "unit-9837a6bd2ccb61c8c523c29a77055921",
      "reading_operation": "Identify the function, order, or relationship of parts of the discourse."
    },
    "q-a-9": {
      "question_id": "unit-b69c51186d4c7d35cb15958e3c57b286",
      "reading_operation": "Identify the author's position or communicative intent from textual evidence."
    },
    "q-a-10": {
      "question_id": "unit-ec2a98518e9f48d820396fc353415207",
      "reading_operation": "Integrate information from separated parts of the same passage into a single supported interpretation."
    }
  }
}
```

## Independent answers

### 2026-12-31 04:29:32 +0330 · review · independent-answers

[Event 118](events/000118-20261231-042932+0330-review-independent-answers.json)

```
[
  {
    "unit_id": "unit-e16f0e4f207df3e70306ffc3d669905e",
    "answer": "site-56984822-00",
    "evidence": {
      "anchors": [
        {
          "id": "span-205aa9f3e3e3b49811bf8a357040f08c",
          "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
          "paragraph_id": "para-ba77a2e18c9bedc0dbddb1eacd530fb7",
          "start": 19,
          "end": 35,
          "text": "site-56984822-00"
        }
      ],
      "searched_paragraph_ids": [],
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
      "site-56984822-00"
    ],
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-4dff5f54518c9deb6319714c5c87122d",
    "answer": "site-56984822-01",
    "evidence": {
      "anchors": [
        {
          "id": "span-f4562988976938dd1ed777fc1684a32c",
          "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
          "paragraph_id": "para-ba77a2e18c9bedc0dbddb1eacd530fb7",
          "start": 37,
          "end": 53,
          "text": "site-56984822-01"
        }
      ],
      "searched_paragraph_ids": [],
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
      "site-56984822-01"
    ],
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-7ad4c8bbe13590e5645ac2a6d2ee44a1",
    "answer": "option-823c5a1e4ed5d12c1bfeb39bb3f0845f",
    "evidence": {
      "anchors": [
        {
          "id": "span-47ed432199a1eefaa552c0da4ef17da0",
          "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
          "paragraph_id": "para-02831be9b0c5b5dbfed47c08054440d6",
          "start": 19,
          "end": 35,
          "text": "site-56984822-02"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-823c5a1e4ed5d12c1bfeb39bb3f0845f",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a.",
        "distractor_check": null
      },
      {
        "option": "option-956d48d89ac34a3b948a9208f97d6a3b",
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
        "option": "option-f78aab55e2172e6dccb10b597f1bf56c",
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
        "option": "option-dc3215983f1ebe1c6827b9223fde637d",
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
    "author_answer": "option-823c5a1e4ed5d12c1bfeb39bb3f0845f",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-60eb489953d95789ee26b5de5772672d",
    "answer": "option-94c5019d2a2f69003475dacaffd9f034",
    "evidence": {
      "anchors": [
        {
          "id": "expression-9f7ca089e8d22ca59055c37bd262482c",
          "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
          "paragraph_id": "para-b71cc9233a2d01d4bacfe4b5b488270b",
          "start": 37,
          "end": 39,
          "text": "It"
        },
        {
          "id": "option-94c5019d2a2f69003475dacaffd9f034",
          "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
          "paragraph_id": "para-b71cc9233a2d01d4bacfe4b5b488270b",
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
        "option": "option-94c5019d2a2f69003475dacaffd9f034",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a.",
        "distractor_check": null
      },
      {
        "option": "option-4e58d731d8e11a164a8d11f7aff228cf",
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
        "option": "option-bbc08d1d5ce1de5b8172ab06cc6cfcec",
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
        "option": "option-87c8ae1e0faa84d37ea2c1501bf63519",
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
    "author_answer": "option-94c5019d2a2f69003475dacaffd9f034",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-73fbffa112dd963e3b026e4e5bc0a6eb",
    "answer": "option-0d6d8bdff1e0508580047efa1d9db2c4",
    "evidence": {
      "anchors": [
        {
          "id": "span-fddc498b5a16fedfed5d3cfcc5c002a6",
          "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
          "paragraph_id": "para-f9187bb90359bb45dd9e64d21b43cc40",
          "start": 19,
          "end": 35,
          "text": "site-56984822-04"
        },
        {
          "id": "span-d30411c1a562cd03237ac06455e710c3",
          "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
          "paragraph_id": "para-f5f2116980beeaca6a3a65ac092ed3fb",
          "start": 0,
          "end": 35,
          "text": "The register lists site-56984822-06"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-0d6d8bdff1e0508580047efa1d9db2c4",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a.",
        "distractor_check": null
      },
      {
        "option": "option-05867b3e6a2dfc0347af9c6864813508",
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
        "option": "option-57f78101cbf775f351bf46fcbdd370dc",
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
        "option": "option-b9d8dc2188f11e28092e805137929db9",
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
    "author_answer": "option-0d6d8bdff1e0508580047efa1d9db2c4",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-998600244976dd98fef49f00301ef569",
    "answer": "option-8e927f1c4688d98014a5d84b97f90f1a",
    "evidence": {
      "anchors": [
        {
          "id": "span-4853046918b8fdf80bc2be1f7c347d5b",
          "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
          "paragraph_id": "para-9f14ab7344a7ae36a9df68c790db17ad",
          "start": 19,
          "end": 35,
          "text": "site-56984822-05"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-fbfade12356cd22173ff35872dea00d4",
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
        "option": "option-8e927f1c4688d98014a5d84b97f90f1a",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b.",
        "distractor_check": null
      },
      {
        "option": "option-04572206cc42eaf7e7c6f6ea67a7c0b2",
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
        "option": "option-77f6fcf7e1ed16cb67db26036b09feb3",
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
    "author_answer": "option-8e927f1c4688d98014a5d84b97f90f1a",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-570b21438b9330c67927b5eaf126d9fb",
    "answer": "option-04572206cc42eaf7e7c6f6ea67a7c0b2",
    "evidence": {
      "anchors": [
        {
          "id": "span-ea1c3356a84fad4c8d1094ebd7a5000a",
          "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
          "paragraph_id": "para-f5f2116980beeaca6a3a65ac092ed3fb",
          "start": 19,
          "end": 35,
          "text": "site-56984822-06"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-fbfade12356cd22173ff35872dea00d4",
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
        "option": "option-8e927f1c4688d98014a5d84b97f90f1a",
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
        "option": "option-04572206cc42eaf7e7c6f6ea67a7c0b2",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c.",
        "distractor_check": null
      },
      {
        "option": "option-77f6fcf7e1ed16cb67db26036b09feb3",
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
    "author_answer": "option-04572206cc42eaf7e7c6f6ea67a7c0b2",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-9837a6bd2ccb61c8c523c29a77055921",
    "answer": "option-77f6fcf7e1ed16cb67db26036b09feb3",
    "evidence": {
      "anchors": [
        {
          "id": "span-92883b8ac58f3069a76113e26b8077e4",
          "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
          "paragraph_id": "para-bc396277912be1e84b9e5825335415d5",
          "start": 19,
          "end": 35,
          "text": "site-56984822-07"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-fbfade12356cd22173ff35872dea00d4",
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
        "option": "option-8e927f1c4688d98014a5d84b97f90f1a",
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
        "option": "option-04572206cc42eaf7e7c6f6ea67a7c0b2",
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
        "option": "option-77f6fcf7e1ed16cb67db26036b09feb3",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d.",
        "distractor_check": null
      }
    ],
    "synthesis": null,
    "author_answer": "option-77f6fcf7e1ed16cb67db26036b09feb3",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-b69c51186d4c7d35cb15958e3c57b286",
    "answer": "option-6a49c13a1136ffb098113eb1ee25c9e0",
    "evidence": {
      "anchors": [
        {
          "id": "span-35d4c23aa33036d7430eda1c0bc43cc9",
          "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
          "paragraph_id": "para-0a51c39f13a3dfa06249448630703f8c",
          "start": 19,
          "end": 35,
          "text": "site-56984822-08"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-6a49c13a1136ffb098113eb1ee25c9e0",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a.",
        "distractor_check": null
      },
      {
        "option": "option-bde27d9054837f647a68d475ab559422",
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
        "option": "option-bf344c9e0aa848d8ba953d8fb4512744",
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
        "option": "option-d58c13f53971b154e88002e4e91fe0eb",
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
    "author_answer": "option-6a49c13a1136ffb098113eb1ee25c9e0",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-ec2a98518e9f48d820396fc353415207",
    "answer": "option-31645af37ba5fea44edad7644ca92f5a",
    "evidence": {
      "anchors": [
        {
          "id": "span-d03b01578b7697f38e9084ead8e47323",
          "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
          "paragraph_id": "para-5657c34520f927e0a213a4d0c9266fd4",
          "start": 19,
          "end": 35,
          "text": "site-56984822-09"
        },
        {
          "id": "span-06ac50f16dec07f00cea8c947c16644d",
          "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
          "paragraph_id": "para-ba77a2e18c9bedc0dbddb1eacd530fb7",
          "start": 0,
          "end": 78,
          "text": "The register lists site-56984822-00, site-56984822-01, site-56984822-alternate"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-31645af37ba5fea44edad7644ca92f5a",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a.",
        "distractor_check": null
      },
      {
        "option": "option-d12e1f0e698b81e554dfc7fb0165814c",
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
        "option": "option-5b8a66bd0f68f7f440b4d2770a7681a1",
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
        "option": "option-daea8f6e8424ce588d0815b5b7a57cc6",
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
          "paragraph": "para-5657c34520f927e0a213a4d0c9266fd4",
          "contribution": "Synthetic contribution from j."
        },
        {
          "paragraph": "para-ba77a2e18c9bedc0dbddb1eacd530fb7",
          "contribution": "Synthetic contribution from a."
        }
      ],
      "explanation": "Synthetic fixture combines the specified contributions."
    },
    "author_answer": "option-31645af37ba5fea44edad7644ca92f5a",
    "key_agreement": true,
    "evidence_validation": "passed"
  }
]
```

## Reviews

### 2026-12-31 04:29:28 +0330 · answer_semantics · operation-started

[Event 48](events/000048-20261231-042928+0330-answer_semantics-operation-started.json)

```
{
  "module_id": "db052287-577b-4d16-8bb4-07582c4f0ffe",
  "operation": "review",
  "request": {
    "segment": "answer_semantics",
    "passage_version": "2685210c123f633fbed89d8d059e34d9c1410efc355b63772c3eb1945f202fa1",
    "title": "site-56984822",
    "passage": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 79,
        "text": "The register lists site-56984822-00, site-56984822-01, site-56984822-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 80,
        "end": 178,
        "text": "5418709: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 179,
        "end": 269,
        "text": "7969275: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 270,
        "end": 369,
        "text": "5629225: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 370,
        "end": 489,
        "text": "1486194 4455491 8297626 8013215 5103002 1473106 3630318 4786314 4845261 7600024 4581726 4430520 8874489 2854528 7243155"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-03."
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
        "end": 213,
        "text": "8558900: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 214,
        "end": 314,
        "text": "8364670: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 315,
        "end": 408,
        "text": "9571227: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 409,
        "end": 440,
        "text": "7813968 7887265 6685705 5882540"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 37,
        "end": 122,
        "text": "4742866: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 123,
        "end": 222,
        "text": "8837938: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 223,
        "end": 322,
        "text": "8242111: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 323,
        "end": 413,
        "text": "7869067: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 414,
        "end": 453,
        "text": "7072591 2634786 8878490 9506364 9184885"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 37,
        "end": 131,
        "text": "3380002: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 132,
        "end": 231,
        "text": "8969515: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 232,
        "end": 327,
        "text": "4678201: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 328,
        "end": 446,
        "text": "8688997 4395764 9650753 425898 1982830 9911393 9765857 6494315 6855193 4554396 2298965 6833738 1872130 3473604 4195372"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 37,
        "end": 136,
        "text": "3923366: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 137,
        "end": 228,
        "text": "5252191: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 229,
        "end": 328,
        "text": "2808890: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 329,
        "end": 438,
        "text": "746723 149131 3937263 1016266 7978373 2485690 1536308 3993321 2356483 9193932 3136968 1301410 5837015 5179343"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 37,
        "end": 135,
        "text": "5379454: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 136,
        "end": 229,
        "text": "8576459: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 230,
        "end": 328,
        "text": "2371850: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 329,
        "end": 463,
        "text": "5896740 6825265 4533899 1590897 852842 5061257 1109568 9439373 7728397 6719695 1156338 4955884 1413866 5572442 8784706 8480682 7235493"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 37,
        "end": 136,
        "text": "5805719: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 137,
        "end": 237,
        "text": "2784201: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 238,
        "end": 328,
        "text": "3407764: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 329,
        "end": 455,
        "text": "7865085 9107293 9766618 6411550 2330783 6461908 446368 7924320 5070253 5122240 7346936 4902635 7566996 1704109 2400104 4077104"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 37,
        "end": 130,
        "text": "3010424: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 131,
        "end": 229,
        "text": "8945763: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 230,
        "end": 323,
        "text": "5461484: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 324,
        "end": 415,
        "text": "7813003: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "start": 416,
        "end": 431,
        "text": "8770936 3610835"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 37,
        "end": 136,
        "text": "2305133: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 137,
        "end": 237,
        "text": "4404705: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 238,
        "end": 337,
        "text": "1912990: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 338,
        "end": 471,
        "text": "4723442 7256605 4386626 6228250 4424233 1380654 1067224 6687134 154579 7677568 8596842 4915246 7201747 1411026 5977478 141832 8152784"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "start": 37,
        "end": 132,
        "text": "4416237: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "start": 133,
        "end": 232,
        "text": "370245: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "start": 233,
        "end": 332,
        "text": "3289274: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "start": 333,
        "end": 458,
        "text": "3519805 5537555 4602211 1129861 1875803 202970 8779732 5726125 9928100 5659849 758985 6771632 7769705 9151003 9655626 1806903"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "start": 37,
        "end": 130,
        "text": "7493719: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "start": 131,
        "end": 229,
        "text": "7931055: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "start": 230,
        "end": 328,
        "text": "731594: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "start": 329,
        "end": 453,
        "text": "3722226 761055 2577386 8491873 6296386 5165966 121344 7233076 4421533 3596079 737788 8726107 2561122 9644082 7324141 4378089"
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
        "prompt": "What site-56984822 detail appears at number 5?",
        "options": [
          {
            "id": "option-05867b3e6a2dfc0347af9c6864813508",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
            "text": "Detail 5 choice a with different wording"
          },
          {
            "id": "option-57f78101cbf775f351bf46fcbdd370dc",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-b9d8dc2188f11e28092e805137929db9",
            "text": "Detail 5 choice d"
          }
        ],
        "keyed_option": {
          "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
          "text": "Detail 5 choice a with different wording"
        },
        "keyed_answer": "option-0d6d8bdff1e0508580047efa1d9db2c4",
        "approved_answer": "Detail 5 choice a",
        "evidence_identifiers": [
          "e1",
          "g1"
        ],
        "authored_evidence": [
          {
            "id": "span-1fa35e22117bce7c2632916b611d7424",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-f9187bb90359bb45dd9e64d21b43cc40",
            "paragraph_ref": "e",
            "sentence_ids": [
              "e1"
            ],
            "start": 19,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "site-56984822-04"
          },
          {
            "id": "span-c572c23d0a92d5243e23009ebd667bd1",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-f5f2116980beeaca6a3a65ac092ed3fb",
            "paragraph_ref": "g",
            "sentence_ids": [
              "g1"
            ],
            "start": 0,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "The register lists site-56984822-06"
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

### 2026-12-31 04:29:29 +0330 · answer_semantics · decoded-response

[Event 49](events/000049-20261231-042929+0330-answer_semantics-decoded-response.json)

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

### 2026-12-31 04:29:29 +0330 · answer_semantics · validated-response

[Event 50](events/000050-20261231-042929+0330-answer_semantics-validated-response.json)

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

### 2026-12-31 04:29:29 +0330 · rejection_adjudication · adjudication-request

[Event 53](events/000053-20261231-042929+0330-rejection_adjudication-adjudication-request.json)

```
{
  "segment": "rejection_adjudication",
  "adjudication_policy_version": 1,
  "passage_version": "2685210c123f633fbed89d8d059e34d9c1410efc355b63772c3eb1945f202fa1",
  "title": "site-56984822",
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
      "end": 79,
      "text": "The register lists site-56984822-00, site-56984822-01, site-56984822-alternate."
    },
    {
      "id": "a2",
      "paragraph": "a",
      "start": 80,
      "end": 178,
      "text": "5418709: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
    },
    {
      "id": "a3",
      "paragraph": "a",
      "start": 179,
      "end": 269,
      "text": "7969275: People agreed to keep detailed records and come back before the end of the month."
    },
    {
      "id": "a4",
      "paragraph": "a",
      "start": 270,
      "end": 369,
      "text": "5629225: Before the holidays, the committee asked residents to write one observation on a postcard."
    },
    {
      "id": "a5",
      "paragraph": "a",
      "start": 370,
      "end": 489,
      "text": "1486194 4455491 8297626 8013215 5103002 1473106 3630318 4786314 4845261 7600024 4581726 4430520 8874489 2854528 7243155"
    },
    {
      "id": "b1",
      "paragraph": "b",
      "start": 0,
      "end": 36,
      "text": "The register lists site-56984822-03."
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
      "end": 213,
      "text": "8558900: A month earlier, these changes would have seemed impossible to everyone in the room."
    },
    {
      "id": "b5",
      "paragraph": "b",
      "start": 214,
      "end": 314,
      "text": "8364670: Several neighbours hoped to share the equipment, although the old timetable made that hard."
    },
    {
      "id": "b6",
      "paragraph": "b",
      "start": 315,
      "end": 408,
      "text": "9571227: After lunch, visitors could examine the notes next to the window near the staircase."
    },
    {
      "id": "b7",
      "paragraph": "b",
      "start": 409,
      "end": 440,
      "text": "7813968 7887265 6685705 5882540"
    },
    {
      "id": "c1",
      "paragraph": "c",
      "start": 0,
      "end": 36,
      "text": "The register lists site-56984822-02."
    },
    {
      "id": "c2",
      "paragraph": "c",
      "start": 37,
      "end": 122,
      "text": "4742866: When the rain stopped, the younger volunteers carried every box back inside."
    },
    {
      "id": "c3",
      "paragraph": "c",
      "start": 123,
      "end": 222,
      "text": "8837938: Before the holidays, the committee asked residents to write one observation on a postcard."
    },
    {
      "id": "c4",
      "paragraph": "c",
      "start": 223,
      "end": 322,
      "text": "8242111: The manager cancelled the appointment and put the newspapers back on their original shelf."
    },
    {
      "id": "c5",
      "paragraph": "c",
      "start": 323,
      "end": 413,
      "text": "7869067: During the second visit, each child received a card with a picture of the garden."
    },
    {
      "id": "c6",
      "paragraph": "c",
      "start": 414,
      "end": 453,
      "text": "7072591 2634786 8878490 9506364 9184885"
    },
    {
      "id": "d1",
      "paragraph": "d",
      "start": 0,
      "end": 36,
      "text": "The register lists site-56984822-03."
    },
    {
      "id": "d2",
      "paragraph": "d",
      "start": 37,
      "end": 131,
      "text": "3380002: Once the shelves were empty, people brought the books down to the tram stop together."
    },
    {
      "id": "d3",
      "paragraph": "d",
      "start": 132,
      "end": 231,
      "text": "8969515: The night staff disagreed with the decision and asked the director to leave the gate open."
    },
    {
      "id": "d4",
      "paragraph": "d",
      "start": 232,
      "end": 327,
      "text": "4678201: The group met without a formal chair, since nobody had offered to lead the discussion."
    },
    {
      "id": "d5",
      "paragraph": "d",
      "start": 328,
      "end": 446,
      "text": "8688997 4395764 9650753 425898 1982830 9911393 9765857 6494315 6855193 4554396 2298965 6833738 1872130 3473604 4195372"
    },
    {
      "id": "e1",
      "paragraph": "e",
      "start": 0,
      "end": 36,
      "text": "The register lists site-56984822-04."
    },
    {
      "id": "e2",
      "paragraph": "e",
      "start": 37,
      "end": 136,
      "text": "3923366: At first, the application arrived in a sealed envelope that someone left by the main door."
    },
    {
      "id": "e3",
      "paragraph": "e",
      "start": 137,
      "end": 228,
      "text": "5252191: Older visitors wanted a bench beside the water so they could rest during the walk."
    },
    {
      "id": "e4",
      "paragraph": "e",
      "start": 229,
      "end": 328,
      "text": "2808890: At first, the application arrived in a sealed envelope that someone left by the main door."
    },
    {
      "id": "e5",
      "paragraph": "e",
      "start": 329,
      "end": 438,
      "text": "746723 149131 3937263 1016266 7978373 2485690 1536308 3993321 2356483 9193932 3136968 1301410 5837015 5179343"
    },
    {
      "id": "f1",
      "paragraph": "f",
      "start": 0,
      "end": 36,
      "text": "The register lists site-56984822-05."
    },
    {
      "id": "f2",
      "paragraph": "f",
      "start": 37,
      "end": 135,
      "text": "5379454: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
    },
    {
      "id": "f3",
      "paragraph": "f",
      "start": 136,
      "end": 229,
      "text": "8576459: After lunch, visitors could examine the notes next to the window near the staircase."
    },
    {
      "id": "f4",
      "paragraph": "f",
      "start": 230,
      "end": 328,
      "text": "2371850: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
    },
    {
      "id": "f5",
      "paragraph": "f",
      "start": 329,
      "end": 463,
      "text": "5896740 6825265 4533899 1590897 852842 5061257 1109568 9439373 7728397 6719695 1156338 4955884 1413866 5572442 8784706 8480682 7235493"
    },
    {
      "id": "g1",
      "paragraph": "g",
      "start": 0,
      "end": 36,
      "text": "The register lists site-56984822-06."
    },
    {
      "id": "g2",
      "paragraph": "g",
      "start": 37,
      "end": 136,
      "text": "5805719: The night staff disagreed with the decision and asked the director to leave the gate open."
    },
    {
      "id": "g3",
      "paragraph": "g",
      "start": 137,
      "end": 237,
      "text": "2784201: Several neighbours hoped to share the equipment, although the old timetable made that hard."
    },
    {
      "id": "g4",
      "paragraph": "g",
      "start": 238,
      "end": 328,
      "text": "3407764: People agreed to keep detailed records and come back before the end of the month."
    },
    {
      "id": "g5",
      "paragraph": "g",
      "start": 329,
      "end": 455,
      "text": "7865085 9107293 9766618 6411550 2330783 6461908 446368 7924320 5070253 5122240 7346936 4902635 7566996 1704109 2400104 4077104"
    },
    {
      "id": "h1",
      "paragraph": "h",
      "start": 0,
      "end": 36,
      "text": "The register lists site-56984822-07."
    },
    {
      "id": "h2",
      "paragraph": "h",
      "start": 37,
      "end": 130,
      "text": "3010424: After lunch, visitors could examine the notes next to the window near the staircase."
    },
    {
      "id": "h3",
      "paragraph": "h",
      "start": 131,
      "end": 229,
      "text": "8945763: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
    },
    {
      "id": "h4",
      "paragraph": "h",
      "start": 230,
      "end": 323,
      "text": "5461484: A month earlier, these changes would have seemed impossible to everyone in the room."
    },
    {
      "id": "h5",
      "paragraph": "h",
      "start": 324,
      "end": 415,
      "text": "7813003: Older visitors wanted a bench beside the water so they could rest during the walk."
    },
    {
      "id": "h6",
      "paragraph": "h",
      "start": 416,
      "end": 431,
      "text": "8770936 3610835"
    },
    {
      "id": "i1",
      "paragraph": "i",
      "start": 0,
      "end": 36,
      "text": "The register lists site-56984822-08."
    },
    {
      "id": "i2",
      "paragraph": "i",
      "start": 37,
      "end": 136,
      "text": "2305133: The night staff disagreed with the decision and asked the director to leave the gate open."
    },
    {
      "id": "i3",
      "paragraph": "i",
      "start": 137,
      "end": 237,
      "text": "4404705: Several neighbours hoped to share the equipment, although the old timetable made that hard."
    },
    {
      "id": "i4",
      "paragraph": "i",
      "start": 238,
      "end": 337,
      "text": "1912990: The manager cancelled the appointment and put the newspapers back on their original shelf."
    },
    {
      "id": "i5",
      "paragraph": "i",
      "start": 338,
      "end": 471,
      "text": "4723442 7256605 4386626 6228250 4424233 1380654 1067224 6687134 154579 7677568 8596842 4915246 7201747 1411026 5977478 141832 8152784"
    },
    {
      "id": "j1",
      "paragraph": "j",
      "start": 0,
      "end": 36,
      "text": "The register lists site-56984822-09."
    },
    {
      "id": "j2",
      "paragraph": "j",
      "start": 37,
      "end": 132,
      "text": "4416237: The group met without a formal chair, since nobody had offered to lead the discussion."
    },
    {
      "id": "j3",
      "paragraph": "j",
      "start": 133,
      "end": 232,
      "text": "370245: Several neighbours hoped to share the equipment, although the old timetable made that hard."
    },
    {
      "id": "j4",
      "paragraph": "j",
      "start": 233,
      "end": 332,
      "text": "3289274: The night staff disagreed with the decision and asked the director to leave the gate open."
    },
    {
      "id": "j5",
      "paragraph": "j",
      "start": 333,
      "end": 458,
      "text": "3519805 5537555 4602211 1129861 1875803 202970 8779732 5726125 9928100 5659849 758985 6771632 7769705 9151003 9655626 1806903"
    },
    {
      "id": "k1",
      "paragraph": "k",
      "start": 0,
      "end": 36,
      "text": "The register lists site-56984822-10."
    },
    {
      "id": "k2",
      "paragraph": "k",
      "start": 37,
      "end": 130,
      "text": "7493719: After lunch, visitors could examine the notes next to the window near the staircase."
    },
    {
      "id": "k3",
      "paragraph": "k",
      "start": 131,
      "end": 229,
      "text": "7931055: The new assistant was patient with callers and always let them explain what had happened."
    },
    {
      "id": "k4",
      "paragraph": "k",
      "start": 230,
      "end": 328,
      "text": "731594: At first, the application arrived in a sealed envelope that someone left by the main door."
    },
    {
      "id": "k5",
      "paragraph": "k",
      "start": 329,
      "end": 453,
      "text": "3722226 761055 2577386 8491873 6296386 5165966 121344 7233076 4421533 3596079 737788 8726107 2561122 9644082 7324141 4378089"
    }
  ],
  "rejections": [
    {
      "id": "1f3e7220b13fcf826b8bf86d163f8fead1e813af27df1c7de98e8c0343b69f25",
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
          "prompt": "What site-56984822 detail appears at number 5?",
          "options": [
            {
              "id": "option-05867b3e6a2dfc0347af9c6864813508",
              "text": "Detail 5 choice b"
            },
            {
              "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
              "text": "Detail 5 choice a with different wording"
            },
            {
              "id": "option-57f78101cbf775f351bf46fcbdd370dc",
              "text": "Detail 5 choice c"
            },
            {
              "id": "option-b9d8dc2188f11e28092e805137929db9",
              "text": "Detail 5 choice d"
            }
          ],
          "keyed_option": {
            "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
            "text": "Detail 5 choice a with different wording"
          },
          "keyed_answer": "option-0d6d8bdff1e0508580047efa1d9db2c4",
          "approved_answer": "Detail 5 choice a",
          "evidence_identifiers": [
            "e1",
            "g1"
          ],
          "authored_evidence": [
            {
              "id": "span-1fa35e22117bce7c2632916b611d7424",
              "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
              "paragraph_id": "para-f9187bb90359bb45dd9e64d21b43cc40",
              "paragraph_ref": "e",
              "sentence_ids": [
                "e1"
              ],
              "start": 19,
              "end": 35,
              "offset_unit": "paragraph_character",
              "text": "site-56984822-04"
            },
            {
              "id": "span-c572c23d0a92d5243e23009ebd667bd1",
              "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
              "paragraph_id": "para-f5f2116980beeaca6a3a65ac092ed3fb",
              "paragraph_ref": "g",
              "sentence_ids": [
                "g1"
              ],
              "start": 0,
              "end": 35,
              "offset_unit": "paragraph_character",
              "text": "The register lists site-56984822-06"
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
          "prompt": "What site-56984822 detail appears at number 5?",
          "options": [
            {
              "id": "option-05867b3e6a2dfc0347af9c6864813508",
              "text": "Detail 5 choice b"
            },
            {
              "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
              "text": "Detail 5 choice a with different wording"
            },
            {
              "id": "option-57f78101cbf775f351bf46fcbdd370dc",
              "text": "Detail 5 choice c"
            },
            {
              "id": "option-b9d8dc2188f11e28092e805137929db9",
              "text": "Detail 5 choice d"
            }
          ],
          "keyed_option": {
            "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
            "text": "Detail 5 choice a with different wording"
          },
          "keyed_answer": "option-0d6d8bdff1e0508580047efa1d9db2c4",
          "approved_answer": "Detail 5 choice a",
          "evidence_identifiers": [
            "e1",
            "g1"
          ],
          "authored_evidence": [
            {
              "id": "span-1fa35e22117bce7c2632916b611d7424",
              "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
              "paragraph_id": "para-f9187bb90359bb45dd9e64d21b43cc40",
              "paragraph_ref": "e",
              "sentence_ids": [
                "e1"
              ],
              "start": 19,
              "end": 35,
              "offset_unit": "paragraph_character",
              "text": "site-56984822-04"
            },
            {
              "id": "span-c572c23d0a92d5243e23009ebd667bd1",
              "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
              "paragraph_id": "para-f5f2116980beeaca6a3a65ac092ed3fb",
              "paragraph_ref": "g",
              "sentence_ids": [
                "g1"
              ],
              "start": 0,
              "end": 35,
              "offset_unit": "paragraph_character",
              "text": "The register lists site-56984822-06"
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
        "prompt": "What site-56984822 detail appears at number 5?",
        "options": [
          {
            "id": "option-05867b3e6a2dfc0347af9c6864813508",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
            "text": "Detail 5 choice a with different wording"
          },
          {
            "id": "option-57f78101cbf775f351bf46fcbdd370dc",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-b9d8dc2188f11e28092e805137929db9",
            "text": "Detail 5 choice d"
          }
        ],
        "keyed_option": {
          "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
          "text": "Detail 5 choice a with different wording"
        },
        "keyed_answer": "option-0d6d8bdff1e0508580047efa1d9db2c4",
        "approved_answer": "Detail 5 choice a",
        "evidence_identifiers": [
          "e1",
          "g1"
        ],
        "authored_evidence": [
          {
            "id": "span-1fa35e22117bce7c2632916b611d7424",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-f9187bb90359bb45dd9e64d21b43cc40",
            "paragraph_ref": "e",
            "sentence_ids": [
              "e1"
            ],
            "start": 19,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "site-56984822-04"
          },
          {
            "id": "span-c572c23d0a92d5243e23009ebd667bd1",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-f5f2116980beeaca6a3a65ac092ed3fb",
            "paragraph_ref": "g",
            "sentence_ids": [
              "g1"
            ],
            "start": 0,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "The register lists site-56984822-06"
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

### 2026-12-31 04:29:29 +0330 · rejection_adjudication · operation-started

[Event 54](events/000054-20261231-042929+0330-rejection_adjudication-operation-started.json)

```
{
  "module_id": "db052287-577b-4d16-8bb4-07582c4f0ffe",
  "operation": "review",
  "request": {
    "segment": "rejection_adjudication",
    "adjudication_policy_version": 1,
    "passage_version": "2685210c123f633fbed89d8d059e34d9c1410efc355b63772c3eb1945f202fa1",
    "title": "site-56984822",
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
        "end": 79,
        "text": "The register lists site-56984822-00, site-56984822-01, site-56984822-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 80,
        "end": 178,
        "text": "5418709: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 179,
        "end": 269,
        "text": "7969275: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 270,
        "end": 369,
        "text": "5629225: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 370,
        "end": 489,
        "text": "1486194 4455491 8297626 8013215 5103002 1473106 3630318 4786314 4845261 7600024 4581726 4430520 8874489 2854528 7243155"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-03."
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
        "end": 213,
        "text": "8558900: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 214,
        "end": 314,
        "text": "8364670: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 315,
        "end": 408,
        "text": "9571227: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 409,
        "end": 440,
        "text": "7813968 7887265 6685705 5882540"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 37,
        "end": 122,
        "text": "4742866: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 123,
        "end": 222,
        "text": "8837938: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 223,
        "end": 322,
        "text": "8242111: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 323,
        "end": 413,
        "text": "7869067: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 414,
        "end": 453,
        "text": "7072591 2634786 8878490 9506364 9184885"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 37,
        "end": 131,
        "text": "3380002: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 132,
        "end": 231,
        "text": "8969515: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 232,
        "end": 327,
        "text": "4678201: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 328,
        "end": 446,
        "text": "8688997 4395764 9650753 425898 1982830 9911393 9765857 6494315 6855193 4554396 2298965 6833738 1872130 3473604 4195372"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 37,
        "end": 136,
        "text": "3923366: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 137,
        "end": 228,
        "text": "5252191: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 229,
        "end": 328,
        "text": "2808890: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 329,
        "end": 438,
        "text": "746723 149131 3937263 1016266 7978373 2485690 1536308 3993321 2356483 9193932 3136968 1301410 5837015 5179343"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 37,
        "end": 135,
        "text": "5379454: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 136,
        "end": 229,
        "text": "8576459: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 230,
        "end": 328,
        "text": "2371850: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 329,
        "end": 463,
        "text": "5896740 6825265 4533899 1590897 852842 5061257 1109568 9439373 7728397 6719695 1156338 4955884 1413866 5572442 8784706 8480682 7235493"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 37,
        "end": 136,
        "text": "5805719: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 137,
        "end": 237,
        "text": "2784201: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 238,
        "end": 328,
        "text": "3407764: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 329,
        "end": 455,
        "text": "7865085 9107293 9766618 6411550 2330783 6461908 446368 7924320 5070253 5122240 7346936 4902635 7566996 1704109 2400104 4077104"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 37,
        "end": 130,
        "text": "3010424: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 131,
        "end": 229,
        "text": "8945763: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 230,
        "end": 323,
        "text": "5461484: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 324,
        "end": 415,
        "text": "7813003: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "start": 416,
        "end": 431,
        "text": "8770936 3610835"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 37,
        "end": 136,
        "text": "2305133: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 137,
        "end": 237,
        "text": "4404705: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 238,
        "end": 337,
        "text": "1912990: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 338,
        "end": 471,
        "text": "4723442 7256605 4386626 6228250 4424233 1380654 1067224 6687134 154579 7677568 8596842 4915246 7201747 1411026 5977478 141832 8152784"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "start": 37,
        "end": 132,
        "text": "4416237: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "start": 133,
        "end": 232,
        "text": "370245: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "start": 233,
        "end": 332,
        "text": "3289274: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "start": 333,
        "end": 458,
        "text": "3519805 5537555 4602211 1129861 1875803 202970 8779732 5726125 9928100 5659849 758985 6771632 7769705 9151003 9655626 1806903"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "start": 37,
        "end": 130,
        "text": "7493719: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "start": 131,
        "end": 229,
        "text": "7931055: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "start": 230,
        "end": 328,
        "text": "731594: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "start": 329,
        "end": 453,
        "text": "3722226 761055 2577386 8491873 6296386 5165966 121344 7233076 4421533 3596079 737788 8726107 2561122 9644082 7324141 4378089"
      }
    ],
    "rejections": [
      {
        "id": "1f3e7220b13fcf826b8bf86d163f8fead1e813af27df1c7de98e8c0343b69f25",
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
            "prompt": "What site-56984822 detail appears at number 5?",
            "options": [
              {
                "id": "option-05867b3e6a2dfc0347af9c6864813508",
                "text": "Detail 5 choice b"
              },
              {
                "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
                "text": "Detail 5 choice a with different wording"
              },
              {
                "id": "option-57f78101cbf775f351bf46fcbdd370dc",
                "text": "Detail 5 choice c"
              },
              {
                "id": "option-b9d8dc2188f11e28092e805137929db9",
                "text": "Detail 5 choice d"
              }
            ],
            "keyed_option": {
              "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
              "text": "Detail 5 choice a with different wording"
            },
            "keyed_answer": "option-0d6d8bdff1e0508580047efa1d9db2c4",
            "approved_answer": "Detail 5 choice a",
            "evidence_identifiers": [
              "e1",
              "g1"
            ],
            "authored_evidence": [
              {
                "id": "span-1fa35e22117bce7c2632916b611d7424",
                "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
                "paragraph_id": "para-f9187bb90359bb45dd9e64d21b43cc40",
                "paragraph_ref": "e",
                "sentence_ids": [
                  "e1"
                ],
                "start": 19,
                "end": 35,
                "offset_unit": "paragraph_character",
                "text": "site-56984822-04"
              },
              {
                "id": "span-c572c23d0a92d5243e23009ebd667bd1",
                "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
                "paragraph_id": "para-f5f2116980beeaca6a3a65ac092ed3fb",
                "paragraph_ref": "g",
                "sentence_ids": [
                  "g1"
                ],
                "start": 0,
                "end": 35,
                "offset_unit": "paragraph_character",
                "text": "The register lists site-56984822-06"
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
            "prompt": "What site-56984822 detail appears at number 5?",
            "options": [
              {
                "id": "option-05867b3e6a2dfc0347af9c6864813508",
                "text": "Detail 5 choice b"
              },
              {
                "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
                "text": "Detail 5 choice a with different wording"
              },
              {
                "id": "option-57f78101cbf775f351bf46fcbdd370dc",
                "text": "Detail 5 choice c"
              },
              {
                "id": "option-b9d8dc2188f11e28092e805137929db9",
                "text": "Detail 5 choice d"
              }
            ],
            "keyed_option": {
              "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
              "text": "Detail 5 choice a with different wording"
            },
            "keyed_answer": "option-0d6d8bdff1e0508580047efa1d9db2c4",
            "approved_answer": "Detail 5 choice a",
            "evidence_identifiers": [
              "e1",
              "g1"
            ],
            "authored_evidence": [
              {
                "id": "span-1fa35e22117bce7c2632916b611d7424",
                "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
                "paragraph_id": "para-f9187bb90359bb45dd9e64d21b43cc40",
                "paragraph_ref": "e",
                "sentence_ids": [
                  "e1"
                ],
                "start": 19,
                "end": 35,
                "offset_unit": "paragraph_character",
                "text": "site-56984822-04"
              },
              {
                "id": "span-c572c23d0a92d5243e23009ebd667bd1",
                "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
                "paragraph_id": "para-f5f2116980beeaca6a3a65ac092ed3fb",
                "paragraph_ref": "g",
                "sentence_ids": [
                  "g1"
                ],
                "start": 0,
                "end": 35,
                "offset_unit": "paragraph_character",
                "text": "The register lists site-56984822-06"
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
          "prompt": "What site-56984822 detail appears at number 5?",
          "options": [
            {
              "id": "option-05867b3e6a2dfc0347af9c6864813508",
              "text": "Detail 5 choice b"
            },
            {
              "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
              "text": "Detail 5 choice a with different wording"
            },
            {
              "id": "option-57f78101cbf775f351bf46fcbdd370dc",
              "text": "Detail 5 choice c"
            },
            {
              "id": "option-b9d8dc2188f11e28092e805137929db9",
              "text": "Detail 5 choice d"
            }
          ],
          "keyed_option": {
            "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
            "text": "Detail 5 choice a with different wording"
          },
          "keyed_answer": "option-0d6d8bdff1e0508580047efa1d9db2c4",
          "approved_answer": "Detail 5 choice a",
          "evidence_identifiers": [
            "e1",
            "g1"
          ],
          "authored_evidence": [
            {
              "id": "span-1fa35e22117bce7c2632916b611d7424",
              "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
              "paragraph_id": "para-f9187bb90359bb45dd9e64d21b43cc40",
              "paragraph_ref": "e",
              "sentence_ids": [
                "e1"
              ],
              "start": 19,
              "end": 35,
              "offset_unit": "paragraph_character",
              "text": "site-56984822-04"
            },
            {
              "id": "span-c572c23d0a92d5243e23009ebd667bd1",
              "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
              "paragraph_id": "para-f5f2116980beeaca6a3a65ac092ed3fb",
              "paragraph_ref": "g",
              "sentence_ids": [
                "g1"
              ],
              "start": 0,
              "end": 35,
              "offset_unit": "paragraph_character",
              "text": "The register lists site-56984822-06"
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

### 2026-12-31 04:29:29 +0330 · rejection_adjudication · decoded-response

[Event 55](events/000055-20261231-042929+0330-rejection_adjudication-decoded-response.json)

```
{
  "verdicts": [
    {
      "id": "1f3e7220b13fcf826b8bf86d163f8fead1e813af27df1c7de98e8c0343b69f25",
      "verdict": "ambiguous",
      "evidence": [],
      "explanation": "No adjudication is recorded for this fixture rejection."
    }
  ]
}
```

### 2026-12-31 04:29:29 +0330 · rejection_adjudication · validated-response

[Event 56](events/000056-20261231-042929+0330-rejection_adjudication-validated-response.json)

```
{
  "verdicts": [
    {
      "id": "1f3e7220b13fcf826b8bf86d163f8fead1e813af27df1c7de98e8c0343b69f25",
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

### 2026-12-31 04:29:29 +0330 · rejection_adjudication · adjudication-verdict

[Event 58](events/000058-20261231-042929+0330-rejection_adjudication-adjudication-verdict.json)

```
{
  "request": {
    "id": "1f3e7220b13fcf826b8bf86d163f8fead1e813af27df1c7de98e8c0343b69f25",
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
        "prompt": "What site-56984822 detail appears at number 5?",
        "options": [
          {
            "id": "option-05867b3e6a2dfc0347af9c6864813508",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
            "text": "Detail 5 choice a with different wording"
          },
          {
            "id": "option-57f78101cbf775f351bf46fcbdd370dc",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-b9d8dc2188f11e28092e805137929db9",
            "text": "Detail 5 choice d"
          }
        ],
        "keyed_option": {
          "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
          "text": "Detail 5 choice a with different wording"
        },
        "keyed_answer": "option-0d6d8bdff1e0508580047efa1d9db2c4",
        "approved_answer": "Detail 5 choice a",
        "evidence_identifiers": [
          "e1",
          "g1"
        ],
        "authored_evidence": [
          {
            "id": "span-1fa35e22117bce7c2632916b611d7424",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-f9187bb90359bb45dd9e64d21b43cc40",
            "paragraph_ref": "e",
            "sentence_ids": [
              "e1"
            ],
            "start": 19,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "site-56984822-04"
          },
          {
            "id": "span-c572c23d0a92d5243e23009ebd667bd1",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-f5f2116980beeaca6a3a65ac092ed3fb",
            "paragraph_ref": "g",
            "sentence_ids": [
              "g1"
            ],
            "start": 0,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "The register lists site-56984822-06"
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
        "prompt": "What site-56984822 detail appears at number 5?",
        "options": [
          {
            "id": "option-05867b3e6a2dfc0347af9c6864813508",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
            "text": "Detail 5 choice a with different wording"
          },
          {
            "id": "option-57f78101cbf775f351bf46fcbdd370dc",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-b9d8dc2188f11e28092e805137929db9",
            "text": "Detail 5 choice d"
          }
        ],
        "keyed_option": {
          "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
          "text": "Detail 5 choice a with different wording"
        },
        "keyed_answer": "option-0d6d8bdff1e0508580047efa1d9db2c4",
        "approved_answer": "Detail 5 choice a",
        "evidence_identifiers": [
          "e1",
          "g1"
        ],
        "authored_evidence": [
          {
            "id": "span-1fa35e22117bce7c2632916b611d7424",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-f9187bb90359bb45dd9e64d21b43cc40",
            "paragraph_ref": "e",
            "sentence_ids": [
              "e1"
            ],
            "start": 19,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "site-56984822-04"
          },
          {
            "id": "span-c572c23d0a92d5243e23009ebd667bd1",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-f5f2116980beeaca6a3a65ac092ed3fb",
            "paragraph_ref": "g",
            "sentence_ids": [
              "g1"
            ],
            "start": 0,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "The register lists site-56984822-06"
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
      "prompt": "What site-56984822 detail appears at number 5?",
      "options": [
        {
          "id": "option-05867b3e6a2dfc0347af9c6864813508",
          "text": "Detail 5 choice b"
        },
        {
          "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
          "text": "Detail 5 choice a with different wording"
        },
        {
          "id": "option-57f78101cbf775f351bf46fcbdd370dc",
          "text": "Detail 5 choice c"
        },
        {
          "id": "option-b9d8dc2188f11e28092e805137929db9",
          "text": "Detail 5 choice d"
        }
      ],
      "keyed_option": {
        "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
        "text": "Detail 5 choice a with different wording"
      },
      "keyed_answer": "option-0d6d8bdff1e0508580047efa1d9db2c4",
      "approved_answer": "Detail 5 choice a",
      "evidence_identifiers": [
        "e1",
        "g1"
      ],
      "authored_evidence": [
        {
          "id": "span-1fa35e22117bce7c2632916b611d7424",
          "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
          "paragraph_id": "para-f9187bb90359bb45dd9e64d21b43cc40",
          "paragraph_ref": "e",
          "sentence_ids": [
            "e1"
          ],
          "start": 19,
          "end": 35,
          "offset_unit": "paragraph_character",
          "text": "site-56984822-04"
        },
        {
          "id": "span-c572c23d0a92d5243e23009ebd667bd1",
          "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
          "paragraph_id": "para-f5f2116980beeaca6a3a65ac092ed3fb",
          "paragraph_ref": "g",
          "sentence_ids": [
            "g1"
          ],
          "start": 0,
          "end": 35,
          "offset_unit": "paragraph_character",
          "text": "The register lists site-56984822-06"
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
  "passage_version": "2685210c123f633fbed89d8d059e34d9c1410efc355b63772c3eb1945f202fa1",
  "classification": "semantically_adjudicable",
  "status": "ambiguous",
  "forced_approval": false,
  "final_outcome": "pending",
  "last_candidate_id": "db052287-577b-4d16-8bb4-07582c4f0ffe",
  "provider": "injected",
  "model": "synthetic-v1",
  "response": {
    "id": "1f3e7220b13fcf826b8bf86d163f8fead1e813af27df1c7de98e8c0343b69f25",
    "verdict": "ambiguous",
    "explanation": "No adjudication is recorded for this fixture rejection.",
    "evidence": [],
    "judgment_relation": null,
    "judgment_scope_matches": false,
    "searched_full_passage": false
  }
}
```

### 2026-12-31 04:29:30 +0330 · answer_semantics · operation-started

[Event 78](events/000078-20261231-042930+0330-answer_semantics-operation-started.json)

```
{
  "module_id": "e05bb915-1948-484f-a3d8-25876809de50",
  "operation": "review",
  "request": {
    "segment": "answer_semantics",
    "passage_version": "2685210c123f633fbed89d8d059e34d9c1410efc355b63772c3eb1945f202fa1",
    "title": "site-56984822",
    "passage": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 79,
        "text": "The register lists site-56984822-00, site-56984822-01, site-56984822-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 80,
        "end": 178,
        "text": "5418709: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 179,
        "end": 269,
        "text": "7969275: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 270,
        "end": 369,
        "text": "5629225: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 370,
        "end": 489,
        "text": "1486194 4455491 8297626 8013215 5103002 1473106 3630318 4786314 4845261 7600024 4581726 4430520 8874489 2854528 7243155"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-03."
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
        "end": 213,
        "text": "8558900: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 214,
        "end": 314,
        "text": "8364670: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 315,
        "end": 408,
        "text": "9571227: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 409,
        "end": 440,
        "text": "7813968 7887265 6685705 5882540"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 37,
        "end": 122,
        "text": "4742866: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 123,
        "end": 222,
        "text": "8837938: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 223,
        "end": 322,
        "text": "8242111: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 323,
        "end": 413,
        "text": "7869067: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 414,
        "end": 453,
        "text": "7072591 2634786 8878490 9506364 9184885"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 37,
        "end": 131,
        "text": "3380002: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 132,
        "end": 231,
        "text": "8969515: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 232,
        "end": 327,
        "text": "4678201: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 328,
        "end": 446,
        "text": "8688997 4395764 9650753 425898 1982830 9911393 9765857 6494315 6855193 4554396 2298965 6833738 1872130 3473604 4195372"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 37,
        "end": 136,
        "text": "3923366: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 137,
        "end": 228,
        "text": "5252191: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 229,
        "end": 328,
        "text": "2808890: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 329,
        "end": 438,
        "text": "746723 149131 3937263 1016266 7978373 2485690 1536308 3993321 2356483 9193932 3136968 1301410 5837015 5179343"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 37,
        "end": 135,
        "text": "5379454: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 136,
        "end": 229,
        "text": "8576459: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 230,
        "end": 328,
        "text": "2371850: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 329,
        "end": 463,
        "text": "5896740 6825265 4533899 1590897 852842 5061257 1109568 9439373 7728397 6719695 1156338 4955884 1413866 5572442 8784706 8480682 7235493"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 37,
        "end": 136,
        "text": "5805719: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 137,
        "end": 237,
        "text": "2784201: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 238,
        "end": 328,
        "text": "3407764: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 329,
        "end": 455,
        "text": "7865085 9107293 9766618 6411550 2330783 6461908 446368 7924320 5070253 5122240 7346936 4902635 7566996 1704109 2400104 4077104"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 37,
        "end": 130,
        "text": "3010424: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 131,
        "end": 229,
        "text": "8945763: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 230,
        "end": 323,
        "text": "5461484: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 324,
        "end": 415,
        "text": "7813003: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "start": 416,
        "end": 431,
        "text": "8770936 3610835"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 37,
        "end": 136,
        "text": "2305133: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 137,
        "end": 237,
        "text": "4404705: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 238,
        "end": 337,
        "text": "1912990: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 338,
        "end": 471,
        "text": "4723442 7256605 4386626 6228250 4424233 1380654 1067224 6687134 154579 7677568 8596842 4915246 7201747 1411026 5977478 141832 8152784"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "start": 37,
        "end": 132,
        "text": "4416237: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "start": 133,
        "end": 232,
        "text": "370245: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "start": 233,
        "end": 332,
        "text": "3289274: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "start": 333,
        "end": 458,
        "text": "3519805 5537555 4602211 1129861 1875803 202970 8779732 5726125 9928100 5659849 758985 6771632 7769705 9151003 9655626 1806903"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "start": 37,
        "end": 130,
        "text": "7493719: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "start": 131,
        "end": 229,
        "text": "7931055: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "start": 230,
        "end": 328,
        "text": "731594: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "start": 329,
        "end": 453,
        "text": "3722226 761055 2577386 8491873 6296386 5165966 121344 7233076 4421533 3596079 737788 8726107 2561122 9644082 7324141 4378089"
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
        "prompt": "What site-56984822 detail appears at number 5?",
        "options": [
          {
            "id": "option-05867b3e6a2dfc0347af9c6864813508",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
            "text": "Detail 5 choice a with different wording again"
          },
          {
            "id": "option-57f78101cbf775f351bf46fcbdd370dc",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-b9d8dc2188f11e28092e805137929db9",
            "text": "Detail 5 choice d"
          }
        ],
        "keyed_option": {
          "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
          "text": "Detail 5 choice a with different wording again"
        },
        "keyed_answer": "option-0d6d8bdff1e0508580047efa1d9db2c4",
        "approved_answer": "Detail 5 choice a",
        "evidence_identifiers": [
          "e1",
          "g1"
        ],
        "authored_evidence": [
          {
            "id": "span-1fa35e22117bce7c2632916b611d7424",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-f9187bb90359bb45dd9e64d21b43cc40",
            "paragraph_ref": "e",
            "sentence_ids": [
              "e1"
            ],
            "start": 19,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "site-56984822-04"
          },
          {
            "id": "span-c572c23d0a92d5243e23009ebd667bd1",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-f5f2116980beeaca6a3a65ac092ed3fb",
            "paragraph_ref": "g",
            "sentence_ids": [
              "g1"
            ],
            "start": 0,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "The register lists site-56984822-06"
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

### 2026-12-31 04:29:30 +0330 · answer_semantics · decoded-response

[Event 79](events/000079-20261231-042930+0330-answer_semantics-decoded-response.json)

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

### 2026-12-31 04:29:30 +0330 · answer_semantics · validated-response

[Event 80](events/000080-20261231-042930+0330-answer_semantics-validated-response.json)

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

### 2026-12-31 04:29:30 +0330 · rejection_adjudication · adjudication-request

[Event 83](events/000083-20261231-042930+0330-rejection_adjudication-adjudication-request.json)

```
{
  "segment": "rejection_adjudication",
  "adjudication_policy_version": 1,
  "passage_version": "2685210c123f633fbed89d8d059e34d9c1410efc355b63772c3eb1945f202fa1",
  "title": "site-56984822",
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
      "end": 79,
      "text": "The register lists site-56984822-00, site-56984822-01, site-56984822-alternate."
    },
    {
      "id": "a2",
      "paragraph": "a",
      "start": 80,
      "end": 178,
      "text": "5418709: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
    },
    {
      "id": "a3",
      "paragraph": "a",
      "start": 179,
      "end": 269,
      "text": "7969275: People agreed to keep detailed records and come back before the end of the month."
    },
    {
      "id": "a4",
      "paragraph": "a",
      "start": 270,
      "end": 369,
      "text": "5629225: Before the holidays, the committee asked residents to write one observation on a postcard."
    },
    {
      "id": "a5",
      "paragraph": "a",
      "start": 370,
      "end": 489,
      "text": "1486194 4455491 8297626 8013215 5103002 1473106 3630318 4786314 4845261 7600024 4581726 4430520 8874489 2854528 7243155"
    },
    {
      "id": "b1",
      "paragraph": "b",
      "start": 0,
      "end": 36,
      "text": "The register lists site-56984822-03."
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
      "end": 213,
      "text": "8558900: A month earlier, these changes would have seemed impossible to everyone in the room."
    },
    {
      "id": "b5",
      "paragraph": "b",
      "start": 214,
      "end": 314,
      "text": "8364670: Several neighbours hoped to share the equipment, although the old timetable made that hard."
    },
    {
      "id": "b6",
      "paragraph": "b",
      "start": 315,
      "end": 408,
      "text": "9571227: After lunch, visitors could examine the notes next to the window near the staircase."
    },
    {
      "id": "b7",
      "paragraph": "b",
      "start": 409,
      "end": 440,
      "text": "7813968 7887265 6685705 5882540"
    },
    {
      "id": "c1",
      "paragraph": "c",
      "start": 0,
      "end": 36,
      "text": "The register lists site-56984822-02."
    },
    {
      "id": "c2",
      "paragraph": "c",
      "start": 37,
      "end": 122,
      "text": "4742866: When the rain stopped, the younger volunteers carried every box back inside."
    },
    {
      "id": "c3",
      "paragraph": "c",
      "start": 123,
      "end": 222,
      "text": "8837938: Before the holidays, the committee asked residents to write one observation on a postcard."
    },
    {
      "id": "c4",
      "paragraph": "c",
      "start": 223,
      "end": 322,
      "text": "8242111: The manager cancelled the appointment and put the newspapers back on their original shelf."
    },
    {
      "id": "c5",
      "paragraph": "c",
      "start": 323,
      "end": 413,
      "text": "7869067: During the second visit, each child received a card with a picture of the garden."
    },
    {
      "id": "c6",
      "paragraph": "c",
      "start": 414,
      "end": 453,
      "text": "7072591 2634786 8878490 9506364 9184885"
    },
    {
      "id": "d1",
      "paragraph": "d",
      "start": 0,
      "end": 36,
      "text": "The register lists site-56984822-03."
    },
    {
      "id": "d2",
      "paragraph": "d",
      "start": 37,
      "end": 131,
      "text": "3380002: Once the shelves were empty, people brought the books down to the tram stop together."
    },
    {
      "id": "d3",
      "paragraph": "d",
      "start": 132,
      "end": 231,
      "text": "8969515: The night staff disagreed with the decision and asked the director to leave the gate open."
    },
    {
      "id": "d4",
      "paragraph": "d",
      "start": 232,
      "end": 327,
      "text": "4678201: The group met without a formal chair, since nobody had offered to lead the discussion."
    },
    {
      "id": "d5",
      "paragraph": "d",
      "start": 328,
      "end": 446,
      "text": "8688997 4395764 9650753 425898 1982830 9911393 9765857 6494315 6855193 4554396 2298965 6833738 1872130 3473604 4195372"
    },
    {
      "id": "e1",
      "paragraph": "e",
      "start": 0,
      "end": 36,
      "text": "The register lists site-56984822-04."
    },
    {
      "id": "e2",
      "paragraph": "e",
      "start": 37,
      "end": 136,
      "text": "3923366: At first, the application arrived in a sealed envelope that someone left by the main door."
    },
    {
      "id": "e3",
      "paragraph": "e",
      "start": 137,
      "end": 228,
      "text": "5252191: Older visitors wanted a bench beside the water so they could rest during the walk."
    },
    {
      "id": "e4",
      "paragraph": "e",
      "start": 229,
      "end": 328,
      "text": "2808890: At first, the application arrived in a sealed envelope that someone left by the main door."
    },
    {
      "id": "e5",
      "paragraph": "e",
      "start": 329,
      "end": 438,
      "text": "746723 149131 3937263 1016266 7978373 2485690 1536308 3993321 2356483 9193932 3136968 1301410 5837015 5179343"
    },
    {
      "id": "f1",
      "paragraph": "f",
      "start": 0,
      "end": 36,
      "text": "The register lists site-56984822-05."
    },
    {
      "id": "f2",
      "paragraph": "f",
      "start": 37,
      "end": 135,
      "text": "5379454: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
    },
    {
      "id": "f3",
      "paragraph": "f",
      "start": 136,
      "end": 229,
      "text": "8576459: After lunch, visitors could examine the notes next to the window near the staircase."
    },
    {
      "id": "f4",
      "paragraph": "f",
      "start": 230,
      "end": 328,
      "text": "2371850: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
    },
    {
      "id": "f5",
      "paragraph": "f",
      "start": 329,
      "end": 463,
      "text": "5896740 6825265 4533899 1590897 852842 5061257 1109568 9439373 7728397 6719695 1156338 4955884 1413866 5572442 8784706 8480682 7235493"
    },
    {
      "id": "g1",
      "paragraph": "g",
      "start": 0,
      "end": 36,
      "text": "The register lists site-56984822-06."
    },
    {
      "id": "g2",
      "paragraph": "g",
      "start": 37,
      "end": 136,
      "text": "5805719: The night staff disagreed with the decision and asked the director to leave the gate open."
    },
    {
      "id": "g3",
      "paragraph": "g",
      "start": 137,
      "end": 237,
      "text": "2784201: Several neighbours hoped to share the equipment, although the old timetable made that hard."
    },
    {
      "id": "g4",
      "paragraph": "g",
      "start": 238,
      "end": 328,
      "text": "3407764: People agreed to keep detailed records and come back before the end of the month."
    },
    {
      "id": "g5",
      "paragraph": "g",
      "start": 329,
      "end": 455,
      "text": "7865085 9107293 9766618 6411550 2330783 6461908 446368 7924320 5070253 5122240 7346936 4902635 7566996 1704109 2400104 4077104"
    },
    {
      "id": "h1",
      "paragraph": "h",
      "start": 0,
      "end": 36,
      "text": "The register lists site-56984822-07."
    },
    {
      "id": "h2",
      "paragraph": "h",
      "start": 37,
      "end": 130,
      "text": "3010424: After lunch, visitors could examine the notes next to the window near the staircase."
    },
    {
      "id": "h3",
      "paragraph": "h",
      "start": 131,
      "end": 229,
      "text": "8945763: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
    },
    {
      "id": "h4",
      "paragraph": "h",
      "start": 230,
      "end": 323,
      "text": "5461484: A month earlier, these changes would have seemed impossible to everyone in the room."
    },
    {
      "id": "h5",
      "paragraph": "h",
      "start": 324,
      "end": 415,
      "text": "7813003: Older visitors wanted a bench beside the water so they could rest during the walk."
    },
    {
      "id": "h6",
      "paragraph": "h",
      "start": 416,
      "end": 431,
      "text": "8770936 3610835"
    },
    {
      "id": "i1",
      "paragraph": "i",
      "start": 0,
      "end": 36,
      "text": "The register lists site-56984822-08."
    },
    {
      "id": "i2",
      "paragraph": "i",
      "start": 37,
      "end": 136,
      "text": "2305133: The night staff disagreed with the decision and asked the director to leave the gate open."
    },
    {
      "id": "i3",
      "paragraph": "i",
      "start": 137,
      "end": 237,
      "text": "4404705: Several neighbours hoped to share the equipment, although the old timetable made that hard."
    },
    {
      "id": "i4",
      "paragraph": "i",
      "start": 238,
      "end": 337,
      "text": "1912990: The manager cancelled the appointment and put the newspapers back on their original shelf."
    },
    {
      "id": "i5",
      "paragraph": "i",
      "start": 338,
      "end": 471,
      "text": "4723442 7256605 4386626 6228250 4424233 1380654 1067224 6687134 154579 7677568 8596842 4915246 7201747 1411026 5977478 141832 8152784"
    },
    {
      "id": "j1",
      "paragraph": "j",
      "start": 0,
      "end": 36,
      "text": "The register lists site-56984822-09."
    },
    {
      "id": "j2",
      "paragraph": "j",
      "start": 37,
      "end": 132,
      "text": "4416237: The group met without a formal chair, since nobody had offered to lead the discussion."
    },
    {
      "id": "j3",
      "paragraph": "j",
      "start": 133,
      "end": 232,
      "text": "370245: Several neighbours hoped to share the equipment, although the old timetable made that hard."
    },
    {
      "id": "j4",
      "paragraph": "j",
      "start": 233,
      "end": 332,
      "text": "3289274: The night staff disagreed with the decision and asked the director to leave the gate open."
    },
    {
      "id": "j5",
      "paragraph": "j",
      "start": 333,
      "end": 458,
      "text": "3519805 5537555 4602211 1129861 1875803 202970 8779732 5726125 9928100 5659849 758985 6771632 7769705 9151003 9655626 1806903"
    },
    {
      "id": "k1",
      "paragraph": "k",
      "start": 0,
      "end": 36,
      "text": "The register lists site-56984822-10."
    },
    {
      "id": "k2",
      "paragraph": "k",
      "start": 37,
      "end": 130,
      "text": "7493719: After lunch, visitors could examine the notes next to the window near the staircase."
    },
    {
      "id": "k3",
      "paragraph": "k",
      "start": 131,
      "end": 229,
      "text": "7931055: The new assistant was patient with callers and always let them explain what had happened."
    },
    {
      "id": "k4",
      "paragraph": "k",
      "start": 230,
      "end": 328,
      "text": "731594: At first, the application arrived in a sealed envelope that someone left by the main door."
    },
    {
      "id": "k5",
      "paragraph": "k",
      "start": 329,
      "end": 453,
      "text": "3722226 761055 2577386 8491873 6296386 5165966 121344 7233076 4421533 3596079 737788 8726107 2561122 9644082 7324141 4378089"
    }
  ],
  "rejections": [
    {
      "id": "0a979f6675680cd67de3f1e9f9bbde93bf89c025da522d44052eec6590452fca",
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
          "prompt": "What site-56984822 detail appears at number 5?",
          "options": [
            {
              "id": "option-05867b3e6a2dfc0347af9c6864813508",
              "text": "Detail 5 choice b"
            },
            {
              "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
              "text": "Detail 5 choice a with different wording again"
            },
            {
              "id": "option-57f78101cbf775f351bf46fcbdd370dc",
              "text": "Detail 5 choice c"
            },
            {
              "id": "option-b9d8dc2188f11e28092e805137929db9",
              "text": "Detail 5 choice d"
            }
          ],
          "keyed_option": {
            "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
            "text": "Detail 5 choice a with different wording again"
          },
          "keyed_answer": "option-0d6d8bdff1e0508580047efa1d9db2c4",
          "approved_answer": "Detail 5 choice a",
          "evidence_identifiers": [
            "e1",
            "g1"
          ],
          "authored_evidence": [
            {
              "id": "span-1fa35e22117bce7c2632916b611d7424",
              "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
              "paragraph_id": "para-f9187bb90359bb45dd9e64d21b43cc40",
              "paragraph_ref": "e",
              "sentence_ids": [
                "e1"
              ],
              "start": 19,
              "end": 35,
              "offset_unit": "paragraph_character",
              "text": "site-56984822-04"
            },
            {
              "id": "span-c572c23d0a92d5243e23009ebd667bd1",
              "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
              "paragraph_id": "para-f5f2116980beeaca6a3a65ac092ed3fb",
              "paragraph_ref": "g",
              "sentence_ids": [
                "g1"
              ],
              "start": 0,
              "end": 35,
              "offset_unit": "paragraph_character",
              "text": "The register lists site-56984822-06"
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
          "prompt": "What site-56984822 detail appears at number 5?",
          "options": [
            {
              "id": "option-05867b3e6a2dfc0347af9c6864813508",
              "text": "Detail 5 choice b"
            },
            {
              "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
              "text": "Detail 5 choice a with different wording again"
            },
            {
              "id": "option-57f78101cbf775f351bf46fcbdd370dc",
              "text": "Detail 5 choice c"
            },
            {
              "id": "option-b9d8dc2188f11e28092e805137929db9",
              "text": "Detail 5 choice d"
            }
          ],
          "keyed_option": {
            "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
            "text": "Detail 5 choice a with different wording again"
          },
          "keyed_answer": "option-0d6d8bdff1e0508580047efa1d9db2c4",
          "approved_answer": "Detail 5 choice a",
          "evidence_identifiers": [
            "e1",
            "g1"
          ],
          "authored_evidence": [
            {
              "id": "span-1fa35e22117bce7c2632916b611d7424",
              "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
              "paragraph_id": "para-f9187bb90359bb45dd9e64d21b43cc40",
              "paragraph_ref": "e",
              "sentence_ids": [
                "e1"
              ],
              "start": 19,
              "end": 35,
              "offset_unit": "paragraph_character",
              "text": "site-56984822-04"
            },
            {
              "id": "span-c572c23d0a92d5243e23009ebd667bd1",
              "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
              "paragraph_id": "para-f5f2116980beeaca6a3a65ac092ed3fb",
              "paragraph_ref": "g",
              "sentence_ids": [
                "g1"
              ],
              "start": 0,
              "end": 35,
              "offset_unit": "paragraph_character",
              "text": "The register lists site-56984822-06"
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
        "prompt": "What site-56984822 detail appears at number 5?",
        "options": [
          {
            "id": "option-05867b3e6a2dfc0347af9c6864813508",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
            "text": "Detail 5 choice a with different wording again"
          },
          {
            "id": "option-57f78101cbf775f351bf46fcbdd370dc",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-b9d8dc2188f11e28092e805137929db9",
            "text": "Detail 5 choice d"
          }
        ],
        "keyed_option": {
          "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
          "text": "Detail 5 choice a with different wording again"
        },
        "keyed_answer": "option-0d6d8bdff1e0508580047efa1d9db2c4",
        "approved_answer": "Detail 5 choice a",
        "evidence_identifiers": [
          "e1",
          "g1"
        ],
        "authored_evidence": [
          {
            "id": "span-1fa35e22117bce7c2632916b611d7424",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-f9187bb90359bb45dd9e64d21b43cc40",
            "paragraph_ref": "e",
            "sentence_ids": [
              "e1"
            ],
            "start": 19,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "site-56984822-04"
          },
          {
            "id": "span-c572c23d0a92d5243e23009ebd667bd1",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-f5f2116980beeaca6a3a65ac092ed3fb",
            "paragraph_ref": "g",
            "sentence_ids": [
              "g1"
            ],
            "start": 0,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "The register lists site-56984822-06"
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

### 2026-12-31 04:29:30 +0330 · rejection_adjudication · operation-started

[Event 84](events/000084-20261231-042930+0330-rejection_adjudication-operation-started.json)

```
{
  "module_id": "e05bb915-1948-484f-a3d8-25876809de50",
  "operation": "review",
  "request": {
    "segment": "rejection_adjudication",
    "adjudication_policy_version": 1,
    "passage_version": "2685210c123f633fbed89d8d059e34d9c1410efc355b63772c3eb1945f202fa1",
    "title": "site-56984822",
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
        "end": 79,
        "text": "The register lists site-56984822-00, site-56984822-01, site-56984822-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 80,
        "end": 178,
        "text": "5418709: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 179,
        "end": 269,
        "text": "7969275: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 270,
        "end": 369,
        "text": "5629225: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 370,
        "end": 489,
        "text": "1486194 4455491 8297626 8013215 5103002 1473106 3630318 4786314 4845261 7600024 4581726 4430520 8874489 2854528 7243155"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-03."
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
        "end": 213,
        "text": "8558900: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 214,
        "end": 314,
        "text": "8364670: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 315,
        "end": 408,
        "text": "9571227: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 409,
        "end": 440,
        "text": "7813968 7887265 6685705 5882540"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 37,
        "end": 122,
        "text": "4742866: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 123,
        "end": 222,
        "text": "8837938: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 223,
        "end": 322,
        "text": "8242111: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 323,
        "end": 413,
        "text": "7869067: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 414,
        "end": 453,
        "text": "7072591 2634786 8878490 9506364 9184885"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 37,
        "end": 131,
        "text": "3380002: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 132,
        "end": 231,
        "text": "8969515: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 232,
        "end": 327,
        "text": "4678201: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 328,
        "end": 446,
        "text": "8688997 4395764 9650753 425898 1982830 9911393 9765857 6494315 6855193 4554396 2298965 6833738 1872130 3473604 4195372"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 37,
        "end": 136,
        "text": "3923366: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 137,
        "end": 228,
        "text": "5252191: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 229,
        "end": 328,
        "text": "2808890: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 329,
        "end": 438,
        "text": "746723 149131 3937263 1016266 7978373 2485690 1536308 3993321 2356483 9193932 3136968 1301410 5837015 5179343"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 37,
        "end": 135,
        "text": "5379454: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 136,
        "end": 229,
        "text": "8576459: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 230,
        "end": 328,
        "text": "2371850: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 329,
        "end": 463,
        "text": "5896740 6825265 4533899 1590897 852842 5061257 1109568 9439373 7728397 6719695 1156338 4955884 1413866 5572442 8784706 8480682 7235493"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 37,
        "end": 136,
        "text": "5805719: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 137,
        "end": 237,
        "text": "2784201: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 238,
        "end": 328,
        "text": "3407764: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 329,
        "end": 455,
        "text": "7865085 9107293 9766618 6411550 2330783 6461908 446368 7924320 5070253 5122240 7346936 4902635 7566996 1704109 2400104 4077104"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 37,
        "end": 130,
        "text": "3010424: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 131,
        "end": 229,
        "text": "8945763: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 230,
        "end": 323,
        "text": "5461484: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 324,
        "end": 415,
        "text": "7813003: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "start": 416,
        "end": 431,
        "text": "8770936 3610835"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 37,
        "end": 136,
        "text": "2305133: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 137,
        "end": 237,
        "text": "4404705: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 238,
        "end": 337,
        "text": "1912990: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 338,
        "end": 471,
        "text": "4723442 7256605 4386626 6228250 4424233 1380654 1067224 6687134 154579 7677568 8596842 4915246 7201747 1411026 5977478 141832 8152784"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "start": 37,
        "end": 132,
        "text": "4416237: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "start": 133,
        "end": 232,
        "text": "370245: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "start": 233,
        "end": 332,
        "text": "3289274: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "start": 333,
        "end": 458,
        "text": "3519805 5537555 4602211 1129861 1875803 202970 8779732 5726125 9928100 5659849 758985 6771632 7769705 9151003 9655626 1806903"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "start": 37,
        "end": 130,
        "text": "7493719: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "start": 131,
        "end": 229,
        "text": "7931055: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "start": 230,
        "end": 328,
        "text": "731594: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "start": 329,
        "end": 453,
        "text": "3722226 761055 2577386 8491873 6296386 5165966 121344 7233076 4421533 3596079 737788 8726107 2561122 9644082 7324141 4378089"
      }
    ],
    "rejections": [
      {
        "id": "0a979f6675680cd67de3f1e9f9bbde93bf89c025da522d44052eec6590452fca",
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
            "prompt": "What site-56984822 detail appears at number 5?",
            "options": [
              {
                "id": "option-05867b3e6a2dfc0347af9c6864813508",
                "text": "Detail 5 choice b"
              },
              {
                "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
                "text": "Detail 5 choice a with different wording again"
              },
              {
                "id": "option-57f78101cbf775f351bf46fcbdd370dc",
                "text": "Detail 5 choice c"
              },
              {
                "id": "option-b9d8dc2188f11e28092e805137929db9",
                "text": "Detail 5 choice d"
              }
            ],
            "keyed_option": {
              "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
              "text": "Detail 5 choice a with different wording again"
            },
            "keyed_answer": "option-0d6d8bdff1e0508580047efa1d9db2c4",
            "approved_answer": "Detail 5 choice a",
            "evidence_identifiers": [
              "e1",
              "g1"
            ],
            "authored_evidence": [
              {
                "id": "span-1fa35e22117bce7c2632916b611d7424",
                "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
                "paragraph_id": "para-f9187bb90359bb45dd9e64d21b43cc40",
                "paragraph_ref": "e",
                "sentence_ids": [
                  "e1"
                ],
                "start": 19,
                "end": 35,
                "offset_unit": "paragraph_character",
                "text": "site-56984822-04"
              },
              {
                "id": "span-c572c23d0a92d5243e23009ebd667bd1",
                "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
                "paragraph_id": "para-f5f2116980beeaca6a3a65ac092ed3fb",
                "paragraph_ref": "g",
                "sentence_ids": [
                  "g1"
                ],
                "start": 0,
                "end": 35,
                "offset_unit": "paragraph_character",
                "text": "The register lists site-56984822-06"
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
            "prompt": "What site-56984822 detail appears at number 5?",
            "options": [
              {
                "id": "option-05867b3e6a2dfc0347af9c6864813508",
                "text": "Detail 5 choice b"
              },
              {
                "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
                "text": "Detail 5 choice a with different wording again"
              },
              {
                "id": "option-57f78101cbf775f351bf46fcbdd370dc",
                "text": "Detail 5 choice c"
              },
              {
                "id": "option-b9d8dc2188f11e28092e805137929db9",
                "text": "Detail 5 choice d"
              }
            ],
            "keyed_option": {
              "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
              "text": "Detail 5 choice a with different wording again"
            },
            "keyed_answer": "option-0d6d8bdff1e0508580047efa1d9db2c4",
            "approved_answer": "Detail 5 choice a",
            "evidence_identifiers": [
              "e1",
              "g1"
            ],
            "authored_evidence": [
              {
                "id": "span-1fa35e22117bce7c2632916b611d7424",
                "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
                "paragraph_id": "para-f9187bb90359bb45dd9e64d21b43cc40",
                "paragraph_ref": "e",
                "sentence_ids": [
                  "e1"
                ],
                "start": 19,
                "end": 35,
                "offset_unit": "paragraph_character",
                "text": "site-56984822-04"
              },
              {
                "id": "span-c572c23d0a92d5243e23009ebd667bd1",
                "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
                "paragraph_id": "para-f5f2116980beeaca6a3a65ac092ed3fb",
                "paragraph_ref": "g",
                "sentence_ids": [
                  "g1"
                ],
                "start": 0,
                "end": 35,
                "offset_unit": "paragraph_character",
                "text": "The register lists site-56984822-06"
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
          "prompt": "What site-56984822 detail appears at number 5?",
          "options": [
            {
              "id": "option-05867b3e6a2dfc0347af9c6864813508",
              "text": "Detail 5 choice b"
            },
            {
              "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
              "text": "Detail 5 choice a with different wording again"
            },
            {
              "id": "option-57f78101cbf775f351bf46fcbdd370dc",
              "text": "Detail 5 choice c"
            },
            {
              "id": "option-b9d8dc2188f11e28092e805137929db9",
              "text": "Detail 5 choice d"
            }
          ],
          "keyed_option": {
            "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
            "text": "Detail 5 choice a with different wording again"
          },
          "keyed_answer": "option-0d6d8bdff1e0508580047efa1d9db2c4",
          "approved_answer": "Detail 5 choice a",
          "evidence_identifiers": [
            "e1",
            "g1"
          ],
          "authored_evidence": [
            {
              "id": "span-1fa35e22117bce7c2632916b611d7424",
              "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
              "paragraph_id": "para-f9187bb90359bb45dd9e64d21b43cc40",
              "paragraph_ref": "e",
              "sentence_ids": [
                "e1"
              ],
              "start": 19,
              "end": 35,
              "offset_unit": "paragraph_character",
              "text": "site-56984822-04"
            },
            {
              "id": "span-c572c23d0a92d5243e23009ebd667bd1",
              "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
              "paragraph_id": "para-f5f2116980beeaca6a3a65ac092ed3fb",
              "paragraph_ref": "g",
              "sentence_ids": [
                "g1"
              ],
              "start": 0,
              "end": 35,
              "offset_unit": "paragraph_character",
              "text": "The register lists site-56984822-06"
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

### 2026-12-31 04:29:30 +0330 · rejection_adjudication · decoded-response

[Event 85](events/000085-20261231-042930+0330-rejection_adjudication-decoded-response.json)

```
{
  "verdicts": [
    {
      "id": "0a979f6675680cd67de3f1e9f9bbde93bf89c025da522d44052eec6590452fca",
      "verdict": "ambiguous",
      "evidence": [],
      "explanation": "No adjudication is recorded for this fixture rejection."
    }
  ]
}
```

### 2026-12-31 04:29:30 +0330 · rejection_adjudication · validated-response

[Event 86](events/000086-20261231-042930+0330-rejection_adjudication-validated-response.json)

```
{
  "verdicts": [
    {
      "id": "0a979f6675680cd67de3f1e9f9bbde93bf89c025da522d44052eec6590452fca",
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

### 2026-12-31 04:29:30 +0330 · rejection_adjudication · adjudication-verdict

[Event 88](events/000088-20261231-042930+0330-rejection_adjudication-adjudication-verdict.json)

```
{
  "request": {
    "id": "0a979f6675680cd67de3f1e9f9bbde93bf89c025da522d44052eec6590452fca",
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
        "prompt": "What site-56984822 detail appears at number 5?",
        "options": [
          {
            "id": "option-05867b3e6a2dfc0347af9c6864813508",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
            "text": "Detail 5 choice a with different wording again"
          },
          {
            "id": "option-57f78101cbf775f351bf46fcbdd370dc",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-b9d8dc2188f11e28092e805137929db9",
            "text": "Detail 5 choice d"
          }
        ],
        "keyed_option": {
          "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
          "text": "Detail 5 choice a with different wording again"
        },
        "keyed_answer": "option-0d6d8bdff1e0508580047efa1d9db2c4",
        "approved_answer": "Detail 5 choice a",
        "evidence_identifiers": [
          "e1",
          "g1"
        ],
        "authored_evidence": [
          {
            "id": "span-1fa35e22117bce7c2632916b611d7424",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-f9187bb90359bb45dd9e64d21b43cc40",
            "paragraph_ref": "e",
            "sentence_ids": [
              "e1"
            ],
            "start": 19,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "site-56984822-04"
          },
          {
            "id": "span-c572c23d0a92d5243e23009ebd667bd1",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-f5f2116980beeaca6a3a65ac092ed3fb",
            "paragraph_ref": "g",
            "sentence_ids": [
              "g1"
            ],
            "start": 0,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "The register lists site-56984822-06"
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
        "prompt": "What site-56984822 detail appears at number 5?",
        "options": [
          {
            "id": "option-05867b3e6a2dfc0347af9c6864813508",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
            "text": "Detail 5 choice a with different wording again"
          },
          {
            "id": "option-57f78101cbf775f351bf46fcbdd370dc",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-b9d8dc2188f11e28092e805137929db9",
            "text": "Detail 5 choice d"
          }
        ],
        "keyed_option": {
          "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
          "text": "Detail 5 choice a with different wording again"
        },
        "keyed_answer": "option-0d6d8bdff1e0508580047efa1d9db2c4",
        "approved_answer": "Detail 5 choice a",
        "evidence_identifiers": [
          "e1",
          "g1"
        ],
        "authored_evidence": [
          {
            "id": "span-1fa35e22117bce7c2632916b611d7424",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-f9187bb90359bb45dd9e64d21b43cc40",
            "paragraph_ref": "e",
            "sentence_ids": [
              "e1"
            ],
            "start": 19,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "site-56984822-04"
          },
          {
            "id": "span-c572c23d0a92d5243e23009ebd667bd1",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-f5f2116980beeaca6a3a65ac092ed3fb",
            "paragraph_ref": "g",
            "sentence_ids": [
              "g1"
            ],
            "start": 0,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "The register lists site-56984822-06"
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
      "prompt": "What site-56984822 detail appears at number 5?",
      "options": [
        {
          "id": "option-05867b3e6a2dfc0347af9c6864813508",
          "text": "Detail 5 choice b"
        },
        {
          "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
          "text": "Detail 5 choice a with different wording again"
        },
        {
          "id": "option-57f78101cbf775f351bf46fcbdd370dc",
          "text": "Detail 5 choice c"
        },
        {
          "id": "option-b9d8dc2188f11e28092e805137929db9",
          "text": "Detail 5 choice d"
        }
      ],
      "keyed_option": {
        "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
        "text": "Detail 5 choice a with different wording again"
      },
      "keyed_answer": "option-0d6d8bdff1e0508580047efa1d9db2c4",
      "approved_answer": "Detail 5 choice a",
      "evidence_identifiers": [
        "e1",
        "g1"
      ],
      "authored_evidence": [
        {
          "id": "span-1fa35e22117bce7c2632916b611d7424",
          "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
          "paragraph_id": "para-f9187bb90359bb45dd9e64d21b43cc40",
          "paragraph_ref": "e",
          "sentence_ids": [
            "e1"
          ],
          "start": 19,
          "end": 35,
          "offset_unit": "paragraph_character",
          "text": "site-56984822-04"
        },
        {
          "id": "span-c572c23d0a92d5243e23009ebd667bd1",
          "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
          "paragraph_id": "para-f5f2116980beeaca6a3a65ac092ed3fb",
          "paragraph_ref": "g",
          "sentence_ids": [
            "g1"
          ],
          "start": 0,
          "end": 35,
          "offset_unit": "paragraph_character",
          "text": "The register lists site-56984822-06"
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
  "passage_version": "2685210c123f633fbed89d8d059e34d9c1410efc355b63772c3eb1945f202fa1",
  "classification": "semantically_adjudicable",
  "status": "ambiguous",
  "forced_approval": false,
  "final_outcome": "pending",
  "last_candidate_id": "e05bb915-1948-484f-a3d8-25876809de50",
  "provider": "injected",
  "model": "synthetic-v1",
  "response": {
    "id": "0a979f6675680cd67de3f1e9f9bbde93bf89c025da522d44052eec6590452fca",
    "verdict": "ambiguous",
    "explanation": "No adjudication is recorded for this fixture rejection.",
    "evidence": [],
    "judgment_relation": null,
    "judgment_scope_matches": false,
    "searched_full_passage": false
  }
}
```

### 2026-12-31 04:29:31 +0330 · answer_semantics · operation-started

[Event 108](events/000108-20261231-042931+0330-answer_semantics-operation-started.json)

```
{
  "module_id": "6068c0b4-2603-4bc0-a1de-f131a5ff575b",
  "operation": "review",
  "request": {
    "segment": "answer_semantics",
    "passage_version": "2685210c123f633fbed89d8d059e34d9c1410efc355b63772c3eb1945f202fa1",
    "title": "site-56984822",
    "passage": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 79,
        "text": "The register lists site-56984822-00, site-56984822-01, site-56984822-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 80,
        "end": 178,
        "text": "5418709: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 179,
        "end": 269,
        "text": "7969275: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 270,
        "end": 369,
        "text": "5629225: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 370,
        "end": 489,
        "text": "1486194 4455491 8297626 8013215 5103002 1473106 3630318 4786314 4845261 7600024 4581726 4430520 8874489 2854528 7243155"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-03."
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
        "end": 213,
        "text": "8558900: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 214,
        "end": 314,
        "text": "8364670: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 315,
        "end": 408,
        "text": "9571227: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 409,
        "end": 440,
        "text": "7813968 7887265 6685705 5882540"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 37,
        "end": 122,
        "text": "4742866: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 123,
        "end": 222,
        "text": "8837938: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 223,
        "end": 322,
        "text": "8242111: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 323,
        "end": 413,
        "text": "7869067: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 414,
        "end": 453,
        "text": "7072591 2634786 8878490 9506364 9184885"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 37,
        "end": 131,
        "text": "3380002: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 132,
        "end": 231,
        "text": "8969515: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 232,
        "end": 327,
        "text": "4678201: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 328,
        "end": 446,
        "text": "8688997 4395764 9650753 425898 1982830 9911393 9765857 6494315 6855193 4554396 2298965 6833738 1872130 3473604 4195372"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 37,
        "end": 136,
        "text": "3923366: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 137,
        "end": 228,
        "text": "5252191: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 229,
        "end": 328,
        "text": "2808890: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 329,
        "end": 438,
        "text": "746723 149131 3937263 1016266 7978373 2485690 1536308 3993321 2356483 9193932 3136968 1301410 5837015 5179343"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 37,
        "end": 135,
        "text": "5379454: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 136,
        "end": 229,
        "text": "8576459: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 230,
        "end": 328,
        "text": "2371850: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 329,
        "end": 463,
        "text": "5896740 6825265 4533899 1590897 852842 5061257 1109568 9439373 7728397 6719695 1156338 4955884 1413866 5572442 8784706 8480682 7235493"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 37,
        "end": 136,
        "text": "5805719: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 137,
        "end": 237,
        "text": "2784201: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 238,
        "end": 328,
        "text": "3407764: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 329,
        "end": 455,
        "text": "7865085 9107293 9766618 6411550 2330783 6461908 446368 7924320 5070253 5122240 7346936 4902635 7566996 1704109 2400104 4077104"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 37,
        "end": 130,
        "text": "3010424: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 131,
        "end": 229,
        "text": "8945763: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 230,
        "end": 323,
        "text": "5461484: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 324,
        "end": 415,
        "text": "7813003: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "start": 416,
        "end": 431,
        "text": "8770936 3610835"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 37,
        "end": 136,
        "text": "2305133: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 137,
        "end": 237,
        "text": "4404705: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 238,
        "end": 337,
        "text": "1912990: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 338,
        "end": 471,
        "text": "4723442 7256605 4386626 6228250 4424233 1380654 1067224 6687134 154579 7677568 8596842 4915246 7201747 1411026 5977478 141832 8152784"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "start": 37,
        "end": 132,
        "text": "4416237: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "start": 133,
        "end": 232,
        "text": "370245: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "start": 233,
        "end": 332,
        "text": "3289274: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "start": 333,
        "end": 458,
        "text": "3519805 5537555 4602211 1129861 1875803 202970 8779732 5726125 9928100 5659849 758985 6771632 7769705 9151003 9655626 1806903"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "start": 37,
        "end": 130,
        "text": "7493719: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "start": 131,
        "end": 229,
        "text": "7931055: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "start": 230,
        "end": 328,
        "text": "731594: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "start": 329,
        "end": 453,
        "text": "3722226 761055 2577386 8491873 6296386 5165966 121344 7233076 4421533 3596079 737788 8726107 2561122 9644082 7324141 4378089"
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
        "prompt": "What site-56984822 detail appears at number 5?",
        "options": [
          {
            "id": "option-05867b3e6a2dfc0347af9c6864813508",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
            "text": "Detail 5 choice a"
          },
          {
            "id": "option-57f78101cbf775f351bf46fcbdd370dc",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-b9d8dc2188f11e28092e805137929db9",
            "text": "Detail 5 choice d"
          }
        ],
        "keyed_option": {
          "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
          "text": "Detail 5 choice a"
        },
        "keyed_answer": "option-0d6d8bdff1e0508580047efa1d9db2c4",
        "approved_answer": "Detail 5 choice a",
        "evidence_identifiers": [
          "e1",
          "g1"
        ],
        "authored_evidence": [
          {
            "id": "span-1fa35e22117bce7c2632916b611d7424",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-f9187bb90359bb45dd9e64d21b43cc40",
            "paragraph_ref": "e",
            "sentence_ids": [
              "e1"
            ],
            "start": 19,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "site-56984822-04"
          },
          {
            "id": "span-c572c23d0a92d5243e23009ebd667bd1",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-f5f2116980beeaca6a3a65ac092ed3fb",
            "paragraph_ref": "g",
            "sentence_ids": [
              "g1"
            ],
            "start": 0,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "The register lists site-56984822-06"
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

### 2026-12-31 04:29:31 +0330 · answer_semantics · decoded-response

[Event 109](events/000109-20261231-042931+0330-answer_semantics-decoded-response.json)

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

### 2026-12-31 04:29:31 +0330 · answer_semantics · validated-response

[Event 110](events/000110-20261231-042931+0330-answer_semantics-validated-response.json)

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

### 2026-12-31 04:29:31 +0330 · review · operation-started

[Event 113](events/000113-20261231-042931+0330-review-operation-started.json)

```
{
  "module_id": "6068c0b4-2603-4bc0-a1de-f131a5ff575b",
  "operation": "review",
  "request": {
    "public": {
      "passages": [
        {
          "id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
          "slot": "passage-a",
          "band": "B2",
          "genre": "opinion_article",
          "topic": "technology in daily life",
          "purpose": "information_and_argument",
          "title": "site-56984822",
          "paragraphs": [
            {
              "id": "para-ba77a2e18c9bedc0dbddb1eacd530fb7",
              "ref": "a",
              "text": "The register lists site-56984822-00, site-56984822-01, site-56984822-alternate. 5418709: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 7969275: People agreed to keep detailed records and come back before the end of the month. 5629225: Before the holidays, the committee asked residents to write one observation on a postcard. 1486194 4455491 8297626 8013215 5103002 1473106 3630318 4786314 4845261 7600024 4581726 4430520 8874489 2854528 7243155"
            },
            {
              "id": "para-b71cc9233a2d01d4bacfe4b5b488270b",
              "ref": "b",
              "text": "The register lists site-56984822-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 8558900: A month earlier, these changes would have seemed impossible to everyone in the room. 8364670: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9571227: After lunch, visitors could examine the notes next to the window near the staircase. 7813968 7887265 6685705 5882540"
            },
            {
              "id": "para-02831be9b0c5b5dbfed47c08054440d6",
              "ref": "c",
              "text": "The register lists site-56984822-02. 4742866: When the rain stopped, the younger volunteers carried every box back inside. 8837938: Before the holidays, the committee asked residents to write one observation on a postcard. 8242111: The manager cancelled the appointment and put the newspapers back on their original shelf. 7869067: During the second visit, each child received a card with a picture of the garden. 7072591 2634786 8878490 9506364 9184885"
            },
            {
              "id": "para-7886e850274b7b7fcabce22f98a327f3",
              "ref": "d",
              "text": "The register lists site-56984822-03. 3380002: Once the shelves were empty, people brought the books down to the tram stop together. 8969515: The night staff disagreed with the decision and asked the director to leave the gate open. 4678201: The group met without a formal chair, since nobody had offered to lead the discussion. 8688997 4395764 9650753 425898 1982830 9911393 9765857 6494315 6855193 4554396 2298965 6833738 1872130 3473604 4195372"
            },
            {
              "id": "para-f9187bb90359bb45dd9e64d21b43cc40",
              "ref": "e",
              "text": "The register lists site-56984822-04. 3923366: At first, the application arrived in a sealed envelope that someone left by the main door. 5252191: Older visitors wanted a bench beside the water so they could rest during the walk. 2808890: At first, the application arrived in a sealed envelope that someone left by the main door. 746723 149131 3937263 1016266 7978373 2485690 1536308 3993321 2356483 9193932 3136968 1301410 5837015 5179343"
            },
            {
              "id": "para-9f14ab7344a7ae36a9df68c790db17ad",
              "ref": "f",
              "text": "The register lists site-56984822-05. 5379454: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 8576459: After lunch, visitors could examine the notes next to the window near the staircase. 2371850: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 5896740 6825265 4533899 1590897 852842 5061257 1109568 9439373 7728397 6719695 1156338 4955884 1413866 5572442 8784706 8480682 7235493"
            },
            {
              "id": "para-f5f2116980beeaca6a3a65ac092ed3fb",
              "ref": "g",
              "text": "The register lists site-56984822-06. 5805719: The night staff disagreed with the decision and asked the director to leave the gate open. 2784201: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3407764: People agreed to keep detailed records and come back before the end of the month. 7865085 9107293 9766618 6411550 2330783 6461908 446368 7924320 5070253 5122240 7346936 4902635 7566996 1704109 2400104 4077104"
            },
            {
              "id": "para-bc396277912be1e84b9e5825335415d5",
              "ref": "h",
              "text": "The register lists site-56984822-07. 3010424: After lunch, visitors could examine the notes next to the window near the staircase. 8945763: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 5461484: A month earlier, these changes would have seemed impossible to everyone in the room. 7813003: Older visitors wanted a bench beside the water so they could rest during the walk. 8770936 3610835"
            },
            {
              "id": "para-0a51c39f13a3dfa06249448630703f8c",
              "ref": "i",
              "text": "The register lists site-56984822-08. 2305133: The night staff disagreed with the decision and asked the director to leave the gate open. 4404705: Several neighbours hoped to share the equipment, although the old timetable made that hard. 1912990: The manager cancelled the appointment and put the newspapers back on their original shelf. 4723442 7256605 4386626 6228250 4424233 1380654 1067224 6687134 154579 7677568 8596842 4915246 7201747 1411026 5977478 141832 8152784"
            },
            {
              "id": "para-5657c34520f927e0a213a4d0c9266fd4",
              "ref": "j",
              "text": "The register lists site-56984822-09. 4416237: The group met without a formal chair, since nobody had offered to lead the discussion. 370245: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3289274: The night staff disagreed with the decision and asked the director to leave the gate open. 3519805 5537555 4602211 1129861 1875803 202970 8779732 5726125 9928100 5659849 758985 6771632 7769705 9151003 9655626 1806903"
            },
            {
              "id": "para-1b7f7c3a634a74a3b6b6d2d71e13d047",
              "ref": "k",
              "text": "The register lists site-56984822-10. 7493719: After lunch, visitors could examine the notes next to the window near the staircase. 7931055: The new assistant was patient with callers and always let them explain what had happened. 731594: At first, the application arrived in a sealed envelope that someone left by the main door. 3722226 761055 2577386 8491873 6296386 5165966 121344 7233076 4421533 3596079 737788 8726107 2561122 9644082 7324141 4378089"
            }
          ],
          "groups": [
            {
              "ref": "g-a",
              "reuse": false,
              "options": [
                {
                  "ref": "c",
                  "text": "Endings option c"
                },
                {
                  "ref": "d",
                  "text": "Endings option d"
                },
                {
                  "ref": "b",
                  "text": "Endings option b"
                },
                {
                  "ref": "a",
                  "text": "Endings option a"
                }
              ],
              "instructions": "Complete the task.",
              "headers": "[redacted]"
            }
          ],
          "sentences": [
            {
              "ref": "a",
              "text": "[a1] The register lists site-56984822-00, site-56984822-01, site-56984822-alternate. [a2] 5418709: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. [a3] 7969275: People agreed to keep detailed records and come back before the end of the month. [a4] 5629225: Before the holidays, the committee asked residents to write one observation on a postcard. [a5] 1486194 4455491 8297626 8013215 5103002 1473106 3630318 4786314 4845261 7600024 4581726 4430520 8874489 2854528 7243155"
            },
            {
              "ref": "b",
              "text": "[b1] The register lists site-56984822-03. [b2] It is open. [b3] The cabinet and the ledger are locked, and the noticeboard is covered. [b4] 8558900: A month earlier, these changes would have seemed impossible to everyone in the room. [b5] 8364670: Several neighbours hoped to share the equipment, although the old timetable made that hard. [b6] 9571227: After lunch, visitors could examine the notes next to the window near the staircase. [b7] 7813968 7887265 6685705 5882540"
            },
            {
              "ref": "c",
              "text": "[c1] The register lists site-56984822-02. [c2] 4742866: When the rain stopped, the younger volunteers carried every box back inside. [c3] 8837938: Before the holidays, the committee asked residents to write one observation on a postcard. [c4] 8242111: The manager cancelled the appointment and put the newspapers back on their original shelf. [c5] 7869067: During the second visit, each child received a card with a picture of the garden. [c6] 7072591 2634786 8878490 9506364 9184885"
            },
            {
              "ref": "d",
              "text": "[d1] The register lists site-56984822-03. [d2] 3380002: Once the shelves were empty, people brought the books down to the tram stop together. [d3] 8969515: The night staff disagreed with the decision and asked the director to leave the gate open. [d4] 4678201: The group met without a formal chair, since nobody had offered to lead the discussion. [d5] 8688997 4395764 9650753 425898 1982830 9911393 9765857 6494315 6855193 4554396 2298965 6833738 1872130 3473604 4195372"
            },
            {
              "ref": "e",
              "text": "[e1] The register lists site-56984822-04. [e2] 3923366: At first, the application arrived in a sealed envelope that someone left by the main door. [e3] 5252191: Older visitors wanted a bench beside the water so they could rest during the walk. [e4] 2808890: At first, the application arrived in a sealed envelope that someone left by the main door. [e5] 746723 149131 3937263 1016266 7978373 2485690 1536308 3993321 2356483 9193932 3136968 1301410 5837015 5179343"
            },
            {
              "ref": "f",
              "text": "[f1] The register lists site-56984822-05. [f2] 5379454: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. [f3] 8576459: After lunch, visitors could examine the notes next to the window near the staircase. [f4] 2371850: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. [f5] 5896740 6825265 4533899 1590897 852842 5061257 1109568 9439373 7728397 6719695 1156338 4955884 1413866 5572442 8784706 8480682 7235493"
            },
            {
              "ref": "g",
              "text": "[g1] The register lists site-56984822-06. [g2] 5805719: The night staff disagreed with the decision and asked the director to leave the gate open. [g3] 2784201: Several neighbours hoped to share the equipment, although the old timetable made that hard. [g4] 3407764: People agreed to keep detailed records and come back before the end of the month. [g5] 7865085 9107293 9766618 6411550 2330783 6461908 446368 7924320 5070253 5122240 7346936 4902635 7566996 1704109 2400104 4077104"
            },
            {
              "ref": "h",
              "text": "[h1] The register lists site-56984822-07. [h2] 3010424: After lunch, visitors could examine the notes next to the window near the staircase. [h3] 8945763: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. [h4] 5461484: A month earlier, these changes would have seemed impossible to everyone in the room. [h5] 7813003: Older visitors wanted a bench beside the water so they could rest during the walk. [h6] 8770936 3610835"
            },
            {
              "ref": "i",
              "text": "[i1] The register lists site-56984822-08. [i2] 2305133: The night staff disagreed with the decision and asked the director to leave the gate open. [i3] 4404705: Several neighbours hoped to share the equipment, although the old timetable made that hard. [i4] 1912990: The manager cancelled the appointment and put the newspapers back on their original shelf. [i5] 4723442 7256605 4386626 6228250 4424233 1380654 1067224 6687134 154579 7677568 8596842 4915246 7201747 1411026 5977478 141832 8152784"
            },
            {
              "ref": "j",
              "text": "[j1] The register lists site-56984822-09. [j2] 4416237: The group met without a formal chair, since nobody had offered to lead the discussion. [j3] 370245: Several neighbours hoped to share the equipment, although the old timetable made that hard. [j4] 3289274: The night staff disagreed with the decision and asked the director to leave the gate open. [j5] 3519805 5537555 4602211 1129861 1875803 202970 8779732 5726125 9928100 5659849 758985 6771632 7769705 9151003 9655626 1806903"
            },
            {
              "ref": "k",
              "text": "[k1] The register lists site-56984822-10. [k2] 7493719: After lunch, visitors could examine the notes next to the window near the staircase. [k3] 7931055: The new assistant was patient with callers and always let them explain what had happened. [k4] 731594: At first, the application arrived in a sealed envelope that someone left by the main door. [k5] 3722226 761055 2577386 8491873 6296386 5165966 121344 7233076 4421533 3596079 737788 8726107 2561122 9644082 7324141 4378089"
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
            "j1",
            "j2",
            "j3",
            "j4",
            "j5",
            "k1",
            "k2",
            "k3",
            "k4",
            "k5"
          ],
          "passage_version": "2685210c123f633fbed89d8d059e34d9c1410efc355b63772c3eb1945f202fa1"
        }
      ],
      "questions": [
        {
          "id": "unit-e16f0e4f207df3e70306ffc3d669905e",
          "slot": "q-a-1",
          "family": "SHORT_ANSWER",
          "prompt": "What site-56984822 detail appears at number 1?",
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
          "id": "unit-4dff5f54518c9deb6319714c5c87122d",
          "slot": "q-a-2",
          "family": "SHORT_ANSWER",
          "prompt": "What site-56984822 detail appears at number 2?",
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
          "id": "unit-7ad4c8bbe13590e5645ac2a6d2ee44a1",
          "slot": "q-a-3",
          "family": "VOCABULARY_IN_CONTEXT",
          "prompt": "What site-56984822 detail appears at number 3?",
          "competency": "R03",
          "passage": "passage-a",
          "difficulty": "A2",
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
          "id": "unit-60eb489953d95789ee26b5de5772672d",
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
              "ref": "d",
              "text": "the noticeboard"
            },
            {
              "ref": "a",
              "text": "The register"
            },
            {
              "ref": "c",
              "text": "the ledger"
            }
          ],
          "expression": {
            "paragraph": "b",
            "text": "It",
            "highlighted_paragraph": "The register lists site-56984822-03. <u>It</u> is open. The cabinet and the ledger are locked, and the noticeboard is covered. 8558900: A month earlier, these changes would have seemed impossible to everyone in the room. 8364670: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9571227: After lunch, visitors could examine the notes next to the window near the staircase. 7813968 7887265 6685705 5882540"
          },
          "reading_scope": {
            "mode": "target_and_antecedent",
            "paragraph_refs": []
          }
        },
        {
          "id": "unit-73fbffa112dd963e3b026e4e5bc0a6eb",
          "slot": "q-a-5",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-56984822 detail appears at number 5?",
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
          "id": "unit-998600244976dd98fef49f00301ef569",
          "slot": "q-a-6",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-56984822 detail appears at number 6?",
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
          "id": "unit-570b21438b9330c67927b5eaf126d9fb",
          "slot": "q-a-7",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-56984822 detail appears at number 7?",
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
          "id": "unit-9837a6bd2ccb61c8c523c29a77055921",
          "slot": "q-a-8",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-56984822 detail appears at number 8?",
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
          "id": "unit-b69c51186d4c7d35cb15958e3c57b286",
          "slot": "q-a-9",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-56984822 detail appears at number 9?",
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
          "id": "unit-ec2a98518e9f48d820396fc353415207",
          "slot": "q-a-10",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-56984822 detail appears at number 10?",
          "competency": "R09",
          "passage": "passage-a",
          "difficulty": "C2",
          "options": [
            {
              "ref": "a",
              "text": "Detail 10 choice a"
            },
            {
              "ref": "c",
              "text": "Detail 10 choice c"
            },
            {
              "ref": "b",
              "text": "Detail 10 choice b"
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

### 2026-12-31 04:29:31 +0330 · review · decoded-response

[Event 114](events/000114-20261231-042931+0330-review-decoded-response.json)

```
{
  "units": [
    {
      "family": "SHORT_ANSWER",
      "question": "q-a-1",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "site-56984822-00",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-56984822-00",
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
      "answer": "site-56984822-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-56984822-01",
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
            "text": "site-56984822-02",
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
            "text": "site-56984822-04",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "g",
            "text": "The register lists site-56984822-06",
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
            "text": "site-56984822-05",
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
            "text": "site-56984822-06",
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
            "text": "site-56984822-07",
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
            "text": "site-56984822-08",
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
            "text": "site-56984822-09",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "a",
            "text": "The register lists site-56984822-00, site-56984822-01, site-56984822-alternate",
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

### 2026-12-31 04:29:31 +0330 · review · normalized-response

[Event 115](events/000115-20261231-042931+0330-review-normalized-response.json)

```
{
  "units": [
    {
      "family": "SHORT_ANSWER",
      "question": "q-a-1",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "site-56984822-00",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-56984822-00",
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
      "answer": "site-56984822-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-56984822-01",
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
            "text": "site-56984822-02",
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
            "text": "site-56984822-04",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "g",
            "text": "The register lists site-56984822-06",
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
            "text": "site-56984822-05",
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
            "text": "site-56984822-06",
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
            "text": "site-56984822-07",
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
            "text": "site-56984822-08",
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
            "text": "site-56984822-09",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "a",
            "text": "The register lists site-56984822-00, site-56984822-01, site-56984822-alternate",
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

### 2026-12-31 04:29:31 +0330 · review · validated-response

[Event 116](events/000116-20261231-042931+0330-review-validated-response.json)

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
      "answer": "site-56984822-00",
      "equivalent_answers": [],
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-56984822-00",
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
      "answer": "site-56984822-01",
      "equivalent_answers": [],
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-56984822-01",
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
            "text": "site-56984822-02",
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
            "text": "site-56984822-04",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "g",
            "text": "The register lists site-56984822-06",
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
            "text": "site-56984822-05",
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
            "text": "site-56984822-06",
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
            "text": "site-56984822-07",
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
            "text": "site-56984822-08",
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
            "text": "site-56984822-09",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "a",
            "text": "The register lists site-56984822-00, site-56984822-01, site-56984822-alternate",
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

### 2026-12-31 04:29:32 +0330 · review · canonical-review

[Event 119](events/000119-20261231-042932+0330-review-canonical-review.json)

```
{
  "contract_id": "reading-module-review",
  "contract_version": "2.6.0",
  "units": [
    {
      "unit_id": "unit-e16f0e4f207df3e70306ffc3d669905e",
      "answer": "site-56984822-00",
      "evidence": {
        "anchors": [
          {
            "id": "span-205aa9f3e3e3b49811bf8a357040f08c",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-ba77a2e18c9bedc0dbddb1eacd530fb7",
            "start": 19,
            "end": 35,
            "text": "site-56984822-00"
          }
        ],
        "searched_paragraph_ids": [],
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
      "unit_id": "unit-4dff5f54518c9deb6319714c5c87122d",
      "answer": "site-56984822-01",
      "evidence": {
        "anchors": [
          {
            "id": "span-f4562988976938dd1ed777fc1684a32c",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-ba77a2e18c9bedc0dbddb1eacd530fb7",
            "start": 37,
            "end": 53,
            "text": "site-56984822-01"
          }
        ],
        "searched_paragraph_ids": [],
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
      "unit_id": "unit-7ad4c8bbe13590e5645ac2a6d2ee44a1",
      "answer": "option-823c5a1e4ed5d12c1bfeb39bb3f0845f",
      "evidence": {
        "anchors": [
          {
            "id": "span-47ed432199a1eefaa552c0da4ef17da0",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-02831be9b0c5b5dbfed47c08054440d6",
            "start": 19,
            "end": 35,
            "text": "site-56984822-02"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-823c5a1e4ed5d12c1bfeb39bb3f0845f",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a.",
          "distractor_check": null
        },
        {
          "option": "option-956d48d89ac34a3b948a9208f97d6a3b",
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
          "option": "option-f78aab55e2172e6dccb10b597f1bf56c",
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
          "option": "option-dc3215983f1ebe1c6827b9223fde637d",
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
      "unit_id": "unit-60eb489953d95789ee26b5de5772672d",
      "answer": "option-94c5019d2a2f69003475dacaffd9f034",
      "evidence": {
        "anchors": [
          {
            "id": "expression-9f7ca089e8d22ca59055c37bd262482c",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-b71cc9233a2d01d4bacfe4b5b488270b",
            "start": 37,
            "end": 39,
            "text": "It"
          },
          {
            "id": "option-94c5019d2a2f69003475dacaffd9f034",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-b71cc9233a2d01d4bacfe4b5b488270b",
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
          "option": "option-94c5019d2a2f69003475dacaffd9f034",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a.",
          "distractor_check": null
        },
        {
          "option": "option-4e58d731d8e11a164a8d11f7aff228cf",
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
          "option": "option-bbc08d1d5ce1de5b8172ab06cc6cfcec",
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
          "option": "option-87c8ae1e0faa84d37ea2c1501bf63519",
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
      "unit_id": "unit-73fbffa112dd963e3b026e4e5bc0a6eb",
      "answer": "option-0d6d8bdff1e0508580047efa1d9db2c4",
      "evidence": {
        "anchors": [
          {
            "id": "span-fddc498b5a16fedfed5d3cfcc5c002a6",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-f9187bb90359bb45dd9e64d21b43cc40",
            "start": 19,
            "end": 35,
            "text": "site-56984822-04"
          },
          {
            "id": "span-d30411c1a562cd03237ac06455e710c3",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-f5f2116980beeaca6a3a65ac092ed3fb",
            "start": 0,
            "end": 35,
            "text": "The register lists site-56984822-06"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-0d6d8bdff1e0508580047efa1d9db2c4",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a.",
          "distractor_check": null
        },
        {
          "option": "option-05867b3e6a2dfc0347af9c6864813508",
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
          "option": "option-57f78101cbf775f351bf46fcbdd370dc",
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
          "option": "option-b9d8dc2188f11e28092e805137929db9",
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
      "unit_id": "unit-998600244976dd98fef49f00301ef569",
      "answer": "option-8e927f1c4688d98014a5d84b97f90f1a",
      "evidence": {
        "anchors": [
          {
            "id": "span-4853046918b8fdf80bc2be1f7c347d5b",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-9f14ab7344a7ae36a9df68c790db17ad",
            "start": 19,
            "end": 35,
            "text": "site-56984822-05"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-fbfade12356cd22173ff35872dea00d4",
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
          "option": "option-8e927f1c4688d98014a5d84b97f90f1a",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b.",
          "distractor_check": null
        },
        {
          "option": "option-04572206cc42eaf7e7c6f6ea67a7c0b2",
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
          "option": "option-77f6fcf7e1ed16cb67db26036b09feb3",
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
      "unit_id": "unit-570b21438b9330c67927b5eaf126d9fb",
      "answer": "option-04572206cc42eaf7e7c6f6ea67a7c0b2",
      "evidence": {
        "anchors": [
          {
            "id": "span-ea1c3356a84fad4c8d1094ebd7a5000a",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-f5f2116980beeaca6a3a65ac092ed3fb",
            "start": 19,
            "end": 35,
            "text": "site-56984822-06"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-fbfade12356cd22173ff35872dea00d4",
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
          "option": "option-8e927f1c4688d98014a5d84b97f90f1a",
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
          "option": "option-04572206cc42eaf7e7c6f6ea67a7c0b2",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c.",
          "distractor_check": null
        },
        {
          "option": "option-77f6fcf7e1ed16cb67db26036b09feb3",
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
      "unit_id": "unit-9837a6bd2ccb61c8c523c29a77055921",
      "answer": "option-77f6fcf7e1ed16cb67db26036b09feb3",
      "evidence": {
        "anchors": [
          {
            "id": "span-92883b8ac58f3069a76113e26b8077e4",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-bc396277912be1e84b9e5825335415d5",
            "start": 19,
            "end": 35,
            "text": "site-56984822-07"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-fbfade12356cd22173ff35872dea00d4",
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
          "option": "option-8e927f1c4688d98014a5d84b97f90f1a",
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
          "option": "option-04572206cc42eaf7e7c6f6ea67a7c0b2",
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
          "option": "option-77f6fcf7e1ed16cb67db26036b09feb3",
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
      "unit_id": "unit-b69c51186d4c7d35cb15958e3c57b286",
      "answer": "option-6a49c13a1136ffb098113eb1ee25c9e0",
      "evidence": {
        "anchors": [
          {
            "id": "span-35d4c23aa33036d7430eda1c0bc43cc9",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-0a51c39f13a3dfa06249448630703f8c",
            "start": 19,
            "end": 35,
            "text": "site-56984822-08"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-6a49c13a1136ffb098113eb1ee25c9e0",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a.",
          "distractor_check": null
        },
        {
          "option": "option-bde27d9054837f647a68d475ab559422",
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
          "option": "option-bf344c9e0aa848d8ba953d8fb4512744",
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
          "option": "option-d58c13f53971b154e88002e4e91fe0eb",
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
      "unit_id": "unit-ec2a98518e9f48d820396fc353415207",
      "answer": "option-31645af37ba5fea44edad7644ca92f5a",
      "evidence": {
        "anchors": [
          {
            "id": "span-d03b01578b7697f38e9084ead8e47323",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-5657c34520f927e0a213a4d0c9266fd4",
            "start": 19,
            "end": 35,
            "text": "site-56984822-09"
          },
          {
            "id": "span-06ac50f16dec07f00cea8c947c16644d",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-ba77a2e18c9bedc0dbddb1eacd530fb7",
            "start": 0,
            "end": 78,
            "text": "The register lists site-56984822-00, site-56984822-01, site-56984822-alternate"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-31645af37ba5fea44edad7644ca92f5a",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a.",
          "distractor_check": null
        },
        {
          "option": "option-d12e1f0e698b81e554dfc7fb0165814c",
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
          "option": "option-5b8a66bd0f68f7f440b4d2770a7681a1",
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
          "option": "option-daea8f6e8424ce588d0815b5b7a57cc6",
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
            "paragraph": "para-5657c34520f927e0a213a4d0c9266fd4",
            "contribution": "Synthetic contribution from j."
          },
          {
            "paragraph": "para-ba77a2e18c9bedc0dbddb1eacd530fb7",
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
      "unit_id": "unit-e16f0e4f207df3e70306ffc3d669905e",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-4dff5f54518c9deb6319714c5c87122d",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-7ad4c8bbe13590e5645ac2a6d2ee44a1",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-60eb489953d95789ee26b5de5772672d",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-73fbffa112dd963e3b026e4e5bc0a6eb",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-998600244976dd98fef49f00301ef569",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-570b21438b9330c67927b5eaf126d9fb",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-9837a6bd2ccb61c8c523c29a77055921",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-b69c51186d4c7d35cb15958e3c57b286",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-ec2a98518e9f48d820396fc353415207",
      "source": "reviewer_selected"
    }
  ]
}
```

### 2026-12-31 04:29:32 +0330 · review · question-dependencies

[Event 120](events/000120-20261231-042932+0330-review-question-dependencies.json)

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

### 2026-12-31 04:29:29 +0330 · answer_semantics · validation-rejected

[Event 59](events/000059-20261231-042929+0330-answer_semantics-validation-rejected.json)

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
        "prompt": "What site-56984822 detail appears at number 5?",
        "options": [
          {
            "id": "option-05867b3e6a2dfc0347af9c6864813508",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
            "text": "Detail 5 choice a with different wording"
          },
          {
            "id": "option-57f78101cbf775f351bf46fcbdd370dc",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-b9d8dc2188f11e28092e805137929db9",
            "text": "Detail 5 choice d"
          }
        ],
        "keyed_option": {
          "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
          "text": "Detail 5 choice a with different wording"
        },
        "keyed_answer": "option-0d6d8bdff1e0508580047efa1d9db2c4",
        "approved_answer": "Detail 5 choice a",
        "evidence_identifiers": [
          "e1",
          "g1"
        ],
        "authored_evidence": [
          {
            "id": "span-1fa35e22117bce7c2632916b611d7424",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-f9187bb90359bb45dd9e64d21b43cc40",
            "paragraph_ref": "e",
            "sentence_ids": [
              "e1"
            ],
            "start": 19,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "site-56984822-04"
          },
          {
            "id": "span-c572c23d0a92d5243e23009ebd667bd1",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-f5f2116980beeaca6a3a65ac092ed3fb",
            "paragraph_ref": "g",
            "sentence_ids": [
              "g1"
            ],
            "start": 0,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "The register lists site-56984822-06"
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
        "prompt": "What site-56984822 detail appears at number 5?",
        "options": [
          {
            "id": "option-05867b3e6a2dfc0347af9c6864813508",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
            "text": "Detail 5 choice a with different wording"
          },
          {
            "id": "option-57f78101cbf775f351bf46fcbdd370dc",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-b9d8dc2188f11e28092e805137929db9",
            "text": "Detail 5 choice d"
          }
        ],
        "keyed_option": {
          "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
          "text": "Detail 5 choice a with different wording"
        },
        "keyed_answer": "option-0d6d8bdff1e0508580047efa1d9db2c4",
        "approved_answer": "Detail 5 choice a",
        "evidence_identifiers": [
          "e1",
          "g1"
        ],
        "authored_evidence": [
          {
            "id": "span-1fa35e22117bce7c2632916b611d7424",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-f9187bb90359bb45dd9e64d21b43cc40",
            "paragraph_ref": "e",
            "sentence_ids": [
              "e1"
            ],
            "start": 19,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "site-56984822-04"
          },
          {
            "id": "span-c572c23d0a92d5243e23009ebd667bd1",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-f5f2116980beeaca6a3a65ac092ed3fb",
            "paragraph_ref": "g",
            "sentence_ids": [
              "g1"
            ],
            "start": 0,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "The register lists site-56984822-06"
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
        "j1",
        "j2",
        "j3",
        "j4",
        "j5",
        "k1",
        "k2",
        "k3",
        "k4",
        "k5"
      ],
      "passage_context": {
        "passage": "passage-a",
        "question_prompt": "What site-56984822 detail appears at number 5?",
        "paragraphs": [
          {
            "ref": "e",
            "text": "The register lists site-56984822-04. 3923366: At first, the application arrived in a sealed envelope that someone left by the main door. 5252191: Older visitors wanted a bench beside the water so they could rest during the walk. 2808890: At first, the application arrived in a sealed envelope that someone left by the main door. 746723 149131 3937263 1016266 7978373 2485690 1536308 3993321 2356483 9193932 3136968 1301410 5837015 5179343"
          },
          {
            "ref": "g",
            "text": "The register lists site-56984822-06. 5805719: The night staff disagreed with the decision and asked the director to leave the gate open. 2784201: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3407764: People agreed to keep detailed records and come back before the end of the month. 7865085 9107293 9766618 6411550 2330783 6461908 446368 7924320 5070253 5122240 7346936 4902635 7566996 1704109 2400104 4077104"
          }
        ],
        "sentence_ids": [
          "e1",
          "e2",
          "e3",
          "e4",
          "e5",
          "g1",
          "g2",
          "g3",
          "g4",
          "g5"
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

### 2026-12-31 04:29:30 +0330 · answer_semantics · validation-rejected

[Event 89](events/000089-20261231-042930+0330-answer_semantics-validation-rejected.json)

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
        "prompt": "What site-56984822 detail appears at number 5?",
        "options": [
          {
            "id": "option-05867b3e6a2dfc0347af9c6864813508",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
            "text": "Detail 5 choice a with different wording again"
          },
          {
            "id": "option-57f78101cbf775f351bf46fcbdd370dc",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-b9d8dc2188f11e28092e805137929db9",
            "text": "Detail 5 choice d"
          }
        ],
        "keyed_option": {
          "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
          "text": "Detail 5 choice a with different wording again"
        },
        "keyed_answer": "option-0d6d8bdff1e0508580047efa1d9db2c4",
        "approved_answer": "Detail 5 choice a",
        "evidence_identifiers": [
          "e1",
          "g1"
        ],
        "authored_evidence": [
          {
            "id": "span-1fa35e22117bce7c2632916b611d7424",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-f9187bb90359bb45dd9e64d21b43cc40",
            "paragraph_ref": "e",
            "sentence_ids": [
              "e1"
            ],
            "start": 19,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "site-56984822-04"
          },
          {
            "id": "span-c572c23d0a92d5243e23009ebd667bd1",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-f5f2116980beeaca6a3a65ac092ed3fb",
            "paragraph_ref": "g",
            "sentence_ids": [
              "g1"
            ],
            "start": 0,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "The register lists site-56984822-06"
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
        "prompt": "What site-56984822 detail appears at number 5?",
        "options": [
          {
            "id": "option-05867b3e6a2dfc0347af9c6864813508",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
            "text": "Detail 5 choice a with different wording again"
          },
          {
            "id": "option-57f78101cbf775f351bf46fcbdd370dc",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-b9d8dc2188f11e28092e805137929db9",
            "text": "Detail 5 choice d"
          }
        ],
        "keyed_option": {
          "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
          "text": "Detail 5 choice a with different wording again"
        },
        "keyed_answer": "option-0d6d8bdff1e0508580047efa1d9db2c4",
        "approved_answer": "Detail 5 choice a",
        "evidence_identifiers": [
          "e1",
          "g1"
        ],
        "authored_evidence": [
          {
            "id": "span-1fa35e22117bce7c2632916b611d7424",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-f9187bb90359bb45dd9e64d21b43cc40",
            "paragraph_ref": "e",
            "sentence_ids": [
              "e1"
            ],
            "start": 19,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "site-56984822-04"
          },
          {
            "id": "span-c572c23d0a92d5243e23009ebd667bd1",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-f5f2116980beeaca6a3a65ac092ed3fb",
            "paragraph_ref": "g",
            "sentence_ids": [
              "g1"
            ],
            "start": 0,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "The register lists site-56984822-06"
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
        "j1",
        "j2",
        "j3",
        "j4",
        "j5",
        "k1",
        "k2",
        "k3",
        "k4",
        "k5"
      ],
      "passage_context": {
        "passage": "passage-a",
        "question_prompt": "What site-56984822 detail appears at number 5?",
        "paragraphs": [
          {
            "ref": "e",
            "text": "The register lists site-56984822-04. 3923366: At first, the application arrived in a sealed envelope that someone left by the main door. 5252191: Older visitors wanted a bench beside the water so they could rest during the walk. 2808890: At first, the application arrived in a sealed envelope that someone left by the main door. 746723 149131 3937263 1016266 7978373 2485690 1536308 3993321 2356483 9193932 3136968 1301410 5837015 5179343"
          },
          {
            "ref": "g",
            "text": "The register lists site-56984822-06. 5805719: The night staff disagreed with the decision and asked the director to leave the gate open. 2784201: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3407764: People agreed to keep detailed records and come back before the end of the month. 7865085 9107293 9766618 6411550 2330783 6461908 446368 7924320 5070253 5122240 7346936 4902635 7566996 1704109 2400104 4077104"
          }
        ],
        "sentence_ids": [
          "e1",
          "e2",
          "e3",
          "e4",
          "e5",
          "g1",
          "g2",
          "g3",
          "g4",
          "g5"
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

### 2026-12-31 04:29:29 +0330 · refine · before-refinement

[Event 63](events/000063-20261231-042929+0330-refine-before-refinement.json)

```
{
  "draft": {
    "passages": [
      {
        "slot": "passage-a",
        "title": "site-56984822",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-56984822-00, site-56984822-01, site-56984822-alternate. 5418709: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 7969275: People agreed to keep detailed records and come back before the end of the month. 5629225: Before the holidays, the committee asked residents to write one observation on a postcard. 1486194 4455491 8297626 8013215 5103002 1473106 3630318 4786314 4845261 7600024 4581726 4430520 8874489 2854528 7243155"
          },
          {
            "ref": "b",
            "text": "The register lists site-56984822-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 8558900: A month earlier, these changes would have seemed impossible to everyone in the room. 8364670: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9571227: After lunch, visitors could examine the notes next to the window near the staircase. 7813968 7887265 6685705 5882540"
          },
          {
            "ref": "c",
            "text": "The register lists site-56984822-02. 4742866: When the rain stopped, the younger volunteers carried every box back inside. 8837938: Before the holidays, the committee asked residents to write one observation on a postcard. 8242111: The manager cancelled the appointment and put the newspapers back on their original shelf. 7869067: During the second visit, each child received a card with a picture of the garden. 7072591 2634786 8878490 9506364 9184885"
          },
          {
            "ref": "d",
            "text": "The register lists site-56984822-03. 3380002: Once the shelves were empty, people brought the books down to the tram stop together. 8969515: The night staff disagreed with the decision and asked the director to leave the gate open. 4678201: The group met without a formal chair, since nobody had offered to lead the discussion. 8688997 4395764 9650753 425898 1982830 9911393 9765857 6494315 6855193 4554396 2298965 6833738 1872130 3473604 4195372"
          },
          {
            "ref": "e",
            "text": "The register lists site-56984822-04. 3923366: At first, the application arrived in a sealed envelope that someone left by the main door. 5252191: Older visitors wanted a bench beside the water so they could rest during the walk. 2808890: At first, the application arrived in a sealed envelope that someone left by the main door. 746723 149131 3937263 1016266 7978373 2485690 1536308 3993321 2356483 9193932 3136968 1301410 5837015 5179343"
          },
          {
            "ref": "f",
            "text": "The register lists site-56984822-05. 5379454: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 8576459: After lunch, visitors could examine the notes next to the window near the staircase. 2371850: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 5896740 6825265 4533899 1590897 852842 5061257 1109568 9439373 7728397 6719695 1156338 4955884 1413866 5572442 8784706 8480682 7235493"
          },
          {
            "ref": "g",
            "text": "The register lists site-56984822-06. 5805719: The night staff disagreed with the decision and asked the director to leave the gate open. 2784201: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3407764: People agreed to keep detailed records and come back before the end of the month. 7865085 9107293 9766618 6411550 2330783 6461908 446368 7924320 5070253 5122240 7346936 4902635 7566996 1704109 2400104 4077104"
          },
          {
            "ref": "h",
            "text": "The register lists site-56984822-07. 3010424: After lunch, visitors could examine the notes next to the window near the staircase. 8945763: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 5461484: A month earlier, these changes would have seemed impossible to everyone in the room. 7813003: Older visitors wanted a bench beside the water so they could rest during the walk. 8770936 3610835"
          },
          {
            "ref": "i",
            "text": "The register lists site-56984822-08. 2305133: The night staff disagreed with the decision and asked the director to leave the gate open. 4404705: Several neighbours hoped to share the equipment, although the old timetable made that hard. 1912990: The manager cancelled the appointment and put the newspapers back on their original shelf. 4723442 7256605 4386626 6228250 4424233 1380654 1067224 6687134 154579 7677568 8596842 4915246 7201747 1411026 5977478 141832 8152784"
          },
          {
            "ref": "j",
            "text": "The register lists site-56984822-09. 4416237: The group met without a formal chair, since nobody had offered to lead the discussion. 370245: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3289274: The night staff disagreed with the decision and asked the director to leave the gate open. 3519805 5537555 4602211 1129861 1875803 202970 8779732 5726125 9928100 5659849 758985 6771632 7769705 9151003 9655626 1806903"
          },
          {
            "ref": "k",
            "text": "The register lists site-56984822-10. 7493719: After lunch, visitors could examine the notes next to the window near the staircase. 7931055: The new assistant was patient with callers and always let them explain what had happened. 731594: At first, the application arrived in a sealed envelope that someone left by the main door. 3722226 761055 2577386 8491873 6296386 5165966 121344 7233076 4421533 3596079 737788 8726107 2561122 9644082 7324141 4378089"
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
        "prompt": "What site-56984822 detail appears at number 1?",
        "justification": "Fixture",
        "family": "SHORT_ANSWER",
        "answer": [
          "site-56984822-00"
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
              "text": "site-56984822-00",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-2",
        "prompt": "What site-56984822 detail appears at number 2?",
        "justification": "Fixture",
        "family": "SHORT_ANSWER",
        "answer": [
          "site-56984822-01"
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
              "text": "site-56984822-01",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-3",
        "prompt": "What site-56984822 detail appears at number 3?",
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
              "text": "site-56984822-02",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-4",
        "prompt": "What site-56984822 detail appears at number 4?",
        "justification": "Fixture",
        "family": "REFERENCE_IDENTIFICATION",
        "candidate_id": "s-83fec51e905c968f4da63643f0b106",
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
        "prompt": "What site-56984822 detail appears at number 5?",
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
              "text": "site-56984822-04",
              "sentence_id": null,
              "context": null
            },
            {
              "paragraph": "g",
              "text": "The register lists site-56984822-06",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-6",
        "prompt": "What site-56984822 detail appears at number 6?",
        "justification": "Fixture",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "group": "g-a",
        "answer": "b",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "f",
              "text": "site-56984822-05",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-7",
        "prompt": "What site-56984822 detail appears at number 7?",
        "justification": "Fixture",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "group": "g-a",
        "answer": "c",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "g",
              "text": "site-56984822-06",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-8",
        "prompt": "What site-56984822 detail appears at number 8?",
        "justification": "Fixture",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "group": "g-a",
        "answer": "d",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "h",
              "text": "site-56984822-07",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-9",
        "prompt": "What site-56984822 detail appears at number 9?",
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
              "text": "site-56984822-08",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-10",
        "prompt": "What site-56984822 detail appears at number 10?",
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
              "text": "site-56984822-09",
              "sentence_id": null,
              "context": null
            },
            {
              "paragraph": "a",
              "text": "The register lists site-56984822-00, site-56984822-01, site-56984822-alternate",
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
        "prompt": "What site-56984822 detail appears at number 5?",
        "options": [
          {
            "id": "option-05867b3e6a2dfc0347af9c6864813508",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
            "text": "Detail 5 choice a with different wording"
          },
          {
            "id": "option-57f78101cbf775f351bf46fcbdd370dc",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-b9d8dc2188f11e28092e805137929db9",
            "text": "Detail 5 choice d"
          }
        ],
        "keyed_option": {
          "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
          "text": "Detail 5 choice a with different wording"
        },
        "keyed_answer": "option-0d6d8bdff1e0508580047efa1d9db2c4",
        "approved_answer": "Detail 5 choice a",
        "evidence_identifiers": [
          "e1",
          "g1"
        ],
        "authored_evidence": [
          {
            "id": "span-1fa35e22117bce7c2632916b611d7424",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-f9187bb90359bb45dd9e64d21b43cc40",
            "paragraph_ref": "e",
            "sentence_ids": [
              "e1"
            ],
            "start": 19,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "site-56984822-04"
          },
          {
            "id": "span-c572c23d0a92d5243e23009ebd667bd1",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-f5f2116980beeaca6a3a65ac092ed3fb",
            "paragraph_ref": "g",
            "sentence_ids": [
              "g1"
            ],
            "start": 0,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "The register lists site-56984822-06"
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
        "prompt": "What site-56984822 detail appears at number 5?",
        "options": [
          {
            "id": "option-05867b3e6a2dfc0347af9c6864813508",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
            "text": "Detail 5 choice a with different wording"
          },
          {
            "id": "option-57f78101cbf775f351bf46fcbdd370dc",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-b9d8dc2188f11e28092e805137929db9",
            "text": "Detail 5 choice d"
          }
        ],
        "keyed_option": {
          "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
          "text": "Detail 5 choice a with different wording"
        },
        "keyed_answer": "option-0d6d8bdff1e0508580047efa1d9db2c4",
        "approved_answer": "Detail 5 choice a",
        "evidence_identifiers": [
          "e1",
          "g1"
        ],
        "authored_evidence": [
          {
            "id": "span-1fa35e22117bce7c2632916b611d7424",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-f9187bb90359bb45dd9e64d21b43cc40",
            "paragraph_ref": "e",
            "sentence_ids": [
              "e1"
            ],
            "start": 19,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "site-56984822-04"
          },
          {
            "id": "span-c572c23d0a92d5243e23009ebd667bd1",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-f5f2116980beeaca6a3a65ac092ed3fb",
            "paragraph_ref": "g",
            "sentence_ids": [
              "g1"
            ],
            "start": 0,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "The register lists site-56984822-06"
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
        "j1",
        "j2",
        "j3",
        "j4",
        "j5",
        "k1",
        "k2",
        "k3",
        "k4",
        "k5"
      ],
      "passage_context": {
        "passage": "passage-a",
        "question_prompt": "What site-56984822 detail appears at number 5?",
        "paragraphs": [
          {
            "ref": "e",
            "text": "The register lists site-56984822-04. 3923366: At first, the application arrived in a sealed envelope that someone left by the main door. 5252191: Older visitors wanted a bench beside the water so they could rest during the walk. 2808890: At first, the application arrived in a sealed envelope that someone left by the main door. 746723 149131 3937263 1016266 7978373 2485690 1536308 3993321 2356483 9193932 3136968 1301410 5837015 5179343"
          },
          {
            "ref": "g",
            "text": "The register lists site-56984822-06. 5805719: The night staff disagreed with the decision and asked the director to leave the gate open. 2784201: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3407764: People agreed to keep detailed records and come back before the end of the month. 7865085 9107293 9766618 6411550 2330783 6461908 446368 7924320 5070253 5122240 7346936 4902635 7566996 1704109 2400104 4077104"
          }
        ],
        "sentence_ids": [
          "e1",
          "e2",
          "e3",
          "e4",
          "e5",
          "g1",
          "g2",
          "g3",
          "g4",
          "g5"
        ],
        "full_passage_in_packet": true
      },
      "recoverability": "refine_question",
      "question_id": "unit-73fbffa112dd963e3b026e4e5bc0a6eb",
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
              "text": "site-56984822-04",
              "sentence_id": null,
              "context": null
            },
            {
              "paragraph": "g",
              "text": "The register lists site-56984822-06",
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
        "prompt": "What site-56984822 detail appears at number 5?",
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
              "text": "site-56984822-04",
              "sentence_id": null,
              "context": null
            },
            {
              "paragraph": "g",
              "text": "The register lists site-56984822-06",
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
  "frozen_passage_fingerprint": "73ad2a97637d730fece9948b6a87033205c153de08d437c293d2de087ce915c4"
}
```

### 2026-12-31 04:29:29 +0330 · refine · operation-started

[Event 64](events/000064-20261231-042929+0330-refine-operation-started.json)

```
{
  "module_id": "e05bb915-1948-484f-a3d8-25876809de50",
  "operation": "refine",
  "request": {
    "_candidate_id": "e05bb915-1948-484f-a3d8-25876809de50",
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
          "prompt": "What site-56984822 detail appears at number 5?",
          "options": [
            {
              "id": "option-05867b3e6a2dfc0347af9c6864813508",
              "text": "Detail 5 choice b"
            },
            {
              "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
              "text": "Detail 5 choice a with different wording"
            },
            {
              "id": "option-57f78101cbf775f351bf46fcbdd370dc",
              "text": "Detail 5 choice c"
            },
            {
              "id": "option-b9d8dc2188f11e28092e805137929db9",
              "text": "Detail 5 choice d"
            }
          ],
          "keyed_option": {
            "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
            "text": "Detail 5 choice a with different wording"
          },
          "keyed_answer": "option-0d6d8bdff1e0508580047efa1d9db2c4",
          "approved_answer": "Detail 5 choice a",
          "evidence_identifiers": [
            "e1",
            "g1"
          ],
          "authored_evidence": [
            {
              "id": "span-1fa35e22117bce7c2632916b611d7424",
              "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
              "paragraph_id": "para-f9187bb90359bb45dd9e64d21b43cc40",
              "paragraph_ref": "e",
              "sentence_ids": [
                "e1"
              ],
              "start": 19,
              "end": 35,
              "offset_unit": "paragraph_character",
              "text": "site-56984822-04"
            },
            {
              "id": "span-c572c23d0a92d5243e23009ebd667bd1",
              "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
              "paragraph_id": "para-f5f2116980beeaca6a3a65ac092ed3fb",
              "paragraph_ref": "g",
              "sentence_ids": [
                "g1"
              ],
              "start": 0,
              "end": 35,
              "offset_unit": "paragraph_character",
              "text": "The register lists site-56984822-06"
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
          "prompt": "What site-56984822 detail appears at number 5?",
          "options": [
            {
              "id": "option-05867b3e6a2dfc0347af9c6864813508",
              "text": "Detail 5 choice b"
            },
            {
              "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
              "text": "Detail 5 choice a with different wording"
            },
            {
              "id": "option-57f78101cbf775f351bf46fcbdd370dc",
              "text": "Detail 5 choice c"
            },
            {
              "id": "option-b9d8dc2188f11e28092e805137929db9",
              "text": "Detail 5 choice d"
            }
          ],
          "keyed_option": {
            "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
            "text": "Detail 5 choice a with different wording"
          },
          "keyed_answer": "option-0d6d8bdff1e0508580047efa1d9db2c4",
          "approved_answer": "Detail 5 choice a",
          "evidence_identifiers": [
            "e1",
            "g1"
          ],
          "authored_evidence": [
            {
              "id": "span-1fa35e22117bce7c2632916b611d7424",
              "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
              "paragraph_id": "para-f9187bb90359bb45dd9e64d21b43cc40",
              "paragraph_ref": "e",
              "sentence_ids": [
                "e1"
              ],
              "start": 19,
              "end": 35,
              "offset_unit": "paragraph_character",
              "text": "site-56984822-04"
            },
            {
              "id": "span-c572c23d0a92d5243e23009ebd667bd1",
              "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
              "paragraph_id": "para-f5f2116980beeaca6a3a65ac092ed3fb",
              "paragraph_ref": "g",
              "sentence_ids": [
                "g1"
              ],
              "start": 0,
              "end": 35,
              "offset_unit": "paragraph_character",
              "text": "The register lists site-56984822-06"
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
          "j1",
          "j2",
          "j3",
          "j4",
          "j5",
          "k1",
          "k2",
          "k3",
          "k4",
          "k5"
        ],
        "passage_context": {
          "passage": "passage-a",
          "question_prompt": "What site-56984822 detail appears at number 5?",
          "paragraphs": [
            {
              "ref": "e",
              "text": "The register lists site-56984822-04. 3923366: At first, the application arrived in a sealed envelope that someone left by the main door. 5252191: Older visitors wanted a bench beside the water so they could rest during the walk. 2808890: At first, the application arrived in a sealed envelope that someone left by the main door. 746723 149131 3937263 1016266 7978373 2485690 1536308 3993321 2356483 9193932 3136968 1301410 5837015 5179343"
            },
            {
              "ref": "g",
              "text": "The register lists site-56984822-06. 5805719: The night staff disagreed with the decision and asked the director to leave the gate open. 2784201: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3407764: People agreed to keep detailed records and come back before the end of the month. 7865085 9107293 9766618 6411550 2330783 6461908 446368 7924320 5070253 5122240 7346936 4902635 7566996 1704109 2400104 4077104"
            }
          ],
          "sentence_ids": [
            "e1",
            "e2",
            "e3",
            "e4",
            "e5",
            "g1",
            "g2",
            "g3",
            "g4",
            "g5"
          ],
          "full_passage_in_packet": true
        },
        "recoverability": "refine_question",
        "question_id": "unit-73fbffa112dd963e3b026e4e5bc0a6eb",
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
                "text": "site-56984822-04",
                "sentence_id": null,
                "context": null
              },
              {
                "paragraph": "g",
                "text": "The register lists site-56984822-06",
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
          "prompt": "What site-56984822 detail appears at number 5?",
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
                "text": "site-56984822-04",
                "sentence_id": null,
                "context": null
              },
              {
                "paragraph": "g",
                "text": "The register lists site-56984822-06",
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
          "title": "site-56984822",
          "paragraphs": [
            {
              "ref": "a",
              "text": "The register lists site-56984822-00, site-56984822-01, site-56984822-alternate. 5418709: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 7969275: People agreed to keep detailed records and come back before the end of the month. 5629225: Before the holidays, the committee asked residents to write one observation on a postcard. 1486194 4455491 8297626 8013215 5103002 1473106 3630318 4786314 4845261 7600024 4581726 4430520 8874489 2854528 7243155"
            },
            {
              "ref": "b",
              "text": "The register lists site-56984822-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 8558900: A month earlier, these changes would have seemed impossible to everyone in the room. 8364670: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9571227: After lunch, visitors could examine the notes next to the window near the staircase. 7813968 7887265 6685705 5882540"
            },
            {
              "ref": "c",
              "text": "The register lists site-56984822-02. 4742866: When the rain stopped, the younger volunteers carried every box back inside. 8837938: Before the holidays, the committee asked residents to write one observation on a postcard. 8242111: The manager cancelled the appointment and put the newspapers back on their original shelf. 7869067: During the second visit, each child received a card with a picture of the garden. 7072591 2634786 8878490 9506364 9184885"
            },
            {
              "ref": "d",
              "text": "The register lists site-56984822-03. 3380002: Once the shelves were empty, people brought the books down to the tram stop together. 8969515: The night staff disagreed with the decision and asked the director to leave the gate open. 4678201: The group met without a formal chair, since nobody had offered to lead the discussion. 8688997 4395764 9650753 425898 1982830 9911393 9765857 6494315 6855193 4554396 2298965 6833738 1872130 3473604 4195372"
            },
            {
              "ref": "e",
              "text": "The register lists site-56984822-04. 3923366: At first, the application arrived in a sealed envelope that someone left by the main door. 5252191: Older visitors wanted a bench beside the water so they could rest during the walk. 2808890: At first, the application arrived in a sealed envelope that someone left by the main door. 746723 149131 3937263 1016266 7978373 2485690 1536308 3993321 2356483 9193932 3136968 1301410 5837015 5179343"
            },
            {
              "ref": "f",
              "text": "The register lists site-56984822-05. 5379454: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 8576459: After lunch, visitors could examine the notes next to the window near the staircase. 2371850: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 5896740 6825265 4533899 1590897 852842 5061257 1109568 9439373 7728397 6719695 1156338 4955884 1413866 5572442 8784706 8480682 7235493"
            },
            {
              "ref": "g",
              "text": "The register lists site-56984822-06. 5805719: The night staff disagreed with the decision and asked the director to leave the gate open. 2784201: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3407764: People agreed to keep detailed records and come back before the end of the month. 7865085 9107293 9766618 6411550 2330783 6461908 446368 7924320 5070253 5122240 7346936 4902635 7566996 1704109 2400104 4077104"
            },
            {
              "ref": "h",
              "text": "The register lists site-56984822-07. 3010424: After lunch, visitors could examine the notes next to the window near the staircase. 8945763: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 5461484: A month earlier, these changes would have seemed impossible to everyone in the room. 7813003: Older visitors wanted a bench beside the water so they could rest during the walk. 8770936 3610835"
            },
            {
              "ref": "i",
              "text": "The register lists site-56984822-08. 2305133: The night staff disagreed with the decision and asked the director to leave the gate open. 4404705: Several neighbours hoped to share the equipment, although the old timetable made that hard. 1912990: The manager cancelled the appointment and put the newspapers back on their original shelf. 4723442 7256605 4386626 6228250 4424233 1380654 1067224 6687134 154579 7677568 8596842 4915246 7201747 1411026 5977478 141832 8152784"
            },
            {
              "ref": "j",
              "text": "The register lists site-56984822-09. 4416237: The group met without a formal chair, since nobody had offered to lead the discussion. 370245: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3289274: The night staff disagreed with the decision and asked the director to leave the gate open. 3519805 5537555 4602211 1129861 1875803 202970 8779732 5726125 9928100 5659849 758985 6771632 7769705 9151003 9655626 1806903"
            },
            {
              "ref": "k",
              "text": "The register lists site-56984822-10. 7493719: After lunch, visitors could examine the notes next to the window near the staircase. 7931055: The new assistant was patient with callers and always let them explain what had happened. 731594: At first, the application arrived in a sealed envelope that someone left by the main door. 3722226 761055 2577386 8491873 6296386 5165966 121344 7233076 4421533 3596079 737788 8726107 2561122 9644082 7324141 4378089"
            }
          ],
          "groups": []
        }
      ],
      "questions": [
        {
          "slot": "q-a-5",
          "prompt": "What site-56984822 detail appears at number 5?",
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
                "text": "site-56984822-04",
                "sentence_id": null,
                "context": null
              },
              {
                "paragraph": "g",
                "text": "The register lists site-56984822-06",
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
        "text": "[a1] The register lists site-56984822-00, site-56984822-01, site-56984822-alternate. [a2] 5418709: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. [a3] 7969275: People agreed to keep detailed records and come back before the end of the month. [a4] 5629225: Before the holidays, the committee asked residents to write one observation on a postcard. [a5] 1486194 4455491 8297626 8013215 5103002 1473106 3630318 4786314 4845261 7600024 4581726 4430520 8874489 2854528 7243155"
      },
      {
        "ref": "b",
        "text": "[b1] The register lists site-56984822-03. [b2] It is open. [b3] The cabinet and the ledger are locked, and the noticeboard is covered. [b4] 8558900: A month earlier, these changes would have seemed impossible to everyone in the room. [b5] 8364670: Several neighbours hoped to share the equipment, although the old timetable made that hard. [b6] 9571227: After lunch, visitors could examine the notes next to the window near the staircase. [b7] 7813968 7887265 6685705 5882540"
      },
      {
        "ref": "c",
        "text": "[c1] The register lists site-56984822-02. [c2] 4742866: When the rain stopped, the younger volunteers carried every box back inside. [c3] 8837938: Before the holidays, the committee asked residents to write one observation on a postcard. [c4] 8242111: The manager cancelled the appointment and put the newspapers back on their original shelf. [c5] 7869067: During the second visit, each child received a card with a picture of the garden. [c6] 7072591 2634786 8878490 9506364 9184885"
      },
      {
        "ref": "d",
        "text": "[d1] The register lists site-56984822-03. [d2] 3380002: Once the shelves were empty, people brought the books down to the tram stop together. [d3] 8969515: The night staff disagreed with the decision and asked the director to leave the gate open. [d4] 4678201: The group met without a formal chair, since nobody had offered to lead the discussion. [d5] 8688997 4395764 9650753 425898 1982830 9911393 9765857 6494315 6855193 4554396 2298965 6833738 1872130 3473604 4195372"
      },
      {
        "ref": "e",
        "text": "[e1] The register lists site-56984822-04. [e2] 3923366: At first, the application arrived in a sealed envelope that someone left by the main door. [e3] 5252191: Older visitors wanted a bench beside the water so they could rest during the walk. [e4] 2808890: At first, the application arrived in a sealed envelope that someone left by the main door. [e5] 746723 149131 3937263 1016266 7978373 2485690 1536308 3993321 2356483 9193932 3136968 1301410 5837015 5179343"
      },
      {
        "ref": "f",
        "text": "[f1] The register lists site-56984822-05. [f2] 5379454: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. [f3] 8576459: After lunch, visitors could examine the notes next to the window near the staircase. [f4] 2371850: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. [f5] 5896740 6825265 4533899 1590897 852842 5061257 1109568 9439373 7728397 6719695 1156338 4955884 1413866 5572442 8784706 8480682 7235493"
      },
      {
        "ref": "g",
        "text": "[g1] The register lists site-56984822-06. [g2] 5805719: The night staff disagreed with the decision and asked the director to leave the gate open. [g3] 2784201: Several neighbours hoped to share the equipment, although the old timetable made that hard. [g4] 3407764: People agreed to keep detailed records and come back before the end of the month. [g5] 7865085 9107293 9766618 6411550 2330783 6461908 446368 7924320 5070253 5122240 7346936 4902635 7566996 1704109 2400104 4077104"
      },
      {
        "ref": "h",
        "text": "[h1] The register lists site-56984822-07. [h2] 3010424: After lunch, visitors could examine the notes next to the window near the staircase. [h3] 8945763: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. [h4] 5461484: A month earlier, these changes would have seemed impossible to everyone in the room. [h5] 7813003: Older visitors wanted a bench beside the water so they could rest during the walk. [h6] 8770936 3610835"
      },
      {
        "ref": "i",
        "text": "[i1] The register lists site-56984822-08. [i2] 2305133: The night staff disagreed with the decision and asked the director to leave the gate open. [i3] 4404705: Several neighbours hoped to share the equipment, although the old timetable made that hard. [i4] 1912990: The manager cancelled the appointment and put the newspapers back on their original shelf. [i5] 4723442 7256605 4386626 6228250 4424233 1380654 1067224 6687134 154579 7677568 8596842 4915246 7201747 1411026 5977478 141832 8152784"
      },
      {
        "ref": "j",
        "text": "[j1] The register lists site-56984822-09. [j2] 4416237: The group met without a formal chair, since nobody had offered to lead the discussion. [j3] 370245: Several neighbours hoped to share the equipment, although the old timetable made that hard. [j4] 3289274: The night staff disagreed with the decision and asked the director to leave the gate open. [j5] 3519805 5537555 4602211 1129861 1875803 202970 8779732 5726125 9928100 5659849 758985 6771632 7769705 9151003 9655626 1806903"
      },
      {
        "ref": "k",
        "text": "[k1] The register lists site-56984822-10. [k2] 7493719: After lunch, visitors could examine the notes next to the window near the staircase. [k3] 7931055: The new assistant was patient with callers and always let them explain what had happened. [k4] 731594: At first, the application arrived in a sealed envelope that someone left by the main door. [k5] 3722226 761055 2577386 8491873 6296386 5165966 121344 7233076 4421533 3596079 737788 8726107 2561122 9644082 7324141 4378089"
      }
    ],
    "passage_version": "2685210c123f633fbed89d8d059e34d9c1410efc355b63772c3eb1945f202fa1",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 79,
        "text": "The register lists site-56984822-00, site-56984822-01, site-56984822-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 80,
        "end": 178,
        "text": "5418709: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 179,
        "end": 269,
        "text": "7969275: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 270,
        "end": 369,
        "text": "5629225: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 370,
        "end": 489,
        "text": "1486194 4455491 8297626 8013215 5103002 1473106 3630318 4786314 4845261 7600024 4581726 4430520 8874489 2854528 7243155"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-03."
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
        "end": 213,
        "text": "8558900: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 214,
        "end": 314,
        "text": "8364670: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 315,
        "end": 408,
        "text": "9571227: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 409,
        "end": 440,
        "text": "7813968 7887265 6685705 5882540"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 37,
        "end": 122,
        "text": "4742866: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 123,
        "end": 222,
        "text": "8837938: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 223,
        "end": 322,
        "text": "8242111: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 323,
        "end": 413,
        "text": "7869067: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 414,
        "end": 453,
        "text": "7072591 2634786 8878490 9506364 9184885"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 37,
        "end": 131,
        "text": "3380002: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 132,
        "end": 231,
        "text": "8969515: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 232,
        "end": 327,
        "text": "4678201: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 328,
        "end": 446,
        "text": "8688997 4395764 9650753 425898 1982830 9911393 9765857 6494315 6855193 4554396 2298965 6833738 1872130 3473604 4195372"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 37,
        "end": 136,
        "text": "3923366: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 137,
        "end": 228,
        "text": "5252191: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 229,
        "end": 328,
        "text": "2808890: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 329,
        "end": 438,
        "text": "746723 149131 3937263 1016266 7978373 2485690 1536308 3993321 2356483 9193932 3136968 1301410 5837015 5179343"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 37,
        "end": 135,
        "text": "5379454: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 136,
        "end": 229,
        "text": "8576459: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 230,
        "end": 328,
        "text": "2371850: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 329,
        "end": 463,
        "text": "5896740 6825265 4533899 1590897 852842 5061257 1109568 9439373 7728397 6719695 1156338 4955884 1413866 5572442 8784706 8480682 7235493"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 37,
        "end": 136,
        "text": "5805719: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 137,
        "end": 237,
        "text": "2784201: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 238,
        "end": 328,
        "text": "3407764: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 329,
        "end": 455,
        "text": "7865085 9107293 9766618 6411550 2330783 6461908 446368 7924320 5070253 5122240 7346936 4902635 7566996 1704109 2400104 4077104"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 37,
        "end": 130,
        "text": "3010424: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 131,
        "end": 229,
        "text": "8945763: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 230,
        "end": 323,
        "text": "5461484: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 324,
        "end": 415,
        "text": "7813003: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "start": 416,
        "end": 431,
        "text": "8770936 3610835"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 37,
        "end": 136,
        "text": "2305133: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 137,
        "end": 237,
        "text": "4404705: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 238,
        "end": 337,
        "text": "1912990: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 338,
        "end": 471,
        "text": "4723442 7256605 4386626 6228250 4424233 1380654 1067224 6687134 154579 7677568 8596842 4915246 7201747 1411026 5977478 141832 8152784"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "start": 37,
        "end": 132,
        "text": "4416237: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "start": 133,
        "end": 232,
        "text": "370245: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "start": 233,
        "end": 332,
        "text": "3289274: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "start": 333,
        "end": 458,
        "text": "3519805 5537555 4602211 1129861 1875803 202970 8779732 5726125 9928100 5659849 758985 6771632 7769705 9151003 9655626 1806903"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "start": 37,
        "end": 130,
        "text": "7493719: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "start": 131,
        "end": 229,
        "text": "7931055: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "start": 230,
        "end": 328,
        "text": "731594: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "start": 329,
        "end": 453,
        "text": "3722226 761055 2577386 8491873 6296386 5165966 121344 7233076 4421533 3596079 737788 8726107 2561122 9644082 7324141 4378089"
      }
    ]
  }
}
```

### 2026-12-31 04:29:29 +0330 · refine · decoded-response

[Event 65](events/000065-20261231-042929+0330-refine-decoded-response.json)

```
{
  "questions": {
    "q-a-5": {
      "slot": "q-a-5",
      "prompt": "What site-56984822 detail appears at number 5?",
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
            "text": "site-56984822-04",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "g",
            "text": "The register lists site-56984822-06",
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

### 2026-12-31 04:29:29 +0330 · refine · validated-response

[Event 66](events/000066-20261231-042929+0330-refine-validated-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "site-56984822",
      "paragraphs": [
        {
          "ref": "a",
          "text": "The register lists site-56984822-00, site-56984822-01, site-56984822-alternate. 5418709: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 7969275: People agreed to keep detailed records and come back before the end of the month. 5629225: Before the holidays, the committee asked residents to write one observation on a postcard. 1486194 4455491 8297626 8013215 5103002 1473106 3630318 4786314 4845261 7600024 4581726 4430520 8874489 2854528 7243155"
        },
        {
          "ref": "b",
          "text": "The register lists site-56984822-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 8558900: A month earlier, these changes would have seemed impossible to everyone in the room. 8364670: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9571227: After lunch, visitors could examine the notes next to the window near the staircase. 7813968 7887265 6685705 5882540"
        },
        {
          "ref": "c",
          "text": "The register lists site-56984822-02. 4742866: When the rain stopped, the younger volunteers carried every box back inside. 8837938: Before the holidays, the committee asked residents to write one observation on a postcard. 8242111: The manager cancelled the appointment and put the newspapers back on their original shelf. 7869067: During the second visit, each child received a card with a picture of the garden. 7072591 2634786 8878490 9506364 9184885"
        },
        {
          "ref": "d",
          "text": "The register lists site-56984822-03. 3380002: Once the shelves were empty, people brought the books down to the tram stop together. 8969515: The night staff disagreed with the decision and asked the director to leave the gate open. 4678201: The group met without a formal chair, since nobody had offered to lead the discussion. 8688997 4395764 9650753 425898 1982830 9911393 9765857 6494315 6855193 4554396 2298965 6833738 1872130 3473604 4195372"
        },
        {
          "ref": "e",
          "text": "The register lists site-56984822-04. 3923366: At first, the application arrived in a sealed envelope that someone left by the main door. 5252191: Older visitors wanted a bench beside the water so they could rest during the walk. 2808890: At first, the application arrived in a sealed envelope that someone left by the main door. 746723 149131 3937263 1016266 7978373 2485690 1536308 3993321 2356483 9193932 3136968 1301410 5837015 5179343"
        },
        {
          "ref": "f",
          "text": "The register lists site-56984822-05. 5379454: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 8576459: After lunch, visitors could examine the notes next to the window near the staircase. 2371850: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 5896740 6825265 4533899 1590897 852842 5061257 1109568 9439373 7728397 6719695 1156338 4955884 1413866 5572442 8784706 8480682 7235493"
        },
        {
          "ref": "g",
          "text": "The register lists site-56984822-06. 5805719: The night staff disagreed with the decision and asked the director to leave the gate open. 2784201: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3407764: People agreed to keep detailed records and come back before the end of the month. 7865085 9107293 9766618 6411550 2330783 6461908 446368 7924320 5070253 5122240 7346936 4902635 7566996 1704109 2400104 4077104"
        },
        {
          "ref": "h",
          "text": "The register lists site-56984822-07. 3010424: After lunch, visitors could examine the notes next to the window near the staircase. 8945763: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 5461484: A month earlier, these changes would have seemed impossible to everyone in the room. 7813003: Older visitors wanted a bench beside the water so they could rest during the walk. 8770936 3610835"
        },
        {
          "ref": "i",
          "text": "The register lists site-56984822-08. 2305133: The night staff disagreed with the decision and asked the director to leave the gate open. 4404705: Several neighbours hoped to share the equipment, although the old timetable made that hard. 1912990: The manager cancelled the appointment and put the newspapers back on their original shelf. 4723442 7256605 4386626 6228250 4424233 1380654 1067224 6687134 154579 7677568 8596842 4915246 7201747 1411026 5977478 141832 8152784"
        },
        {
          "ref": "j",
          "text": "The register lists site-56984822-09. 4416237: The group met without a formal chair, since nobody had offered to lead the discussion. 370245: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3289274: The night staff disagreed with the decision and asked the director to leave the gate open. 3519805 5537555 4602211 1129861 1875803 202970 8779732 5726125 9928100 5659849 758985 6771632 7769705 9151003 9655626 1806903"
        },
        {
          "ref": "k",
          "text": "The register lists site-56984822-10. 7493719: After lunch, visitors could examine the notes next to the window near the staircase. 7931055: The new assistant was patient with callers and always let them explain what had happened. 731594: At first, the application arrived in a sealed envelope that someone left by the main door. 3722226 761055 2577386 8491873 6296386 5165966 121344 7233076 4421533 3596079 737788 8726107 2561122 9644082 7324141 4378089"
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
      "prompt": "What site-56984822 detail appears at number 1?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-56984822-00"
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
            "text": "site-56984822-00",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-2",
      "prompt": "What site-56984822 detail appears at number 2?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-56984822-01"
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
            "text": "site-56984822-01",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-3",
      "prompt": "What site-56984822 detail appears at number 3?",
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
            "text": "site-56984822-02",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-4",
      "prompt": "What site-56984822 detail appears at number 4?",
      "justification": "Fixture",
      "family": "REFERENCE_IDENTIFICATION",
      "candidate_id": "s-83fec51e905c968f4da63643f0b106",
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
      "prompt": "What site-56984822 detail appears at number 5?",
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
            "text": "site-56984822-04",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "g",
            "text": "The register lists site-56984822-06",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-6",
      "prompt": "What site-56984822 detail appears at number 6?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "site-56984822-05",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-7",
      "prompt": "What site-56984822 detail appears at number 7?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-56984822-06",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-8",
      "prompt": "What site-56984822 detail appears at number 8?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-56984822-07",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-9",
      "prompt": "What site-56984822 detail appears at number 9?",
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
            "text": "site-56984822-08",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-10",
      "prompt": "What site-56984822 detail appears at number 10?",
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
            "text": "site-56984822-09",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "a",
            "text": "The register lists site-56984822-00, site-56984822-01, site-56984822-alternate",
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

### 2026-12-31 04:29:29 +0330 · refine · refinement-validated

[Event 70](events/000070-20261231-042929+0330-refine-refinement-validated.json)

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
        "prompt": "What site-56984822 detail appears at number 5?",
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
              "text": "site-56984822-04",
              "sentence_id": null,
              "context": null
            },
            {
              "paragraph": "g",
              "text": "The register lists site-56984822-06",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      "after": {
        "slot": "q-a-5",
        "prompt": "What site-56984822 detail appears at number 5?",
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
              "text": "site-56984822-04",
              "sentence_id": null,
              "context": null
            },
            {
              "paragraph": "g",
              "text": "The register lists site-56984822-06",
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
  "frozen_passage_fingerprint": "1b126bc279e09e7c201e37e0ed2bbc2bf8debe365ecbfe138649374376618990",
  "requires_fresh_review": true
}
```

### 2026-12-31 04:29:30 +0330 · refine · before-refinement

[Event 93](events/000093-20261231-042930+0330-refine-before-refinement.json)

```
{
  "draft": {
    "passages": [
      {
        "slot": "passage-a",
        "title": "site-56984822",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-56984822-00, site-56984822-01, site-56984822-alternate. 5418709: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 7969275: People agreed to keep detailed records and come back before the end of the month. 5629225: Before the holidays, the committee asked residents to write one observation on a postcard. 1486194 4455491 8297626 8013215 5103002 1473106 3630318 4786314 4845261 7600024 4581726 4430520 8874489 2854528 7243155"
          },
          {
            "ref": "b",
            "text": "The register lists site-56984822-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 8558900: A month earlier, these changes would have seemed impossible to everyone in the room. 8364670: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9571227: After lunch, visitors could examine the notes next to the window near the staircase. 7813968 7887265 6685705 5882540"
          },
          {
            "ref": "c",
            "text": "The register lists site-56984822-02. 4742866: When the rain stopped, the younger volunteers carried every box back inside. 8837938: Before the holidays, the committee asked residents to write one observation on a postcard. 8242111: The manager cancelled the appointment and put the newspapers back on their original shelf. 7869067: During the second visit, each child received a card with a picture of the garden. 7072591 2634786 8878490 9506364 9184885"
          },
          {
            "ref": "d",
            "text": "The register lists site-56984822-03. 3380002: Once the shelves were empty, people brought the books down to the tram stop together. 8969515: The night staff disagreed with the decision and asked the director to leave the gate open. 4678201: The group met without a formal chair, since nobody had offered to lead the discussion. 8688997 4395764 9650753 425898 1982830 9911393 9765857 6494315 6855193 4554396 2298965 6833738 1872130 3473604 4195372"
          },
          {
            "ref": "e",
            "text": "The register lists site-56984822-04. 3923366: At first, the application arrived in a sealed envelope that someone left by the main door. 5252191: Older visitors wanted a bench beside the water so they could rest during the walk. 2808890: At first, the application arrived in a sealed envelope that someone left by the main door. 746723 149131 3937263 1016266 7978373 2485690 1536308 3993321 2356483 9193932 3136968 1301410 5837015 5179343"
          },
          {
            "ref": "f",
            "text": "The register lists site-56984822-05. 5379454: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 8576459: After lunch, visitors could examine the notes next to the window near the staircase. 2371850: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 5896740 6825265 4533899 1590897 852842 5061257 1109568 9439373 7728397 6719695 1156338 4955884 1413866 5572442 8784706 8480682 7235493"
          },
          {
            "ref": "g",
            "text": "The register lists site-56984822-06. 5805719: The night staff disagreed with the decision and asked the director to leave the gate open. 2784201: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3407764: People agreed to keep detailed records and come back before the end of the month. 7865085 9107293 9766618 6411550 2330783 6461908 446368 7924320 5070253 5122240 7346936 4902635 7566996 1704109 2400104 4077104"
          },
          {
            "ref": "h",
            "text": "The register lists site-56984822-07. 3010424: After lunch, visitors could examine the notes next to the window near the staircase. 8945763: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 5461484: A month earlier, these changes would have seemed impossible to everyone in the room. 7813003: Older visitors wanted a bench beside the water so they could rest during the walk. 8770936 3610835"
          },
          {
            "ref": "i",
            "text": "The register lists site-56984822-08. 2305133: The night staff disagreed with the decision and asked the director to leave the gate open. 4404705: Several neighbours hoped to share the equipment, although the old timetable made that hard. 1912990: The manager cancelled the appointment and put the newspapers back on their original shelf. 4723442 7256605 4386626 6228250 4424233 1380654 1067224 6687134 154579 7677568 8596842 4915246 7201747 1411026 5977478 141832 8152784"
          },
          {
            "ref": "j",
            "text": "The register lists site-56984822-09. 4416237: The group met without a formal chair, since nobody had offered to lead the discussion. 370245: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3289274: The night staff disagreed with the decision and asked the director to leave the gate open. 3519805 5537555 4602211 1129861 1875803 202970 8779732 5726125 9928100 5659849 758985 6771632 7769705 9151003 9655626 1806903"
          },
          {
            "ref": "k",
            "text": "The register lists site-56984822-10. 7493719: After lunch, visitors could examine the notes next to the window near the staircase. 7931055: The new assistant was patient with callers and always let them explain what had happened. 731594: At first, the application arrived in a sealed envelope that someone left by the main door. 3722226 761055 2577386 8491873 6296386 5165966 121344 7233076 4421533 3596079 737788 8726107 2561122 9644082 7324141 4378089"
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
        "prompt": "What site-56984822 detail appears at number 1?",
        "justification": "Fixture",
        "family": "SHORT_ANSWER",
        "answer": [
          "site-56984822-00"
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
              "text": "site-56984822-00",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-2",
        "prompt": "What site-56984822 detail appears at number 2?",
        "justification": "Fixture",
        "family": "SHORT_ANSWER",
        "answer": [
          "site-56984822-01"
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
              "text": "site-56984822-01",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-3",
        "prompt": "What site-56984822 detail appears at number 3?",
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
              "text": "site-56984822-02",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-4",
        "prompt": "What site-56984822 detail appears at number 4?",
        "justification": "Fixture",
        "family": "REFERENCE_IDENTIFICATION",
        "candidate_id": "s-83fec51e905c968f4da63643f0b106",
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
        "prompt": "What site-56984822 detail appears at number 5?",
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
              "text": "site-56984822-04",
              "sentence_id": null,
              "context": null
            },
            {
              "paragraph": "g",
              "text": "The register lists site-56984822-06",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-6",
        "prompt": "What site-56984822 detail appears at number 6?",
        "justification": "Fixture",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "group": "g-a",
        "answer": "b",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "f",
              "text": "site-56984822-05",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-7",
        "prompt": "What site-56984822 detail appears at number 7?",
        "justification": "Fixture",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "group": "g-a",
        "answer": "c",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "g",
              "text": "site-56984822-06",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-8",
        "prompt": "What site-56984822 detail appears at number 8?",
        "justification": "Fixture",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "group": "g-a",
        "answer": "d",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "h",
              "text": "site-56984822-07",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-9",
        "prompt": "What site-56984822 detail appears at number 9?",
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
              "text": "site-56984822-08",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-10",
        "prompt": "What site-56984822 detail appears at number 10?",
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
              "text": "site-56984822-09",
              "sentence_id": null,
              "context": null
            },
            {
              "paragraph": "a",
              "text": "The register lists site-56984822-00, site-56984822-01, site-56984822-alternate",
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
        "prompt": "What site-56984822 detail appears at number 5?",
        "options": [
          {
            "id": "option-05867b3e6a2dfc0347af9c6864813508",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
            "text": "Detail 5 choice a with different wording again"
          },
          {
            "id": "option-57f78101cbf775f351bf46fcbdd370dc",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-b9d8dc2188f11e28092e805137929db9",
            "text": "Detail 5 choice d"
          }
        ],
        "keyed_option": {
          "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
          "text": "Detail 5 choice a with different wording again"
        },
        "keyed_answer": "option-0d6d8bdff1e0508580047efa1d9db2c4",
        "approved_answer": "Detail 5 choice a",
        "evidence_identifiers": [
          "e1",
          "g1"
        ],
        "authored_evidence": [
          {
            "id": "span-1fa35e22117bce7c2632916b611d7424",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-f9187bb90359bb45dd9e64d21b43cc40",
            "paragraph_ref": "e",
            "sentence_ids": [
              "e1"
            ],
            "start": 19,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "site-56984822-04"
          },
          {
            "id": "span-c572c23d0a92d5243e23009ebd667bd1",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-f5f2116980beeaca6a3a65ac092ed3fb",
            "paragraph_ref": "g",
            "sentence_ids": [
              "g1"
            ],
            "start": 0,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "The register lists site-56984822-06"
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
        "prompt": "What site-56984822 detail appears at number 5?",
        "options": [
          {
            "id": "option-05867b3e6a2dfc0347af9c6864813508",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
            "text": "Detail 5 choice a with different wording again"
          },
          {
            "id": "option-57f78101cbf775f351bf46fcbdd370dc",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-b9d8dc2188f11e28092e805137929db9",
            "text": "Detail 5 choice d"
          }
        ],
        "keyed_option": {
          "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
          "text": "Detail 5 choice a with different wording again"
        },
        "keyed_answer": "option-0d6d8bdff1e0508580047efa1d9db2c4",
        "approved_answer": "Detail 5 choice a",
        "evidence_identifiers": [
          "e1",
          "g1"
        ],
        "authored_evidence": [
          {
            "id": "span-1fa35e22117bce7c2632916b611d7424",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-f9187bb90359bb45dd9e64d21b43cc40",
            "paragraph_ref": "e",
            "sentence_ids": [
              "e1"
            ],
            "start": 19,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "site-56984822-04"
          },
          {
            "id": "span-c572c23d0a92d5243e23009ebd667bd1",
            "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
            "paragraph_id": "para-f5f2116980beeaca6a3a65ac092ed3fb",
            "paragraph_ref": "g",
            "sentence_ids": [
              "g1"
            ],
            "start": 0,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "The register lists site-56984822-06"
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
        "j1",
        "j2",
        "j3",
        "j4",
        "j5",
        "k1",
        "k2",
        "k3",
        "k4",
        "k5"
      ],
      "passage_context": {
        "passage": "passage-a",
        "question_prompt": "What site-56984822 detail appears at number 5?",
        "paragraphs": [
          {
            "ref": "e",
            "text": "The register lists site-56984822-04. 3923366: At first, the application arrived in a sealed envelope that someone left by the main door. 5252191: Older visitors wanted a bench beside the water so they could rest during the walk. 2808890: At first, the application arrived in a sealed envelope that someone left by the main door. 746723 149131 3937263 1016266 7978373 2485690 1536308 3993321 2356483 9193932 3136968 1301410 5837015 5179343"
          },
          {
            "ref": "g",
            "text": "The register lists site-56984822-06. 5805719: The night staff disagreed with the decision and asked the director to leave the gate open. 2784201: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3407764: People agreed to keep detailed records and come back before the end of the month. 7865085 9107293 9766618 6411550 2330783 6461908 446368 7924320 5070253 5122240 7346936 4902635 7566996 1704109 2400104 4077104"
          }
        ],
        "sentence_ids": [
          "e1",
          "e2",
          "e3",
          "e4",
          "e5",
          "g1",
          "g2",
          "g3",
          "g4",
          "g5"
        ],
        "full_passage_in_packet": true
      },
      "recoverability": "refine_question",
      "question_id": "unit-73fbffa112dd963e3b026e4e5bc0a6eb",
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
              "text": "site-56984822-04",
              "sentence_id": null,
              "context": null
            },
            {
              "paragraph": "g",
              "text": "The register lists site-56984822-06",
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
        "prompt": "What site-56984822 detail appears at number 5?",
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
              "text": "site-56984822-04",
              "sentence_id": null,
              "context": null
            },
            {
              "paragraph": "g",
              "text": "The register lists site-56984822-06",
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
        "prompt": "What site-56984822 detail appears at number 5?",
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
              "text": "site-56984822-04",
              "sentence_id": null,
              "context": null
            },
            {
              "paragraph": "g",
              "text": "The register lists site-56984822-06",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      }
    }
  ],
  "frozen_passage_fingerprint": "73ad2a97637d730fece9948b6a87033205c153de08d437c293d2de087ce915c4"
}
```

### 2026-12-31 04:29:30 +0330 · refine · operation-started

[Event 94](events/000094-20261231-042930+0330-refine-operation-started.json)

```
{
  "module_id": "6068c0b4-2603-4bc0-a1de-f131a5ff575b",
  "operation": "refine",
  "request": {
    "_candidate_id": "6068c0b4-2603-4bc0-a1de-f131a5ff575b",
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
          "prompt": "What site-56984822 detail appears at number 5?",
          "options": [
            {
              "id": "option-05867b3e6a2dfc0347af9c6864813508",
              "text": "Detail 5 choice b"
            },
            {
              "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
              "text": "Detail 5 choice a with different wording again"
            },
            {
              "id": "option-57f78101cbf775f351bf46fcbdd370dc",
              "text": "Detail 5 choice c"
            },
            {
              "id": "option-b9d8dc2188f11e28092e805137929db9",
              "text": "Detail 5 choice d"
            }
          ],
          "keyed_option": {
            "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
            "text": "Detail 5 choice a with different wording again"
          },
          "keyed_answer": "option-0d6d8bdff1e0508580047efa1d9db2c4",
          "approved_answer": "Detail 5 choice a",
          "evidence_identifiers": [
            "e1",
            "g1"
          ],
          "authored_evidence": [
            {
              "id": "span-1fa35e22117bce7c2632916b611d7424",
              "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
              "paragraph_id": "para-f9187bb90359bb45dd9e64d21b43cc40",
              "paragraph_ref": "e",
              "sentence_ids": [
                "e1"
              ],
              "start": 19,
              "end": 35,
              "offset_unit": "paragraph_character",
              "text": "site-56984822-04"
            },
            {
              "id": "span-c572c23d0a92d5243e23009ebd667bd1",
              "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
              "paragraph_id": "para-f5f2116980beeaca6a3a65ac092ed3fb",
              "paragraph_ref": "g",
              "sentence_ids": [
                "g1"
              ],
              "start": 0,
              "end": 35,
              "offset_unit": "paragraph_character",
              "text": "The register lists site-56984822-06"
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
          "prompt": "What site-56984822 detail appears at number 5?",
          "options": [
            {
              "id": "option-05867b3e6a2dfc0347af9c6864813508",
              "text": "Detail 5 choice b"
            },
            {
              "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
              "text": "Detail 5 choice a with different wording again"
            },
            {
              "id": "option-57f78101cbf775f351bf46fcbdd370dc",
              "text": "Detail 5 choice c"
            },
            {
              "id": "option-b9d8dc2188f11e28092e805137929db9",
              "text": "Detail 5 choice d"
            }
          ],
          "keyed_option": {
            "id": "option-0d6d8bdff1e0508580047efa1d9db2c4",
            "text": "Detail 5 choice a with different wording again"
          },
          "keyed_answer": "option-0d6d8bdff1e0508580047efa1d9db2c4",
          "approved_answer": "Detail 5 choice a",
          "evidence_identifiers": [
            "e1",
            "g1"
          ],
          "authored_evidence": [
            {
              "id": "span-1fa35e22117bce7c2632916b611d7424",
              "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
              "paragraph_id": "para-f9187bb90359bb45dd9e64d21b43cc40",
              "paragraph_ref": "e",
              "sentence_ids": [
                "e1"
              ],
              "start": 19,
              "end": 35,
              "offset_unit": "paragraph_character",
              "text": "site-56984822-04"
            },
            {
              "id": "span-c572c23d0a92d5243e23009ebd667bd1",
              "passage_id": "passage-fd54a10ba7691e5b967d67e3b826b8d4",
              "paragraph_id": "para-f5f2116980beeaca6a3a65ac092ed3fb",
              "paragraph_ref": "g",
              "sentence_ids": [
                "g1"
              ],
              "start": 0,
              "end": 35,
              "offset_unit": "paragraph_character",
              "text": "The register lists site-56984822-06"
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
          "j1",
          "j2",
          "j3",
          "j4",
          "j5",
          "k1",
          "k2",
          "k3",
          "k4",
          "k5"
        ],
        "passage_context": {
          "passage": "passage-a",
          "question_prompt": "What site-56984822 detail appears at number 5?",
          "paragraphs": [
            {
              "ref": "e",
              "text": "The register lists site-56984822-04. 3923366: At first, the application arrived in a sealed envelope that someone left by the main door. 5252191: Older visitors wanted a bench beside the water so they could rest during the walk. 2808890: At first, the application arrived in a sealed envelope that someone left by the main door. 746723 149131 3937263 1016266 7978373 2485690 1536308 3993321 2356483 9193932 3136968 1301410 5837015 5179343"
            },
            {
              "ref": "g",
              "text": "The register lists site-56984822-06. 5805719: The night staff disagreed with the decision and asked the director to leave the gate open. 2784201: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3407764: People agreed to keep detailed records and come back before the end of the month. 7865085 9107293 9766618 6411550 2330783 6461908 446368 7924320 5070253 5122240 7346936 4902635 7566996 1704109 2400104 4077104"
            }
          ],
          "sentence_ids": [
            "e1",
            "e2",
            "e3",
            "e4",
            "e5",
            "g1",
            "g2",
            "g3",
            "g4",
            "g5"
          ],
          "full_passage_in_packet": true
        },
        "recoverability": "refine_question",
        "question_id": "unit-73fbffa112dd963e3b026e4e5bc0a6eb",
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
                "text": "site-56984822-04",
                "sentence_id": null,
                "context": null
              },
              {
                "paragraph": "g",
                "text": "The register lists site-56984822-06",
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
          "prompt": "What site-56984822 detail appears at number 5?",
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
                "text": "site-56984822-04",
                "sentence_id": null,
                "context": null
              },
              {
                "paragraph": "g",
                "text": "The register lists site-56984822-06",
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
          "prompt": "What site-56984822 detail appears at number 5?",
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
                "text": "site-56984822-04",
                "sentence_id": null,
                "context": null
              },
              {
                "paragraph": "g",
                "text": "The register lists site-56984822-06",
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
          "title": "site-56984822",
          "paragraphs": [
            {
              "ref": "a",
              "text": "The register lists site-56984822-00, site-56984822-01, site-56984822-alternate. 5418709: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 7969275: People agreed to keep detailed records and come back before the end of the month. 5629225: Before the holidays, the committee asked residents to write one observation on a postcard. 1486194 4455491 8297626 8013215 5103002 1473106 3630318 4786314 4845261 7600024 4581726 4430520 8874489 2854528 7243155"
            },
            {
              "ref": "b",
              "text": "The register lists site-56984822-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 8558900: A month earlier, these changes would have seemed impossible to everyone in the room. 8364670: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9571227: After lunch, visitors could examine the notes next to the window near the staircase. 7813968 7887265 6685705 5882540"
            },
            {
              "ref": "c",
              "text": "The register lists site-56984822-02. 4742866: When the rain stopped, the younger volunteers carried every box back inside. 8837938: Before the holidays, the committee asked residents to write one observation on a postcard. 8242111: The manager cancelled the appointment and put the newspapers back on their original shelf. 7869067: During the second visit, each child received a card with a picture of the garden. 7072591 2634786 8878490 9506364 9184885"
            },
            {
              "ref": "d",
              "text": "The register lists site-56984822-03. 3380002: Once the shelves were empty, people brought the books down to the tram stop together. 8969515: The night staff disagreed with the decision and asked the director to leave the gate open. 4678201: The group met without a formal chair, since nobody had offered to lead the discussion. 8688997 4395764 9650753 425898 1982830 9911393 9765857 6494315 6855193 4554396 2298965 6833738 1872130 3473604 4195372"
            },
            {
              "ref": "e",
              "text": "The register lists site-56984822-04. 3923366: At first, the application arrived in a sealed envelope that someone left by the main door. 5252191: Older visitors wanted a bench beside the water so they could rest during the walk. 2808890: At first, the application arrived in a sealed envelope that someone left by the main door. 746723 149131 3937263 1016266 7978373 2485690 1536308 3993321 2356483 9193932 3136968 1301410 5837015 5179343"
            },
            {
              "ref": "f",
              "text": "The register lists site-56984822-05. 5379454: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 8576459: After lunch, visitors could examine the notes next to the window near the staircase. 2371850: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 5896740 6825265 4533899 1590897 852842 5061257 1109568 9439373 7728397 6719695 1156338 4955884 1413866 5572442 8784706 8480682 7235493"
            },
            {
              "ref": "g",
              "text": "The register lists site-56984822-06. 5805719: The night staff disagreed with the decision and asked the director to leave the gate open. 2784201: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3407764: People agreed to keep detailed records and come back before the end of the month. 7865085 9107293 9766618 6411550 2330783 6461908 446368 7924320 5070253 5122240 7346936 4902635 7566996 1704109 2400104 4077104"
            },
            {
              "ref": "h",
              "text": "The register lists site-56984822-07. 3010424: After lunch, visitors could examine the notes next to the window near the staircase. 8945763: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 5461484: A month earlier, these changes would have seemed impossible to everyone in the room. 7813003: Older visitors wanted a bench beside the water so they could rest during the walk. 8770936 3610835"
            },
            {
              "ref": "i",
              "text": "The register lists site-56984822-08. 2305133: The night staff disagreed with the decision and asked the director to leave the gate open. 4404705: Several neighbours hoped to share the equipment, although the old timetable made that hard. 1912990: The manager cancelled the appointment and put the newspapers back on their original shelf. 4723442 7256605 4386626 6228250 4424233 1380654 1067224 6687134 154579 7677568 8596842 4915246 7201747 1411026 5977478 141832 8152784"
            },
            {
              "ref": "j",
              "text": "The register lists site-56984822-09. 4416237: The group met without a formal chair, since nobody had offered to lead the discussion. 370245: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3289274: The night staff disagreed with the decision and asked the director to leave the gate open. 3519805 5537555 4602211 1129861 1875803 202970 8779732 5726125 9928100 5659849 758985 6771632 7769705 9151003 9655626 1806903"
            },
            {
              "ref": "k",
              "text": "The register lists site-56984822-10. 7493719: After lunch, visitors could examine the notes next to the window near the staircase. 7931055: The new assistant was patient with callers and always let them explain what had happened. 731594: At first, the application arrived in a sealed envelope that someone left by the main door. 3722226 761055 2577386 8491873 6296386 5165966 121344 7233076 4421533 3596079 737788 8726107 2561122 9644082 7324141 4378089"
            }
          ],
          "groups": []
        }
      ],
      "questions": [
        {
          "slot": "q-a-5",
          "prompt": "What site-56984822 detail appears at number 5?",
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
                "text": "site-56984822-04",
                "sentence_id": null,
                "context": null
              },
              {
                "paragraph": "g",
                "text": "The register lists site-56984822-06",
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
        "text": "[a1] The register lists site-56984822-00, site-56984822-01, site-56984822-alternate. [a2] 5418709: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. [a3] 7969275: People agreed to keep detailed records and come back before the end of the month. [a4] 5629225: Before the holidays, the committee asked residents to write one observation on a postcard. [a5] 1486194 4455491 8297626 8013215 5103002 1473106 3630318 4786314 4845261 7600024 4581726 4430520 8874489 2854528 7243155"
      },
      {
        "ref": "b",
        "text": "[b1] The register lists site-56984822-03. [b2] It is open. [b3] The cabinet and the ledger are locked, and the noticeboard is covered. [b4] 8558900: A month earlier, these changes would have seemed impossible to everyone in the room. [b5] 8364670: Several neighbours hoped to share the equipment, although the old timetable made that hard. [b6] 9571227: After lunch, visitors could examine the notes next to the window near the staircase. [b7] 7813968 7887265 6685705 5882540"
      },
      {
        "ref": "c",
        "text": "[c1] The register lists site-56984822-02. [c2] 4742866: When the rain stopped, the younger volunteers carried every box back inside. [c3] 8837938: Before the holidays, the committee asked residents to write one observation on a postcard. [c4] 8242111: The manager cancelled the appointment and put the newspapers back on their original shelf. [c5] 7869067: During the second visit, each child received a card with a picture of the garden. [c6] 7072591 2634786 8878490 9506364 9184885"
      },
      {
        "ref": "d",
        "text": "[d1] The register lists site-56984822-03. [d2] 3380002: Once the shelves were empty, people brought the books down to the tram stop together. [d3] 8969515: The night staff disagreed with the decision and asked the director to leave the gate open. [d4] 4678201: The group met without a formal chair, since nobody had offered to lead the discussion. [d5] 8688997 4395764 9650753 425898 1982830 9911393 9765857 6494315 6855193 4554396 2298965 6833738 1872130 3473604 4195372"
      },
      {
        "ref": "e",
        "text": "[e1] The register lists site-56984822-04. [e2] 3923366: At first, the application arrived in a sealed envelope that someone left by the main door. [e3] 5252191: Older visitors wanted a bench beside the water so they could rest during the walk. [e4] 2808890: At first, the application arrived in a sealed envelope that someone left by the main door. [e5] 746723 149131 3937263 1016266 7978373 2485690 1536308 3993321 2356483 9193932 3136968 1301410 5837015 5179343"
      },
      {
        "ref": "f",
        "text": "[f1] The register lists site-56984822-05. [f2] 5379454: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. [f3] 8576459: After lunch, visitors could examine the notes next to the window near the staircase. [f4] 2371850: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. [f5] 5896740 6825265 4533899 1590897 852842 5061257 1109568 9439373 7728397 6719695 1156338 4955884 1413866 5572442 8784706 8480682 7235493"
      },
      {
        "ref": "g",
        "text": "[g1] The register lists site-56984822-06. [g2] 5805719: The night staff disagreed with the decision and asked the director to leave the gate open. [g3] 2784201: Several neighbours hoped to share the equipment, although the old timetable made that hard. [g4] 3407764: People agreed to keep detailed records and come back before the end of the month. [g5] 7865085 9107293 9766618 6411550 2330783 6461908 446368 7924320 5070253 5122240 7346936 4902635 7566996 1704109 2400104 4077104"
      },
      {
        "ref": "h",
        "text": "[h1] The register lists site-56984822-07. [h2] 3010424: After lunch, visitors could examine the notes next to the window near the staircase. [h3] 8945763: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. [h4] 5461484: A month earlier, these changes would have seemed impossible to everyone in the room. [h5] 7813003: Older visitors wanted a bench beside the water so they could rest during the walk. [h6] 8770936 3610835"
      },
      {
        "ref": "i",
        "text": "[i1] The register lists site-56984822-08. [i2] 2305133: The night staff disagreed with the decision and asked the director to leave the gate open. [i3] 4404705: Several neighbours hoped to share the equipment, although the old timetable made that hard. [i4] 1912990: The manager cancelled the appointment and put the newspapers back on their original shelf. [i5] 4723442 7256605 4386626 6228250 4424233 1380654 1067224 6687134 154579 7677568 8596842 4915246 7201747 1411026 5977478 141832 8152784"
      },
      {
        "ref": "j",
        "text": "[j1] The register lists site-56984822-09. [j2] 4416237: The group met without a formal chair, since nobody had offered to lead the discussion. [j3] 370245: Several neighbours hoped to share the equipment, although the old timetable made that hard. [j4] 3289274: The night staff disagreed with the decision and asked the director to leave the gate open. [j5] 3519805 5537555 4602211 1129861 1875803 202970 8779732 5726125 9928100 5659849 758985 6771632 7769705 9151003 9655626 1806903"
      },
      {
        "ref": "k",
        "text": "[k1] The register lists site-56984822-10. [k2] 7493719: After lunch, visitors could examine the notes next to the window near the staircase. [k3] 7931055: The new assistant was patient with callers and always let them explain what had happened. [k4] 731594: At first, the application arrived in a sealed envelope that someone left by the main door. [k5] 3722226 761055 2577386 8491873 6296386 5165966 121344 7233076 4421533 3596079 737788 8726107 2561122 9644082 7324141 4378089"
      }
    ],
    "passage_version": "2685210c123f633fbed89d8d059e34d9c1410efc355b63772c3eb1945f202fa1",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 79,
        "text": "The register lists site-56984822-00, site-56984822-01, site-56984822-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 80,
        "end": 178,
        "text": "5418709: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 179,
        "end": 269,
        "text": "7969275: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 270,
        "end": 369,
        "text": "5629225: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 370,
        "end": 489,
        "text": "1486194 4455491 8297626 8013215 5103002 1473106 3630318 4786314 4845261 7600024 4581726 4430520 8874489 2854528 7243155"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-03."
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
        "end": 213,
        "text": "8558900: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 214,
        "end": 314,
        "text": "8364670: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 315,
        "end": 408,
        "text": "9571227: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 409,
        "end": 440,
        "text": "7813968 7887265 6685705 5882540"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 37,
        "end": 122,
        "text": "4742866: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 123,
        "end": 222,
        "text": "8837938: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 223,
        "end": 322,
        "text": "8242111: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 323,
        "end": 413,
        "text": "7869067: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 414,
        "end": 453,
        "text": "7072591 2634786 8878490 9506364 9184885"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 37,
        "end": 131,
        "text": "3380002: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 132,
        "end": 231,
        "text": "8969515: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 232,
        "end": 327,
        "text": "4678201: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 328,
        "end": 446,
        "text": "8688997 4395764 9650753 425898 1982830 9911393 9765857 6494315 6855193 4554396 2298965 6833738 1872130 3473604 4195372"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 37,
        "end": 136,
        "text": "3923366: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 137,
        "end": 228,
        "text": "5252191: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 229,
        "end": 328,
        "text": "2808890: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 329,
        "end": 438,
        "text": "746723 149131 3937263 1016266 7978373 2485690 1536308 3993321 2356483 9193932 3136968 1301410 5837015 5179343"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 37,
        "end": 135,
        "text": "5379454: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 136,
        "end": 229,
        "text": "8576459: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 230,
        "end": 328,
        "text": "2371850: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 329,
        "end": 463,
        "text": "5896740 6825265 4533899 1590897 852842 5061257 1109568 9439373 7728397 6719695 1156338 4955884 1413866 5572442 8784706 8480682 7235493"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 37,
        "end": 136,
        "text": "5805719: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 137,
        "end": 237,
        "text": "2784201: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 238,
        "end": 328,
        "text": "3407764: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 329,
        "end": 455,
        "text": "7865085 9107293 9766618 6411550 2330783 6461908 446368 7924320 5070253 5122240 7346936 4902635 7566996 1704109 2400104 4077104"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 37,
        "end": 130,
        "text": "3010424: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 131,
        "end": 229,
        "text": "8945763: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 230,
        "end": 323,
        "text": "5461484: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 324,
        "end": 415,
        "text": "7813003: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "start": 416,
        "end": 431,
        "text": "8770936 3610835"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 37,
        "end": 136,
        "text": "2305133: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 137,
        "end": 237,
        "text": "4404705: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 238,
        "end": 337,
        "text": "1912990: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 338,
        "end": 471,
        "text": "4723442 7256605 4386626 6228250 4424233 1380654 1067224 6687134 154579 7677568 8596842 4915246 7201747 1411026 5977478 141832 8152784"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "start": 37,
        "end": 132,
        "text": "4416237: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "start": 133,
        "end": 232,
        "text": "370245: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "start": 233,
        "end": 332,
        "text": "3289274: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "start": 333,
        "end": 458,
        "text": "3519805 5537555 4602211 1129861 1875803 202970 8779732 5726125 9928100 5659849 758985 6771632 7769705 9151003 9655626 1806903"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "start": 0,
        "end": 36,
        "text": "The register lists site-56984822-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "start": 37,
        "end": 130,
        "text": "7493719: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "start": 131,
        "end": 229,
        "text": "7931055: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "start": 230,
        "end": 328,
        "text": "731594: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "start": 329,
        "end": 453,
        "text": "3722226 761055 2577386 8491873 6296386 5165966 121344 7233076 4421533 3596079 737788 8726107 2561122 9644082 7324141 4378089"
      }
    ]
  }
}
```

### 2026-12-31 04:29:30 +0330 · refine · decoded-response

[Event 95](events/000095-20261231-042930+0330-refine-decoded-response.json)

```
{
  "questions": {
    "q-a-5": {
      "slot": "q-a-5",
      "prompt": "What site-56984822 detail appears at number 5?",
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
            "text": "site-56984822-04",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "g",
            "text": "The register lists site-56984822-06",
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

### 2026-12-31 04:29:31 +0330 · refine · validated-response

[Event 96](events/000096-20261231-042931+0330-refine-validated-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "site-56984822",
      "paragraphs": [
        {
          "ref": "a",
          "text": "The register lists site-56984822-00, site-56984822-01, site-56984822-alternate. 5418709: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 7969275: People agreed to keep detailed records and come back before the end of the month. 5629225: Before the holidays, the committee asked residents to write one observation on a postcard. 1486194 4455491 8297626 8013215 5103002 1473106 3630318 4786314 4845261 7600024 4581726 4430520 8874489 2854528 7243155"
        },
        {
          "ref": "b",
          "text": "The register lists site-56984822-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 8558900: A month earlier, these changes would have seemed impossible to everyone in the room. 8364670: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9571227: After lunch, visitors could examine the notes next to the window near the staircase. 7813968 7887265 6685705 5882540"
        },
        {
          "ref": "c",
          "text": "The register lists site-56984822-02. 4742866: When the rain stopped, the younger volunteers carried every box back inside. 8837938: Before the holidays, the committee asked residents to write one observation on a postcard. 8242111: The manager cancelled the appointment and put the newspapers back on their original shelf. 7869067: During the second visit, each child received a card with a picture of the garden. 7072591 2634786 8878490 9506364 9184885"
        },
        {
          "ref": "d",
          "text": "The register lists site-56984822-03. 3380002: Once the shelves were empty, people brought the books down to the tram stop together. 8969515: The night staff disagreed with the decision and asked the director to leave the gate open. 4678201: The group met without a formal chair, since nobody had offered to lead the discussion. 8688997 4395764 9650753 425898 1982830 9911393 9765857 6494315 6855193 4554396 2298965 6833738 1872130 3473604 4195372"
        },
        {
          "ref": "e",
          "text": "The register lists site-56984822-04. 3923366: At first, the application arrived in a sealed envelope that someone left by the main door. 5252191: Older visitors wanted a bench beside the water so they could rest during the walk. 2808890: At first, the application arrived in a sealed envelope that someone left by the main door. 746723 149131 3937263 1016266 7978373 2485690 1536308 3993321 2356483 9193932 3136968 1301410 5837015 5179343"
        },
        {
          "ref": "f",
          "text": "The register lists site-56984822-05. 5379454: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 8576459: After lunch, visitors could examine the notes next to the window near the staircase. 2371850: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 5896740 6825265 4533899 1590897 852842 5061257 1109568 9439373 7728397 6719695 1156338 4955884 1413866 5572442 8784706 8480682 7235493"
        },
        {
          "ref": "g",
          "text": "The register lists site-56984822-06. 5805719: The night staff disagreed with the decision and asked the director to leave the gate open. 2784201: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3407764: People agreed to keep detailed records and come back before the end of the month. 7865085 9107293 9766618 6411550 2330783 6461908 446368 7924320 5070253 5122240 7346936 4902635 7566996 1704109 2400104 4077104"
        },
        {
          "ref": "h",
          "text": "The register lists site-56984822-07. 3010424: After lunch, visitors could examine the notes next to the window near the staircase. 8945763: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 5461484: A month earlier, these changes would have seemed impossible to everyone in the room. 7813003: Older visitors wanted a bench beside the water so they could rest during the walk. 8770936 3610835"
        },
        {
          "ref": "i",
          "text": "The register lists site-56984822-08. 2305133: The night staff disagreed with the decision and asked the director to leave the gate open. 4404705: Several neighbours hoped to share the equipment, although the old timetable made that hard. 1912990: The manager cancelled the appointment and put the newspapers back on their original shelf. 4723442 7256605 4386626 6228250 4424233 1380654 1067224 6687134 154579 7677568 8596842 4915246 7201747 1411026 5977478 141832 8152784"
        },
        {
          "ref": "j",
          "text": "The register lists site-56984822-09. 4416237: The group met without a formal chair, since nobody had offered to lead the discussion. 370245: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3289274: The night staff disagreed with the decision and asked the director to leave the gate open. 3519805 5537555 4602211 1129861 1875803 202970 8779732 5726125 9928100 5659849 758985 6771632 7769705 9151003 9655626 1806903"
        },
        {
          "ref": "k",
          "text": "The register lists site-56984822-10. 7493719: After lunch, visitors could examine the notes next to the window near the staircase. 7931055: The new assistant was patient with callers and always let them explain what had happened. 731594: At first, the application arrived in a sealed envelope that someone left by the main door. 3722226 761055 2577386 8491873 6296386 5165966 121344 7233076 4421533 3596079 737788 8726107 2561122 9644082 7324141 4378089"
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
      "prompt": "What site-56984822 detail appears at number 1?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-56984822-00"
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
            "text": "site-56984822-00",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-2",
      "prompt": "What site-56984822 detail appears at number 2?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-56984822-01"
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
            "text": "site-56984822-01",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-3",
      "prompt": "What site-56984822 detail appears at number 3?",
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
            "text": "site-56984822-02",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-4",
      "prompt": "What site-56984822 detail appears at number 4?",
      "justification": "Fixture",
      "family": "REFERENCE_IDENTIFICATION",
      "candidate_id": "s-83fec51e905c968f4da63643f0b106",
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
      "prompt": "What site-56984822 detail appears at number 5?",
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
            "text": "site-56984822-04",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "g",
            "text": "The register lists site-56984822-06",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-6",
      "prompt": "What site-56984822 detail appears at number 6?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "site-56984822-05",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-7",
      "prompt": "What site-56984822 detail appears at number 7?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-56984822-06",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-8",
      "prompt": "What site-56984822 detail appears at number 8?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-56984822-07",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-9",
      "prompt": "What site-56984822 detail appears at number 9?",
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
            "text": "site-56984822-08",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-10",
      "prompt": "What site-56984822 detail appears at number 10?",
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
            "text": "site-56984822-09",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "a",
            "text": "The register lists site-56984822-00, site-56984822-01, site-56984822-alternate",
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

### 2026-12-31 04:29:31 +0330 · refine · refinement-validated

[Event 100](events/000100-20261231-042931+0330-refine-refinement-validated.json)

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
        "prompt": "What site-56984822 detail appears at number 5?",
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
              "text": "site-56984822-04",
              "sentence_id": null,
              "context": null
            },
            {
              "paragraph": "g",
              "text": "The register lists site-56984822-06",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      "after": {
        "slot": "q-a-5",
        "prompt": "What site-56984822 detail appears at number 5?",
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
              "text": "site-56984822-04",
              "sentence_id": null,
              "context": null
            },
            {
              "paragraph": "g",
              "text": "The register lists site-56984822-06",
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
  "frozen_passage_fingerprint": "1b126bc279e09e7c201e37e0ed2bbc2bf8debe365ecbfe138649374376618990",
  "requires_fresh_review": true
}
```

### 2026-12-31 04:29:32 +0330 · refine · fresh-review-decision

[Event 121](events/000121-20261231-042932+0330-refine-fresh-review-decision.json)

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
  "completed": "2026-12-31 04:29:32 +0330",
  "last_completed_stage": "approval",
  "final_rejection_reason": "Not available",
  "retry_number": 0,
  "recovery_count": 0,
  "inference_operations_started": 13,
  "generation_started_at": "2026-12-31T00:59:27.432179Z",
  "generation_completed_at": "2026-12-31T00:59:32.367320Z",
  "generation_duration_ms": 4924,
  "generation_duration_seconds": 4.924,
  "reason": null,
  "chain_operations": 13,
  "elapsed_ms": 5093,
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
    "1f3e7220b13fcf826b8bf86d163f8fead1e813af27df1c7de98e8c0343b69f25": "rejected",
    "0a979f6675680cd67de3f1e9f9bbde93bf89c025da522d44052eec6590452fca": "rejected"
  },
  "reported_cost": "Not available"
}
```
