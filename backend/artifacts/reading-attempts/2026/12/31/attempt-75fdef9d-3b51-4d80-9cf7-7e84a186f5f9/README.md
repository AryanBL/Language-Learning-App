# Reading attempt

## Attempt overview

Created 2026-12-31 04:01:51 +0330 (Asia/Tehran). Noted status: rejected.

```
{
  "logging_schema_version": 1,
  "attempt_id": "75fdef9d-3b51-4d80-9cf7-7e84a186f5f9",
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
  "session_id": "eac8b1bc-691a-44c7-949a-39ad3e5eddaf",
  "provider_and_model": {
    "provider": "injected"
  }
}
```

[Timeline](timeline.md) · [Attempt metadata](attempt.json)

## Generation configuration

### 2026-12-31 04:01:51 +0330 · configuration · assessment-contract

[Event 2](events/000002-20261231-040151+0330-configuration-assessment-contract.json)

```
{
  "module_id": "7c908ab5-25da-4dfd-bb8a-b900310d9e3e",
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
      "genre": "formal_correspondence",
      "topic": "public services",
      "purpose": "correspondence",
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
    "deadline_at": "2026-12-31T00:46:51.543401+00:00"
  }
}
```

### 2026-12-31 04:01:54 +0330 · configuration · assessment-contract

[Event 59](events/000059-20261231-040154+0330-configuration-assessment-contract.json)

```
{
  "module_id": "d9644cd1-f6ad-470b-871d-a8190e04e141",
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
      "genre": "formal_correspondence",
      "topic": "public services",
      "purpose": "correspondence",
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
    "deadline_at": "2026-12-31T00:46:51.543401+00:00"
  }
}
```

## Passage generation

### 2026-12-31 04:01:51 +0330 · passage · operation-started

[Event 5](events/000005-20261231-040151+0330-passage-operation-started.json)

```
{
  "module_id": "7c908ab5-25da-4dfd-bb8a-b900310d9e3e",
  "operation": "generate",
  "request": {
    "_candidate_id": "7c908ab5-25da-4dfd-bb8a-b900310d9e3e",
    "slots": [
      {
        "slot": "passage-a",
        "band": "B2",
        "genre": "formal_correspondence",
        "topic": "public services",
        "purpose": "correspondence",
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
          "objective": "Introduce the subject through a specific situation",
          "advisory_words": 84
        },
        {
          "ref": "b",
          "objective": "Explain the relevant background",
          "advisory_words": 84
        },
        {
          "ref": "c",
          "objective": "Explain how the central process works",
          "advisory_words": 84
        },
        {
          "ref": "d",
          "objective": "Make that explanation concrete with an example",
          "advisory_words": 83
        },
        {
          "ref": "e",
          "objective": "Compare another case or perspective",
          "advisory_words": 83
        },
        {
          "ref": "f",
          "objective": "Explain a constraint, exception or complication",
          "advisory_words": 83
        },
        {
          "ref": "g",
          "objective": "Connect earlier details to an implication",
          "advisory_words": 83
        },
        {
          "ref": "h",
          "objective": "Develop a distinct, relevant implication or contrasting example",
          "advisory_words": 83
        },
        {
          "ref": "i",
          "objective": "Explain the wider significance using the details already developed",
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

### 2026-12-31 04:01:51 +0330 · passage · decoded-response

[Event 6](events/000006-20261231-040151+0330-passage-decoded-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "site-38162453",
      "paragraphs": [
        {
          "ref": "a",
          "text": "The register lists site-38162453-00, site-38162453-01, site-38162453-alternate. 3898483: When the rain stopped, the younger volunteers carried every box back inside. 9293415: The night staff disagreed with the decision and asked the director to leave the gate open. 8881283: A month earlier, these changes would have seemed impossible to everyone in the room. 4506608 5253229 5015676 7730470 1483431 7366935 6487623 8122859 4993012 3071801 5363855 3673532 3945808 5939035 8969605 2696659 8628177"
        },
        {
          "ref": "b",
          "text": "The register lists site-38162453-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 6333628: Several neighbours hoped to share the equipment, although the old timetable made that hard. 322205: The night staff disagreed with the decision and asked the director to leave the gate open. 2510441 6042558 8098158 2744925 5833184 86219 2737325 613364 6990468 3115345 9793654 2830793 9740268 2706705 9687900 9249728 1082048"
        },
        {
          "ref": "c",
          "text": "The register lists site-38162453-02. 1610227: People agreed to keep detailed records and come back before the end of the month. 6842009: The new assistant was patient with callers and always let them explain what had happened. 3652221: People agreed to keep detailed records and come back before the end of the month. 7942257 7852110 4788767 9665754 5023692 3240625 59585 1564020 2299164 1231874 4016291 2580626 61820 435580 285366 8867354"
        },
        {
          "ref": "d",
          "text": "The register lists site-38162453-03. 3220893: The group met without a formal chair, since nobody had offered to lead the discussion. 1124415: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 7933350: The new assistant was patient with callers and always let them explain what had happened. 965457 639567 5776688 291285 2898162 7504467 4584200 3658288 1963035 2244322 444841 9577855 890897 6692494 2134220 1678735"
        },
        {
          "ref": "e",
          "text": "The register lists site-38162453-04. 1943204: At first, the application arrived in a sealed envelope that someone left by the main door. 7391195: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9083838: Once the shelves were empty, people brought the books down to the tram stop together. 3527595 2788026 5630274 4448276 182240 6880740 5762904 8074518 6374318 4938121 436747 6355452 4151859 4389366 3647848 1167143"
        },
        {
          "ref": "f",
          "text": "The register lists site-38162453-05. 1024658: The group met without a formal chair, since nobody had offered to lead the discussion. 4594637: During the second visit, each child received a card with a picture of the garden. 2909481: Several neighbours hoped to share the equipment, although the old timetable made that hard. 7932996 7856443 7777119 2372167 7599984 3043689 9428463 4070285 9594847 363992 2402301 9302893 4675277 7543728 1220621 9595954 6025293"
        },
        {
          "ref": "g",
          "text": "The register lists site-38162453-06. 8372066: The new assistant was patient with callers and always let them explain what had happened. 6528711: The night staff disagreed with the decision and asked the director to leave the gate open. 1218327: Once the shelves were empty, people brought the books down to the tram stop together. 3482122 250442 3639066 893478 7942712 1322698 9321122 2332778 1369086 5735 551629 9174354 2442154 7815041 5984560"
        },
        {
          "ref": "h",
          "text": "The register lists site-38162453-07. 6549188: The night staff disagreed with the decision and asked the director to leave the gate open. 8362109: When the rain stopped, the younger volunteers carried every box back inside. 8519600: After lunch, visitors could examine the notes next to the window near the staircase. 7650643: One director worried that changing the entrance would make the building harder to find. 90589 2613784 8354785 1036266"
        },
        {
          "ref": "i",
          "text": "The register lists site-38162453-08. 70623: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3571323: The new assistant was patient with callers and always let them explain what had happened. 8231049: People agreed to keep detailed records and come back before the end of the month. 259362 5696596 43701 1304546 2783384 2751150 5997834 5907772 805472 1913816 6051097 3130918 5870307 8771349 7417951 5723898 1016532"
        },
        {
          "ref": "j",
          "text": "The register lists site-38162453-09. 9544480: Older visitors wanted a bench beside the water so they could rest during the walk. 1164768: People agreed to keep detailed records and come back before the end of the month. 8658508: Older visitors wanted a bench beside the water so they could rest during the walk. 4947545 7115479 3097587 6931585 7931835 348534 921396 4264774 739620 6915514 9138607 429343 8527491 6767831 1317753 7261215"
        },
        {
          "ref": "k",
          "text": "The register lists site-38162453-10. 9088820: At first, the application arrived in a sealed envelope that someone left by the main door. 935001: One director worried that changing the entrance would make the building harder to find. 126903: People agreed to keep detailed records and come back before the end of the month. 7936500 117787 6229620 2681761 1950739 2146214 6179420 2870591 6047417 1003530 2657253 1055323 3920713 1291729 5116877 9823161"
        }
      ]
    }
  ]
}
```

### 2026-12-31 04:01:51 +0330 · passage · validated-response

[Event 7](events/000007-20261231-040151+0330-passage-validated-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "site-38162453",
      "paragraphs": [
        {
          "ref": "a",
          "text": "The register lists site-38162453-00, site-38162453-01, site-38162453-alternate. 3898483: When the rain stopped, the younger volunteers carried every box back inside. 9293415: The night staff disagreed with the decision and asked the director to leave the gate open. 8881283: A month earlier, these changes would have seemed impossible to everyone in the room. 4506608 5253229 5015676 7730470 1483431 7366935 6487623 8122859 4993012 3071801 5363855 3673532 3945808 5939035 8969605 2696659 8628177"
        },
        {
          "ref": "b",
          "text": "The register lists site-38162453-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 6333628: Several neighbours hoped to share the equipment, although the old timetable made that hard. 322205: The night staff disagreed with the decision and asked the director to leave the gate open. 2510441 6042558 8098158 2744925 5833184 86219 2737325 613364 6990468 3115345 9793654 2830793 9740268 2706705 9687900 9249728 1082048"
        },
        {
          "ref": "c",
          "text": "The register lists site-38162453-02. 1610227: People agreed to keep detailed records and come back before the end of the month. 6842009: The new assistant was patient with callers and always let them explain what had happened. 3652221: People agreed to keep detailed records and come back before the end of the month. 7942257 7852110 4788767 9665754 5023692 3240625 59585 1564020 2299164 1231874 4016291 2580626 61820 435580 285366 8867354"
        },
        {
          "ref": "d",
          "text": "The register lists site-38162453-03. 3220893: The group met without a formal chair, since nobody had offered to lead the discussion. 1124415: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 7933350: The new assistant was patient with callers and always let them explain what had happened. 965457 639567 5776688 291285 2898162 7504467 4584200 3658288 1963035 2244322 444841 9577855 890897 6692494 2134220 1678735"
        },
        {
          "ref": "e",
          "text": "The register lists site-38162453-04. 1943204: At first, the application arrived in a sealed envelope that someone left by the main door. 7391195: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9083838: Once the shelves were empty, people brought the books down to the tram stop together. 3527595 2788026 5630274 4448276 182240 6880740 5762904 8074518 6374318 4938121 436747 6355452 4151859 4389366 3647848 1167143"
        },
        {
          "ref": "f",
          "text": "The register lists site-38162453-05. 1024658: The group met without a formal chair, since nobody had offered to lead the discussion. 4594637: During the second visit, each child received a card with a picture of the garden. 2909481: Several neighbours hoped to share the equipment, although the old timetable made that hard. 7932996 7856443 7777119 2372167 7599984 3043689 9428463 4070285 9594847 363992 2402301 9302893 4675277 7543728 1220621 9595954 6025293"
        },
        {
          "ref": "g",
          "text": "The register lists site-38162453-06. 8372066: The new assistant was patient with callers and always let them explain what had happened. 6528711: The night staff disagreed with the decision and asked the director to leave the gate open. 1218327: Once the shelves were empty, people brought the books down to the tram stop together. 3482122 250442 3639066 893478 7942712 1322698 9321122 2332778 1369086 5735 551629 9174354 2442154 7815041 5984560"
        },
        {
          "ref": "h",
          "text": "The register lists site-38162453-07. 6549188: The night staff disagreed with the decision and asked the director to leave the gate open. 8362109: When the rain stopped, the younger volunteers carried every box back inside. 8519600: After lunch, visitors could examine the notes next to the window near the staircase. 7650643: One director worried that changing the entrance would make the building harder to find. 90589 2613784 8354785 1036266"
        },
        {
          "ref": "i",
          "text": "The register lists site-38162453-08. 70623: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3571323: The new assistant was patient with callers and always let them explain what had happened. 8231049: People agreed to keep detailed records and come back before the end of the month. 259362 5696596 43701 1304546 2783384 2751150 5997834 5907772 805472 1913816 6051097 3130918 5870307 8771349 7417951 5723898 1016532"
        },
        {
          "ref": "j",
          "text": "The register lists site-38162453-09. 9544480: Older visitors wanted a bench beside the water so they could rest during the walk. 1164768: People agreed to keep detailed records and come back before the end of the month. 8658508: Older visitors wanted a bench beside the water so they could rest during the walk. 4947545 7115479 3097587 6931585 7931835 348534 921396 4264774 739620 6915514 9138607 429343 8527491 6767831 1317753 7261215"
        },
        {
          "ref": "k",
          "text": "The register lists site-38162453-10. 9088820: At first, the application arrived in a sealed envelope that someone left by the main door. 935001: One director worried that changing the entrance would make the building harder to find. 126903: People agreed to keep detailed records and come back before the end of the month. 7936500 117787 6229620 2681761 1950739 2146214 6179420 2870591 6047417 1003530 2657253 1055323 3920713 1291729 5116877 9823161"
        }
      ]
    }
  ]
}
```

### 2026-12-31 04:01:51 +0330 · passage · passage-validation

[Event 9](events/000009-20261231-040151+0330-passage-passage-validation.json)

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

### 2026-12-31 04:01:52 +0330 · passage_suitability · operation-started

[Event 11](events/000011-20261231-040152+0330-passage_suitability-operation-started.json)

```
{
  "module_id": "7c908ab5-25da-4dfd-bb8a-b900310d9e3e",
  "operation": "generate",
  "request": {
    "passage_version": "83d7e131ed7a765d0fd6ab8fdf0f7df29060c0450177af60a787e42b108de0f7",
    "title": "site-38162453",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "text": "The register lists site-38162453-00, site-38162453-01, site-38162453-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "text": "3898483: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "text": "9293415: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "text": "8881283: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "text": "4506608 5253229 5015676 7730470 1483431 7366935 6487623 8122859 4993012 3071801 5363855 3673532 3945808 5939035 8969605 2696659 8628177"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "text": "The register lists site-38162453-03."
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
        "text": "6333628: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "text": "322205: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "text": "2510441 6042558 8098158 2744925 5833184 86219 2737325 613364 6990468 3115345 9793654 2830793 9740268 2706705 9687900 9249728 1082048"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "text": "The register lists site-38162453-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "text": "1610227: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "text": "6842009: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "text": "3652221: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "text": "7942257 7852110 4788767 9665754 5023692 3240625 59585 1564020 2299164 1231874 4016291 2580626 61820 435580 285366 8867354"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "text": "The register lists site-38162453-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "text": "3220893: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "text": "1124415: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "text": "7933350: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "text": "965457 639567 5776688 291285 2898162 7504467 4584200 3658288 1963035 2244322 444841 9577855 890897 6692494 2134220 1678735"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "text": "The register lists site-38162453-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "text": "1943204: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "text": "7391195: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "text": "9083838: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "text": "3527595 2788026 5630274 4448276 182240 6880740 5762904 8074518 6374318 4938121 436747 6355452 4151859 4389366 3647848 1167143"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "text": "The register lists site-38162453-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "text": "1024658: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "text": "4594637: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "text": "2909481: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "text": "7932996 7856443 7777119 2372167 7599984 3043689 9428463 4070285 9594847 363992 2402301 9302893 4675277 7543728 1220621 9595954 6025293"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "text": "The register lists site-38162453-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "text": "8372066: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "text": "6528711: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "text": "1218327: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "text": "3482122 250442 3639066 893478 7942712 1322698 9321122 2332778 1369086 5735 551629 9174354 2442154 7815041 5984560"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "text": "The register lists site-38162453-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "text": "6549188: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "text": "8362109: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "text": "8519600: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "text": "7650643: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "text": "90589 2613784 8354785 1036266"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "text": "The register lists site-38162453-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "text": "70623: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "text": "3571323: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "text": "8231049: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "text": "259362 5696596 43701 1304546 2783384 2751150 5997834 5907772 805472 1913816 6051097 3130918 5870307 8771349 7417951 5723898 1016532"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "text": "The register lists site-38162453-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "text": "9544480: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "text": "1164768: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "text": "8658508: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "text": "4947545 7115479 3097587 6931585 7931835 348534 921396 4264774 739620 6915514 9138607 429343 8527491 6767831 1317753 7261215"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "text": "The register lists site-38162453-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "text": "9088820: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "text": "935001: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "text": "126903: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "text": "7936500 117787 6229620 2681761 1950739 2146214 6179420 2870591 6047417 1003530 2657253 1055323 3920713 1291729 5116877 9823161"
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
        "title": "site-38162453",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-38162453-00, site-38162453-01, site-38162453-alternate. 3898483: When the rain stopped, the younger volunteers carried every box back inside. 9293415: The night staff disagreed with the decision and asked the director to leave the gate open. 8881283: A month earlier, these changes would have seemed impossible to everyone in the room. 4506608 5253229 5015676 7730470 1483431 7366935 6487623 8122859 4993012 3071801 5363855 3673532 3945808 5939035 8969605 2696659 8628177"
          },
          {
            "ref": "b",
            "text": "The register lists site-38162453-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 6333628: Several neighbours hoped to share the equipment, although the old timetable made that hard. 322205: The night staff disagreed with the decision and asked the director to leave the gate open. 2510441 6042558 8098158 2744925 5833184 86219 2737325 613364 6990468 3115345 9793654 2830793 9740268 2706705 9687900 9249728 1082048"
          },
          {
            "ref": "c",
            "text": "The register lists site-38162453-02. 1610227: People agreed to keep detailed records and come back before the end of the month. 6842009: The new assistant was patient with callers and always let them explain what had happened. 3652221: People agreed to keep detailed records and come back before the end of the month. 7942257 7852110 4788767 9665754 5023692 3240625 59585 1564020 2299164 1231874 4016291 2580626 61820 435580 285366 8867354"
          },
          {
            "ref": "d",
            "text": "The register lists site-38162453-03. 3220893: The group met without a formal chair, since nobody had offered to lead the discussion. 1124415: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 7933350: The new assistant was patient with callers and always let them explain what had happened. 965457 639567 5776688 291285 2898162 7504467 4584200 3658288 1963035 2244322 444841 9577855 890897 6692494 2134220 1678735"
          },
          {
            "ref": "e",
            "text": "The register lists site-38162453-04. 1943204: At first, the application arrived in a sealed envelope that someone left by the main door. 7391195: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9083838: Once the shelves were empty, people brought the books down to the tram stop together. 3527595 2788026 5630274 4448276 182240 6880740 5762904 8074518 6374318 4938121 436747 6355452 4151859 4389366 3647848 1167143"
          },
          {
            "ref": "f",
            "text": "The register lists site-38162453-05. 1024658: The group met without a formal chair, since nobody had offered to lead the discussion. 4594637: During the second visit, each child received a card with a picture of the garden. 2909481: Several neighbours hoped to share the equipment, although the old timetable made that hard. 7932996 7856443 7777119 2372167 7599984 3043689 9428463 4070285 9594847 363992 2402301 9302893 4675277 7543728 1220621 9595954 6025293"
          },
          {
            "ref": "g",
            "text": "The register lists site-38162453-06. 8372066: The new assistant was patient with callers and always let them explain what had happened. 6528711: The night staff disagreed with the decision and asked the director to leave the gate open. 1218327: Once the shelves were empty, people brought the books down to the tram stop together. 3482122 250442 3639066 893478 7942712 1322698 9321122 2332778 1369086 5735 551629 9174354 2442154 7815041 5984560"
          },
          {
            "ref": "h",
            "text": "The register lists site-38162453-07. 6549188: The night staff disagreed with the decision and asked the director to leave the gate open. 8362109: When the rain stopped, the younger volunteers carried every box back inside. 8519600: After lunch, visitors could examine the notes next to the window near the staircase. 7650643: One director worried that changing the entrance would make the building harder to find. 90589 2613784 8354785 1036266"
          },
          {
            "ref": "i",
            "text": "The register lists site-38162453-08. 70623: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3571323: The new assistant was patient with callers and always let them explain what had happened. 8231049: People agreed to keep detailed records and come back before the end of the month. 259362 5696596 43701 1304546 2783384 2751150 5997834 5907772 805472 1913816 6051097 3130918 5870307 8771349 7417951 5723898 1016532"
          },
          {
            "ref": "j",
            "text": "The register lists site-38162453-09. 9544480: Older visitors wanted a bench beside the water so they could rest during the walk. 1164768: People agreed to keep detailed records and come back before the end of the month. 8658508: Older visitors wanted a bench beside the water so they could rest during the walk. 4947545 7115479 3097587 6931585 7931835 348534 921396 4264774 739620 6915514 9138607 429343 8527491 6767831 1317753 7261215"
          },
          {
            "ref": "k",
            "text": "The register lists site-38162453-10. 9088820: At first, the application arrived in a sealed envelope that someone left by the main door. 935001: One director worried that changing the entrance would make the building harder to find. 126903: People agreed to keep detailed records and come back before the end of the month. 7936500 117787 6229620 2681761 1950739 2146214 6179420 2870591 6047417 1003530 2657253 1055323 3920713 1291729 5116877 9823161"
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

### 2026-12-31 04:01:52 +0330 · passage_suitability · decoded-response

[Event 12](events/000012-20261231-040152+0330-passage_suitability-decoded-response.json)

```
{
  "passage_version": "83d7e131ed7a765d0fd6ab8fdf0f7df29060c0450177af60a787e42b108de0f7",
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

### 2026-12-31 04:01:52 +0330 · passage_suitability · validated-response

[Event 13](events/000013-20261231-040152+0330-passage_suitability-validated-response.json)

```
{
  "passage_version": "83d7e131ed7a765d0fd6ab8fdf0f7df29060c0450177af60a787e42b108de0f7",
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

### 2026-12-31 04:01:52 +0330 · passage_suitability · suitability-record-validation

[Event 15](events/000015-20261231-040152+0330-passage_suitability-suitability-record-validation.json)

```
{
  "attempt": 1,
  "passage_version": "83d7e131ed7a765d0fd6ab8fdf0f7df29060c0450177af60a787e42b108de0f7",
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

### 2026-12-31 04:01:52 +0330 · passage_suitability · suitability-disposition

[Event 16](events/000016-20261231-040152+0330-passage_suitability-suitability-disposition.json)

```
{
  "passage_version": "83d7e131ed7a765d0fd6ab8fdf0f7df29060c0450177af60a787e42b108de0f7",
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
  "global_operations_remaining": 8,
  "global_http_requests_remaining": 14
}
```

### 2026-12-31 04:01:52 +0330 · passage · passage-retained

[Event 31](events/000031-20261231-040152+0330-passage-passage-retained.json)

```
{
  "passage_version": "83d7e131ed7a765d0fd6ab8fdf0f7df29060c0450177af60a787e42b108de0f7",
  "reason": "approved_opportunities_satisfy_blueprint"
}
```

### 2026-12-31 04:01:53 +0330 · passage · passage-frozen

[Event 33](events/000033-20261231-040153+0330-passage-passage-frozen.json)

```
[
  {
    "slot": "passage-a",
    "title": "site-38162453",
    "paragraphs": [
      {
        "ref": "a",
        "text": "The register lists site-38162453-00, site-38162453-01, site-38162453-alternate. 3898483: When the rain stopped, the younger volunteers carried every box back inside. 9293415: The night staff disagreed with the decision and asked the director to leave the gate open. 8881283: A month earlier, these changes would have seemed impossible to everyone in the room. 4506608 5253229 5015676 7730470 1483431 7366935 6487623 8122859 4993012 3071801 5363855 3673532 3945808 5939035 8969605 2696659 8628177"
      },
      {
        "ref": "b",
        "text": "The register lists site-38162453-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 6333628: Several neighbours hoped to share the equipment, although the old timetable made that hard. 322205: The night staff disagreed with the decision and asked the director to leave the gate open. 2510441 6042558 8098158 2744925 5833184 86219 2737325 613364 6990468 3115345 9793654 2830793 9740268 2706705 9687900 9249728 1082048"
      },
      {
        "ref": "c",
        "text": "The register lists site-38162453-02. 1610227: People agreed to keep detailed records and come back before the end of the month. 6842009: The new assistant was patient with callers and always let them explain what had happened. 3652221: People agreed to keep detailed records and come back before the end of the month. 7942257 7852110 4788767 9665754 5023692 3240625 59585 1564020 2299164 1231874 4016291 2580626 61820 435580 285366 8867354"
      },
      {
        "ref": "d",
        "text": "The register lists site-38162453-03. 3220893: The group met without a formal chair, since nobody had offered to lead the discussion. 1124415: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 7933350: The new assistant was patient with callers and always let them explain what had happened. 965457 639567 5776688 291285 2898162 7504467 4584200 3658288 1963035 2244322 444841 9577855 890897 6692494 2134220 1678735"
      },
      {
        "ref": "e",
        "text": "The register lists site-38162453-04. 1943204: At first, the application arrived in a sealed envelope that someone left by the main door. 7391195: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9083838: Once the shelves were empty, people brought the books down to the tram stop together. 3527595 2788026 5630274 4448276 182240 6880740 5762904 8074518 6374318 4938121 436747 6355452 4151859 4389366 3647848 1167143"
      },
      {
        "ref": "f",
        "text": "The register lists site-38162453-05. 1024658: The group met without a formal chair, since nobody had offered to lead the discussion. 4594637: During the second visit, each child received a card with a picture of the garden. 2909481: Several neighbours hoped to share the equipment, although the old timetable made that hard. 7932996 7856443 7777119 2372167 7599984 3043689 9428463 4070285 9594847 363992 2402301 9302893 4675277 7543728 1220621 9595954 6025293"
      },
      {
        "ref": "g",
        "text": "The register lists site-38162453-06. 8372066: The new assistant was patient with callers and always let them explain what had happened. 6528711: The night staff disagreed with the decision and asked the director to leave the gate open. 1218327: Once the shelves were empty, people brought the books down to the tram stop together. 3482122 250442 3639066 893478 7942712 1322698 9321122 2332778 1369086 5735 551629 9174354 2442154 7815041 5984560"
      },
      {
        "ref": "h",
        "text": "The register lists site-38162453-07. 6549188: The night staff disagreed with the decision and asked the director to leave the gate open. 8362109: When the rain stopped, the younger volunteers carried every box back inside. 8519600: After lunch, visitors could examine the notes next to the window near the staircase. 7650643: One director worried that changing the entrance would make the building harder to find. 90589 2613784 8354785 1036266"
      },
      {
        "ref": "i",
        "text": "The register lists site-38162453-08. 70623: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3571323: The new assistant was patient with callers and always let them explain what had happened. 8231049: People agreed to keep detailed records and come back before the end of the month. 259362 5696596 43701 1304546 2783384 2751150 5997834 5907772 805472 1913816 6051097 3130918 5870307 8771349 7417951 5723898 1016532"
      },
      {
        "ref": "j",
        "text": "The register lists site-38162453-09. 9544480: Older visitors wanted a bench beside the water so they could rest during the walk. 1164768: People agreed to keep detailed records and come back before the end of the month. 8658508: Older visitors wanted a bench beside the water so they could rest during the walk. 4947545 7115479 3097587 6931585 7931835 348534 921396 4264774 739620 6915514 9138607 429343 8527491 6767831 1317753 7261215"
      },
      {
        "ref": "k",
        "text": "The register lists site-38162453-10. 9088820: At first, the application arrived in a sealed envelope that someone left by the main door. 935001: One director worried that changing the entrance would make the building harder to find. 126903: People agreed to keep detailed records and come back before the end of the month. 7936500 117787 6229620 2681761 1950739 2146214 6179420 2870591 6047417 1003530 2657253 1055323 3920713 1291729 5116877 9823161"
      }
    ]
  }
]
```

## Question generation

### 2026-12-31 04:01:52 +0330 · question_feasibility · operation-started

[Event 18](events/000018-20261231-040152+0330-question_feasibility-operation-started.json)

```
{
  "module_id": "7c908ab5-25da-4dfd-bb8a-b900310d9e3e",
  "operation": "generate",
  "request": {
    "passage_version": "83d7e131ed7a765d0fd6ab8fdf0f7df29060c0450177af60a787e42b108de0f7",
    "title": "site-38162453",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "text": "The register lists site-38162453-00, site-38162453-01, site-38162453-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "text": "3898483: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "text": "9293415: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "text": "8881283: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "text": "4506608 5253229 5015676 7730470 1483431 7366935 6487623 8122859 4993012 3071801 5363855 3673532 3945808 5939035 8969605 2696659 8628177"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "text": "The register lists site-38162453-03."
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
        "text": "6333628: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "text": "322205: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "text": "2510441 6042558 8098158 2744925 5833184 86219 2737325 613364 6990468 3115345 9793654 2830793 9740268 2706705 9687900 9249728 1082048"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "text": "The register lists site-38162453-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "text": "1610227: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "text": "6842009: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "text": "3652221: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "text": "7942257 7852110 4788767 9665754 5023692 3240625 59585 1564020 2299164 1231874 4016291 2580626 61820 435580 285366 8867354"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "text": "The register lists site-38162453-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "text": "3220893: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "text": "1124415: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "text": "7933350: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "text": "965457 639567 5776688 291285 2898162 7504467 4584200 3658288 1963035 2244322 444841 9577855 890897 6692494 2134220 1678735"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "text": "The register lists site-38162453-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "text": "1943204: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "text": "7391195: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "text": "9083838: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "text": "3527595 2788026 5630274 4448276 182240 6880740 5762904 8074518 6374318 4938121 436747 6355452 4151859 4389366 3647848 1167143"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "text": "The register lists site-38162453-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "text": "1024658: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "text": "4594637: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "text": "2909481: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "text": "7932996 7856443 7777119 2372167 7599984 3043689 9428463 4070285 9594847 363992 2402301 9302893 4675277 7543728 1220621 9595954 6025293"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "text": "The register lists site-38162453-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "text": "8372066: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "text": "6528711: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "text": "1218327: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "text": "3482122 250442 3639066 893478 7942712 1322698 9321122 2332778 1369086 5735 551629 9174354 2442154 7815041 5984560"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "text": "The register lists site-38162453-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "text": "6549188: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "text": "8362109: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "text": "8519600: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "text": "7650643: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "text": "90589 2613784 8354785 1036266"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "text": "The register lists site-38162453-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "text": "70623: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "text": "3571323: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "text": "8231049: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "text": "259362 5696596 43701 1304546 2783384 2751150 5997834 5907772 805472 1913816 6051097 3130918 5870307 8771349 7417951 5723898 1016532"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "text": "The register lists site-38162453-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "text": "9544480: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "text": "1164768: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "text": "8658508: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "text": "4947545 7115479 3097587 6931585 7931835 348534 921396 4264774 739620 6915514 9138607 429343 8527491 6767831 1317753 7261215"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "text": "The register lists site-38162453-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "text": "9088820: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "text": "935001: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "text": "126903: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "text": "7936500 117787 6229620 2681761 1950739 2146214 6179420 2870591 6047417 1003530 2657253 1055323 3920713 1291729 5116877 9823161"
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
        "title": "site-38162453",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-38162453-00, site-38162453-01, site-38162453-alternate. 3898483: When the rain stopped, the younger volunteers carried every box back inside. 9293415: The night staff disagreed with the decision and asked the director to leave the gate open. 8881283: A month earlier, these changes would have seemed impossible to everyone in the room. 4506608 5253229 5015676 7730470 1483431 7366935 6487623 8122859 4993012 3071801 5363855 3673532 3945808 5939035 8969605 2696659 8628177"
          },
          {
            "ref": "b",
            "text": "The register lists site-38162453-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 6333628: Several neighbours hoped to share the equipment, although the old timetable made that hard. 322205: The night staff disagreed with the decision and asked the director to leave the gate open. 2510441 6042558 8098158 2744925 5833184 86219 2737325 613364 6990468 3115345 9793654 2830793 9740268 2706705 9687900 9249728 1082048"
          },
          {
            "ref": "c",
            "text": "The register lists site-38162453-02. 1610227: People agreed to keep detailed records and come back before the end of the month. 6842009: The new assistant was patient with callers and always let them explain what had happened. 3652221: People agreed to keep detailed records and come back before the end of the month. 7942257 7852110 4788767 9665754 5023692 3240625 59585 1564020 2299164 1231874 4016291 2580626 61820 435580 285366 8867354"
          },
          {
            "ref": "d",
            "text": "The register lists site-38162453-03. 3220893: The group met without a formal chair, since nobody had offered to lead the discussion. 1124415: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 7933350: The new assistant was patient with callers and always let them explain what had happened. 965457 639567 5776688 291285 2898162 7504467 4584200 3658288 1963035 2244322 444841 9577855 890897 6692494 2134220 1678735"
          },
          {
            "ref": "e",
            "text": "The register lists site-38162453-04. 1943204: At first, the application arrived in a sealed envelope that someone left by the main door. 7391195: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9083838: Once the shelves were empty, people brought the books down to the tram stop together. 3527595 2788026 5630274 4448276 182240 6880740 5762904 8074518 6374318 4938121 436747 6355452 4151859 4389366 3647848 1167143"
          },
          {
            "ref": "f",
            "text": "The register lists site-38162453-05. 1024658: The group met without a formal chair, since nobody had offered to lead the discussion. 4594637: During the second visit, each child received a card with a picture of the garden. 2909481: Several neighbours hoped to share the equipment, although the old timetable made that hard. 7932996 7856443 7777119 2372167 7599984 3043689 9428463 4070285 9594847 363992 2402301 9302893 4675277 7543728 1220621 9595954 6025293"
          },
          {
            "ref": "g",
            "text": "The register lists site-38162453-06. 8372066: The new assistant was patient with callers and always let them explain what had happened. 6528711: The night staff disagreed with the decision and asked the director to leave the gate open. 1218327: Once the shelves were empty, people brought the books down to the tram stop together. 3482122 250442 3639066 893478 7942712 1322698 9321122 2332778 1369086 5735 551629 9174354 2442154 7815041 5984560"
          },
          {
            "ref": "h",
            "text": "The register lists site-38162453-07. 6549188: The night staff disagreed with the decision and asked the director to leave the gate open. 8362109: When the rain stopped, the younger volunteers carried every box back inside. 8519600: After lunch, visitors could examine the notes next to the window near the staircase. 7650643: One director worried that changing the entrance would make the building harder to find. 90589 2613784 8354785 1036266"
          },
          {
            "ref": "i",
            "text": "The register lists site-38162453-08. 70623: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3571323: The new assistant was patient with callers and always let them explain what had happened. 8231049: People agreed to keep detailed records and come back before the end of the month. 259362 5696596 43701 1304546 2783384 2751150 5997834 5907772 805472 1913816 6051097 3130918 5870307 8771349 7417951 5723898 1016532"
          },
          {
            "ref": "j",
            "text": "The register lists site-38162453-09. 9544480: Older visitors wanted a bench beside the water so they could rest during the walk. 1164768: People agreed to keep detailed records and come back before the end of the month. 8658508: Older visitors wanted a bench beside the water so they could rest during the walk. 4947545 7115479 3097587 6931585 7931835 348534 921396 4264774 739620 6915514 9138607 429343 8527491 6767831 1317753 7261215"
          },
          {
            "ref": "k",
            "text": "The register lists site-38162453-10. 9088820: At first, the application arrived in a sealed envelope that someone left by the main door. 935001: One director worried that changing the entrance would make the building harder to find. 126903: People agreed to keep detailed records and come back before the end of the month. 7936500 117787 6229620 2681761 1950739 2146214 6179420 2870591 6047417 1003530 2657253 1055323 3920713 1291729 5116877 9823161"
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

### 2026-12-31 04:01:52 +0330 · question_feasibility · decoded-response

[Event 19](events/000019-20261231-040152+0330-question_feasibility-decoded-response.json)

```
{
  "passage_version": "83d7e131ed7a765d0fd6ab8fdf0f7df29060c0450177af60a787e42b108de0f7",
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

### 2026-12-31 04:01:52 +0330 · question_feasibility · validated-response

[Event 20](events/000020-20261231-040152+0330-question_feasibility-validated-response.json)

```
{
  "passage_version": "83d7e131ed7a765d0fd6ab8fdf0f7df29060c0450177af60a787e42b108de0f7",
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

### 2026-12-31 04:01:52 +0330 · questions · opportunities-discovered

[Event 22](events/000022-20261231-040152+0330-questions-opportunities-discovered.json)

```
{
  "passage_version": "83d7e131ed7a765d0fd6ab8fdf0f7df29060c0450177af60a787e42b108de0f7",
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

### 2026-12-31 04:01:52 +0330 · opportunity_review · operation-started

[Event 24](events/000024-20261231-040152+0330-opportunity_review-operation-started.json)

```
{
  "module_id": "7c908ab5-25da-4dfd-bb8a-b900310d9e3e",
  "operation": "generate",
  "request": {
    "passage_version": "83d7e131ed7a765d0fd6ab8fdf0f7df29060c0450177af60a787e42b108de0f7",
    "title": "site-38162453",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "text": "The register lists site-38162453-00, site-38162453-01, site-38162453-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "text": "3898483: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "text": "9293415: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "text": "8881283: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "text": "4506608 5253229 5015676 7730470 1483431 7366935 6487623 8122859 4993012 3071801 5363855 3673532 3945808 5939035 8969605 2696659 8628177"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "text": "The register lists site-38162453-03."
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
        "text": "6333628: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "text": "322205: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "text": "2510441 6042558 8098158 2744925 5833184 86219 2737325 613364 6990468 3115345 9793654 2830793 9740268 2706705 9687900 9249728 1082048"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "text": "The register lists site-38162453-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "text": "1610227: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "text": "6842009: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "text": "3652221: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "text": "7942257 7852110 4788767 9665754 5023692 3240625 59585 1564020 2299164 1231874 4016291 2580626 61820 435580 285366 8867354"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "text": "The register lists site-38162453-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "text": "3220893: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "text": "1124415: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "text": "7933350: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "text": "965457 639567 5776688 291285 2898162 7504467 4584200 3658288 1963035 2244322 444841 9577855 890897 6692494 2134220 1678735"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "text": "The register lists site-38162453-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "text": "1943204: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "text": "7391195: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "text": "9083838: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "text": "3527595 2788026 5630274 4448276 182240 6880740 5762904 8074518 6374318 4938121 436747 6355452 4151859 4389366 3647848 1167143"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "text": "The register lists site-38162453-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "text": "1024658: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "text": "4594637: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "text": "2909481: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "text": "7932996 7856443 7777119 2372167 7599984 3043689 9428463 4070285 9594847 363992 2402301 9302893 4675277 7543728 1220621 9595954 6025293"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "text": "The register lists site-38162453-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "text": "8372066: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "text": "6528711: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "text": "1218327: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "text": "3482122 250442 3639066 893478 7942712 1322698 9321122 2332778 1369086 5735 551629 9174354 2442154 7815041 5984560"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "text": "The register lists site-38162453-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "text": "6549188: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "text": "8362109: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "text": "8519600: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "text": "7650643: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "text": "90589 2613784 8354785 1036266"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "text": "The register lists site-38162453-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "text": "70623: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "text": "3571323: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "text": "8231049: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "text": "259362 5696596 43701 1304546 2783384 2751150 5997834 5907772 805472 1913816 6051097 3130918 5870307 8771349 7417951 5723898 1016532"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "text": "The register lists site-38162453-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "text": "9544480: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "text": "1164768: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "text": "8658508: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "text": "4947545 7115479 3097587 6931585 7931835 348534 921396 4264774 739620 6915514 9138607 429343 8527491 6767831 1317753 7261215"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "text": "The register lists site-38162453-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "text": "9088820: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "text": "935001: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "text": "126903: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "text": "7936500 117787 6229620 2681761 1950739 2146214 6179420 2870591 6047417 1003530 2657253 1055323 3920713 1291729 5116877 9823161"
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

### 2026-12-31 04:01:52 +0330 · opportunity_review · decoded-response

[Event 25](events/000025-20261231-040152+0330-opportunity_review-decoded-response.json)

```
{
  "passage_version": "83d7e131ed7a765d0fd6ab8fdf0f7df29060c0450177af60a787e42b108de0f7",
  "verdicts": [
    {
      "id": "o-01",
      "answer": "site-38162453-00",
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
      "answer": "site-38162453-01",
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
      "answer": "site-38162453-alternate",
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

### 2026-12-31 04:01:52 +0330 · opportunity_review · validated-response

[Event 26](events/000026-20261231-040152+0330-opportunity_review-validated-response.json)

```
{
  "passage_version": "83d7e131ed7a765d0fd6ab8fdf0f7df29060c0450177af60a787e42b108de0f7",
  "opportunities": [],
  "verdicts": [
    {
      "id": "o-01",
      "answer": "site-38162453-00",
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
      "answer": "site-38162453-01",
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
      "answer": "site-38162453-alternate",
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

### 2026-12-31 04:01:52 +0330 · questions · opportunity-review

[Event 28](events/000028-20261231-040152+0330-questions-opportunity-review.json)

```
{
  "passage_version": "83d7e131ed7a765d0fd6ab8fdf0f7df29060c0450177af60a787e42b108de0f7",
  "verdicts": [
    {
      "id": "o-01",
      "answer": "site-38162453-00",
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
      "answer": "site-38162453-01",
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
      "answer": "site-38162453-alternate",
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

### 2026-12-31 04:01:52 +0330 · questions · opportunities-qualified

[Event 29](events/000029-20261231-040152+0330-questions-opportunities-qualified.json)

```
{
  "passage_version": "83d7e131ed7a765d0fd6ab8fdf0f7df29060c0450177af60a787e42b108de0f7",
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
        "answer": "site-38162453-00",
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
        "answer": "site-38162453-01",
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
        "answer": "site-38162453-alternate",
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

### 2026-12-31 04:01:52 +0330 · questions · allocation-succeeded

[Event 30](events/000030-20261231-040152+0330-questions-allocation-succeeded.json)

```
{
  "passage_version": "83d7e131ed7a765d0fd6ab8fdf0f7df29060c0450177af60a787e42b108de0f7",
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

### 2026-12-31 04:01:53 +0330 · questions · operation-started

[Event 35](events/000035-20261231-040153+0330-questions-operation-started.json)

```
{
  "module_id": "7c908ab5-25da-4dfd-bb8a-b900310d9e3e",
  "operation": "generate",
  "request": {
    "_candidate_id": "7c908ab5-25da-4dfd-bb8a-b900310d9e3e",
    "slots": [
      {
        "slot": "passage-a",
        "band": "B2",
        "genre": "formal_correspondence",
        "topic": "public services",
        "purpose": "correspondence",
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
        "title": "site-38162453",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-38162453-00, site-38162453-01, site-38162453-alternate. 3898483: When the rain stopped, the younger volunteers carried every box back inside. 9293415: The night staff disagreed with the decision and asked the director to leave the gate open. 8881283: A month earlier, these changes would have seemed impossible to everyone in the room. 4506608 5253229 5015676 7730470 1483431 7366935 6487623 8122859 4993012 3071801 5363855 3673532 3945808 5939035 8969605 2696659 8628177"
          },
          {
            "ref": "b",
            "text": "The register lists site-38162453-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 6333628: Several neighbours hoped to share the equipment, although the old timetable made that hard. 322205: The night staff disagreed with the decision and asked the director to leave the gate open. 2510441 6042558 8098158 2744925 5833184 86219 2737325 613364 6990468 3115345 9793654 2830793 9740268 2706705 9687900 9249728 1082048"
          },
          {
            "ref": "c",
            "text": "The register lists site-38162453-02. 1610227: People agreed to keep detailed records and come back before the end of the month. 6842009: The new assistant was patient with callers and always let them explain what had happened. 3652221: People agreed to keep detailed records and come back before the end of the month. 7942257 7852110 4788767 9665754 5023692 3240625 59585 1564020 2299164 1231874 4016291 2580626 61820 435580 285366 8867354"
          },
          {
            "ref": "d",
            "text": "The register lists site-38162453-03. 3220893: The group met without a formal chair, since nobody had offered to lead the discussion. 1124415: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 7933350: The new assistant was patient with callers and always let them explain what had happened. 965457 639567 5776688 291285 2898162 7504467 4584200 3658288 1963035 2244322 444841 9577855 890897 6692494 2134220 1678735"
          },
          {
            "ref": "e",
            "text": "The register lists site-38162453-04. 1943204: At first, the application arrived in a sealed envelope that someone left by the main door. 7391195: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9083838: Once the shelves were empty, people brought the books down to the tram stop together. 3527595 2788026 5630274 4448276 182240 6880740 5762904 8074518 6374318 4938121 436747 6355452 4151859 4389366 3647848 1167143"
          },
          {
            "ref": "f",
            "text": "The register lists site-38162453-05. 1024658: The group met without a formal chair, since nobody had offered to lead the discussion. 4594637: During the second visit, each child received a card with a picture of the garden. 2909481: Several neighbours hoped to share the equipment, although the old timetable made that hard. 7932996 7856443 7777119 2372167 7599984 3043689 9428463 4070285 9594847 363992 2402301 9302893 4675277 7543728 1220621 9595954 6025293"
          },
          {
            "ref": "g",
            "text": "The register lists site-38162453-06. 8372066: The new assistant was patient with callers and always let them explain what had happened. 6528711: The night staff disagreed with the decision and asked the director to leave the gate open. 1218327: Once the shelves were empty, people brought the books down to the tram stop together. 3482122 250442 3639066 893478 7942712 1322698 9321122 2332778 1369086 5735 551629 9174354 2442154 7815041 5984560"
          },
          {
            "ref": "h",
            "text": "The register lists site-38162453-07. 6549188: The night staff disagreed with the decision and asked the director to leave the gate open. 8362109: When the rain stopped, the younger volunteers carried every box back inside. 8519600: After lunch, visitors could examine the notes next to the window near the staircase. 7650643: One director worried that changing the entrance would make the building harder to find. 90589 2613784 8354785 1036266"
          },
          {
            "ref": "i",
            "text": "The register lists site-38162453-08. 70623: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3571323: The new assistant was patient with callers and always let them explain what had happened. 8231049: People agreed to keep detailed records and come back before the end of the month. 259362 5696596 43701 1304546 2783384 2751150 5997834 5907772 805472 1913816 6051097 3130918 5870307 8771349 7417951 5723898 1016532"
          },
          {
            "ref": "j",
            "text": "The register lists site-38162453-09. 9544480: Older visitors wanted a bench beside the water so they could rest during the walk. 1164768: People agreed to keep detailed records and come back before the end of the month. 8658508: Older visitors wanted a bench beside the water so they could rest during the walk. 4947545 7115479 3097587 6931585 7931835 348534 921396 4264774 739620 6915514 9138607 429343 8527491 6767831 1317753 7261215"
          },
          {
            "ref": "k",
            "text": "The register lists site-38162453-10. 9088820: At first, the application arrived in a sealed envelope that someone left by the main door. 935001: One director worried that changing the entrance would make the building harder to find. 126903: People agreed to keep detailed records and come back before the end of the month. 7936500 117787 6229620 2681761 1950739 2146214 6179420 2870591 6047417 1003530 2657253 1055323 3920713 1291729 5116877 9823161"
          }
        ]
      }
    ],
    "passage_version": "83d7e131ed7a765d0fd6ab8fdf0f7df29060c0450177af60a787e42b108de0f7",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 79,
        "text": "The register lists site-38162453-00, site-38162453-01, site-38162453-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 80,
        "end": 165,
        "text": "3898483: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 166,
        "end": 265,
        "text": "9293415: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 266,
        "end": 359,
        "text": "8881283: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 360,
        "end": 495,
        "text": "4506608 5253229 5015676 7730470 1483431 7366935 6487623 8122859 4993012 3071801 5363855 3673532 3945808 5939035 8969605 2696659 8628177"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 36,
        "text": "The register lists site-38162453-03."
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
        "end": 220,
        "text": "6333628: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 221,
        "end": 319,
        "text": "322205: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 320,
        "end": 452,
        "text": "2510441 6042558 8098158 2744925 5833184 86219 2737325 613364 6990468 3115345 9793654 2830793 9740268 2706705 9687900 9249728 1082048"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 36,
        "text": "The register lists site-38162453-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 37,
        "end": 127,
        "text": "1610227: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 128,
        "end": 226,
        "text": "6842009: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 227,
        "end": 317,
        "text": "3652221: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 318,
        "end": 439,
        "text": "7942257 7852110 4788767 9665754 5023692 3240625 59585 1564020 2299164 1231874 4016291 2580626 61820 435580 285366 8867354"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 36,
        "text": "The register lists site-38162453-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 37,
        "end": 132,
        "text": "3220893: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 133,
        "end": 231,
        "text": "1124415: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 232,
        "end": 330,
        "text": "7933350: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 331,
        "end": 453,
        "text": "965457 639567 5776688 291285 2898162 7504467 4584200 3658288 1963035 2244322 444841 9577855 890897 6692494 2134220 1678735"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 36,
        "text": "The register lists site-38162453-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 37,
        "end": 136,
        "text": "1943204: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 137,
        "end": 237,
        "text": "7391195: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 238,
        "end": 332,
        "text": "9083838: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 333,
        "end": 458,
        "text": "3527595 2788026 5630274 4448276 182240 6880740 5762904 8074518 6374318 4938121 436747 6355452 4151859 4389366 3647848 1167143"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 36,
        "text": "The register lists site-38162453-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 37,
        "end": 132,
        "text": "1024658: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 133,
        "end": 223,
        "text": "4594637: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 224,
        "end": 324,
        "text": "2909481: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 325,
        "end": 459,
        "text": "7932996 7856443 7777119 2372167 7599984 3043689 9428463 4070285 9594847 363992 2402301 9302893 4675277 7543728 1220621 9595954 6025293"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 36,
        "text": "The register lists site-38162453-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 37,
        "end": 135,
        "text": "8372066: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 136,
        "end": 235,
        "text": "6528711: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 236,
        "end": 330,
        "text": "1218327: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 331,
        "end": 444,
        "text": "3482122 250442 3639066 893478 7942712 1322698 9321122 2332778 1369086 5735 551629 9174354 2442154 7815041 5984560"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 36,
        "text": "The register lists site-38162453-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 37,
        "end": 136,
        "text": "6549188: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 137,
        "end": 222,
        "text": "8362109: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 223,
        "end": 316,
        "text": "8519600: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 317,
        "end": 413,
        "text": "7650643: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "start": 414,
        "end": 443,
        "text": "90589 2613784 8354785 1036266"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 36,
        "text": "The register lists site-38162453-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 37,
        "end": 135,
        "text": "70623: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 136,
        "end": 234,
        "text": "3571323: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 235,
        "end": 325,
        "text": "8231049: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 326,
        "end": 457,
        "text": "259362 5696596 43701 1304546 2783384 2751150 5997834 5907772 805472 1913816 6051097 3130918 5870307 8771349 7417951 5723898 1016532"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "start": 0,
        "end": 36,
        "text": "The register lists site-38162453-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "start": 37,
        "end": 128,
        "text": "9544480: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "start": 129,
        "end": 219,
        "text": "1164768: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "start": 220,
        "end": 311,
        "text": "8658508: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "start": 312,
        "end": 435,
        "text": "4947545 7115479 3097587 6931585 7931835 348534 921396 4264774 739620 6915514 9138607 429343 8527491 6767831 1317753 7261215"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "start": 0,
        "end": 36,
        "text": "The register lists site-38162453-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "start": 37,
        "end": 136,
        "text": "9088820: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "start": 137,
        "end": 232,
        "text": "935001: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "start": 233,
        "end": 322,
        "text": "126903: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "start": 323,
        "end": 449,
        "text": "7936500 117787 6229620 2681761 1950739 2146214 6179420 2870591 6047417 1003530 2657253 1055323 3920713 1291729 5116877 9823161"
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
        "correct_answer": "site-38162453-00",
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
        "correct_answer": "site-38162453-01",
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
        "id": "s-457326056015c37b6f212c64d2abd2",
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

### 2026-12-31 04:01:53 +0330 · questions · decoded-response

[Event 36](events/000036-20261231-040153+0330-questions-decoded-response.json)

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
      "prompt": "What site-38162453 detail appears at number 1?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-38162453-00"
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
            "text": "site-38162453-00",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-2",
      "prompt": "What site-38162453 detail appears at number 2?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-38162453-01"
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
            "text": "site-38162453-01",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-3",
      "prompt": "What site-38162453 detail appears at number 3?",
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
            "text": "site-38162453-02",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-4",
      "prompt": "What site-38162453 detail appears at number 4?",
      "justification": "Fixture",
      "family": "REFERENCE_IDENTIFICATION",
      "candidate_id": "s-457326056015c37b6f212c64d2abd2",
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
      "prompt": "What site-38162453 detail appears at number 5?",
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
            "text": "site-38162453-04",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "g",
            "text": "The register lists site-38162453-06",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-6",
      "prompt": "What site-38162453 detail appears at number 6?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "site-38162453-05",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-7",
      "prompt": "What site-38162453 detail appears at number 7?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-38162453-06",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-8",
      "prompt": "What site-38162453 detail appears at number 8?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-38162453-07",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-9",
      "prompt": "What site-38162453 detail appears at number 9?",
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
            "text": "site-38162453-08",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-10",
      "prompt": "What site-38162453 detail appears at number 10?",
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
            "text": "site-38162453-09",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "a",
            "text": "The register lists site-38162453-00, site-38162453-01, site-38162453-alternate",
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

### 2026-12-31 04:01:53 +0330 · questions · validated-response

[Event 37](events/000037-20261231-040153+0330-questions-validated-response.json)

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
      "prompt": "What site-38162453 detail appears at number 1?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-38162453-00"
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
            "text": "site-38162453-00",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-2",
      "prompt": "What site-38162453 detail appears at number 2?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-38162453-01"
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
            "text": "site-38162453-01",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-3",
      "prompt": "What site-38162453 detail appears at number 3?",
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
            "text": "site-38162453-02",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-4",
      "prompt": "What site-38162453 detail appears at number 4?",
      "justification": "Fixture",
      "family": "REFERENCE_IDENTIFICATION",
      "candidate_id": "s-457326056015c37b6f212c64d2abd2",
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
      "prompt": "What site-38162453 detail appears at number 5?",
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
            "text": "site-38162453-04",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "g",
            "text": "The register lists site-38162453-06",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-6",
      "prompt": "What site-38162453 detail appears at number 6?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "site-38162453-05",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-7",
      "prompt": "What site-38162453 detail appears at number 7?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-38162453-06",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-8",
      "prompt": "What site-38162453 detail appears at number 8?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-38162453-07",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-9",
      "prompt": "What site-38162453 detail appears at number 9?",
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
            "text": "site-38162453-08",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-10",
      "prompt": "What site-38162453 detail appears at number 10?",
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
            "text": "site-38162453-09",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "a",
            "text": "The register lists site-38162453-00, site-38162453-01, site-38162453-alternate",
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

### 2026-12-31 04:01:53 +0330 · reference_resolution · reference-spans

[Event 39](events/000039-20261231-040153+0330-reference_resolution-reference-spans.json)

```
{
  "slot": "q-a-4",
  "opportunity_id": "o-04",
  "target_span_id": "s-457326056015c37b6f212c64d2abd2",
  "options": {
    "a": {
      "span_id": "s-82f57e4c7ca910709d3edc1d6e507d",
      "paragraph": "b",
      "text": "The register",
      "sentence_id": "b1",
      "context": null,
      "start": 0,
      "end": 12
    },
    "b": {
      "span_id": "s-b6900718ad74edbec6ba130db62542",
      "paragraph": "b",
      "text": "The cabinet",
      "sentence_id": "b3",
      "context": null,
      "start": 49,
      "end": 60
    },
    "c": {
      "span_id": "s-e297bf7a9efcdd838490b5501fed18",
      "paragraph": "b",
      "text": "the ledger",
      "sentence_id": "b3",
      "context": null,
      "start": 65,
      "end": 75
    },
    "d": {
      "span_id": "s-e990437b0d313e5551d44c667bbce5",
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

### 2026-12-31 04:01:53 +0330 · questions · candidate-validated

[Event 40](events/000040-20261231-040153+0330-questions-candidate-validated.json)

```
{
  "questions": [
    {
      "difficulty": "A2",
      "id": "unit-a02677c2e1d950db41d8b2085a15bfb9",
      "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
      "target_band": "B2",
      "competency": "R02",
      "prompt": "What site-38162453 detail appears at number 1?",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 12
      }
    },
    {
      "difficulty": "B2",
      "id": "unit-358c6485131556bfe4ee63635e99ff0a",
      "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
      "target_band": "B2",
      "competency": "R02",
      "prompt": "What site-38162453 detail appears at number 2?",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 12
      }
    },
    {
      "difficulty": "A2",
      "id": "unit-3fd186f8218673a1f147abb786508d62",
      "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
      "target_band": "B2",
      "competency": "R03",
      "prompt": "What site-38162453 detail appears at number 3?",
      "family": "VOCABULARY_IN_CONTEXT",
      "response": {
        "options": [
          {
            "id": "option-2b0df8aaac3a03ad32371690f1312d93",
            "text": "Detail 3 choice b"
          },
          {
            "id": "option-4aafd09a2d4aeb3bf0accd7295575a40",
            "text": "Detail 3 choice c"
          },
          {
            "id": "option-84302af7f00c5a071098eb9dae08cdfc",
            "text": "Detail 3 choice d"
          },
          {
            "id": "option-e66bf5c038b60b83e6b7b13133569276",
            "text": "Detail 3 choice a"
          }
        ]
      }
    },
    {
      "difficulty": "A2",
      "id": "unit-24c07548cb10624987db5fc1d1259527",
      "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
      "target_band": "B2",
      "competency": "R06",
      "prompt": "In paragraph B, what does “It” refer to?",
      "family": "REFERENCE_IDENTIFICATION",
      "response": {
        "options": [
          {
            "id": "option-6ce572cfb12883d22b02174866514c93",
            "text": "The cabinet"
          },
          {
            "id": "option-8ccdf8f2b1ae46b9832f86015d2753a7",
            "text": "the noticeboard"
          },
          {
            "id": "option-bfd883cea3902d6397150ab3946b0f46",
            "text": "The register"
          },
          {
            "id": "option-f5cb3a031a87941aec2858960f182d37",
            "text": "the ledger"
          }
        ],
        "expression": {
          "id": "expression-c438d248ec5e644ebe0b4bd70a34592a",
          "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
          "paragraph_id": "para-f1fa2d637aaa471b032cfc8b21c5413e",
          "start": 37,
          "end": 39,
          "text": "It"
        }
      }
    },
    {
      "difficulty": "B1",
      "id": "unit-57dbcc1ec8de0dde4dc53eb5c327ac7e",
      "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
      "target_band": "B2",
      "competency": "R01",
      "prompt": "What site-38162453 detail appears at number 5?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-811761563c58b830ba73da824e2e990e",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-a5208472ce0f2289c8bf3ed501225eed",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-ada7bf896a13806ce125d5535552444f",
            "text": "Detail 5 choice a"
          },
          {
            "id": "option-d19cd66eaf0b196908e4b8f0b3719bba",
            "text": "Detail 5 choice d"
          }
        ]
      }
    },
    {
      "difficulty": "B1",
      "task_id": "group-4133202b0321420488c2c346d18db726",
      "id": "unit-22de9b28ab5d04b510179a19a93870ab",
      "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
      "target_band": "B2",
      "competency": "R04",
      "prompt": "What site-38162453 detail appears at number 6?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-4133202b0321420488c2c346d18db726"
      }
    },
    {
      "difficulty": "B2",
      "task_id": "group-4133202b0321420488c2c346d18db726",
      "id": "unit-3f73fc2339e481854ca70ade5fac00f9",
      "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
      "target_band": "B2",
      "competency": "R08",
      "prompt": "What site-38162453 detail appears at number 7?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-4133202b0321420488c2c346d18db726"
      }
    },
    {
      "difficulty": "C2",
      "task_id": "group-4133202b0321420488c2c346d18db726",
      "id": "unit-3dcf0876206b792c9e19cf4ff9dc8942",
      "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
      "target_band": "B2",
      "competency": "R05",
      "prompt": "What site-38162453 detail appears at number 8?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-4133202b0321420488c2c346d18db726"
      }
    },
    {
      "difficulty": "C1",
      "id": "unit-515d1c729ea85918bb96840e016e0979",
      "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
      "target_band": "B2",
      "competency": "R07",
      "prompt": "What site-38162453 detail appears at number 9?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-cbf74290256011aed74c3e7718e02944",
            "text": "Detail 9 choice b"
          },
          {
            "id": "option-ddb3975957856c32b65cc9570157df52",
            "text": "Detail 9 choice a"
          },
          {
            "id": "option-e041102745c102772930e4913f4fd225",
            "text": "Detail 9 choice c"
          },
          {
            "id": "option-e83042739f03d23c979d4f298ae8c252",
            "text": "Detail 9 choice d"
          }
        ]
      }
    },
    {
      "difficulty": "C2",
      "id": "unit-ecc0b7080a46023f9f786039d4f67196",
      "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
      "target_band": "B2",
      "competency": "R09",
      "prompt": "What site-38162453 detail appears at number 10?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-14a8ffe4fefa6100ac1a4534dc6f2101",
            "text": "Detail 10 choice c"
          },
          {
            "id": "option-2eb53d9a9a441522c5663fd9a88623fb",
            "text": "Detail 10 choice a"
          },
          {
            "id": "option-81d38c476d99d29725f211b5a806b91e",
            "text": "Detail 10 choice b"
          },
          {
            "id": "option-bcca2533c5c1a7f34063bb666d60ffe7",
            "text": "Detail 10 choice d"
          }
        ]
      }
    }
  ],
  "author_answers": [
    {
      "unit_id": "unit-a02677c2e1d950db41d8b2085a15bfb9",
      "answer": [
        "site-38162453-00"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-c2b1cee422e283fd5b82ce03fb2af832",
            "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
            "paragraph_id": "para-84414db93b00a4392b6459e43481e49c",
            "start": 19,
            "end": 35,
            "text": "site-38162453-00"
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
      "unit_id": "unit-358c6485131556bfe4ee63635e99ff0a",
      "answer": [
        "site-38162453-01"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-e7c97d19b31ef77ab07e546617cf9464",
            "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
            "paragraph_id": "para-84414db93b00a4392b6459e43481e49c",
            "start": 37,
            "end": 53,
            "text": "site-38162453-01"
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
      "unit_id": "unit-3fd186f8218673a1f147abb786508d62",
      "answer": "option-e66bf5c038b60b83e6b7b13133569276",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-ce314d55ece3427f6b7520bada556d63",
            "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
            "paragraph_id": "para-958d7ebf23585a7b964b2bf75d771881",
            "start": 19,
            "end": 35,
            "text": "site-38162453-02"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-24c07548cb10624987db5fc1d1259527",
      "answer": "option-bfd883cea3902d6397150ab3946b0f46",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "expression-c438d248ec5e644ebe0b4bd70a34592a",
            "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
            "paragraph_id": "para-f1fa2d637aaa471b032cfc8b21c5413e",
            "start": 37,
            "end": 39,
            "text": "It"
          },
          {
            "id": "option-bfd883cea3902d6397150ab3946b0f46",
            "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
            "paragraph_id": "para-f1fa2d637aaa471b032cfc8b21c5413e",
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
      "unit_id": "unit-57dbcc1ec8de0dde4dc53eb5c327ac7e",
      "answer": "option-ada7bf896a13806ce125d5535552444f",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-62303bae4e60e3d240eed92cf02cd479",
            "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
            "paragraph_id": "para-64c07b43b995656ea7358f388164b150",
            "start": 19,
            "end": 35,
            "text": "site-38162453-04"
          },
          {
            "id": "span-dfc836349de6b6d86ba4a4789af4eff0",
            "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
            "paragraph_id": "para-89cb205c9d9bd778f49a9585383cfb37",
            "start": 0,
            "end": 35,
            "text": "The register lists site-38162453-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-22de9b28ab5d04b510179a19a93870ab",
      "answer": "option-f36a0f66f40b7b47f7717580e2d7a9cd",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-1bcf06b7cc87dbac24caea15a9fcc48c",
            "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
            "paragraph_id": "para-cf615cdbeafc615ef010a123012f4006",
            "start": 19,
            "end": 35,
            "text": "site-38162453-05"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-3f73fc2339e481854ca70ade5fac00f9",
      "answer": "option-01ee56607570297b7c072af18bd6558b",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-1c3788166cb0ab25575848626449e502",
            "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
            "paragraph_id": "para-89cb205c9d9bd778f49a9585383cfb37",
            "start": 19,
            "end": 35,
            "text": "site-38162453-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-3dcf0876206b792c9e19cf4ff9dc8942",
      "answer": "option-d3d7ffd3bcf69d56600b6cb2687bae34",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-fefe9847fc7073be72d0644101c9cc98",
            "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
            "paragraph_id": "para-0364a9cec69af9d692c448b76d9fff1d",
            "start": 19,
            "end": 35,
            "text": "site-38162453-07"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-515d1c729ea85918bb96840e016e0979",
      "answer": "option-ddb3975957856c32b65cc9570157df52",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-4b27428c59afcf41fb93d43b9a289778",
            "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
            "paragraph_id": "para-0314b330cecd536657505dded584040a",
            "start": 19,
            "end": 35,
            "text": "site-38162453-08"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-ecc0b7080a46023f9f786039d4f67196",
      "answer": "option-2eb53d9a9a441522c5663fd9a88623fb",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-0f0e28e05792d86b6448cbdddf3c4db6",
            "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
            "paragraph_id": "para-a01b2b8332cbb704682973752342bce6",
            "start": 19,
            "end": 35,
            "text": "site-38162453-09"
          },
          {
            "id": "span-126a24af25ff63b31a6bd4d5f58746f6",
            "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
            "paragraph_id": "para-84414db93b00a4392b6459e43481e49c",
            "start": 0,
            "end": 78,
            "text": "The register lists site-38162453-00, site-38162453-01, site-38162453-alternate"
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
      "id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
      "ordinal": 1,
      "target_band": "B2",
      "genre": "formal_correspondence",
      "topic": "public services",
      "reading_purpose": "correspondence",
      "title": "site-38162453",
      "word_count": 748,
      "paragraphs": [
        {
          "id": "para-84414db93b00a4392b6459e43481e49c",
          "text": "The register lists site-38162453-00, site-38162453-01, site-38162453-alternate. 3898483: When the rain stopped, the younger volunteers carried every box back inside. 9293415: The night staff disagreed with the decision and asked the director to leave the gate open. 8881283: A month earlier, these changes would have seemed impossible to everyone in the room. 4506608 5253229 5015676 7730470 1483431 7366935 6487623 8122859 4993012 3071801 5363855 3673532 3945808 5939035 8969605 2696659 8628177"
        },
        {
          "id": "para-f1fa2d637aaa471b032cfc8b21c5413e",
          "text": "The register lists site-38162453-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 6333628: Several neighbours hoped to share the equipment, although the old timetable made that hard. 322205: The night staff disagreed with the decision and asked the director to leave the gate open. 2510441 6042558 8098158 2744925 5833184 86219 2737325 613364 6990468 3115345 9793654 2830793 9740268 2706705 9687900 9249728 1082048"
        },
        {
          "id": "para-958d7ebf23585a7b964b2bf75d771881",
          "text": "The register lists site-38162453-02. 1610227: People agreed to keep detailed records and come back before the end of the month. 6842009: The new assistant was patient with callers and always let them explain what had happened. 3652221: People agreed to keep detailed records and come back before the end of the month. 7942257 7852110 4788767 9665754 5023692 3240625 59585 1564020 2299164 1231874 4016291 2580626 61820 435580 285366 8867354"
        },
        {
          "id": "para-ab06e4e0cf747b57e732ad0c2370f5f7",
          "text": "The register lists site-38162453-03. 3220893: The group met without a formal chair, since nobody had offered to lead the discussion. 1124415: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 7933350: The new assistant was patient with callers and always let them explain what had happened. 965457 639567 5776688 291285 2898162 7504467 4584200 3658288 1963035 2244322 444841 9577855 890897 6692494 2134220 1678735"
        },
        {
          "id": "para-64c07b43b995656ea7358f388164b150",
          "text": "The register lists site-38162453-04. 1943204: At first, the application arrived in a sealed envelope that someone left by the main door. 7391195: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9083838: Once the shelves were empty, people brought the books down to the tram stop together. 3527595 2788026 5630274 4448276 182240 6880740 5762904 8074518 6374318 4938121 436747 6355452 4151859 4389366 3647848 1167143"
        },
        {
          "id": "para-cf615cdbeafc615ef010a123012f4006",
          "text": "The register lists site-38162453-05. 1024658: The group met without a formal chair, since nobody had offered to lead the discussion. 4594637: During the second visit, each child received a card with a picture of the garden. 2909481: Several neighbours hoped to share the equipment, although the old timetable made that hard. 7932996 7856443 7777119 2372167 7599984 3043689 9428463 4070285 9594847 363992 2402301 9302893 4675277 7543728 1220621 9595954 6025293"
        },
        {
          "id": "para-89cb205c9d9bd778f49a9585383cfb37",
          "text": "The register lists site-38162453-06. 8372066: The new assistant was patient with callers and always let them explain what had happened. 6528711: The night staff disagreed with the decision and asked the director to leave the gate open. 1218327: Once the shelves were empty, people brought the books down to the tram stop together. 3482122 250442 3639066 893478 7942712 1322698 9321122 2332778 1369086 5735 551629 9174354 2442154 7815041 5984560"
        },
        {
          "id": "para-0364a9cec69af9d692c448b76d9fff1d",
          "text": "The register lists site-38162453-07. 6549188: The night staff disagreed with the decision and asked the director to leave the gate open. 8362109: When the rain stopped, the younger volunteers carried every box back inside. 8519600: After lunch, visitors could examine the notes next to the window near the staircase. 7650643: One director worried that changing the entrance would make the building harder to find. 90589 2613784 8354785 1036266"
        },
        {
          "id": "para-0314b330cecd536657505dded584040a",
          "text": "The register lists site-38162453-08. 70623: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3571323: The new assistant was patient with callers and always let them explain what had happened. 8231049: People agreed to keep detailed records and come back before the end of the month. 259362 5696596 43701 1304546 2783384 2751150 5997834 5907772 805472 1913816 6051097 3130918 5870307 8771349 7417951 5723898 1016532"
        },
        {
          "id": "para-a01b2b8332cbb704682973752342bce6",
          "text": "The register lists site-38162453-09. 9544480: Older visitors wanted a bench beside the water so they could rest during the walk. 1164768: People agreed to keep detailed records and come back before the end of the month. 8658508: Older visitors wanted a bench beside the water so they could rest during the walk. 4947545 7115479 3097587 6931585 7931835 348534 921396 4264774 739620 6915514 9138607 429343 8527491 6767831 1317753 7261215"
        },
        {
          "id": "para-003758b62488822c61a07d501b589d74",
          "text": "The register lists site-38162453-10. 9088820: At first, the application arrived in a sealed envelope that someone left by the main door. 935001: One director worried that changing the entrance would make the building harder to find. 126903: People agreed to keep detailed records and come back before the end of the month. 7936500 117787 6229620 2681761 1950739 2146214 6179420 2870591 6047417 1003530 2657253 1055323 3920713 1291729 5116877 9823161"
        }
      ]
    }
  ],
  "allocation_slots": {
    "q-a-1": {
      "question_id": "unit-a02677c2e1d950db41d8b2085a15bfb9",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-2": {
      "question_id": "unit-358c6485131556bfe4ee63635e99ff0a",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-3": {
      "question_id": "unit-3fd186f8218673a1f147abb786508d62",
      "reading_operation": "Use surrounding language to determine the intended sense of a word or phrase."
    },
    "q-a-4": {
      "question_id": "unit-24c07548cb10624987db5fc1d1259527",
      "reading_operation": "Resolve a referring expression or interpret a cohesive link."
    },
    "q-a-5": {
      "question_id": "unit-57dbcc1ec8de0dde4dc53eb5c327ac7e",
      "reading_operation": "Identify the main message or summarize the text as a whole."
    },
    "q-a-6": {
      "question_id": "unit-22de9b28ab5d04b510179a19a93870ab",
      "reading_operation": "Derive a warranted implication from textual clues."
    },
    "q-a-7": {
      "question_id": "unit-3f73fc2339e481854ca70ade5fac00f9",
      "reading_operation": "Explain the relationship between a claim, reason, and evidence using the text."
    },
    "q-a-8": {
      "question_id": "unit-3dcf0876206b792c9e19cf4ff9dc8942",
      "reading_operation": "Identify the function, order, or relationship of parts of the discourse."
    },
    "q-a-9": {
      "question_id": "unit-515d1c729ea85918bb96840e016e0979",
      "reading_operation": "Identify the author's position or communicative intent from textual evidence."
    },
    "q-a-10": {
      "question_id": "unit-ecc0b7080a46023f9f786039d4f67196",
      "reading_operation": "Integrate information from separated parts of the same passage into a single supported interpretation."
    }
  }
}
```

### 2026-12-31 04:01:54 +0330 · reference_resolution · reference-spans

[Event 65](events/000065-20261231-040154+0330-reference_resolution-reference-spans.json)

```
{
  "slot": "q-a-4",
  "opportunity_id": "o-04",
  "target_span_id": "s-457326056015c37b6f212c64d2abd2",
  "options": {
    "a": {
      "span_id": "s-82f57e4c7ca910709d3edc1d6e507d",
      "paragraph": "b",
      "text": "The register",
      "sentence_id": "b1",
      "context": null,
      "start": 0,
      "end": 12
    },
    "b": {
      "span_id": "s-b6900718ad74edbec6ba130db62542",
      "paragraph": "b",
      "text": "The cabinet",
      "sentence_id": "b3",
      "context": null,
      "start": 49,
      "end": 60
    },
    "c": {
      "span_id": "s-e297bf7a9efcdd838490b5501fed18",
      "paragraph": "b",
      "text": "the ledger",
      "sentence_id": "b3",
      "context": null,
      "start": 65,
      "end": 75
    },
    "d": {
      "span_id": "s-e990437b0d313e5551d44c667bbce5",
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

### 2026-12-31 04:01:54 +0330 · questions · candidate-validated

[Event 66](events/000066-20261231-040154+0330-questions-candidate-validated.json)

```
{
  "questions": [
    {
      "difficulty": "A2",
      "id": "unit-a02677c2e1d950db41d8b2085a15bfb9",
      "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
      "target_band": "B2",
      "competency": "R02",
      "prompt": "What site-38162453 detail appears at number 1? Give the full detail on attempt 1.",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 12
      }
    },
    {
      "difficulty": "B2",
      "id": "unit-358c6485131556bfe4ee63635e99ff0a",
      "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
      "target_band": "B2",
      "competency": "R02",
      "prompt": "What site-38162453 detail appears at number 2?",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 12
      }
    },
    {
      "difficulty": "A2",
      "id": "unit-3fd186f8218673a1f147abb786508d62",
      "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
      "target_band": "B2",
      "competency": "R03",
      "prompt": "What site-38162453 detail appears at number 3?",
      "family": "VOCABULARY_IN_CONTEXT",
      "response": {
        "options": [
          {
            "id": "option-2b0df8aaac3a03ad32371690f1312d93",
            "text": "Detail 3 choice b"
          },
          {
            "id": "option-4aafd09a2d4aeb3bf0accd7295575a40",
            "text": "Detail 3 choice c"
          },
          {
            "id": "option-84302af7f00c5a071098eb9dae08cdfc",
            "text": "Detail 3 choice d"
          },
          {
            "id": "option-e66bf5c038b60b83e6b7b13133569276",
            "text": "Detail 3 choice a"
          }
        ]
      }
    },
    {
      "difficulty": "A2",
      "id": "unit-24c07548cb10624987db5fc1d1259527",
      "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
      "target_band": "B2",
      "competency": "R06",
      "prompt": "In paragraph B, what does “It” refer to?",
      "family": "REFERENCE_IDENTIFICATION",
      "response": {
        "options": [
          {
            "id": "option-6ce572cfb12883d22b02174866514c93",
            "text": "The cabinet"
          },
          {
            "id": "option-8ccdf8f2b1ae46b9832f86015d2753a7",
            "text": "the noticeboard"
          },
          {
            "id": "option-bfd883cea3902d6397150ab3946b0f46",
            "text": "The register"
          },
          {
            "id": "option-f5cb3a031a87941aec2858960f182d37",
            "text": "the ledger"
          }
        ],
        "expression": {
          "id": "expression-c438d248ec5e644ebe0b4bd70a34592a",
          "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
          "paragraph_id": "para-f1fa2d637aaa471b032cfc8b21c5413e",
          "start": 37,
          "end": 39,
          "text": "It"
        }
      }
    },
    {
      "difficulty": "B1",
      "id": "unit-57dbcc1ec8de0dde4dc53eb5c327ac7e",
      "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
      "target_band": "B2",
      "competency": "R01",
      "prompt": "What site-38162453 detail appears at number 5?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-811761563c58b830ba73da824e2e990e",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-a5208472ce0f2289c8bf3ed501225eed",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-ada7bf896a13806ce125d5535552444f",
            "text": "Detail 5 choice a"
          },
          {
            "id": "option-d19cd66eaf0b196908e4b8f0b3719bba",
            "text": "Detail 5 choice d"
          }
        ]
      }
    },
    {
      "difficulty": "B1",
      "task_id": "group-4133202b0321420488c2c346d18db726",
      "id": "unit-22de9b28ab5d04b510179a19a93870ab",
      "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
      "target_band": "B2",
      "competency": "R04",
      "prompt": "What site-38162453 detail appears at number 6?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-4133202b0321420488c2c346d18db726"
      }
    },
    {
      "difficulty": "B2",
      "task_id": "group-4133202b0321420488c2c346d18db726",
      "id": "unit-3f73fc2339e481854ca70ade5fac00f9",
      "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
      "target_band": "B2",
      "competency": "R08",
      "prompt": "What site-38162453 detail appears at number 7?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-4133202b0321420488c2c346d18db726"
      }
    },
    {
      "difficulty": "C2",
      "task_id": "group-4133202b0321420488c2c346d18db726",
      "id": "unit-3dcf0876206b792c9e19cf4ff9dc8942",
      "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
      "target_band": "B2",
      "competency": "R05",
      "prompt": "What site-38162453 detail appears at number 8?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-4133202b0321420488c2c346d18db726"
      }
    },
    {
      "difficulty": "C1",
      "id": "unit-515d1c729ea85918bb96840e016e0979",
      "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
      "target_band": "B2",
      "competency": "R07",
      "prompt": "What site-38162453 detail appears at number 9?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-cbf74290256011aed74c3e7718e02944",
            "text": "Detail 9 choice b"
          },
          {
            "id": "option-ddb3975957856c32b65cc9570157df52",
            "text": "Detail 9 choice a"
          },
          {
            "id": "option-e041102745c102772930e4913f4fd225",
            "text": "Detail 9 choice c"
          },
          {
            "id": "option-e83042739f03d23c979d4f298ae8c252",
            "text": "Detail 9 choice d"
          }
        ]
      }
    },
    {
      "difficulty": "C2",
      "id": "unit-ecc0b7080a46023f9f786039d4f67196",
      "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
      "target_band": "B2",
      "competency": "R09",
      "prompt": "What site-38162453 detail appears at number 10?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-14a8ffe4fefa6100ac1a4534dc6f2101",
            "text": "Detail 10 choice c"
          },
          {
            "id": "option-2eb53d9a9a441522c5663fd9a88623fb",
            "text": "Detail 10 choice a"
          },
          {
            "id": "option-81d38c476d99d29725f211b5a806b91e",
            "text": "Detail 10 choice b"
          },
          {
            "id": "option-bcca2533c5c1a7f34063bb666d60ffe7",
            "text": "Detail 10 choice d"
          }
        ]
      }
    }
  ],
  "author_answers": [
    {
      "unit_id": "unit-a02677c2e1d950db41d8b2085a15bfb9",
      "answer": [
        "site-38162453-00"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-c2b1cee422e283fd5b82ce03fb2af832",
            "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
            "paragraph_id": "para-84414db93b00a4392b6459e43481e49c",
            "start": 19,
            "end": 35,
            "text": "site-38162453-00"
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
      "unit_id": "unit-358c6485131556bfe4ee63635e99ff0a",
      "answer": [
        "site-38162453-01"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-e7c97d19b31ef77ab07e546617cf9464",
            "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
            "paragraph_id": "para-84414db93b00a4392b6459e43481e49c",
            "start": 37,
            "end": 53,
            "text": "site-38162453-01"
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
      "unit_id": "unit-3fd186f8218673a1f147abb786508d62",
      "answer": "option-e66bf5c038b60b83e6b7b13133569276",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-ce314d55ece3427f6b7520bada556d63",
            "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
            "paragraph_id": "para-958d7ebf23585a7b964b2bf75d771881",
            "start": 19,
            "end": 35,
            "text": "site-38162453-02"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-24c07548cb10624987db5fc1d1259527",
      "answer": "option-bfd883cea3902d6397150ab3946b0f46",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "expression-c438d248ec5e644ebe0b4bd70a34592a",
            "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
            "paragraph_id": "para-f1fa2d637aaa471b032cfc8b21c5413e",
            "start": 37,
            "end": 39,
            "text": "It"
          },
          {
            "id": "option-bfd883cea3902d6397150ab3946b0f46",
            "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
            "paragraph_id": "para-f1fa2d637aaa471b032cfc8b21c5413e",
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
      "unit_id": "unit-57dbcc1ec8de0dde4dc53eb5c327ac7e",
      "answer": "option-ada7bf896a13806ce125d5535552444f",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-62303bae4e60e3d240eed92cf02cd479",
            "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
            "paragraph_id": "para-64c07b43b995656ea7358f388164b150",
            "start": 19,
            "end": 35,
            "text": "site-38162453-04"
          },
          {
            "id": "span-dfc836349de6b6d86ba4a4789af4eff0",
            "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
            "paragraph_id": "para-89cb205c9d9bd778f49a9585383cfb37",
            "start": 0,
            "end": 35,
            "text": "The register lists site-38162453-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-22de9b28ab5d04b510179a19a93870ab",
      "answer": "option-f36a0f66f40b7b47f7717580e2d7a9cd",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-1bcf06b7cc87dbac24caea15a9fcc48c",
            "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
            "paragraph_id": "para-cf615cdbeafc615ef010a123012f4006",
            "start": 19,
            "end": 35,
            "text": "site-38162453-05"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-3f73fc2339e481854ca70ade5fac00f9",
      "answer": "option-01ee56607570297b7c072af18bd6558b",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-1c3788166cb0ab25575848626449e502",
            "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
            "paragraph_id": "para-89cb205c9d9bd778f49a9585383cfb37",
            "start": 19,
            "end": 35,
            "text": "site-38162453-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-3dcf0876206b792c9e19cf4ff9dc8942",
      "answer": "option-d3d7ffd3bcf69d56600b6cb2687bae34",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-fefe9847fc7073be72d0644101c9cc98",
            "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
            "paragraph_id": "para-0364a9cec69af9d692c448b76d9fff1d",
            "start": 19,
            "end": 35,
            "text": "site-38162453-07"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-515d1c729ea85918bb96840e016e0979",
      "answer": "option-ddb3975957856c32b65cc9570157df52",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-4b27428c59afcf41fb93d43b9a289778",
            "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
            "paragraph_id": "para-0314b330cecd536657505dded584040a",
            "start": 19,
            "end": 35,
            "text": "site-38162453-08"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-ecc0b7080a46023f9f786039d4f67196",
      "answer": "option-2eb53d9a9a441522c5663fd9a88623fb",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-0f0e28e05792d86b6448cbdddf3c4db6",
            "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
            "paragraph_id": "para-a01b2b8332cbb704682973752342bce6",
            "start": 19,
            "end": 35,
            "text": "site-38162453-09"
          },
          {
            "id": "span-126a24af25ff63b31a6bd4d5f58746f6",
            "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
            "paragraph_id": "para-84414db93b00a4392b6459e43481e49c",
            "start": 0,
            "end": 78,
            "text": "The register lists site-38162453-00, site-38162453-01, site-38162453-alternate"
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
      "id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
      "ordinal": 1,
      "target_band": "B2",
      "genre": "formal_correspondence",
      "topic": "public services",
      "reading_purpose": "correspondence",
      "title": "site-38162453",
      "word_count": 748,
      "paragraphs": [
        {
          "id": "para-84414db93b00a4392b6459e43481e49c",
          "text": "The register lists site-38162453-00, site-38162453-01, site-38162453-alternate. 3898483: When the rain stopped, the younger volunteers carried every box back inside. 9293415: The night staff disagreed with the decision and asked the director to leave the gate open. 8881283: A month earlier, these changes would have seemed impossible to everyone in the room. 4506608 5253229 5015676 7730470 1483431 7366935 6487623 8122859 4993012 3071801 5363855 3673532 3945808 5939035 8969605 2696659 8628177"
        },
        {
          "id": "para-f1fa2d637aaa471b032cfc8b21c5413e",
          "text": "The register lists site-38162453-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 6333628: Several neighbours hoped to share the equipment, although the old timetable made that hard. 322205: The night staff disagreed with the decision and asked the director to leave the gate open. 2510441 6042558 8098158 2744925 5833184 86219 2737325 613364 6990468 3115345 9793654 2830793 9740268 2706705 9687900 9249728 1082048"
        },
        {
          "id": "para-958d7ebf23585a7b964b2bf75d771881",
          "text": "The register lists site-38162453-02. 1610227: People agreed to keep detailed records and come back before the end of the month. 6842009: The new assistant was patient with callers and always let them explain what had happened. 3652221: People agreed to keep detailed records and come back before the end of the month. 7942257 7852110 4788767 9665754 5023692 3240625 59585 1564020 2299164 1231874 4016291 2580626 61820 435580 285366 8867354"
        },
        {
          "id": "para-ab06e4e0cf747b57e732ad0c2370f5f7",
          "text": "The register lists site-38162453-03. 3220893: The group met without a formal chair, since nobody had offered to lead the discussion. 1124415: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 7933350: The new assistant was patient with callers and always let them explain what had happened. 965457 639567 5776688 291285 2898162 7504467 4584200 3658288 1963035 2244322 444841 9577855 890897 6692494 2134220 1678735"
        },
        {
          "id": "para-64c07b43b995656ea7358f388164b150",
          "text": "The register lists site-38162453-04. 1943204: At first, the application arrived in a sealed envelope that someone left by the main door. 7391195: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9083838: Once the shelves were empty, people brought the books down to the tram stop together. 3527595 2788026 5630274 4448276 182240 6880740 5762904 8074518 6374318 4938121 436747 6355452 4151859 4389366 3647848 1167143"
        },
        {
          "id": "para-cf615cdbeafc615ef010a123012f4006",
          "text": "The register lists site-38162453-05. 1024658: The group met without a formal chair, since nobody had offered to lead the discussion. 4594637: During the second visit, each child received a card with a picture of the garden. 2909481: Several neighbours hoped to share the equipment, although the old timetable made that hard. 7932996 7856443 7777119 2372167 7599984 3043689 9428463 4070285 9594847 363992 2402301 9302893 4675277 7543728 1220621 9595954 6025293"
        },
        {
          "id": "para-89cb205c9d9bd778f49a9585383cfb37",
          "text": "The register lists site-38162453-06. 8372066: The new assistant was patient with callers and always let them explain what had happened. 6528711: The night staff disagreed with the decision and asked the director to leave the gate open. 1218327: Once the shelves were empty, people brought the books down to the tram stop together. 3482122 250442 3639066 893478 7942712 1322698 9321122 2332778 1369086 5735 551629 9174354 2442154 7815041 5984560"
        },
        {
          "id": "para-0364a9cec69af9d692c448b76d9fff1d",
          "text": "The register lists site-38162453-07. 6549188: The night staff disagreed with the decision and asked the director to leave the gate open. 8362109: When the rain stopped, the younger volunteers carried every box back inside. 8519600: After lunch, visitors could examine the notes next to the window near the staircase. 7650643: One director worried that changing the entrance would make the building harder to find. 90589 2613784 8354785 1036266"
        },
        {
          "id": "para-0314b330cecd536657505dded584040a",
          "text": "The register lists site-38162453-08. 70623: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3571323: The new assistant was patient with callers and always let them explain what had happened. 8231049: People agreed to keep detailed records and come back before the end of the month. 259362 5696596 43701 1304546 2783384 2751150 5997834 5907772 805472 1913816 6051097 3130918 5870307 8771349 7417951 5723898 1016532"
        },
        {
          "id": "para-a01b2b8332cbb704682973752342bce6",
          "text": "The register lists site-38162453-09. 9544480: Older visitors wanted a bench beside the water so they could rest during the walk. 1164768: People agreed to keep detailed records and come back before the end of the month. 8658508: Older visitors wanted a bench beside the water so they could rest during the walk. 4947545 7115479 3097587 6931585 7931835 348534 921396 4264774 739620 6915514 9138607 429343 8527491 6767831 1317753 7261215"
        },
        {
          "id": "para-003758b62488822c61a07d501b589d74",
          "text": "The register lists site-38162453-10. 9088820: At first, the application arrived in a sealed envelope that someone left by the main door. 935001: One director worried that changing the entrance would make the building harder to find. 126903: People agreed to keep detailed records and come back before the end of the month. 7936500 117787 6229620 2681761 1950739 2146214 6179420 2870591 6047417 1003530 2657253 1055323 3920713 1291729 5116877 9823161"
        }
      ]
    }
  ],
  "allocation_slots": {
    "q-a-1": {
      "question_id": "unit-a02677c2e1d950db41d8b2085a15bfb9",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-2": {
      "question_id": "unit-358c6485131556bfe4ee63635e99ff0a",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-3": {
      "question_id": "unit-3fd186f8218673a1f147abb786508d62",
      "reading_operation": "Use surrounding language to determine the intended sense of a word or phrase."
    },
    "q-a-4": {
      "question_id": "unit-24c07548cb10624987db5fc1d1259527",
      "reading_operation": "Resolve a referring expression or interpret a cohesive link."
    },
    "q-a-5": {
      "question_id": "unit-57dbcc1ec8de0dde4dc53eb5c327ac7e",
      "reading_operation": "Identify the main message or summarize the text as a whole."
    },
    "q-a-6": {
      "question_id": "unit-22de9b28ab5d04b510179a19a93870ab",
      "reading_operation": "Derive a warranted implication from textual clues."
    },
    "q-a-7": {
      "question_id": "unit-3f73fc2339e481854ca70ade5fac00f9",
      "reading_operation": "Explain the relationship between a claim, reason, and evidence using the text."
    },
    "q-a-8": {
      "question_id": "unit-3dcf0876206b792c9e19cf4ff9dc8942",
      "reading_operation": "Identify the function, order, or relationship of parts of the discourse."
    },
    "q-a-9": {
      "question_id": "unit-515d1c729ea85918bb96840e016e0979",
      "reading_operation": "Identify the author's position or communicative intent from textual evidence."
    },
    "q-a-10": {
      "question_id": "unit-ecc0b7080a46023f9f786039d4f67196",
      "reading_operation": "Integrate information from separated parts of the same passage into a single supported interpretation."
    }
  }
}
```

## Independent answers

### 2026-12-31 04:01:53 +0330 · review · independent-answers

[Event 53](events/000053-20261231-040153+0330-review-independent-answers.json)

```
[
  {
    "unit_id": "unit-a02677c2e1d950db41d8b2085a15bfb9",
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
      "site-38162453-00"
    ],
    "key_agreement": false,
    "evidence_validation": "unavailable"
  },
  {
    "unit_id": "unit-358c6485131556bfe4ee63635e99ff0a",
    "answer": "site-38162453-01",
    "evidence": {
      "anchors": [
        {
          "id": "span-61805524623ffbc4d944662ab3a633b9",
          "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
          "paragraph_id": "para-84414db93b00a4392b6459e43481e49c",
          "start": 37,
          "end": 53,
          "text": "site-38162453-01"
        }
      ],
      "searched_paragraph_ids": [],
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
      "site-38162453-01"
    ],
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-3fd186f8218673a1f147abb786508d62",
    "answer": "option-e66bf5c038b60b83e6b7b13133569276",
    "evidence": {
      "anchors": [
        {
          "id": "span-d7c435b6b2b1f2525cb3b2f19d3e431d",
          "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
          "paragraph_id": "para-958d7ebf23585a7b964b2bf75d771881",
          "start": 19,
          "end": 35,
          "text": "site-38162453-02"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-e66bf5c038b60b83e6b7b13133569276",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a.",
        "distractor_check": null
      },
      {
        "option": "option-2b0df8aaac3a03ad32371690f1312d93",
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
        "option": "option-4aafd09a2d4aeb3bf0accd7295575a40",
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
        "option": "option-84302af7f00c5a071098eb9dae08cdfc",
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
    "author_answer": "option-e66bf5c038b60b83e6b7b13133569276",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-24c07548cb10624987db5fc1d1259527",
    "answer": "option-bfd883cea3902d6397150ab3946b0f46",
    "evidence": {
      "anchors": [
        {
          "id": "expression-c438d248ec5e644ebe0b4bd70a34592a",
          "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
          "paragraph_id": "para-f1fa2d637aaa471b032cfc8b21c5413e",
          "start": 37,
          "end": 39,
          "text": "It"
        },
        {
          "id": "option-bfd883cea3902d6397150ab3946b0f46",
          "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
          "paragraph_id": "para-f1fa2d637aaa471b032cfc8b21c5413e",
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
        "option": "option-bfd883cea3902d6397150ab3946b0f46",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a.",
        "distractor_check": null
      },
      {
        "option": "option-6ce572cfb12883d22b02174866514c93",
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
        "option": "option-f5cb3a031a87941aec2858960f182d37",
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
        "option": "option-8ccdf8f2b1ae46b9832f86015d2753a7",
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
    "author_answer": "option-bfd883cea3902d6397150ab3946b0f46",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-57dbcc1ec8de0dde4dc53eb5c327ac7e",
    "answer": "option-ada7bf896a13806ce125d5535552444f",
    "evidence": {
      "anchors": [
        {
          "id": "span-9a6eb740f3287860cfbb9a22a34be321",
          "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
          "paragraph_id": "para-64c07b43b995656ea7358f388164b150",
          "start": 19,
          "end": 35,
          "text": "site-38162453-04"
        },
        {
          "id": "span-bfe9a89d5058a79e9b55f71b76a7c94b",
          "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
          "paragraph_id": "para-89cb205c9d9bd778f49a9585383cfb37",
          "start": 0,
          "end": 35,
          "text": "The register lists site-38162453-06"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-ada7bf896a13806ce125d5535552444f",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a.",
        "distractor_check": null
      },
      {
        "option": "option-811761563c58b830ba73da824e2e990e",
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
        "option": "option-a5208472ce0f2289c8bf3ed501225eed",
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
        "option": "option-d19cd66eaf0b196908e4b8f0b3719bba",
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
    "author_answer": "option-ada7bf896a13806ce125d5535552444f",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-22de9b28ab5d04b510179a19a93870ab",
    "answer": "option-f36a0f66f40b7b47f7717580e2d7a9cd",
    "evidence": {
      "anchors": [
        {
          "id": "span-79847713f325e7f1a9d977c5a194a0f3",
          "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
          "paragraph_id": "para-cf615cdbeafc615ef010a123012f4006",
          "start": 19,
          "end": 35,
          "text": "site-38162453-05"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-affb084c32297cd33e05236eadfa16a9",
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
        "option": "option-f36a0f66f40b7b47f7717580e2d7a9cd",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b.",
        "distractor_check": null
      },
      {
        "option": "option-01ee56607570297b7c072af18bd6558b",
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
        "option": "option-d3d7ffd3bcf69d56600b6cb2687bae34",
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
    "author_answer": "option-f36a0f66f40b7b47f7717580e2d7a9cd",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-3f73fc2339e481854ca70ade5fac00f9",
    "answer": "option-01ee56607570297b7c072af18bd6558b",
    "evidence": {
      "anchors": [
        {
          "id": "span-5206998986c47a06c897948b51a043e3",
          "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
          "paragraph_id": "para-89cb205c9d9bd778f49a9585383cfb37",
          "start": 19,
          "end": 35,
          "text": "site-38162453-06"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-affb084c32297cd33e05236eadfa16a9",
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
        "option": "option-f36a0f66f40b7b47f7717580e2d7a9cd",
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
        "option": "option-01ee56607570297b7c072af18bd6558b",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c.",
        "distractor_check": null
      },
      {
        "option": "option-d3d7ffd3bcf69d56600b6cb2687bae34",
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
    "author_answer": "option-01ee56607570297b7c072af18bd6558b",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-3dcf0876206b792c9e19cf4ff9dc8942",
    "answer": "option-d3d7ffd3bcf69d56600b6cb2687bae34",
    "evidence": {
      "anchors": [
        {
          "id": "span-0e2e85035b4113471c9adddd34cb0d9b",
          "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
          "paragraph_id": "para-0364a9cec69af9d692c448b76d9fff1d",
          "start": 19,
          "end": 35,
          "text": "site-38162453-07"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-affb084c32297cd33e05236eadfa16a9",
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
        "option": "option-f36a0f66f40b7b47f7717580e2d7a9cd",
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
        "option": "option-01ee56607570297b7c072af18bd6558b",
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
        "option": "option-d3d7ffd3bcf69d56600b6cb2687bae34",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d.",
        "distractor_check": null
      }
    ],
    "synthesis": null,
    "author_answer": "option-d3d7ffd3bcf69d56600b6cb2687bae34",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-515d1c729ea85918bb96840e016e0979",
    "answer": "option-ddb3975957856c32b65cc9570157df52",
    "evidence": {
      "anchors": [
        {
          "id": "span-6c910f3ac300f9dbc9a20109f3b20b3f",
          "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
          "paragraph_id": "para-0314b330cecd536657505dded584040a",
          "start": 19,
          "end": 35,
          "text": "site-38162453-08"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-ddb3975957856c32b65cc9570157df52",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a.",
        "distractor_check": null
      },
      {
        "option": "option-cbf74290256011aed74c3e7718e02944",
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
        "option": "option-e041102745c102772930e4913f4fd225",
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
        "option": "option-e83042739f03d23c979d4f298ae8c252",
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
    "author_answer": "option-ddb3975957856c32b65cc9570157df52",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-ecc0b7080a46023f9f786039d4f67196",
    "answer": "option-2eb53d9a9a441522c5663fd9a88623fb",
    "evidence": {
      "anchors": [
        {
          "id": "span-a16b3115dc869ba8d9efab619291e476",
          "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
          "paragraph_id": "para-a01b2b8332cbb704682973752342bce6",
          "start": 19,
          "end": 35,
          "text": "site-38162453-09"
        },
        {
          "id": "span-52c4dda5fc2f672a099424f45ce0dceb",
          "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
          "paragraph_id": "para-84414db93b00a4392b6459e43481e49c",
          "start": 0,
          "end": 78,
          "text": "The register lists site-38162453-00, site-38162453-01, site-38162453-alternate"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-2eb53d9a9a441522c5663fd9a88623fb",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a.",
        "distractor_check": null
      },
      {
        "option": "option-81d38c476d99d29725f211b5a806b91e",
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
        "option": "option-14a8ffe4fefa6100ac1a4534dc6f2101",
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
        "option": "option-bcca2533c5c1a7f34063bb666d60ffe7",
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
          "paragraph": "para-a01b2b8332cbb704682973752342bce6",
          "contribution": "Synthetic contribution from j."
        },
        {
          "paragraph": "para-84414db93b00a4392b6459e43481e49c",
          "contribution": "Synthetic contribution from a."
        }
      ],
      "explanation": "Synthetic fixture combines the specified contributions."
    },
    "author_answer": "option-2eb53d9a9a441522c5663fd9a88623fb",
    "key_agreement": true,
    "evidence_validation": "passed"
  }
]
```

### 2026-12-31 04:01:54 +0330 · review · independent-answers

[Event 80](events/000080-20261231-040154+0330-review-independent-answers.json)

```
[
  {
    "unit_id": "unit-a02677c2e1d950db41d8b2085a15bfb9",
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
      "site-38162453-00"
    ],
    "key_agreement": false,
    "evidence_validation": "unavailable"
  },
  {
    "unit_id": "unit-358c6485131556bfe4ee63635e99ff0a",
    "answer": "site-38162453-01",
    "evidence": {
      "anchors": [
        {
          "id": "span-962a0748468a314caf56374092cfc4d8",
          "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
          "paragraph_id": "para-84414db93b00a4392b6459e43481e49c",
          "start": 37,
          "end": 53,
          "text": "site-38162453-01"
        }
      ],
      "searched_paragraph_ids": [],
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
      "site-38162453-01"
    ],
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-3fd186f8218673a1f147abb786508d62",
    "answer": "option-e66bf5c038b60b83e6b7b13133569276",
    "evidence": {
      "anchors": [
        {
          "id": "span-486861af29e633716bf4f9a4d6248f57",
          "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
          "paragraph_id": "para-958d7ebf23585a7b964b2bf75d771881",
          "start": 19,
          "end": 35,
          "text": "site-38162453-02"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-e66bf5c038b60b83e6b7b13133569276",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a.",
        "distractor_check": null
      },
      {
        "option": "option-2b0df8aaac3a03ad32371690f1312d93",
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
        "option": "option-4aafd09a2d4aeb3bf0accd7295575a40",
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
        "option": "option-84302af7f00c5a071098eb9dae08cdfc",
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
    "author_answer": "option-e66bf5c038b60b83e6b7b13133569276",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-24c07548cb10624987db5fc1d1259527",
    "answer": "option-bfd883cea3902d6397150ab3946b0f46",
    "evidence": {
      "anchors": [
        {
          "id": "expression-c438d248ec5e644ebe0b4bd70a34592a",
          "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
          "paragraph_id": "para-f1fa2d637aaa471b032cfc8b21c5413e",
          "start": 37,
          "end": 39,
          "text": "It"
        },
        {
          "id": "option-bfd883cea3902d6397150ab3946b0f46",
          "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
          "paragraph_id": "para-f1fa2d637aaa471b032cfc8b21c5413e",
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
        "option": "option-bfd883cea3902d6397150ab3946b0f46",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a.",
        "distractor_check": null
      },
      {
        "option": "option-6ce572cfb12883d22b02174866514c93",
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
        "option": "option-f5cb3a031a87941aec2858960f182d37",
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
        "option": "option-8ccdf8f2b1ae46b9832f86015d2753a7",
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
    "author_answer": "option-bfd883cea3902d6397150ab3946b0f46",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-57dbcc1ec8de0dde4dc53eb5c327ac7e",
    "answer": "option-ada7bf896a13806ce125d5535552444f",
    "evidence": {
      "anchors": [
        {
          "id": "span-91561c99fc3748cf3ff26d163d589930",
          "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
          "paragraph_id": "para-64c07b43b995656ea7358f388164b150",
          "start": 19,
          "end": 35,
          "text": "site-38162453-04"
        },
        {
          "id": "span-04d6d07724b7f025533d007607501b63",
          "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
          "paragraph_id": "para-89cb205c9d9bd778f49a9585383cfb37",
          "start": 0,
          "end": 35,
          "text": "The register lists site-38162453-06"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-ada7bf896a13806ce125d5535552444f",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a.",
        "distractor_check": null
      },
      {
        "option": "option-811761563c58b830ba73da824e2e990e",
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
        "option": "option-a5208472ce0f2289c8bf3ed501225eed",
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
        "option": "option-d19cd66eaf0b196908e4b8f0b3719bba",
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
    "author_answer": "option-ada7bf896a13806ce125d5535552444f",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-22de9b28ab5d04b510179a19a93870ab",
    "answer": "option-f36a0f66f40b7b47f7717580e2d7a9cd",
    "evidence": {
      "anchors": [
        {
          "id": "span-b0409f0b6b3b614550a923a82e53336c",
          "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
          "paragraph_id": "para-cf615cdbeafc615ef010a123012f4006",
          "start": 19,
          "end": 35,
          "text": "site-38162453-05"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-affb084c32297cd33e05236eadfa16a9",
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
        "option": "option-f36a0f66f40b7b47f7717580e2d7a9cd",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b.",
        "distractor_check": null
      },
      {
        "option": "option-01ee56607570297b7c072af18bd6558b",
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
        "option": "option-d3d7ffd3bcf69d56600b6cb2687bae34",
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
    "author_answer": "option-f36a0f66f40b7b47f7717580e2d7a9cd",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-3f73fc2339e481854ca70ade5fac00f9",
    "answer": "option-01ee56607570297b7c072af18bd6558b",
    "evidence": {
      "anchors": [
        {
          "id": "span-188df17b907bd29c281fcb9c0f6b439e",
          "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
          "paragraph_id": "para-89cb205c9d9bd778f49a9585383cfb37",
          "start": 19,
          "end": 35,
          "text": "site-38162453-06"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-affb084c32297cd33e05236eadfa16a9",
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
        "option": "option-f36a0f66f40b7b47f7717580e2d7a9cd",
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
        "option": "option-01ee56607570297b7c072af18bd6558b",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c.",
        "distractor_check": null
      },
      {
        "option": "option-d3d7ffd3bcf69d56600b6cb2687bae34",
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
    "author_answer": "option-01ee56607570297b7c072af18bd6558b",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-3dcf0876206b792c9e19cf4ff9dc8942",
    "answer": "option-d3d7ffd3bcf69d56600b6cb2687bae34",
    "evidence": {
      "anchors": [
        {
          "id": "span-5a1be73e865e32c6ab039057b2946954",
          "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
          "paragraph_id": "para-0364a9cec69af9d692c448b76d9fff1d",
          "start": 19,
          "end": 35,
          "text": "site-38162453-07"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-affb084c32297cd33e05236eadfa16a9",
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
        "option": "option-f36a0f66f40b7b47f7717580e2d7a9cd",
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
        "option": "option-01ee56607570297b7c072af18bd6558b",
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
        "option": "option-d3d7ffd3bcf69d56600b6cb2687bae34",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d.",
        "distractor_check": null
      }
    ],
    "synthesis": null,
    "author_answer": "option-d3d7ffd3bcf69d56600b6cb2687bae34",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-515d1c729ea85918bb96840e016e0979",
    "answer": "option-ddb3975957856c32b65cc9570157df52",
    "evidence": {
      "anchors": [
        {
          "id": "span-fd86a5d34ff454b9a10b31cd8109388c",
          "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
          "paragraph_id": "para-0314b330cecd536657505dded584040a",
          "start": 19,
          "end": 35,
          "text": "site-38162453-08"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-ddb3975957856c32b65cc9570157df52",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a.",
        "distractor_check": null
      },
      {
        "option": "option-cbf74290256011aed74c3e7718e02944",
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
        "option": "option-e041102745c102772930e4913f4fd225",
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
        "option": "option-e83042739f03d23c979d4f298ae8c252",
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
    "author_answer": "option-ddb3975957856c32b65cc9570157df52",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-ecc0b7080a46023f9f786039d4f67196",
    "answer": "option-2eb53d9a9a441522c5663fd9a88623fb",
    "evidence": {
      "anchors": [
        {
          "id": "span-eaa3d65af2a8014236cb0f56f924fe2d",
          "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
          "paragraph_id": "para-a01b2b8332cbb704682973752342bce6",
          "start": 19,
          "end": 35,
          "text": "site-38162453-09"
        },
        {
          "id": "span-190ef56af940368fe9bd078b6ad6037a",
          "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
          "paragraph_id": "para-84414db93b00a4392b6459e43481e49c",
          "start": 0,
          "end": 78,
          "text": "The register lists site-38162453-00, site-38162453-01, site-38162453-alternate"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-2eb53d9a9a441522c5663fd9a88623fb",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a.",
        "distractor_check": null
      },
      {
        "option": "option-81d38c476d99d29725f211b5a806b91e",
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
        "option": "option-14a8ffe4fefa6100ac1a4534dc6f2101",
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
        "option": "option-bcca2533c5c1a7f34063bb666d60ffe7",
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
          "paragraph": "para-a01b2b8332cbb704682973752342bce6",
          "contribution": "Synthetic contribution from j."
        },
        {
          "paragraph": "para-84414db93b00a4392b6459e43481e49c",
          "contribution": "Synthetic contribution from a."
        }
      ],
      "explanation": "Synthetic fixture combines the specified contributions."
    },
    "author_answer": "option-2eb53d9a9a441522c5663fd9a88623fb",
    "key_agreement": true,
    "evidence_validation": "passed"
  }
]
```

## Reviews

### 2026-12-31 04:01:53 +0330 · review · operation-started

[Event 48](events/000048-20261231-040153+0330-review-operation-started.json)

```
{
  "module_id": "7c908ab5-25da-4dfd-bb8a-b900310d9e3e",
  "operation": "review",
  "request": {
    "public": {
      "passages": [
        {
          "id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
          "slot": "passage-a",
          "band": "B2",
          "genre": "formal_correspondence",
          "topic": "public services",
          "purpose": "correspondence",
          "title": "site-38162453",
          "paragraphs": [
            {
              "id": "para-84414db93b00a4392b6459e43481e49c",
              "ref": "a",
              "text": "The register lists site-38162453-00, site-38162453-01, site-38162453-alternate. 3898483: When the rain stopped, the younger volunteers carried every box back inside. 9293415: The night staff disagreed with the decision and asked the director to leave the gate open. 8881283: A month earlier, these changes would have seemed impossible to everyone in the room. 4506608 5253229 5015676 7730470 1483431 7366935 6487623 8122859 4993012 3071801 5363855 3673532 3945808 5939035 8969605 2696659 8628177"
            },
            {
              "id": "para-f1fa2d637aaa471b032cfc8b21c5413e",
              "ref": "b",
              "text": "The register lists site-38162453-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 6333628: Several neighbours hoped to share the equipment, although the old timetable made that hard. 322205: The night staff disagreed with the decision and asked the director to leave the gate open. 2510441 6042558 8098158 2744925 5833184 86219 2737325 613364 6990468 3115345 9793654 2830793 9740268 2706705 9687900 9249728 1082048"
            },
            {
              "id": "para-958d7ebf23585a7b964b2bf75d771881",
              "ref": "c",
              "text": "The register lists site-38162453-02. 1610227: People agreed to keep detailed records and come back before the end of the month. 6842009: The new assistant was patient with callers and always let them explain what had happened. 3652221: People agreed to keep detailed records and come back before the end of the month. 7942257 7852110 4788767 9665754 5023692 3240625 59585 1564020 2299164 1231874 4016291 2580626 61820 435580 285366 8867354"
            },
            {
              "id": "para-ab06e4e0cf747b57e732ad0c2370f5f7",
              "ref": "d",
              "text": "The register lists site-38162453-03. 3220893: The group met without a formal chair, since nobody had offered to lead the discussion. 1124415: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 7933350: The new assistant was patient with callers and always let them explain what had happened. 965457 639567 5776688 291285 2898162 7504467 4584200 3658288 1963035 2244322 444841 9577855 890897 6692494 2134220 1678735"
            },
            {
              "id": "para-64c07b43b995656ea7358f388164b150",
              "ref": "e",
              "text": "The register lists site-38162453-04. 1943204: At first, the application arrived in a sealed envelope that someone left by the main door. 7391195: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9083838: Once the shelves were empty, people brought the books down to the tram stop together. 3527595 2788026 5630274 4448276 182240 6880740 5762904 8074518 6374318 4938121 436747 6355452 4151859 4389366 3647848 1167143"
            },
            {
              "id": "para-cf615cdbeafc615ef010a123012f4006",
              "ref": "f",
              "text": "The register lists site-38162453-05. 1024658: The group met without a formal chair, since nobody had offered to lead the discussion. 4594637: During the second visit, each child received a card with a picture of the garden. 2909481: Several neighbours hoped to share the equipment, although the old timetable made that hard. 7932996 7856443 7777119 2372167 7599984 3043689 9428463 4070285 9594847 363992 2402301 9302893 4675277 7543728 1220621 9595954 6025293"
            },
            {
              "id": "para-89cb205c9d9bd778f49a9585383cfb37",
              "ref": "g",
              "text": "The register lists site-38162453-06. 8372066: The new assistant was patient with callers and always let them explain what had happened. 6528711: The night staff disagreed with the decision and asked the director to leave the gate open. 1218327: Once the shelves were empty, people brought the books down to the tram stop together. 3482122 250442 3639066 893478 7942712 1322698 9321122 2332778 1369086 5735 551629 9174354 2442154 7815041 5984560"
            },
            {
              "id": "para-0364a9cec69af9d692c448b76d9fff1d",
              "ref": "h",
              "text": "The register lists site-38162453-07. 6549188: The night staff disagreed with the decision and asked the director to leave the gate open. 8362109: When the rain stopped, the younger volunteers carried every box back inside. 8519600: After lunch, visitors could examine the notes next to the window near the staircase. 7650643: One director worried that changing the entrance would make the building harder to find. 90589 2613784 8354785 1036266"
            },
            {
              "id": "para-0314b330cecd536657505dded584040a",
              "ref": "i",
              "text": "The register lists site-38162453-08. 70623: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3571323: The new assistant was patient with callers and always let them explain what had happened. 8231049: People agreed to keep detailed records and come back before the end of the month. 259362 5696596 43701 1304546 2783384 2751150 5997834 5907772 805472 1913816 6051097 3130918 5870307 8771349 7417951 5723898 1016532"
            },
            {
              "id": "para-a01b2b8332cbb704682973752342bce6",
              "ref": "j",
              "text": "The register lists site-38162453-09. 9544480: Older visitors wanted a bench beside the water so they could rest during the walk. 1164768: People agreed to keep detailed records and come back before the end of the month. 8658508: Older visitors wanted a bench beside the water so they could rest during the walk. 4947545 7115479 3097587 6931585 7931835 348534 921396 4264774 739620 6915514 9138607 429343 8527491 6767831 1317753 7261215"
            },
            {
              "id": "para-003758b62488822c61a07d501b589d74",
              "ref": "k",
              "text": "The register lists site-38162453-10. 9088820: At first, the application arrived in a sealed envelope that someone left by the main door. 935001: One director worried that changing the entrance would make the building harder to find. 126903: People agreed to keep detailed records and come back before the end of the month. 7936500 117787 6229620 2681761 1950739 2146214 6179420 2870591 6047417 1003530 2657253 1055323 3920713 1291729 5116877 9823161"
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
                  "ref": "a",
                  "text": "Endings option a"
                },
                {
                  "ref": "d",
                  "text": "Endings option d"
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
              "text": "[a1] The register lists site-38162453-00, site-38162453-01, site-38162453-alternate. [a2] 3898483: When the rain stopped, the younger volunteers carried every box back inside. [a3] 9293415: The night staff disagreed with the decision and asked the director to leave the gate open. [a4] 8881283: A month earlier, these changes would have seemed impossible to everyone in the room. [a5] 4506608 5253229 5015676 7730470 1483431 7366935 6487623 8122859 4993012 3071801 5363855 3673532 3945808 5939035 8969605 2696659 8628177"
            },
            {
              "ref": "b",
              "text": "[b1] The register lists site-38162453-03. [b2] It is open. [b3] The cabinet and the ledger are locked, and the noticeboard is covered. [b4] 6333628: Several neighbours hoped to share the equipment, although the old timetable made that hard. [b5] 322205: The night staff disagreed with the decision and asked the director to leave the gate open. [b6] 2510441 6042558 8098158 2744925 5833184 86219 2737325 613364 6990468 3115345 9793654 2830793 9740268 2706705 9687900 9249728 1082048"
            },
            {
              "ref": "c",
              "text": "[c1] The register lists site-38162453-02. [c2] 1610227: People agreed to keep detailed records and come back before the end of the month. [c3] 6842009: The new assistant was patient with callers and always let them explain what had happened. [c4] 3652221: People agreed to keep detailed records and come back before the end of the month. [c5] 7942257 7852110 4788767 9665754 5023692 3240625 59585 1564020 2299164 1231874 4016291 2580626 61820 435580 285366 8867354"
            },
            {
              "ref": "d",
              "text": "[d1] The register lists site-38162453-03. [d2] 3220893: The group met without a formal chair, since nobody had offered to lead the discussion. [d3] 1124415: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. [d4] 7933350: The new assistant was patient with callers and always let them explain what had happened. [d5] 965457 639567 5776688 291285 2898162 7504467 4584200 3658288 1963035 2244322 444841 9577855 890897 6692494 2134220 1678735"
            },
            {
              "ref": "e",
              "text": "[e1] The register lists site-38162453-04. [e2] 1943204: At first, the application arrived in a sealed envelope that someone left by the main door. [e3] 7391195: Several neighbours hoped to share the equipment, although the old timetable made that hard. [e4] 9083838: Once the shelves were empty, people brought the books down to the tram stop together. [e5] 3527595 2788026 5630274 4448276 182240 6880740 5762904 8074518 6374318 4938121 436747 6355452 4151859 4389366 3647848 1167143"
            },
            {
              "ref": "f",
              "text": "[f1] The register lists site-38162453-05. [f2] 1024658: The group met without a formal chair, since nobody had offered to lead the discussion. [f3] 4594637: During the second visit, each child received a card with a picture of the garden. [f4] 2909481: Several neighbours hoped to share the equipment, although the old timetable made that hard. [f5] 7932996 7856443 7777119 2372167 7599984 3043689 9428463 4070285 9594847 363992 2402301 9302893 4675277 7543728 1220621 9595954 6025293"
            },
            {
              "ref": "g",
              "text": "[g1] The register lists site-38162453-06. [g2] 8372066: The new assistant was patient with callers and always let them explain what had happened. [g3] 6528711: The night staff disagreed with the decision and asked the director to leave the gate open. [g4] 1218327: Once the shelves were empty, people brought the books down to the tram stop together. [g5] 3482122 250442 3639066 893478 7942712 1322698 9321122 2332778 1369086 5735 551629 9174354 2442154 7815041 5984560"
            },
            {
              "ref": "h",
              "text": "[h1] The register lists site-38162453-07. [h2] 6549188: The night staff disagreed with the decision and asked the director to leave the gate open. [h3] 8362109: When the rain stopped, the younger volunteers carried every box back inside. [h4] 8519600: After lunch, visitors could examine the notes next to the window near the staircase. [h5] 7650643: One director worried that changing the entrance would make the building harder to find. [h6] 90589 2613784 8354785 1036266"
            },
            {
              "ref": "i",
              "text": "[i1] The register lists site-38162453-08. [i2] 70623: Several neighbours hoped to share the equipment, although the old timetable made that hard. [i3] 3571323: The new assistant was patient with callers and always let them explain what had happened. [i4] 8231049: People agreed to keep detailed records and come back before the end of the month. [i5] 259362 5696596 43701 1304546 2783384 2751150 5997834 5907772 805472 1913816 6051097 3130918 5870307 8771349 7417951 5723898 1016532"
            },
            {
              "ref": "j",
              "text": "[j1] The register lists site-38162453-09. [j2] 9544480: Older visitors wanted a bench beside the water so they could rest during the walk. [j3] 1164768: People agreed to keep detailed records and come back before the end of the month. [j4] 8658508: Older visitors wanted a bench beside the water so they could rest during the walk. [j5] 4947545 7115479 3097587 6931585 7931835 348534 921396 4264774 739620 6915514 9138607 429343 8527491 6767831 1317753 7261215"
            },
            {
              "ref": "k",
              "text": "[k1] The register lists site-38162453-10. [k2] 9088820: At first, the application arrived in a sealed envelope that someone left by the main door. [k3] 935001: One director worried that changing the entrance would make the building harder to find. [k4] 126903: People agreed to keep detailed records and come back before the end of the month. [k5] 7936500 117787 6229620 2681761 1950739 2146214 6179420 2870591 6047417 1003530 2657253 1055323 3920713 1291729 5116877 9823161"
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
          "passage_version": "83d7e131ed7a765d0fd6ab8fdf0f7df29060c0450177af60a787e42b108de0f7"
        }
      ],
      "questions": [
        {
          "id": "unit-a02677c2e1d950db41d8b2085a15bfb9",
          "slot": "q-a-1",
          "family": "SHORT_ANSWER",
          "prompt": "What site-38162453 detail appears at number 1?",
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
          "id": "unit-358c6485131556bfe4ee63635e99ff0a",
          "slot": "q-a-2",
          "family": "SHORT_ANSWER",
          "prompt": "What site-38162453 detail appears at number 2?",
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
          "id": "unit-3fd186f8218673a1f147abb786508d62",
          "slot": "q-a-3",
          "family": "VOCABULARY_IN_CONTEXT",
          "prompt": "What site-38162453 detail appears at number 3?",
          "competency": "R03",
          "passage": "passage-a",
          "difficulty": "A2",
          "options": [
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
          "id": "unit-24c07548cb10624987db5fc1d1259527",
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
            "highlighted_paragraph": "The register lists site-38162453-03. <u>It</u> is open. The cabinet and the ledger are locked, and the noticeboard is covered. 6333628: Several neighbours hoped to share the equipment, although the old timetable made that hard. 322205: The night staff disagreed with the decision and asked the director to leave the gate open. 2510441 6042558 8098158 2744925 5833184 86219 2737325 613364 6990468 3115345 9793654 2830793 9740268 2706705 9687900 9249728 1082048"
          },
          "reading_scope": {
            "mode": "target_and_antecedent",
            "paragraph_refs": []
          }
        },
        {
          "id": "unit-57dbcc1ec8de0dde4dc53eb5c327ac7e",
          "slot": "q-a-5",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-38162453 detail appears at number 5?",
          "competency": "R01",
          "passage": "passage-a",
          "difficulty": "B1",
          "options": [
            {
              "ref": "b",
              "text": "Detail 5 choice b"
            },
            {
              "ref": "c",
              "text": "Detail 5 choice c"
            },
            {
              "ref": "a",
              "text": "Detail 5 choice a"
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
          "id": "unit-22de9b28ab5d04b510179a19a93870ab",
          "slot": "q-a-6",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-38162453 detail appears at number 6?",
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
          "id": "unit-3f73fc2339e481854ca70ade5fac00f9",
          "slot": "q-a-7",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-38162453 detail appears at number 7?",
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
          "id": "unit-3dcf0876206b792c9e19cf4ff9dc8942",
          "slot": "q-a-8",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-38162453 detail appears at number 8?",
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
          "id": "unit-515d1c729ea85918bb96840e016e0979",
          "slot": "q-a-9",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-38162453 detail appears at number 9?",
          "competency": "R07",
          "passage": "passage-a",
          "difficulty": "C1",
          "options": [
            {
              "ref": "b",
              "text": "Detail 9 choice b"
            },
            {
              "ref": "a",
              "text": "Detail 9 choice a"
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
          "id": "unit-ecc0b7080a46023f9f786039d4f67196",
          "slot": "q-a-10",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-38162453 detail appears at number 10?",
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

### 2026-12-31 04:01:53 +0330 · review · decoded-response

[Event 49](events/000049-20261231-040153+0330-review-decoded-response.json)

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
      "answer": "site-38162453-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-38162453-01",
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
            "text": "site-38162453-02",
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
            "text": "site-38162453-04",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "g",
            "text": "The register lists site-38162453-06",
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
            "text": "site-38162453-05",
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
            "text": "site-38162453-06",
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
            "text": "site-38162453-07",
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
            "text": "site-38162453-08",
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
            "text": "site-38162453-09",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "a",
            "text": "The register lists site-38162453-00, site-38162453-01, site-38162453-alternate",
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

### 2026-12-31 04:01:53 +0330 · review · normalized-response

[Event 50](events/000050-20261231-040153+0330-review-normalized-response.json)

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
      "answer": "site-38162453-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-38162453-01",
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
            "text": "site-38162453-02",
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
            "text": "site-38162453-04",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "g",
            "text": "The register lists site-38162453-06",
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
            "text": "site-38162453-05",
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
            "text": "site-38162453-06",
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
            "text": "site-38162453-07",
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
            "text": "site-38162453-08",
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
            "text": "site-38162453-09",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "a",
            "text": "The register lists site-38162453-00, site-38162453-01, site-38162453-alternate",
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

### 2026-12-31 04:01:53 +0330 · review · validated-response

[Event 51](events/000051-20261231-040153+0330-review-validated-response.json)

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
      "answer": "site-38162453-01",
      "equivalent_answers": [],
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-38162453-01",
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
            "text": "site-38162453-02",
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
            "text": "site-38162453-04",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "g",
            "text": "The register lists site-38162453-06",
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
            "text": "site-38162453-05",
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
            "text": "site-38162453-06",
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
            "text": "site-38162453-07",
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
            "text": "site-38162453-08",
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
            "text": "site-38162453-09",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "a",
            "text": "The register lists site-38162453-00, site-38162453-01, site-38162453-alternate",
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

### 2026-12-31 04:01:53 +0330 · review · canonical-review

[Event 54](events/000054-20261231-040153+0330-review-canonical-review.json)

```
{
  "contract_id": "reading-module-review",
  "contract_version": "2.6.0",
  "units": [
    {
      "unit_id": "unit-a02677c2e1d950db41d8b2085a15bfb9",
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
      "unit_id": "unit-358c6485131556bfe4ee63635e99ff0a",
      "answer": "site-38162453-01",
      "evidence": {
        "anchors": [
          {
            "id": "span-61805524623ffbc4d944662ab3a633b9",
            "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
            "paragraph_id": "para-84414db93b00a4392b6459e43481e49c",
            "start": 37,
            "end": 53,
            "text": "site-38162453-01"
          }
        ],
        "searched_paragraph_ids": [],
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
      "unit_id": "unit-3fd186f8218673a1f147abb786508d62",
      "answer": "option-e66bf5c038b60b83e6b7b13133569276",
      "evidence": {
        "anchors": [
          {
            "id": "span-d7c435b6b2b1f2525cb3b2f19d3e431d",
            "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
            "paragraph_id": "para-958d7ebf23585a7b964b2bf75d771881",
            "start": 19,
            "end": 35,
            "text": "site-38162453-02"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-e66bf5c038b60b83e6b7b13133569276",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a.",
          "distractor_check": null
        },
        {
          "option": "option-2b0df8aaac3a03ad32371690f1312d93",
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
          "option": "option-4aafd09a2d4aeb3bf0accd7295575a40",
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
          "option": "option-84302af7f00c5a071098eb9dae08cdfc",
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
      "unit_id": "unit-24c07548cb10624987db5fc1d1259527",
      "answer": "option-bfd883cea3902d6397150ab3946b0f46",
      "evidence": {
        "anchors": [
          {
            "id": "expression-c438d248ec5e644ebe0b4bd70a34592a",
            "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
            "paragraph_id": "para-f1fa2d637aaa471b032cfc8b21c5413e",
            "start": 37,
            "end": 39,
            "text": "It"
          },
          {
            "id": "option-bfd883cea3902d6397150ab3946b0f46",
            "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
            "paragraph_id": "para-f1fa2d637aaa471b032cfc8b21c5413e",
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
          "option": "option-bfd883cea3902d6397150ab3946b0f46",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a.",
          "distractor_check": null
        },
        {
          "option": "option-6ce572cfb12883d22b02174866514c93",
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
          "option": "option-f5cb3a031a87941aec2858960f182d37",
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
          "option": "option-8ccdf8f2b1ae46b9832f86015d2753a7",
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
      "unit_id": "unit-57dbcc1ec8de0dde4dc53eb5c327ac7e",
      "answer": "option-ada7bf896a13806ce125d5535552444f",
      "evidence": {
        "anchors": [
          {
            "id": "span-9a6eb740f3287860cfbb9a22a34be321",
            "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
            "paragraph_id": "para-64c07b43b995656ea7358f388164b150",
            "start": 19,
            "end": 35,
            "text": "site-38162453-04"
          },
          {
            "id": "span-bfe9a89d5058a79e9b55f71b76a7c94b",
            "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
            "paragraph_id": "para-89cb205c9d9bd778f49a9585383cfb37",
            "start": 0,
            "end": 35,
            "text": "The register lists site-38162453-06"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-ada7bf896a13806ce125d5535552444f",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a.",
          "distractor_check": null
        },
        {
          "option": "option-811761563c58b830ba73da824e2e990e",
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
          "option": "option-a5208472ce0f2289c8bf3ed501225eed",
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
          "option": "option-d19cd66eaf0b196908e4b8f0b3719bba",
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
      "unit_id": "unit-22de9b28ab5d04b510179a19a93870ab",
      "answer": "option-f36a0f66f40b7b47f7717580e2d7a9cd",
      "evidence": {
        "anchors": [
          {
            "id": "span-79847713f325e7f1a9d977c5a194a0f3",
            "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
            "paragraph_id": "para-cf615cdbeafc615ef010a123012f4006",
            "start": 19,
            "end": 35,
            "text": "site-38162453-05"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-affb084c32297cd33e05236eadfa16a9",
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
          "option": "option-f36a0f66f40b7b47f7717580e2d7a9cd",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b.",
          "distractor_check": null
        },
        {
          "option": "option-01ee56607570297b7c072af18bd6558b",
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
          "option": "option-d3d7ffd3bcf69d56600b6cb2687bae34",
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
      "unit_id": "unit-3f73fc2339e481854ca70ade5fac00f9",
      "answer": "option-01ee56607570297b7c072af18bd6558b",
      "evidence": {
        "anchors": [
          {
            "id": "span-5206998986c47a06c897948b51a043e3",
            "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
            "paragraph_id": "para-89cb205c9d9bd778f49a9585383cfb37",
            "start": 19,
            "end": 35,
            "text": "site-38162453-06"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-affb084c32297cd33e05236eadfa16a9",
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
          "option": "option-f36a0f66f40b7b47f7717580e2d7a9cd",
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
          "option": "option-01ee56607570297b7c072af18bd6558b",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c.",
          "distractor_check": null
        },
        {
          "option": "option-d3d7ffd3bcf69d56600b6cb2687bae34",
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
      "unit_id": "unit-3dcf0876206b792c9e19cf4ff9dc8942",
      "answer": "option-d3d7ffd3bcf69d56600b6cb2687bae34",
      "evidence": {
        "anchors": [
          {
            "id": "span-0e2e85035b4113471c9adddd34cb0d9b",
            "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
            "paragraph_id": "para-0364a9cec69af9d692c448b76d9fff1d",
            "start": 19,
            "end": 35,
            "text": "site-38162453-07"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-affb084c32297cd33e05236eadfa16a9",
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
          "option": "option-f36a0f66f40b7b47f7717580e2d7a9cd",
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
          "option": "option-01ee56607570297b7c072af18bd6558b",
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
          "option": "option-d3d7ffd3bcf69d56600b6cb2687bae34",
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
      "unit_id": "unit-515d1c729ea85918bb96840e016e0979",
      "answer": "option-ddb3975957856c32b65cc9570157df52",
      "evidence": {
        "anchors": [
          {
            "id": "span-6c910f3ac300f9dbc9a20109f3b20b3f",
            "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
            "paragraph_id": "para-0314b330cecd536657505dded584040a",
            "start": 19,
            "end": 35,
            "text": "site-38162453-08"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-ddb3975957856c32b65cc9570157df52",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a.",
          "distractor_check": null
        },
        {
          "option": "option-cbf74290256011aed74c3e7718e02944",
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
          "option": "option-e041102745c102772930e4913f4fd225",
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
          "option": "option-e83042739f03d23c979d4f298ae8c252",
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
      "unit_id": "unit-ecc0b7080a46023f9f786039d4f67196",
      "answer": "option-2eb53d9a9a441522c5663fd9a88623fb",
      "evidence": {
        "anchors": [
          {
            "id": "span-a16b3115dc869ba8d9efab619291e476",
            "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
            "paragraph_id": "para-a01b2b8332cbb704682973752342bce6",
            "start": 19,
            "end": 35,
            "text": "site-38162453-09"
          },
          {
            "id": "span-52c4dda5fc2f672a099424f45ce0dceb",
            "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
            "paragraph_id": "para-84414db93b00a4392b6459e43481e49c",
            "start": 0,
            "end": 78,
            "text": "The register lists site-38162453-00, site-38162453-01, site-38162453-alternate"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-2eb53d9a9a441522c5663fd9a88623fb",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a.",
          "distractor_check": null
        },
        {
          "option": "option-81d38c476d99d29725f211b5a806b91e",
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
          "option": "option-14a8ffe4fefa6100ac1a4534dc6f2101",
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
          "option": "option-bcca2533c5c1a7f34063bb666d60ffe7",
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
            "paragraph": "para-a01b2b8332cbb704682973752342bce6",
            "contribution": "Synthetic contribution from j."
          },
          {
            "paragraph": "para-84414db93b00a4392b6459e43481e49c",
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
      "unit_id": "unit-a02677c2e1d950db41d8b2085a15bfb9",
      "source": "unavailable"
    },
    {
      "unit_id": "unit-358c6485131556bfe4ee63635e99ff0a",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-3fd186f8218673a1f147abb786508d62",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-24c07548cb10624987db5fc1d1259527",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-57dbcc1ec8de0dde4dc53eb5c327ac7e",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-22de9b28ab5d04b510179a19a93870ab",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-3f73fc2339e481854ca70ade5fac00f9",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-3dcf0876206b792c9e19cf4ff9dc8942",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-515d1c729ea85918bb96840e016e0979",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-ecc0b7080a46023f9f786039d4f67196",
      "source": "reviewer_selected"
    }
  ]
}
```

### 2026-12-31 04:01:53 +0330 · review · question-dependencies

[Event 55](events/000055-20261231-040153+0330-review-question-dependencies.json)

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

### 2026-12-31 04:01:54 +0330 · review · operation-started

[Event 75](events/000075-20261231-040154+0330-review-operation-started.json)

```
{
  "module_id": "d9644cd1-f6ad-470b-871d-a8190e04e141",
  "operation": "review",
  "request": {
    "public": {
      "passages": [
        {
          "id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
          "slot": "passage-a",
          "band": "B2",
          "genre": "formal_correspondence",
          "topic": "public services",
          "purpose": "correspondence",
          "title": "site-38162453",
          "paragraphs": [
            {
              "id": "para-84414db93b00a4392b6459e43481e49c",
              "ref": "a",
              "text": "The register lists site-38162453-00, site-38162453-01, site-38162453-alternate. 3898483: When the rain stopped, the younger volunteers carried every box back inside. 9293415: The night staff disagreed with the decision and asked the director to leave the gate open. 8881283: A month earlier, these changes would have seemed impossible to everyone in the room. 4506608 5253229 5015676 7730470 1483431 7366935 6487623 8122859 4993012 3071801 5363855 3673532 3945808 5939035 8969605 2696659 8628177"
            },
            {
              "id": "para-f1fa2d637aaa471b032cfc8b21c5413e",
              "ref": "b",
              "text": "The register lists site-38162453-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 6333628: Several neighbours hoped to share the equipment, although the old timetable made that hard. 322205: The night staff disagreed with the decision and asked the director to leave the gate open. 2510441 6042558 8098158 2744925 5833184 86219 2737325 613364 6990468 3115345 9793654 2830793 9740268 2706705 9687900 9249728 1082048"
            },
            {
              "id": "para-958d7ebf23585a7b964b2bf75d771881",
              "ref": "c",
              "text": "The register lists site-38162453-02. 1610227: People agreed to keep detailed records and come back before the end of the month. 6842009: The new assistant was patient with callers and always let them explain what had happened. 3652221: People agreed to keep detailed records and come back before the end of the month. 7942257 7852110 4788767 9665754 5023692 3240625 59585 1564020 2299164 1231874 4016291 2580626 61820 435580 285366 8867354"
            },
            {
              "id": "para-ab06e4e0cf747b57e732ad0c2370f5f7",
              "ref": "d",
              "text": "The register lists site-38162453-03. 3220893: The group met without a formal chair, since nobody had offered to lead the discussion. 1124415: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 7933350: The new assistant was patient with callers and always let them explain what had happened. 965457 639567 5776688 291285 2898162 7504467 4584200 3658288 1963035 2244322 444841 9577855 890897 6692494 2134220 1678735"
            },
            {
              "id": "para-64c07b43b995656ea7358f388164b150",
              "ref": "e",
              "text": "The register lists site-38162453-04. 1943204: At first, the application arrived in a sealed envelope that someone left by the main door. 7391195: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9083838: Once the shelves were empty, people brought the books down to the tram stop together. 3527595 2788026 5630274 4448276 182240 6880740 5762904 8074518 6374318 4938121 436747 6355452 4151859 4389366 3647848 1167143"
            },
            {
              "id": "para-cf615cdbeafc615ef010a123012f4006",
              "ref": "f",
              "text": "The register lists site-38162453-05. 1024658: The group met without a formal chair, since nobody had offered to lead the discussion. 4594637: During the second visit, each child received a card with a picture of the garden. 2909481: Several neighbours hoped to share the equipment, although the old timetable made that hard. 7932996 7856443 7777119 2372167 7599984 3043689 9428463 4070285 9594847 363992 2402301 9302893 4675277 7543728 1220621 9595954 6025293"
            },
            {
              "id": "para-89cb205c9d9bd778f49a9585383cfb37",
              "ref": "g",
              "text": "The register lists site-38162453-06. 8372066: The new assistant was patient with callers and always let them explain what had happened. 6528711: The night staff disagreed with the decision and asked the director to leave the gate open. 1218327: Once the shelves were empty, people brought the books down to the tram stop together. 3482122 250442 3639066 893478 7942712 1322698 9321122 2332778 1369086 5735 551629 9174354 2442154 7815041 5984560"
            },
            {
              "id": "para-0364a9cec69af9d692c448b76d9fff1d",
              "ref": "h",
              "text": "The register lists site-38162453-07. 6549188: The night staff disagreed with the decision and asked the director to leave the gate open. 8362109: When the rain stopped, the younger volunteers carried every box back inside. 8519600: After lunch, visitors could examine the notes next to the window near the staircase. 7650643: One director worried that changing the entrance would make the building harder to find. 90589 2613784 8354785 1036266"
            },
            {
              "id": "para-0314b330cecd536657505dded584040a",
              "ref": "i",
              "text": "The register lists site-38162453-08. 70623: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3571323: The new assistant was patient with callers and always let them explain what had happened. 8231049: People agreed to keep detailed records and come back before the end of the month. 259362 5696596 43701 1304546 2783384 2751150 5997834 5907772 805472 1913816 6051097 3130918 5870307 8771349 7417951 5723898 1016532"
            },
            {
              "id": "para-a01b2b8332cbb704682973752342bce6",
              "ref": "j",
              "text": "The register lists site-38162453-09. 9544480: Older visitors wanted a bench beside the water so they could rest during the walk. 1164768: People agreed to keep detailed records and come back before the end of the month. 8658508: Older visitors wanted a bench beside the water so they could rest during the walk. 4947545 7115479 3097587 6931585 7931835 348534 921396 4264774 739620 6915514 9138607 429343 8527491 6767831 1317753 7261215"
            },
            {
              "id": "para-003758b62488822c61a07d501b589d74",
              "ref": "k",
              "text": "The register lists site-38162453-10. 9088820: At first, the application arrived in a sealed envelope that someone left by the main door. 935001: One director worried that changing the entrance would make the building harder to find. 126903: People agreed to keep detailed records and come back before the end of the month. 7936500 117787 6229620 2681761 1950739 2146214 6179420 2870591 6047417 1003530 2657253 1055323 3920713 1291729 5116877 9823161"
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
                  "ref": "a",
                  "text": "Endings option a"
                },
                {
                  "ref": "d",
                  "text": "Endings option d"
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
              "text": "[a1] The register lists site-38162453-00, site-38162453-01, site-38162453-alternate. [a2] 3898483: When the rain stopped, the younger volunteers carried every box back inside. [a3] 9293415: The night staff disagreed with the decision and asked the director to leave the gate open. [a4] 8881283: A month earlier, these changes would have seemed impossible to everyone in the room. [a5] 4506608 5253229 5015676 7730470 1483431 7366935 6487623 8122859 4993012 3071801 5363855 3673532 3945808 5939035 8969605 2696659 8628177"
            },
            {
              "ref": "b",
              "text": "[b1] The register lists site-38162453-03. [b2] It is open. [b3] The cabinet and the ledger are locked, and the noticeboard is covered. [b4] 6333628: Several neighbours hoped to share the equipment, although the old timetable made that hard. [b5] 322205: The night staff disagreed with the decision and asked the director to leave the gate open. [b6] 2510441 6042558 8098158 2744925 5833184 86219 2737325 613364 6990468 3115345 9793654 2830793 9740268 2706705 9687900 9249728 1082048"
            },
            {
              "ref": "c",
              "text": "[c1] The register lists site-38162453-02. [c2] 1610227: People agreed to keep detailed records and come back before the end of the month. [c3] 6842009: The new assistant was patient with callers and always let them explain what had happened. [c4] 3652221: People agreed to keep detailed records and come back before the end of the month. [c5] 7942257 7852110 4788767 9665754 5023692 3240625 59585 1564020 2299164 1231874 4016291 2580626 61820 435580 285366 8867354"
            },
            {
              "ref": "d",
              "text": "[d1] The register lists site-38162453-03. [d2] 3220893: The group met without a formal chair, since nobody had offered to lead the discussion. [d3] 1124415: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. [d4] 7933350: The new assistant was patient with callers and always let them explain what had happened. [d5] 965457 639567 5776688 291285 2898162 7504467 4584200 3658288 1963035 2244322 444841 9577855 890897 6692494 2134220 1678735"
            },
            {
              "ref": "e",
              "text": "[e1] The register lists site-38162453-04. [e2] 1943204: At first, the application arrived in a sealed envelope that someone left by the main door. [e3] 7391195: Several neighbours hoped to share the equipment, although the old timetable made that hard. [e4] 9083838: Once the shelves were empty, people brought the books down to the tram stop together. [e5] 3527595 2788026 5630274 4448276 182240 6880740 5762904 8074518 6374318 4938121 436747 6355452 4151859 4389366 3647848 1167143"
            },
            {
              "ref": "f",
              "text": "[f1] The register lists site-38162453-05. [f2] 1024658: The group met without a formal chair, since nobody had offered to lead the discussion. [f3] 4594637: During the second visit, each child received a card with a picture of the garden. [f4] 2909481: Several neighbours hoped to share the equipment, although the old timetable made that hard. [f5] 7932996 7856443 7777119 2372167 7599984 3043689 9428463 4070285 9594847 363992 2402301 9302893 4675277 7543728 1220621 9595954 6025293"
            },
            {
              "ref": "g",
              "text": "[g1] The register lists site-38162453-06. [g2] 8372066: The new assistant was patient with callers and always let them explain what had happened. [g3] 6528711: The night staff disagreed with the decision and asked the director to leave the gate open. [g4] 1218327: Once the shelves were empty, people brought the books down to the tram stop together. [g5] 3482122 250442 3639066 893478 7942712 1322698 9321122 2332778 1369086 5735 551629 9174354 2442154 7815041 5984560"
            },
            {
              "ref": "h",
              "text": "[h1] The register lists site-38162453-07. [h2] 6549188: The night staff disagreed with the decision and asked the director to leave the gate open. [h3] 8362109: When the rain stopped, the younger volunteers carried every box back inside. [h4] 8519600: After lunch, visitors could examine the notes next to the window near the staircase. [h5] 7650643: One director worried that changing the entrance would make the building harder to find. [h6] 90589 2613784 8354785 1036266"
            },
            {
              "ref": "i",
              "text": "[i1] The register lists site-38162453-08. [i2] 70623: Several neighbours hoped to share the equipment, although the old timetable made that hard. [i3] 3571323: The new assistant was patient with callers and always let them explain what had happened. [i4] 8231049: People agreed to keep detailed records and come back before the end of the month. [i5] 259362 5696596 43701 1304546 2783384 2751150 5997834 5907772 805472 1913816 6051097 3130918 5870307 8771349 7417951 5723898 1016532"
            },
            {
              "ref": "j",
              "text": "[j1] The register lists site-38162453-09. [j2] 9544480: Older visitors wanted a bench beside the water so they could rest during the walk. [j3] 1164768: People agreed to keep detailed records and come back before the end of the month. [j4] 8658508: Older visitors wanted a bench beside the water so they could rest during the walk. [j5] 4947545 7115479 3097587 6931585 7931835 348534 921396 4264774 739620 6915514 9138607 429343 8527491 6767831 1317753 7261215"
            },
            {
              "ref": "k",
              "text": "[k1] The register lists site-38162453-10. [k2] 9088820: At first, the application arrived in a sealed envelope that someone left by the main door. [k3] 935001: One director worried that changing the entrance would make the building harder to find. [k4] 126903: People agreed to keep detailed records and come back before the end of the month. [k5] 7936500 117787 6229620 2681761 1950739 2146214 6179420 2870591 6047417 1003530 2657253 1055323 3920713 1291729 5116877 9823161"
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
          "passage_version": "83d7e131ed7a765d0fd6ab8fdf0f7df29060c0450177af60a787e42b108de0f7"
        }
      ],
      "questions": [
        {
          "id": "unit-a02677c2e1d950db41d8b2085a15bfb9",
          "slot": "q-a-1",
          "family": "SHORT_ANSWER",
          "prompt": "What site-38162453 detail appears at number 1? Give the full detail on attempt 1.",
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
          "id": "unit-358c6485131556bfe4ee63635e99ff0a",
          "slot": "q-a-2",
          "family": "SHORT_ANSWER",
          "prompt": "What site-38162453 detail appears at number 2?",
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
          "id": "unit-3fd186f8218673a1f147abb786508d62",
          "slot": "q-a-3",
          "family": "VOCABULARY_IN_CONTEXT",
          "prompt": "What site-38162453 detail appears at number 3?",
          "competency": "R03",
          "passage": "passage-a",
          "difficulty": "A2",
          "options": [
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
          "id": "unit-24c07548cb10624987db5fc1d1259527",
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
            "highlighted_paragraph": "The register lists site-38162453-03. <u>It</u> is open. The cabinet and the ledger are locked, and the noticeboard is covered. 6333628: Several neighbours hoped to share the equipment, although the old timetable made that hard. 322205: The night staff disagreed with the decision and asked the director to leave the gate open. 2510441 6042558 8098158 2744925 5833184 86219 2737325 613364 6990468 3115345 9793654 2830793 9740268 2706705 9687900 9249728 1082048"
          },
          "reading_scope": {
            "mode": "target_and_antecedent",
            "paragraph_refs": []
          }
        },
        {
          "id": "unit-57dbcc1ec8de0dde4dc53eb5c327ac7e",
          "slot": "q-a-5",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-38162453 detail appears at number 5?",
          "competency": "R01",
          "passage": "passage-a",
          "difficulty": "B1",
          "options": [
            {
              "ref": "b",
              "text": "Detail 5 choice b"
            },
            {
              "ref": "c",
              "text": "Detail 5 choice c"
            },
            {
              "ref": "a",
              "text": "Detail 5 choice a"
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
          "id": "unit-22de9b28ab5d04b510179a19a93870ab",
          "slot": "q-a-6",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-38162453 detail appears at number 6?",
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
          "id": "unit-3f73fc2339e481854ca70ade5fac00f9",
          "slot": "q-a-7",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-38162453 detail appears at number 7?",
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
          "id": "unit-3dcf0876206b792c9e19cf4ff9dc8942",
          "slot": "q-a-8",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-38162453 detail appears at number 8?",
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
          "id": "unit-515d1c729ea85918bb96840e016e0979",
          "slot": "q-a-9",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-38162453 detail appears at number 9?",
          "competency": "R07",
          "passage": "passage-a",
          "difficulty": "C1",
          "options": [
            {
              "ref": "b",
              "text": "Detail 9 choice b"
            },
            {
              "ref": "a",
              "text": "Detail 9 choice a"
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
          "id": "unit-ecc0b7080a46023f9f786039d4f67196",
          "slot": "q-a-10",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-38162453 detail appears at number 10?",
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

### 2026-12-31 04:01:54 +0330 · review · decoded-response

[Event 76](events/000076-20261231-040154+0330-review-decoded-response.json)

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
      "answer": "site-38162453-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-38162453-01",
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
            "text": "site-38162453-02",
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
            "text": "site-38162453-04",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "g",
            "text": "The register lists site-38162453-06",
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
            "text": "site-38162453-05",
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
            "text": "site-38162453-06",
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
            "text": "site-38162453-07",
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
            "text": "site-38162453-08",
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
            "text": "site-38162453-09",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "a",
            "text": "The register lists site-38162453-00, site-38162453-01, site-38162453-alternate",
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

### 2026-12-31 04:01:54 +0330 · review · normalized-response

[Event 77](events/000077-20261231-040154+0330-review-normalized-response.json)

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
      "answer": "site-38162453-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-38162453-01",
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
            "text": "site-38162453-02",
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
            "text": "site-38162453-04",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "g",
            "text": "The register lists site-38162453-06",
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
            "text": "site-38162453-05",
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
            "text": "site-38162453-06",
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
            "text": "site-38162453-07",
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
            "text": "site-38162453-08",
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
            "text": "site-38162453-09",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "a",
            "text": "The register lists site-38162453-00, site-38162453-01, site-38162453-alternate",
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

### 2026-12-31 04:01:54 +0330 · review · validated-response

[Event 78](events/000078-20261231-040154+0330-review-validated-response.json)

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
      "answer": "site-38162453-01",
      "equivalent_answers": [],
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-38162453-01",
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
            "text": "site-38162453-02",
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
            "text": "site-38162453-04",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "g",
            "text": "The register lists site-38162453-06",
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
            "text": "site-38162453-05",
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
            "text": "site-38162453-06",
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
            "text": "site-38162453-07",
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
            "text": "site-38162453-08",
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
            "text": "site-38162453-09",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "a",
            "text": "The register lists site-38162453-00, site-38162453-01, site-38162453-alternate",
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

### 2026-12-31 04:01:55 +0330 · review · canonical-review

[Event 81](events/000081-20261231-040155+0330-review-canonical-review.json)

```
{
  "contract_id": "reading-module-review",
  "contract_version": "2.6.0",
  "units": [
    {
      "unit_id": "unit-a02677c2e1d950db41d8b2085a15bfb9",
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
      "unit_id": "unit-358c6485131556bfe4ee63635e99ff0a",
      "answer": "site-38162453-01",
      "evidence": {
        "anchors": [
          {
            "id": "span-962a0748468a314caf56374092cfc4d8",
            "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
            "paragraph_id": "para-84414db93b00a4392b6459e43481e49c",
            "start": 37,
            "end": 53,
            "text": "site-38162453-01"
          }
        ],
        "searched_paragraph_ids": [],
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
      "unit_id": "unit-3fd186f8218673a1f147abb786508d62",
      "answer": "option-e66bf5c038b60b83e6b7b13133569276",
      "evidence": {
        "anchors": [
          {
            "id": "span-486861af29e633716bf4f9a4d6248f57",
            "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
            "paragraph_id": "para-958d7ebf23585a7b964b2bf75d771881",
            "start": 19,
            "end": 35,
            "text": "site-38162453-02"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-e66bf5c038b60b83e6b7b13133569276",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a.",
          "distractor_check": null
        },
        {
          "option": "option-2b0df8aaac3a03ad32371690f1312d93",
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
          "option": "option-4aafd09a2d4aeb3bf0accd7295575a40",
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
          "option": "option-84302af7f00c5a071098eb9dae08cdfc",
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
      "unit_id": "unit-24c07548cb10624987db5fc1d1259527",
      "answer": "option-bfd883cea3902d6397150ab3946b0f46",
      "evidence": {
        "anchors": [
          {
            "id": "expression-c438d248ec5e644ebe0b4bd70a34592a",
            "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
            "paragraph_id": "para-f1fa2d637aaa471b032cfc8b21c5413e",
            "start": 37,
            "end": 39,
            "text": "It"
          },
          {
            "id": "option-bfd883cea3902d6397150ab3946b0f46",
            "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
            "paragraph_id": "para-f1fa2d637aaa471b032cfc8b21c5413e",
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
          "option": "option-bfd883cea3902d6397150ab3946b0f46",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a.",
          "distractor_check": null
        },
        {
          "option": "option-6ce572cfb12883d22b02174866514c93",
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
          "option": "option-f5cb3a031a87941aec2858960f182d37",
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
          "option": "option-8ccdf8f2b1ae46b9832f86015d2753a7",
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
      "unit_id": "unit-57dbcc1ec8de0dde4dc53eb5c327ac7e",
      "answer": "option-ada7bf896a13806ce125d5535552444f",
      "evidence": {
        "anchors": [
          {
            "id": "span-91561c99fc3748cf3ff26d163d589930",
            "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
            "paragraph_id": "para-64c07b43b995656ea7358f388164b150",
            "start": 19,
            "end": 35,
            "text": "site-38162453-04"
          },
          {
            "id": "span-04d6d07724b7f025533d007607501b63",
            "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
            "paragraph_id": "para-89cb205c9d9bd778f49a9585383cfb37",
            "start": 0,
            "end": 35,
            "text": "The register lists site-38162453-06"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-ada7bf896a13806ce125d5535552444f",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a.",
          "distractor_check": null
        },
        {
          "option": "option-811761563c58b830ba73da824e2e990e",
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
          "option": "option-a5208472ce0f2289c8bf3ed501225eed",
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
          "option": "option-d19cd66eaf0b196908e4b8f0b3719bba",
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
      "unit_id": "unit-22de9b28ab5d04b510179a19a93870ab",
      "answer": "option-f36a0f66f40b7b47f7717580e2d7a9cd",
      "evidence": {
        "anchors": [
          {
            "id": "span-b0409f0b6b3b614550a923a82e53336c",
            "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
            "paragraph_id": "para-cf615cdbeafc615ef010a123012f4006",
            "start": 19,
            "end": 35,
            "text": "site-38162453-05"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-affb084c32297cd33e05236eadfa16a9",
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
          "option": "option-f36a0f66f40b7b47f7717580e2d7a9cd",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b.",
          "distractor_check": null
        },
        {
          "option": "option-01ee56607570297b7c072af18bd6558b",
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
          "option": "option-d3d7ffd3bcf69d56600b6cb2687bae34",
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
      "unit_id": "unit-3f73fc2339e481854ca70ade5fac00f9",
      "answer": "option-01ee56607570297b7c072af18bd6558b",
      "evidence": {
        "anchors": [
          {
            "id": "span-188df17b907bd29c281fcb9c0f6b439e",
            "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
            "paragraph_id": "para-89cb205c9d9bd778f49a9585383cfb37",
            "start": 19,
            "end": 35,
            "text": "site-38162453-06"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-affb084c32297cd33e05236eadfa16a9",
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
          "option": "option-f36a0f66f40b7b47f7717580e2d7a9cd",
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
          "option": "option-01ee56607570297b7c072af18bd6558b",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c.",
          "distractor_check": null
        },
        {
          "option": "option-d3d7ffd3bcf69d56600b6cb2687bae34",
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
      "unit_id": "unit-3dcf0876206b792c9e19cf4ff9dc8942",
      "answer": "option-d3d7ffd3bcf69d56600b6cb2687bae34",
      "evidence": {
        "anchors": [
          {
            "id": "span-5a1be73e865e32c6ab039057b2946954",
            "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
            "paragraph_id": "para-0364a9cec69af9d692c448b76d9fff1d",
            "start": 19,
            "end": 35,
            "text": "site-38162453-07"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-affb084c32297cd33e05236eadfa16a9",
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
          "option": "option-f36a0f66f40b7b47f7717580e2d7a9cd",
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
          "option": "option-01ee56607570297b7c072af18bd6558b",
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
          "option": "option-d3d7ffd3bcf69d56600b6cb2687bae34",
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
      "unit_id": "unit-515d1c729ea85918bb96840e016e0979",
      "answer": "option-ddb3975957856c32b65cc9570157df52",
      "evidence": {
        "anchors": [
          {
            "id": "span-fd86a5d34ff454b9a10b31cd8109388c",
            "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
            "paragraph_id": "para-0314b330cecd536657505dded584040a",
            "start": 19,
            "end": 35,
            "text": "site-38162453-08"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-ddb3975957856c32b65cc9570157df52",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a.",
          "distractor_check": null
        },
        {
          "option": "option-cbf74290256011aed74c3e7718e02944",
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
          "option": "option-e041102745c102772930e4913f4fd225",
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
          "option": "option-e83042739f03d23c979d4f298ae8c252",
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
      "unit_id": "unit-ecc0b7080a46023f9f786039d4f67196",
      "answer": "option-2eb53d9a9a441522c5663fd9a88623fb",
      "evidence": {
        "anchors": [
          {
            "id": "span-eaa3d65af2a8014236cb0f56f924fe2d",
            "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
            "paragraph_id": "para-a01b2b8332cbb704682973752342bce6",
            "start": 19,
            "end": 35,
            "text": "site-38162453-09"
          },
          {
            "id": "span-190ef56af940368fe9bd078b6ad6037a",
            "passage_id": "passage-52e102a597b1c664a6c0bcbe3915cfcd",
            "paragraph_id": "para-84414db93b00a4392b6459e43481e49c",
            "start": 0,
            "end": 78,
            "text": "The register lists site-38162453-00, site-38162453-01, site-38162453-alternate"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-2eb53d9a9a441522c5663fd9a88623fb",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a.",
          "distractor_check": null
        },
        {
          "option": "option-81d38c476d99d29725f211b5a806b91e",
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
          "option": "option-14a8ffe4fefa6100ac1a4534dc6f2101",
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
          "option": "option-bcca2533c5c1a7f34063bb666d60ffe7",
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
            "paragraph": "para-a01b2b8332cbb704682973752342bce6",
            "contribution": "Synthetic contribution from j."
          },
          {
            "paragraph": "para-84414db93b00a4392b6459e43481e49c",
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
      "unit_id": "unit-a02677c2e1d950db41d8b2085a15bfb9",
      "source": "unavailable"
    },
    {
      "unit_id": "unit-358c6485131556bfe4ee63635e99ff0a",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-3fd186f8218673a1f147abb786508d62",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-24c07548cb10624987db5fc1d1259527",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-57dbcc1ec8de0dde4dc53eb5c327ac7e",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-22de9b28ab5d04b510179a19a93870ab",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-3f73fc2339e481854ca70ade5fac00f9",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-3dcf0876206b792c9e19cf4ff9dc8942",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-515d1c729ea85918bb96840e016e0979",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-ecc0b7080a46023f9f786039d4f67196",
      "source": "reviewer_selected"
    }
  ]
}
```

### 2026-12-31 04:01:55 +0330 · review · question-dependencies

[Event 82](events/000082-20261231-040155+0330-review-question-dependencies.json)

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

## Rejection reasons

### 2026-12-31 04:01:53 +0330 · review · validation-rejected

[Event 56](events/000056-20261231-040153+0330-review-validation-rejected.json)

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
        "question_prompt": "What site-38162453 detail appears at number 1?",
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

### 2026-12-31 04:01:55 +0330 · review · validation-rejected

[Event 84](events/000084-20261231-040155+0330-review-validation-rejected.json)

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
        "question_prompt": "What site-38162453 detail appears at number 1? Give the full detail on attempt 1.",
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

### 2026-12-31 04:01:54 +0330 · refine · before-refinement

[Event 60](events/000060-20261231-040154+0330-refine-before-refinement.json)

```
{
  "draft": {
    "passages": [
      {
        "slot": "passage-a",
        "title": "site-38162453",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-38162453-00, site-38162453-01, site-38162453-alternate. 3898483: When the rain stopped, the younger volunteers carried every box back inside. 9293415: The night staff disagreed with the decision and asked the director to leave the gate open. 8881283: A month earlier, these changes would have seemed impossible to everyone in the room. 4506608 5253229 5015676 7730470 1483431 7366935 6487623 8122859 4993012 3071801 5363855 3673532 3945808 5939035 8969605 2696659 8628177"
          },
          {
            "ref": "b",
            "text": "The register lists site-38162453-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 6333628: Several neighbours hoped to share the equipment, although the old timetable made that hard. 322205: The night staff disagreed with the decision and asked the director to leave the gate open. 2510441 6042558 8098158 2744925 5833184 86219 2737325 613364 6990468 3115345 9793654 2830793 9740268 2706705 9687900 9249728 1082048"
          },
          {
            "ref": "c",
            "text": "The register lists site-38162453-02. 1610227: People agreed to keep detailed records and come back before the end of the month. 6842009: The new assistant was patient with callers and always let them explain what had happened. 3652221: People agreed to keep detailed records and come back before the end of the month. 7942257 7852110 4788767 9665754 5023692 3240625 59585 1564020 2299164 1231874 4016291 2580626 61820 435580 285366 8867354"
          },
          {
            "ref": "d",
            "text": "The register lists site-38162453-03. 3220893: The group met without a formal chair, since nobody had offered to lead the discussion. 1124415: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 7933350: The new assistant was patient with callers and always let them explain what had happened. 965457 639567 5776688 291285 2898162 7504467 4584200 3658288 1963035 2244322 444841 9577855 890897 6692494 2134220 1678735"
          },
          {
            "ref": "e",
            "text": "The register lists site-38162453-04. 1943204: At first, the application arrived in a sealed envelope that someone left by the main door. 7391195: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9083838: Once the shelves were empty, people brought the books down to the tram stop together. 3527595 2788026 5630274 4448276 182240 6880740 5762904 8074518 6374318 4938121 436747 6355452 4151859 4389366 3647848 1167143"
          },
          {
            "ref": "f",
            "text": "The register lists site-38162453-05. 1024658: The group met without a formal chair, since nobody had offered to lead the discussion. 4594637: During the second visit, each child received a card with a picture of the garden. 2909481: Several neighbours hoped to share the equipment, although the old timetable made that hard. 7932996 7856443 7777119 2372167 7599984 3043689 9428463 4070285 9594847 363992 2402301 9302893 4675277 7543728 1220621 9595954 6025293"
          },
          {
            "ref": "g",
            "text": "The register lists site-38162453-06. 8372066: The new assistant was patient with callers and always let them explain what had happened. 6528711: The night staff disagreed with the decision and asked the director to leave the gate open. 1218327: Once the shelves were empty, people brought the books down to the tram stop together. 3482122 250442 3639066 893478 7942712 1322698 9321122 2332778 1369086 5735 551629 9174354 2442154 7815041 5984560"
          },
          {
            "ref": "h",
            "text": "The register lists site-38162453-07. 6549188: The night staff disagreed with the decision and asked the director to leave the gate open. 8362109: When the rain stopped, the younger volunteers carried every box back inside. 8519600: After lunch, visitors could examine the notes next to the window near the staircase. 7650643: One director worried that changing the entrance would make the building harder to find. 90589 2613784 8354785 1036266"
          },
          {
            "ref": "i",
            "text": "The register lists site-38162453-08. 70623: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3571323: The new assistant was patient with callers and always let them explain what had happened. 8231049: People agreed to keep detailed records and come back before the end of the month. 259362 5696596 43701 1304546 2783384 2751150 5997834 5907772 805472 1913816 6051097 3130918 5870307 8771349 7417951 5723898 1016532"
          },
          {
            "ref": "j",
            "text": "The register lists site-38162453-09. 9544480: Older visitors wanted a bench beside the water so they could rest during the walk. 1164768: People agreed to keep detailed records and come back before the end of the month. 8658508: Older visitors wanted a bench beside the water so they could rest during the walk. 4947545 7115479 3097587 6931585 7931835 348534 921396 4264774 739620 6915514 9138607 429343 8527491 6767831 1317753 7261215"
          },
          {
            "ref": "k",
            "text": "The register lists site-38162453-10. 9088820: At first, the application arrived in a sealed envelope that someone left by the main door. 935001: One director worried that changing the entrance would make the building harder to find. 126903: People agreed to keep detailed records and come back before the end of the month. 7936500 117787 6229620 2681761 1950739 2146214 6179420 2870591 6047417 1003530 2657253 1055323 3920713 1291729 5116877 9823161"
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
        "prompt": "What site-38162453 detail appears at number 1?",
        "justification": "Fixture",
        "family": "SHORT_ANSWER",
        "answer": [
          "site-38162453-00"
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
              "text": "site-38162453-00",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-2",
        "prompt": "What site-38162453 detail appears at number 2?",
        "justification": "Fixture",
        "family": "SHORT_ANSWER",
        "answer": [
          "site-38162453-01"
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
              "text": "site-38162453-01",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-3",
        "prompt": "What site-38162453 detail appears at number 3?",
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
              "text": "site-38162453-02",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-4",
        "prompt": "What site-38162453 detail appears at number 4?",
        "justification": "Fixture",
        "family": "REFERENCE_IDENTIFICATION",
        "candidate_id": "s-457326056015c37b6f212c64d2abd2",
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
        "prompt": "What site-38162453 detail appears at number 5?",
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
              "text": "site-38162453-04",
              "sentence_id": null,
              "context": null
            },
            {
              "paragraph": "g",
              "text": "The register lists site-38162453-06",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-6",
        "prompt": "What site-38162453 detail appears at number 6?",
        "justification": "Fixture",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "group": "g-a",
        "answer": "b",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "f",
              "text": "site-38162453-05",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-7",
        "prompt": "What site-38162453 detail appears at number 7?",
        "justification": "Fixture",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "group": "g-a",
        "answer": "c",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "g",
              "text": "site-38162453-06",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-8",
        "prompt": "What site-38162453 detail appears at number 8?",
        "justification": "Fixture",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "group": "g-a",
        "answer": "d",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "h",
              "text": "site-38162453-07",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-9",
        "prompt": "What site-38162453 detail appears at number 9?",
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
              "text": "site-38162453-08",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-10",
        "prompt": "What site-38162453 detail appears at number 10?",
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
              "text": "site-38162453-09",
              "sentence_id": null,
              "context": null
            },
            {
              "paragraph": "a",
              "text": "The register lists site-38162453-00, site-38162453-01, site-38162453-alternate",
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
        "question_prompt": "What site-38162453 detail appears at number 1?",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-38162453-00, site-38162453-01, site-38162453-alternate. 3898483: When the rain stopped, the younger volunteers carried every box back inside. 9293415: The night staff disagreed with the decision and asked the director to leave the gate open. 8881283: A month earlier, these changes would have seemed impossible to everyone in the room. 4506608 5253229 5015676 7730470 1483431 7366935 6487623 8122859 4993012 3071801 5363855 3673532 3945808 5939035 8969605 2696659 8628177"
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
      "question_id": "unit-a02677c2e1d950db41d8b2085a15bfb9",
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
              "text": "site-38162453-00",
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
      "rejected_content": "What site-38162453 detail appears at number 1?",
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
  "frozen_passage_fingerprint": "5d595089190fae267dfddc8cf233dba75f43e66bf2d063a8b1927a0d3ec0ee80"
}
```

### 2026-12-31 04:01:54 +0330 · refine · operation-started

[Event 61](events/000061-20261231-040154+0330-refine-operation-started.json)

```
{
  "module_id": "d9644cd1-f6ad-470b-871d-a8190e04e141",
  "operation": "refine",
  "request": {
    "_candidate_id": "d9644cd1-f6ad-470b-871d-a8190e04e141",
    "slots": [
      {
        "slot": "passage-a",
        "band": "B2",
        "genre": "formal_correspondence",
        "topic": "public services",
        "purpose": "correspondence",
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
          "question_prompt": "What site-38162453 detail appears at number 1?",
          "paragraphs": [
            {
              "ref": "a",
              "text": "The register lists site-38162453-00, site-38162453-01, site-38162453-alternate. 3898483: When the rain stopped, the younger volunteers carried every box back inside. 9293415: The night staff disagreed with the decision and asked the director to leave the gate open. 8881283: A month earlier, these changes would have seemed impossible to everyone in the room. 4506608 5253229 5015676 7730470 1483431 7366935 6487623 8122859 4993012 3071801 5363855 3673532 3945808 5939035 8969605 2696659 8628177"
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
        "question_id": "unit-a02677c2e1d950db41d8b2085a15bfb9",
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
                "text": "site-38162453-00",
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
        "rejected_content": "What site-38162453 detail appears at number 1?",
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
          "title": "site-38162453",
          "paragraphs": [
            {
              "ref": "a",
              "text": "The register lists site-38162453-00, site-38162453-01, site-38162453-alternate. 3898483: When the rain stopped, the younger volunteers carried every box back inside. 9293415: The night staff disagreed with the decision and asked the director to leave the gate open. 8881283: A month earlier, these changes would have seemed impossible to everyone in the room. 4506608 5253229 5015676 7730470 1483431 7366935 6487623 8122859 4993012 3071801 5363855 3673532 3945808 5939035 8969605 2696659 8628177"
            },
            {
              "ref": "b",
              "text": "The register lists site-38162453-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 6333628: Several neighbours hoped to share the equipment, although the old timetable made that hard. 322205: The night staff disagreed with the decision and asked the director to leave the gate open. 2510441 6042558 8098158 2744925 5833184 86219 2737325 613364 6990468 3115345 9793654 2830793 9740268 2706705 9687900 9249728 1082048"
            },
            {
              "ref": "c",
              "text": "The register lists site-38162453-02. 1610227: People agreed to keep detailed records and come back before the end of the month. 6842009: The new assistant was patient with callers and always let them explain what had happened. 3652221: People agreed to keep detailed records and come back before the end of the month. 7942257 7852110 4788767 9665754 5023692 3240625 59585 1564020 2299164 1231874 4016291 2580626 61820 435580 285366 8867354"
            },
            {
              "ref": "d",
              "text": "The register lists site-38162453-03. 3220893: The group met without a formal chair, since nobody had offered to lead the discussion. 1124415: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 7933350: The new assistant was patient with callers and always let them explain what had happened. 965457 639567 5776688 291285 2898162 7504467 4584200 3658288 1963035 2244322 444841 9577855 890897 6692494 2134220 1678735"
            },
            {
              "ref": "e",
              "text": "The register lists site-38162453-04. 1943204: At first, the application arrived in a sealed envelope that someone left by the main door. 7391195: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9083838: Once the shelves were empty, people brought the books down to the tram stop together. 3527595 2788026 5630274 4448276 182240 6880740 5762904 8074518 6374318 4938121 436747 6355452 4151859 4389366 3647848 1167143"
            },
            {
              "ref": "f",
              "text": "The register lists site-38162453-05. 1024658: The group met without a formal chair, since nobody had offered to lead the discussion. 4594637: During the second visit, each child received a card with a picture of the garden. 2909481: Several neighbours hoped to share the equipment, although the old timetable made that hard. 7932996 7856443 7777119 2372167 7599984 3043689 9428463 4070285 9594847 363992 2402301 9302893 4675277 7543728 1220621 9595954 6025293"
            },
            {
              "ref": "g",
              "text": "The register lists site-38162453-06. 8372066: The new assistant was patient with callers and always let them explain what had happened. 6528711: The night staff disagreed with the decision and asked the director to leave the gate open. 1218327: Once the shelves were empty, people brought the books down to the tram stop together. 3482122 250442 3639066 893478 7942712 1322698 9321122 2332778 1369086 5735 551629 9174354 2442154 7815041 5984560"
            },
            {
              "ref": "h",
              "text": "The register lists site-38162453-07. 6549188: The night staff disagreed with the decision and asked the director to leave the gate open. 8362109: When the rain stopped, the younger volunteers carried every box back inside. 8519600: After lunch, visitors could examine the notes next to the window near the staircase. 7650643: One director worried that changing the entrance would make the building harder to find. 90589 2613784 8354785 1036266"
            },
            {
              "ref": "i",
              "text": "The register lists site-38162453-08. 70623: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3571323: The new assistant was patient with callers and always let them explain what had happened. 8231049: People agreed to keep detailed records and come back before the end of the month. 259362 5696596 43701 1304546 2783384 2751150 5997834 5907772 805472 1913816 6051097 3130918 5870307 8771349 7417951 5723898 1016532"
            },
            {
              "ref": "j",
              "text": "The register lists site-38162453-09. 9544480: Older visitors wanted a bench beside the water so they could rest during the walk. 1164768: People agreed to keep detailed records and come back before the end of the month. 8658508: Older visitors wanted a bench beside the water so they could rest during the walk. 4947545 7115479 3097587 6931585 7931835 348534 921396 4264774 739620 6915514 9138607 429343 8527491 6767831 1317753 7261215"
            },
            {
              "ref": "k",
              "text": "The register lists site-38162453-10. 9088820: At first, the application arrived in a sealed envelope that someone left by the main door. 935001: One director worried that changing the entrance would make the building harder to find. 126903: People agreed to keep detailed records and come back before the end of the month. 7936500 117787 6229620 2681761 1950739 2146214 6179420 2870591 6047417 1003530 2657253 1055323 3920713 1291729 5116877 9823161"
            }
          ],
          "groups": []
        }
      ],
      "questions": [
        {
          "slot": "q-a-1",
          "prompt": "What site-38162453 detail appears at number 1?",
          "justification": "Fixture",
          "family": "SHORT_ANSWER",
          "answer": [
            "site-38162453-00"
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
                "text": "site-38162453-00",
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
        "correct_answer": "site-38162453-00",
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
        "text": "[a1] The register lists site-38162453-00, site-38162453-01, site-38162453-alternate. [a2] 3898483: When the rain stopped, the younger volunteers carried every box back inside. [a3] 9293415: The night staff disagreed with the decision and asked the director to leave the gate open. [a4] 8881283: A month earlier, these changes would have seemed impossible to everyone in the room. [a5] 4506608 5253229 5015676 7730470 1483431 7366935 6487623 8122859 4993012 3071801 5363855 3673532 3945808 5939035 8969605 2696659 8628177"
      },
      {
        "ref": "b",
        "text": "[b1] The register lists site-38162453-03. [b2] It is open. [b3] The cabinet and the ledger are locked, and the noticeboard is covered. [b4] 6333628: Several neighbours hoped to share the equipment, although the old timetable made that hard. [b5] 322205: The night staff disagreed with the decision and asked the director to leave the gate open. [b6] 2510441 6042558 8098158 2744925 5833184 86219 2737325 613364 6990468 3115345 9793654 2830793 9740268 2706705 9687900 9249728 1082048"
      },
      {
        "ref": "c",
        "text": "[c1] The register lists site-38162453-02. [c2] 1610227: People agreed to keep detailed records and come back before the end of the month. [c3] 6842009: The new assistant was patient with callers and always let them explain what had happened. [c4] 3652221: People agreed to keep detailed records and come back before the end of the month. [c5] 7942257 7852110 4788767 9665754 5023692 3240625 59585 1564020 2299164 1231874 4016291 2580626 61820 435580 285366 8867354"
      },
      {
        "ref": "d",
        "text": "[d1] The register lists site-38162453-03. [d2] 3220893: The group met without a formal chair, since nobody had offered to lead the discussion. [d3] 1124415: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. [d4] 7933350: The new assistant was patient with callers and always let them explain what had happened. [d5] 965457 639567 5776688 291285 2898162 7504467 4584200 3658288 1963035 2244322 444841 9577855 890897 6692494 2134220 1678735"
      },
      {
        "ref": "e",
        "text": "[e1] The register lists site-38162453-04. [e2] 1943204: At first, the application arrived in a sealed envelope that someone left by the main door. [e3] 7391195: Several neighbours hoped to share the equipment, although the old timetable made that hard. [e4] 9083838: Once the shelves were empty, people brought the books down to the tram stop together. [e5] 3527595 2788026 5630274 4448276 182240 6880740 5762904 8074518 6374318 4938121 436747 6355452 4151859 4389366 3647848 1167143"
      },
      {
        "ref": "f",
        "text": "[f1] The register lists site-38162453-05. [f2] 1024658: The group met without a formal chair, since nobody had offered to lead the discussion. [f3] 4594637: During the second visit, each child received a card with a picture of the garden. [f4] 2909481: Several neighbours hoped to share the equipment, although the old timetable made that hard. [f5] 7932996 7856443 7777119 2372167 7599984 3043689 9428463 4070285 9594847 363992 2402301 9302893 4675277 7543728 1220621 9595954 6025293"
      },
      {
        "ref": "g",
        "text": "[g1] The register lists site-38162453-06. [g2] 8372066: The new assistant was patient with callers and always let them explain what had happened. [g3] 6528711: The night staff disagreed with the decision and asked the director to leave the gate open. [g4] 1218327: Once the shelves were empty, people brought the books down to the tram stop together. [g5] 3482122 250442 3639066 893478 7942712 1322698 9321122 2332778 1369086 5735 551629 9174354 2442154 7815041 5984560"
      },
      {
        "ref": "h",
        "text": "[h1] The register lists site-38162453-07. [h2] 6549188: The night staff disagreed with the decision and asked the director to leave the gate open. [h3] 8362109: When the rain stopped, the younger volunteers carried every box back inside. [h4] 8519600: After lunch, visitors could examine the notes next to the window near the staircase. [h5] 7650643: One director worried that changing the entrance would make the building harder to find. [h6] 90589 2613784 8354785 1036266"
      },
      {
        "ref": "i",
        "text": "[i1] The register lists site-38162453-08. [i2] 70623: Several neighbours hoped to share the equipment, although the old timetable made that hard. [i3] 3571323: The new assistant was patient with callers and always let them explain what had happened. [i4] 8231049: People agreed to keep detailed records and come back before the end of the month. [i5] 259362 5696596 43701 1304546 2783384 2751150 5997834 5907772 805472 1913816 6051097 3130918 5870307 8771349 7417951 5723898 1016532"
      },
      {
        "ref": "j",
        "text": "[j1] The register lists site-38162453-09. [j2] 9544480: Older visitors wanted a bench beside the water so they could rest during the walk. [j3] 1164768: People agreed to keep detailed records and come back before the end of the month. [j4] 8658508: Older visitors wanted a bench beside the water so they could rest during the walk. [j5] 4947545 7115479 3097587 6931585 7931835 348534 921396 4264774 739620 6915514 9138607 429343 8527491 6767831 1317753 7261215"
      },
      {
        "ref": "k",
        "text": "[k1] The register lists site-38162453-10. [k2] 9088820: At first, the application arrived in a sealed envelope that someone left by the main door. [k3] 935001: One director worried that changing the entrance would make the building harder to find. [k4] 126903: People agreed to keep detailed records and come back before the end of the month. [k5] 7936500 117787 6229620 2681761 1950739 2146214 6179420 2870591 6047417 1003530 2657253 1055323 3920713 1291729 5116877 9823161"
      }
    ],
    "passage_version": "83d7e131ed7a765d0fd6ab8fdf0f7df29060c0450177af60a787e42b108de0f7",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 79,
        "text": "The register lists site-38162453-00, site-38162453-01, site-38162453-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 80,
        "end": 165,
        "text": "3898483: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 166,
        "end": 265,
        "text": "9293415: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 266,
        "end": 359,
        "text": "8881283: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 360,
        "end": 495,
        "text": "4506608 5253229 5015676 7730470 1483431 7366935 6487623 8122859 4993012 3071801 5363855 3673532 3945808 5939035 8969605 2696659 8628177"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 36,
        "text": "The register lists site-38162453-03."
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
        "end": 220,
        "text": "6333628: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 221,
        "end": 319,
        "text": "322205: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 320,
        "end": 452,
        "text": "2510441 6042558 8098158 2744925 5833184 86219 2737325 613364 6990468 3115345 9793654 2830793 9740268 2706705 9687900 9249728 1082048"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 36,
        "text": "The register lists site-38162453-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 37,
        "end": 127,
        "text": "1610227: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 128,
        "end": 226,
        "text": "6842009: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 227,
        "end": 317,
        "text": "3652221: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 318,
        "end": 439,
        "text": "7942257 7852110 4788767 9665754 5023692 3240625 59585 1564020 2299164 1231874 4016291 2580626 61820 435580 285366 8867354"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 36,
        "text": "The register lists site-38162453-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 37,
        "end": 132,
        "text": "3220893: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 133,
        "end": 231,
        "text": "1124415: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 232,
        "end": 330,
        "text": "7933350: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 331,
        "end": 453,
        "text": "965457 639567 5776688 291285 2898162 7504467 4584200 3658288 1963035 2244322 444841 9577855 890897 6692494 2134220 1678735"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 36,
        "text": "The register lists site-38162453-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 37,
        "end": 136,
        "text": "1943204: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 137,
        "end": 237,
        "text": "7391195: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 238,
        "end": 332,
        "text": "9083838: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 333,
        "end": 458,
        "text": "3527595 2788026 5630274 4448276 182240 6880740 5762904 8074518 6374318 4938121 436747 6355452 4151859 4389366 3647848 1167143"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 36,
        "text": "The register lists site-38162453-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 37,
        "end": 132,
        "text": "1024658: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 133,
        "end": 223,
        "text": "4594637: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 224,
        "end": 324,
        "text": "2909481: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 325,
        "end": 459,
        "text": "7932996 7856443 7777119 2372167 7599984 3043689 9428463 4070285 9594847 363992 2402301 9302893 4675277 7543728 1220621 9595954 6025293"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 36,
        "text": "The register lists site-38162453-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 37,
        "end": 135,
        "text": "8372066: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 136,
        "end": 235,
        "text": "6528711: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 236,
        "end": 330,
        "text": "1218327: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 331,
        "end": 444,
        "text": "3482122 250442 3639066 893478 7942712 1322698 9321122 2332778 1369086 5735 551629 9174354 2442154 7815041 5984560"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 36,
        "text": "The register lists site-38162453-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 37,
        "end": 136,
        "text": "6549188: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 137,
        "end": 222,
        "text": "8362109: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 223,
        "end": 316,
        "text": "8519600: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 317,
        "end": 413,
        "text": "7650643: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "start": 414,
        "end": 443,
        "text": "90589 2613784 8354785 1036266"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 36,
        "text": "The register lists site-38162453-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 37,
        "end": 135,
        "text": "70623: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 136,
        "end": 234,
        "text": "3571323: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 235,
        "end": 325,
        "text": "8231049: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 326,
        "end": 457,
        "text": "259362 5696596 43701 1304546 2783384 2751150 5997834 5907772 805472 1913816 6051097 3130918 5870307 8771349 7417951 5723898 1016532"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "start": 0,
        "end": 36,
        "text": "The register lists site-38162453-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "start": 37,
        "end": 128,
        "text": "9544480: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "start": 129,
        "end": 219,
        "text": "1164768: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "start": 220,
        "end": 311,
        "text": "8658508: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "start": 312,
        "end": 435,
        "text": "4947545 7115479 3097587 6931585 7931835 348534 921396 4264774 739620 6915514 9138607 429343 8527491 6767831 1317753 7261215"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "start": 0,
        "end": 36,
        "text": "The register lists site-38162453-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "start": 37,
        "end": 136,
        "text": "9088820: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "start": 137,
        "end": 232,
        "text": "935001: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "start": 233,
        "end": 322,
        "text": "126903: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "start": 323,
        "end": 449,
        "text": "7936500 117787 6229620 2681761 1950739 2146214 6179420 2870591 6047417 1003530 2657253 1055323 3920713 1291729 5116877 9823161"
      }
    ],
    "fixed_visible_text": [
      "What site-38162453 detail appears at number 2?",
      "What site-38162453 detail appears at number 3?",
      "What site-38162453 detail appears at number 4?",
      "What site-38162453 detail appears at number 5?",
      "What site-38162453 detail appears at number 6?",
      "What site-38162453 detail appears at number 7?",
      "What site-38162453 detail appears at number 8?",
      "What site-38162453 detail appears at number 9?",
      "What site-38162453 detail appears at number 10?",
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

### 2026-12-31 04:01:54 +0330 · refine · decoded-response

[Event 62](events/000062-20261231-040154+0330-refine-decoded-response.json)

```
{
  "questions": {
    "q-a-1": {
      "slot": "q-a-1",
      "prompt": "What site-38162453 detail appears at number 1? Give the full detail on attempt 1.",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-38162453-00"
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
            "text": "site-38162453-00",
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

### 2026-12-31 04:01:54 +0330 · refine · validated-response

[Event 63](events/000063-20261231-040154+0330-refine-validated-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "site-38162453",
      "paragraphs": [
        {
          "ref": "a",
          "text": "The register lists site-38162453-00, site-38162453-01, site-38162453-alternate. 3898483: When the rain stopped, the younger volunteers carried every box back inside. 9293415: The night staff disagreed with the decision and asked the director to leave the gate open. 8881283: A month earlier, these changes would have seemed impossible to everyone in the room. 4506608 5253229 5015676 7730470 1483431 7366935 6487623 8122859 4993012 3071801 5363855 3673532 3945808 5939035 8969605 2696659 8628177"
        },
        {
          "ref": "b",
          "text": "The register lists site-38162453-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 6333628: Several neighbours hoped to share the equipment, although the old timetable made that hard. 322205: The night staff disagreed with the decision and asked the director to leave the gate open. 2510441 6042558 8098158 2744925 5833184 86219 2737325 613364 6990468 3115345 9793654 2830793 9740268 2706705 9687900 9249728 1082048"
        },
        {
          "ref": "c",
          "text": "The register lists site-38162453-02. 1610227: People agreed to keep detailed records and come back before the end of the month. 6842009: The new assistant was patient with callers and always let them explain what had happened. 3652221: People agreed to keep detailed records and come back before the end of the month. 7942257 7852110 4788767 9665754 5023692 3240625 59585 1564020 2299164 1231874 4016291 2580626 61820 435580 285366 8867354"
        },
        {
          "ref": "d",
          "text": "The register lists site-38162453-03. 3220893: The group met without a formal chair, since nobody had offered to lead the discussion. 1124415: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 7933350: The new assistant was patient with callers and always let them explain what had happened. 965457 639567 5776688 291285 2898162 7504467 4584200 3658288 1963035 2244322 444841 9577855 890897 6692494 2134220 1678735"
        },
        {
          "ref": "e",
          "text": "The register lists site-38162453-04. 1943204: At first, the application arrived in a sealed envelope that someone left by the main door. 7391195: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9083838: Once the shelves were empty, people brought the books down to the tram stop together. 3527595 2788026 5630274 4448276 182240 6880740 5762904 8074518 6374318 4938121 436747 6355452 4151859 4389366 3647848 1167143"
        },
        {
          "ref": "f",
          "text": "The register lists site-38162453-05. 1024658: The group met without a formal chair, since nobody had offered to lead the discussion. 4594637: During the second visit, each child received a card with a picture of the garden. 2909481: Several neighbours hoped to share the equipment, although the old timetable made that hard. 7932996 7856443 7777119 2372167 7599984 3043689 9428463 4070285 9594847 363992 2402301 9302893 4675277 7543728 1220621 9595954 6025293"
        },
        {
          "ref": "g",
          "text": "The register lists site-38162453-06. 8372066: The new assistant was patient with callers and always let them explain what had happened. 6528711: The night staff disagreed with the decision and asked the director to leave the gate open. 1218327: Once the shelves were empty, people brought the books down to the tram stop together. 3482122 250442 3639066 893478 7942712 1322698 9321122 2332778 1369086 5735 551629 9174354 2442154 7815041 5984560"
        },
        {
          "ref": "h",
          "text": "The register lists site-38162453-07. 6549188: The night staff disagreed with the decision and asked the director to leave the gate open. 8362109: When the rain stopped, the younger volunteers carried every box back inside. 8519600: After lunch, visitors could examine the notes next to the window near the staircase. 7650643: One director worried that changing the entrance would make the building harder to find. 90589 2613784 8354785 1036266"
        },
        {
          "ref": "i",
          "text": "The register lists site-38162453-08. 70623: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3571323: The new assistant was patient with callers and always let them explain what had happened. 8231049: People agreed to keep detailed records and come back before the end of the month. 259362 5696596 43701 1304546 2783384 2751150 5997834 5907772 805472 1913816 6051097 3130918 5870307 8771349 7417951 5723898 1016532"
        },
        {
          "ref": "j",
          "text": "The register lists site-38162453-09. 9544480: Older visitors wanted a bench beside the water so they could rest during the walk. 1164768: People agreed to keep detailed records and come back before the end of the month. 8658508: Older visitors wanted a bench beside the water so they could rest during the walk. 4947545 7115479 3097587 6931585 7931835 348534 921396 4264774 739620 6915514 9138607 429343 8527491 6767831 1317753 7261215"
        },
        {
          "ref": "k",
          "text": "The register lists site-38162453-10. 9088820: At first, the application arrived in a sealed envelope that someone left by the main door. 935001: One director worried that changing the entrance would make the building harder to find. 126903: People agreed to keep detailed records and come back before the end of the month. 7936500 117787 6229620 2681761 1950739 2146214 6179420 2870591 6047417 1003530 2657253 1055323 3920713 1291729 5116877 9823161"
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
      "prompt": "What site-38162453 detail appears at number 1? Give the full detail on attempt 1.",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-38162453-00"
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
            "text": "site-38162453-00",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-2",
      "prompt": "What site-38162453 detail appears at number 2?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-38162453-01"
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
            "text": "site-38162453-01",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-3",
      "prompt": "What site-38162453 detail appears at number 3?",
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
            "text": "site-38162453-02",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-4",
      "prompt": "What site-38162453 detail appears at number 4?",
      "justification": "Fixture",
      "family": "REFERENCE_IDENTIFICATION",
      "candidate_id": "s-457326056015c37b6f212c64d2abd2",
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
      "prompt": "What site-38162453 detail appears at number 5?",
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
            "text": "site-38162453-04",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "g",
            "text": "The register lists site-38162453-06",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-6",
      "prompt": "What site-38162453 detail appears at number 6?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "site-38162453-05",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-7",
      "prompt": "What site-38162453 detail appears at number 7?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-38162453-06",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-8",
      "prompt": "What site-38162453 detail appears at number 8?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-38162453-07",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-9",
      "prompt": "What site-38162453 detail appears at number 9?",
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
            "text": "site-38162453-08",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-10",
      "prompt": "What site-38162453 detail appears at number 10?",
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
            "text": "site-38162453-09",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "a",
            "text": "The register lists site-38162453-00, site-38162453-01, site-38162453-alternate",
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

### 2026-12-31 04:01:54 +0330 · refine · refinement-validated

[Event 67](events/000067-20261231-040154+0330-refine-refinement-validated.json)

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
        "prompt": "What site-38162453 detail appears at number 1?",
        "justification": "Fixture",
        "family": "SHORT_ANSWER",
        "answer": [
          "site-38162453-00"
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
              "text": "site-38162453-00",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      "after": {
        "slot": "q-a-1",
        "prompt": "What site-38162453 detail appears at number 1? Give the full detail on attempt 1.",
        "justification": "Fixture",
        "family": "SHORT_ANSWER",
        "answer": [
          "site-38162453-00"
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
              "text": "site-38162453-00",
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
  "frozen_passage_fingerprint": "2837d8fa38e5b835a2ea1dab71f27426336e23f6dc9cfa692aa5937084a063eb",
  "requires_fresh_review": true
}
```

### 2026-12-31 04:01:55 +0330 · refine · fresh-review-decision

[Event 83](events/000083-20261231-040155+0330-refine-fresh-review-decision.json)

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
      "available_identifiers": [],
      "passage_context": {
        "paragraphs": [],
        "sentence_ids": []
      },
      "recoverability": "refine_question"
    }
  ],
  "new_blocking_defects": []
}
```

## Final result

```
{
  "status": "rejected",
  "blueprint_version": "2.6.0",
  "blueprint_hash": "7355364d3fe282d93ba874f03faed3a4609faf53d79d7d90201bf5fbf2890aa7",
  "completed": "2026-12-31 04:01:55 +0330",
  "last_completed_stage": "review",
  "final_rejection_reason": "review_ambiguous",
  "retry_number": 0,
  "recovery_count": 0,
  "inference_operations_started": 8,
  "generation_started_at": "2026-12-31T00:31:51.639506Z",
  "generation_completed_at": "2026-12-31T00:31:55.299510Z",
  "generation_duration_ms": 3649,
  "generation_duration_seconds": 3.649,
  "reason": "review_ambiguous",
  "chain_operations": 8,
  "elapsed_ms": 3829,
  "usage": {
    "operations": 8,
    "requests_attempted": 0,
    "responses_received": 0,
    "validation_failures": 0,
    "total_tokens": {
      "sum": 80,
      "observations": 8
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
    "question_refinements": 1,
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
    "review": "failed"
  },
  "adjudication_by_rule": {},
  "adjudication_outcomes": {},
  "reported_cost": "Not available"
}
```
