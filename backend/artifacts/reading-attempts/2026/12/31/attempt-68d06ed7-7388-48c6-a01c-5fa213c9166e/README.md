# Reading attempt

## Attempt overview

Created 2026-12-31 04:29:18 +0330 (Asia/Tehran). Noted status: rejected.

```
{
  "logging_schema_version": 1,
  "attempt_id": "68d06ed7-7388-48c6-a01c-5fa213c9166e",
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
  "session_id": "b94093e2-826f-42ba-9b49-79ee86c7442a",
  "provider_and_model": {
    "provider": "injected"
  }
}
```

[Timeline](timeline.md) · [Attempt metadata](attempt.json)

## Generation configuration

### 2026-12-31 04:29:18 +0330 · configuration · assessment-contract

[Event 2](events/000002-20261231-042918+0330-configuration-assessment-contract.json)

```
{
  "module_id": "1f306791-2823-446e-9029-3cf1eaf07a08",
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
      "genre": "feature_article",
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
  "blueprint_hash": "7355364d3fe282d93ba874f03faed3a4609faf53d79d7d90201bf5fbf2890aa7",
  "stage_configuration": {
    "provider": "injected"
  },
  "budgets": {
    "operations": 12,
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
    "deadline_at": "2026-12-31T01:14:18.087422+00:00"
  }
}
```

### 2026-12-31 04:29:20 +0330 · configuration · assessment-contract

[Event 62](events/000062-20261231-042920+0330-configuration-assessment-contract.json)

```
{
  "module_id": "64f13cdd-9829-4f0e-bc3b-71dc967b74fe",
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
      "genre": "feature_article",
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
  "blueprint_hash": "7355364d3fe282d93ba874f03faed3a4609faf53d79d7d90201bf5fbf2890aa7",
  "stage_configuration": {
    "provider": "injected"
  },
  "budgets": {
    "operations": 12,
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
    "deadline_at": "2026-12-31T01:14:18.087422+00:00"
  }
}
```

## Passage generation

### 2026-12-31 04:29:18 +0330 · passage · operation-started

[Event 5](events/000005-20261231-042918+0330-passage-operation-started.json)

```
{
  "module_id": "1f306791-2823-446e-9029-3cf1eaf07a08",
  "operation": "generate",
  "request": {
    "_candidate_id": "1f306791-2823-446e-9029-3cf1eaf07a08",
    "slots": [
      {
        "slot": "passage-a",
        "band": "B2",
        "genre": "feature_article",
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

### 2026-12-31 04:29:18 +0330 · passage · decoded-response

[Event 6](events/000006-20261231-042918+0330-passage-decoded-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "site-85471091",
      "paragraphs": [
        {
          "ref": "a",
          "text": "The register lists site-85471091-00, site-85471091-01, site-85471091-alternate. 4451365: People agreed to keep detailed records and come back before the end of the month. 9936023: The manager cancelled the appointment and put the newspapers back on their original shelf. 9550273: One director worried that changing the entrance would make the building harder to find. 7577418 2764490 5448576 6391028 3666278 129265 5784158 2395649 5318370 9272014 8470877 7288461 8700973 6372089 529943 6880362"
        },
        {
          "ref": "b",
          "text": "The register lists site-85471091-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 7738983: People agreed to keep detailed records and come back before the end of the month. 2052894: Before the holidays, the committee asked residents to write one observation on a postcard. 3041326: After lunch, visitors could examine the notes next to the window near the staircase. 5683094 6720787 3579327"
        },
        {
          "ref": "c",
          "text": "The register lists site-85471091-02. 4730223: People agreed to keep detailed records and come back before the end of the month. 6106771: The new assistant was patient with callers and always let them explain what had happened. 8346593: When the rain stopped, the younger volunteers carried every box back inside. 7591097: After lunch, visitors could examine the notes next to the window near the staircase. 6110118 6341616 5966355 4363475"
        },
        {
          "ref": "d",
          "text": "The register lists site-85471091-03. 1165059: After lunch, visitors could examine the notes next to the window near the staircase. 8796256: At first, the application arrived in a sealed envelope that someone left by the main door. 5071595: One director worried that changing the entrance would make the building harder to find. 2577359 2068019 6560820 1425379 1431202 402888 9059683 2199887 5667957 3686313 2916089 3233276 8453753 8692087 7060082 4734160 5581694"
        },
        {
          "ref": "e",
          "text": "The register lists site-85471091-04. 3962986: After lunch, visitors could examine the notes next to the window near the staircase. 5826906: Older visitors wanted a bench beside the water so they could rest during the walk. 6691901: At first, the application arrived in a sealed envelope that someone left by the main door. 6731353 2790931 3112449 4698936 4613325 2741915 3221957 8333490 5726714 1670236 2687248 8448946 229791 1867780 2156937 8404101"
        },
        {
          "ref": "f",
          "text": "The register lists site-85471091-05. 5588421: The night staff disagreed with the decision and asked the director to leave the gate open. 1162313: After lunch, visitors could examine the notes next to the window near the staircase. 305344: People agreed to keep detailed records and come back before the end of the month. 8627121 1847409 361632 6118601 4082985 2954567 6513364 5284992 380546 4055724 7621755 3337855 6753402 8785680 4196086 9538389"
        },
        {
          "ref": "g",
          "text": "The register lists site-85471091-06. 3190998: After lunch, visitors could examine the notes next to the window near the staircase. 6102711: The manager cancelled the appointment and put the newspapers back on their original shelf. 2073275: At first, the application arrived in a sealed envelope that someone left by the main door. 8880553 4888059 2729280 9572463 9915985 3838620 4927869 7176467 8184909 2980737 5294000 4838108 2058322 6149472 8777892 3965578 6910672"
        },
        {
          "ref": "h",
          "text": "The register lists site-85471091-07. 897017: The manager cancelled the appointment and put the newspapers back on their original shelf. 961494: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 375545: Older visitors wanted a bench beside the water so they could rest during the walk. 1157385 6049693 2901666 9653103 5111235 8070659 5812088 7073849 7500805 2680748 6015196 9567595 5544338 2405445 8351022 6148227 35591"
        },
        {
          "ref": "i",
          "text": "The register lists site-85471091-08. 29291: After lunch, visitors could examine the notes next to the window near the staircase. 4534669: Older visitors wanted a bench beside the water so they could rest during the walk. 7905871: The manager cancelled the appointment and put the newspapers back on their original shelf. 6831755: Before the holidays, the committee asked residents to write one observation on a postcard. 3843595 6408676 9619183"
        },
        {
          "ref": "j",
          "text": "The register lists site-85471091-09. 4556703: Several neighbours hoped to share the equipment, although the old timetable made that hard. 6611605: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 3214287: The manager cancelled the appointment and put the newspapers back on their original shelf. 5263423: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3709476 4517064 2017198"
        },
        {
          "ref": "k",
          "text": "The register lists site-85471091-10. 1118376: The new assistant was patient with callers and always let them explain what had happened. 7063018: The new assistant was patient with callers and always let them explain what had happened. 5538215: Once the shelves were empty, people brought the books down to the tram stop together. 2709269 1380442 7583483 855934 9264758 5578009 4186526 6910241 6672672 1139629 6079681 6434425 8412368 2079245 1035315 3082088"
        }
      ]
    }
  ]
}
```

### 2026-12-31 04:29:18 +0330 · passage · validated-response

[Event 7](events/000007-20261231-042918+0330-passage-validated-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "site-85471091",
      "paragraphs": [
        {
          "ref": "a",
          "text": "The register lists site-85471091-00, site-85471091-01, site-85471091-alternate. 4451365: People agreed to keep detailed records and come back before the end of the month. 9936023: The manager cancelled the appointment and put the newspapers back on their original shelf. 9550273: One director worried that changing the entrance would make the building harder to find. 7577418 2764490 5448576 6391028 3666278 129265 5784158 2395649 5318370 9272014 8470877 7288461 8700973 6372089 529943 6880362"
        },
        {
          "ref": "b",
          "text": "The register lists site-85471091-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 7738983: People agreed to keep detailed records and come back before the end of the month. 2052894: Before the holidays, the committee asked residents to write one observation on a postcard. 3041326: After lunch, visitors could examine the notes next to the window near the staircase. 5683094 6720787 3579327"
        },
        {
          "ref": "c",
          "text": "The register lists site-85471091-02. 4730223: People agreed to keep detailed records and come back before the end of the month. 6106771: The new assistant was patient with callers and always let them explain what had happened. 8346593: When the rain stopped, the younger volunteers carried every box back inside. 7591097: After lunch, visitors could examine the notes next to the window near the staircase. 6110118 6341616 5966355 4363475"
        },
        {
          "ref": "d",
          "text": "The register lists site-85471091-03. 1165059: After lunch, visitors could examine the notes next to the window near the staircase. 8796256: At first, the application arrived in a sealed envelope that someone left by the main door. 5071595: One director worried that changing the entrance would make the building harder to find. 2577359 2068019 6560820 1425379 1431202 402888 9059683 2199887 5667957 3686313 2916089 3233276 8453753 8692087 7060082 4734160 5581694"
        },
        {
          "ref": "e",
          "text": "The register lists site-85471091-04. 3962986: After lunch, visitors could examine the notes next to the window near the staircase. 5826906: Older visitors wanted a bench beside the water so they could rest during the walk. 6691901: At first, the application arrived in a sealed envelope that someone left by the main door. 6731353 2790931 3112449 4698936 4613325 2741915 3221957 8333490 5726714 1670236 2687248 8448946 229791 1867780 2156937 8404101"
        },
        {
          "ref": "f",
          "text": "The register lists site-85471091-05. 5588421: The night staff disagreed with the decision and asked the director to leave the gate open. 1162313: After lunch, visitors could examine the notes next to the window near the staircase. 305344: People agreed to keep detailed records and come back before the end of the month. 8627121 1847409 361632 6118601 4082985 2954567 6513364 5284992 380546 4055724 7621755 3337855 6753402 8785680 4196086 9538389"
        },
        {
          "ref": "g",
          "text": "The register lists site-85471091-06. 3190998: After lunch, visitors could examine the notes next to the window near the staircase. 6102711: The manager cancelled the appointment and put the newspapers back on their original shelf. 2073275: At first, the application arrived in a sealed envelope that someone left by the main door. 8880553 4888059 2729280 9572463 9915985 3838620 4927869 7176467 8184909 2980737 5294000 4838108 2058322 6149472 8777892 3965578 6910672"
        },
        {
          "ref": "h",
          "text": "The register lists site-85471091-07. 897017: The manager cancelled the appointment and put the newspapers back on their original shelf. 961494: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 375545: Older visitors wanted a bench beside the water so they could rest during the walk. 1157385 6049693 2901666 9653103 5111235 8070659 5812088 7073849 7500805 2680748 6015196 9567595 5544338 2405445 8351022 6148227 35591"
        },
        {
          "ref": "i",
          "text": "The register lists site-85471091-08. 29291: After lunch, visitors could examine the notes next to the window near the staircase. 4534669: Older visitors wanted a bench beside the water so they could rest during the walk. 7905871: The manager cancelled the appointment and put the newspapers back on their original shelf. 6831755: Before the holidays, the committee asked residents to write one observation on a postcard. 3843595 6408676 9619183"
        },
        {
          "ref": "j",
          "text": "The register lists site-85471091-09. 4556703: Several neighbours hoped to share the equipment, although the old timetable made that hard. 6611605: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 3214287: The manager cancelled the appointment and put the newspapers back on their original shelf. 5263423: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3709476 4517064 2017198"
        },
        {
          "ref": "k",
          "text": "The register lists site-85471091-10. 1118376: The new assistant was patient with callers and always let them explain what had happened. 7063018: The new assistant was patient with callers and always let them explain what had happened. 5538215: Once the shelves were empty, people brought the books down to the tram stop together. 2709269 1380442 7583483 855934 9264758 5578009 4186526 6910241 6672672 1139629 6079681 6434425 8412368 2079245 1035315 3082088"
        }
      ]
    }
  ]
}
```

### 2026-12-31 04:29:18 +0330 · passage · passage-validation

[Event 9](events/000009-20261231-042918+0330-passage-passage-validation.json)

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

### 2026-12-31 04:29:18 +0330 · passage_suitability · operation-started

[Event 11](events/000011-20261231-042918+0330-passage_suitability-operation-started.json)

```
{
  "module_id": "1f306791-2823-446e-9029-3cf1eaf07a08",
  "operation": "generate",
  "request": {
    "passage_version": "3145a77abc72a7bd4c4886a730b0bdb9a3c67edc97ee570d07d4422143fd2ee1",
    "title": "site-85471091",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "text": "The register lists site-85471091-00, site-85471091-01, site-85471091-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "text": "4451365: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "text": "9936023: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "text": "9550273: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "text": "7577418 2764490 5448576 6391028 3666278 129265 5784158 2395649 5318370 9272014 8470877 7288461 8700973 6372089 529943 6880362"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "text": "The register lists site-85471091-03."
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
        "text": "7738983: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "text": "2052894: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "text": "3041326: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "text": "5683094 6720787 3579327"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "text": "The register lists site-85471091-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "text": "4730223: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "text": "6106771: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "text": "8346593: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "text": "7591097: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "text": "6110118 6341616 5966355 4363475"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "text": "The register lists site-85471091-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "text": "1165059: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "text": "8796256: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "text": "5071595: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "text": "2577359 2068019 6560820 1425379 1431202 402888 9059683 2199887 5667957 3686313 2916089 3233276 8453753 8692087 7060082 4734160 5581694"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "text": "The register lists site-85471091-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "text": "3962986: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "text": "5826906: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "text": "6691901: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "text": "6731353 2790931 3112449 4698936 4613325 2741915 3221957 8333490 5726714 1670236 2687248 8448946 229791 1867780 2156937 8404101"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "text": "The register lists site-85471091-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "text": "5588421: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "text": "1162313: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "text": "305344: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "text": "8627121 1847409 361632 6118601 4082985 2954567 6513364 5284992 380546 4055724 7621755 3337855 6753402 8785680 4196086 9538389"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "text": "The register lists site-85471091-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "text": "3190998: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "text": "6102711: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "text": "2073275: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "text": "8880553 4888059 2729280 9572463 9915985 3838620 4927869 7176467 8184909 2980737 5294000 4838108 2058322 6149472 8777892 3965578 6910672"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "text": "The register lists site-85471091-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "text": "897017: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "text": "961494: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "text": "375545: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "text": "1157385 6049693 2901666 9653103 5111235 8070659 5812088 7073849 7500805 2680748 6015196 9567595 5544338 2405445 8351022 6148227 35591"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "text": "The register lists site-85471091-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "text": "29291: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "text": "4534669: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "text": "7905871: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "text": "6831755: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "text": "3843595 6408676 9619183"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "text": "The register lists site-85471091-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "text": "4556703: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "text": "6611605: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "text": "3214287: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "text": "5263423: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "j6",
        "paragraph": "j",
        "text": "3709476 4517064 2017198"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "text": "The register lists site-85471091-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "text": "1118376: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "text": "7063018: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "text": "5538215: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "text": "2709269 1380442 7583483 855934 9264758 5578009 4186526 6910241 6672672 1139629 6079681 6434425 8412368 2079245 1035315 3082088"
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
        "title": "site-85471091",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-85471091-00, site-85471091-01, site-85471091-alternate. 4451365: People agreed to keep detailed records and come back before the end of the month. 9936023: The manager cancelled the appointment and put the newspapers back on their original shelf. 9550273: One director worried that changing the entrance would make the building harder to find. 7577418 2764490 5448576 6391028 3666278 129265 5784158 2395649 5318370 9272014 8470877 7288461 8700973 6372089 529943 6880362"
          },
          {
            "ref": "b",
            "text": "The register lists site-85471091-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 7738983: People agreed to keep detailed records and come back before the end of the month. 2052894: Before the holidays, the committee asked residents to write one observation on a postcard. 3041326: After lunch, visitors could examine the notes next to the window near the staircase. 5683094 6720787 3579327"
          },
          {
            "ref": "c",
            "text": "The register lists site-85471091-02. 4730223: People agreed to keep detailed records and come back before the end of the month. 6106771: The new assistant was patient with callers and always let them explain what had happened. 8346593: When the rain stopped, the younger volunteers carried every box back inside. 7591097: After lunch, visitors could examine the notes next to the window near the staircase. 6110118 6341616 5966355 4363475"
          },
          {
            "ref": "d",
            "text": "The register lists site-85471091-03. 1165059: After lunch, visitors could examine the notes next to the window near the staircase. 8796256: At first, the application arrived in a sealed envelope that someone left by the main door. 5071595: One director worried that changing the entrance would make the building harder to find. 2577359 2068019 6560820 1425379 1431202 402888 9059683 2199887 5667957 3686313 2916089 3233276 8453753 8692087 7060082 4734160 5581694"
          },
          {
            "ref": "e",
            "text": "The register lists site-85471091-04. 3962986: After lunch, visitors could examine the notes next to the window near the staircase. 5826906: Older visitors wanted a bench beside the water so they could rest during the walk. 6691901: At first, the application arrived in a sealed envelope that someone left by the main door. 6731353 2790931 3112449 4698936 4613325 2741915 3221957 8333490 5726714 1670236 2687248 8448946 229791 1867780 2156937 8404101"
          },
          {
            "ref": "f",
            "text": "The register lists site-85471091-05. 5588421: The night staff disagreed with the decision and asked the director to leave the gate open. 1162313: After lunch, visitors could examine the notes next to the window near the staircase. 305344: People agreed to keep detailed records and come back before the end of the month. 8627121 1847409 361632 6118601 4082985 2954567 6513364 5284992 380546 4055724 7621755 3337855 6753402 8785680 4196086 9538389"
          },
          {
            "ref": "g",
            "text": "The register lists site-85471091-06. 3190998: After lunch, visitors could examine the notes next to the window near the staircase. 6102711: The manager cancelled the appointment and put the newspapers back on their original shelf. 2073275: At first, the application arrived in a sealed envelope that someone left by the main door. 8880553 4888059 2729280 9572463 9915985 3838620 4927869 7176467 8184909 2980737 5294000 4838108 2058322 6149472 8777892 3965578 6910672"
          },
          {
            "ref": "h",
            "text": "The register lists site-85471091-07. 897017: The manager cancelled the appointment and put the newspapers back on their original shelf. 961494: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 375545: Older visitors wanted a bench beside the water so they could rest during the walk. 1157385 6049693 2901666 9653103 5111235 8070659 5812088 7073849 7500805 2680748 6015196 9567595 5544338 2405445 8351022 6148227 35591"
          },
          {
            "ref": "i",
            "text": "The register lists site-85471091-08. 29291: After lunch, visitors could examine the notes next to the window near the staircase. 4534669: Older visitors wanted a bench beside the water so they could rest during the walk. 7905871: The manager cancelled the appointment and put the newspapers back on their original shelf. 6831755: Before the holidays, the committee asked residents to write one observation on a postcard. 3843595 6408676 9619183"
          },
          {
            "ref": "j",
            "text": "The register lists site-85471091-09. 4556703: Several neighbours hoped to share the equipment, although the old timetable made that hard. 6611605: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 3214287: The manager cancelled the appointment and put the newspapers back on their original shelf. 5263423: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3709476 4517064 2017198"
          },
          {
            "ref": "k",
            "text": "The register lists site-85471091-10. 1118376: The new assistant was patient with callers and always let them explain what had happened. 7063018: The new assistant was patient with callers and always let them explain what had happened. 5538215: Once the shelves were empty, people brought the books down to the tram stop together. 2709269 1380442 7583483 855934 9264758 5578009 4186526 6910241 6672672 1139629 6079681 6434425 8412368 2079245 1035315 3082088"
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

### 2026-12-31 04:29:18 +0330 · passage_suitability · decoded-response

[Event 12](events/000012-20261231-042918+0330-passage_suitability-decoded-response.json)

```
{
  "passage_version": "3145a77abc72a7bd4c4886a730b0bdb9a3c67edc97ee570d07d4422143fd2ee1",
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

### 2026-12-31 04:29:18 +0330 · passage_suitability · validated-response

[Event 13](events/000013-20261231-042918+0330-passage_suitability-validated-response.json)

```
{
  "passage_version": "3145a77abc72a7bd4c4886a730b0bdb9a3c67edc97ee570d07d4422143fd2ee1",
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

### 2026-12-31 04:29:18 +0330 · passage_suitability · suitability-record-validation

[Event 15](events/000015-20261231-042918+0330-passage_suitability-suitability-record-validation.json)

```
{
  "attempt": 1,
  "passage_version": "3145a77abc72a7bd4c4886a730b0bdb9a3c67edc97ee570d07d4422143fd2ee1",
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

### 2026-12-31 04:29:18 +0330 · passage_suitability · suitability-disposition

[Event 16](events/000016-20261231-042918+0330-passage_suitability-suitability-disposition.json)

```
{
  "passage_version": "3145a77abc72a7bd4c4886a730b0bdb9a3c67edc97ee570d07d4422143fd2ee1",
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
  "global_operations_remaining": 10,
  "global_http_requests_remaining": 14
}
```

### 2026-12-31 04:29:19 +0330 · passage · passage-retained

[Event 31](events/000031-20261231-042919+0330-passage-passage-retained.json)

```
{
  "passage_version": "3145a77abc72a7bd4c4886a730b0bdb9a3c67edc97ee570d07d4422143fd2ee1",
  "reason": "approved_opportunities_satisfy_blueprint"
}
```

### 2026-12-31 04:29:19 +0330 · passage · passage-frozen

[Event 33](events/000033-20261231-042919+0330-passage-passage-frozen.json)

```
[
  {
    "slot": "passage-a",
    "title": "site-85471091",
    "paragraphs": [
      {
        "ref": "a",
        "text": "The register lists site-85471091-00, site-85471091-01, site-85471091-alternate. 4451365: People agreed to keep detailed records and come back before the end of the month. 9936023: The manager cancelled the appointment and put the newspapers back on their original shelf. 9550273: One director worried that changing the entrance would make the building harder to find. 7577418 2764490 5448576 6391028 3666278 129265 5784158 2395649 5318370 9272014 8470877 7288461 8700973 6372089 529943 6880362"
      },
      {
        "ref": "b",
        "text": "The register lists site-85471091-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 7738983: People agreed to keep detailed records and come back before the end of the month. 2052894: Before the holidays, the committee asked residents to write one observation on a postcard. 3041326: After lunch, visitors could examine the notes next to the window near the staircase. 5683094 6720787 3579327"
      },
      {
        "ref": "c",
        "text": "The register lists site-85471091-02. 4730223: People agreed to keep detailed records and come back before the end of the month. 6106771: The new assistant was patient with callers and always let them explain what had happened. 8346593: When the rain stopped, the younger volunteers carried every box back inside. 7591097: After lunch, visitors could examine the notes next to the window near the staircase. 6110118 6341616 5966355 4363475"
      },
      {
        "ref": "d",
        "text": "The register lists site-85471091-03. 1165059: After lunch, visitors could examine the notes next to the window near the staircase. 8796256: At first, the application arrived in a sealed envelope that someone left by the main door. 5071595: One director worried that changing the entrance would make the building harder to find. 2577359 2068019 6560820 1425379 1431202 402888 9059683 2199887 5667957 3686313 2916089 3233276 8453753 8692087 7060082 4734160 5581694"
      },
      {
        "ref": "e",
        "text": "The register lists site-85471091-04. 3962986: After lunch, visitors could examine the notes next to the window near the staircase. 5826906: Older visitors wanted a bench beside the water so they could rest during the walk. 6691901: At first, the application arrived in a sealed envelope that someone left by the main door. 6731353 2790931 3112449 4698936 4613325 2741915 3221957 8333490 5726714 1670236 2687248 8448946 229791 1867780 2156937 8404101"
      },
      {
        "ref": "f",
        "text": "The register lists site-85471091-05. 5588421: The night staff disagreed with the decision and asked the director to leave the gate open. 1162313: After lunch, visitors could examine the notes next to the window near the staircase. 305344: People agreed to keep detailed records and come back before the end of the month. 8627121 1847409 361632 6118601 4082985 2954567 6513364 5284992 380546 4055724 7621755 3337855 6753402 8785680 4196086 9538389"
      },
      {
        "ref": "g",
        "text": "The register lists site-85471091-06. 3190998: After lunch, visitors could examine the notes next to the window near the staircase. 6102711: The manager cancelled the appointment and put the newspapers back on their original shelf. 2073275: At first, the application arrived in a sealed envelope that someone left by the main door. 8880553 4888059 2729280 9572463 9915985 3838620 4927869 7176467 8184909 2980737 5294000 4838108 2058322 6149472 8777892 3965578 6910672"
      },
      {
        "ref": "h",
        "text": "The register lists site-85471091-07. 897017: The manager cancelled the appointment and put the newspapers back on their original shelf. 961494: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 375545: Older visitors wanted a bench beside the water so they could rest during the walk. 1157385 6049693 2901666 9653103 5111235 8070659 5812088 7073849 7500805 2680748 6015196 9567595 5544338 2405445 8351022 6148227 35591"
      },
      {
        "ref": "i",
        "text": "The register lists site-85471091-08. 29291: After lunch, visitors could examine the notes next to the window near the staircase. 4534669: Older visitors wanted a bench beside the water so they could rest during the walk. 7905871: The manager cancelled the appointment and put the newspapers back on their original shelf. 6831755: Before the holidays, the committee asked residents to write one observation on a postcard. 3843595 6408676 9619183"
      },
      {
        "ref": "j",
        "text": "The register lists site-85471091-09. 4556703: Several neighbours hoped to share the equipment, although the old timetable made that hard. 6611605: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 3214287: The manager cancelled the appointment and put the newspapers back on their original shelf. 5263423: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3709476 4517064 2017198"
      },
      {
        "ref": "k",
        "text": "The register lists site-85471091-10. 1118376: The new assistant was patient with callers and always let them explain what had happened. 7063018: The new assistant was patient with callers and always let them explain what had happened. 5538215: Once the shelves were empty, people brought the books down to the tram stop together. 2709269 1380442 7583483 855934 9264758 5578009 4186526 6910241 6672672 1139629 6079681 6434425 8412368 2079245 1035315 3082088"
      }
    ]
  }
]
```

## Question generation

### 2026-12-31 04:29:18 +0330 · question_feasibility · operation-started

[Event 18](events/000018-20261231-042918+0330-question_feasibility-operation-started.json)

```
{
  "module_id": "1f306791-2823-446e-9029-3cf1eaf07a08",
  "operation": "generate",
  "request": {
    "passage_version": "3145a77abc72a7bd4c4886a730b0bdb9a3c67edc97ee570d07d4422143fd2ee1",
    "title": "site-85471091",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "text": "The register lists site-85471091-00, site-85471091-01, site-85471091-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "text": "4451365: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "text": "9936023: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "text": "9550273: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "text": "7577418 2764490 5448576 6391028 3666278 129265 5784158 2395649 5318370 9272014 8470877 7288461 8700973 6372089 529943 6880362"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "text": "The register lists site-85471091-03."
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
        "text": "7738983: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "text": "2052894: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "text": "3041326: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "text": "5683094 6720787 3579327"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "text": "The register lists site-85471091-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "text": "4730223: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "text": "6106771: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "text": "8346593: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "text": "7591097: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "text": "6110118 6341616 5966355 4363475"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "text": "The register lists site-85471091-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "text": "1165059: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "text": "8796256: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "text": "5071595: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "text": "2577359 2068019 6560820 1425379 1431202 402888 9059683 2199887 5667957 3686313 2916089 3233276 8453753 8692087 7060082 4734160 5581694"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "text": "The register lists site-85471091-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "text": "3962986: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "text": "5826906: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "text": "6691901: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "text": "6731353 2790931 3112449 4698936 4613325 2741915 3221957 8333490 5726714 1670236 2687248 8448946 229791 1867780 2156937 8404101"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "text": "The register lists site-85471091-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "text": "5588421: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "text": "1162313: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "text": "305344: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "text": "8627121 1847409 361632 6118601 4082985 2954567 6513364 5284992 380546 4055724 7621755 3337855 6753402 8785680 4196086 9538389"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "text": "The register lists site-85471091-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "text": "3190998: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "text": "6102711: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "text": "2073275: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "text": "8880553 4888059 2729280 9572463 9915985 3838620 4927869 7176467 8184909 2980737 5294000 4838108 2058322 6149472 8777892 3965578 6910672"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "text": "The register lists site-85471091-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "text": "897017: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "text": "961494: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "text": "375545: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "text": "1157385 6049693 2901666 9653103 5111235 8070659 5812088 7073849 7500805 2680748 6015196 9567595 5544338 2405445 8351022 6148227 35591"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "text": "The register lists site-85471091-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "text": "29291: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "text": "4534669: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "text": "7905871: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "text": "6831755: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "text": "3843595 6408676 9619183"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "text": "The register lists site-85471091-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "text": "4556703: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "text": "6611605: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "text": "3214287: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "text": "5263423: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "j6",
        "paragraph": "j",
        "text": "3709476 4517064 2017198"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "text": "The register lists site-85471091-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "text": "1118376: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "text": "7063018: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "text": "5538215: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "text": "2709269 1380442 7583483 855934 9264758 5578009 4186526 6910241 6672672 1139629 6079681 6434425 8412368 2079245 1035315 3082088"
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
        "title": "site-85471091",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-85471091-00, site-85471091-01, site-85471091-alternate. 4451365: People agreed to keep detailed records and come back before the end of the month. 9936023: The manager cancelled the appointment and put the newspapers back on their original shelf. 9550273: One director worried that changing the entrance would make the building harder to find. 7577418 2764490 5448576 6391028 3666278 129265 5784158 2395649 5318370 9272014 8470877 7288461 8700973 6372089 529943 6880362"
          },
          {
            "ref": "b",
            "text": "The register lists site-85471091-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 7738983: People agreed to keep detailed records and come back before the end of the month. 2052894: Before the holidays, the committee asked residents to write one observation on a postcard. 3041326: After lunch, visitors could examine the notes next to the window near the staircase. 5683094 6720787 3579327"
          },
          {
            "ref": "c",
            "text": "The register lists site-85471091-02. 4730223: People agreed to keep detailed records and come back before the end of the month. 6106771: The new assistant was patient with callers and always let them explain what had happened. 8346593: When the rain stopped, the younger volunteers carried every box back inside. 7591097: After lunch, visitors could examine the notes next to the window near the staircase. 6110118 6341616 5966355 4363475"
          },
          {
            "ref": "d",
            "text": "The register lists site-85471091-03. 1165059: After lunch, visitors could examine the notes next to the window near the staircase. 8796256: At first, the application arrived in a sealed envelope that someone left by the main door. 5071595: One director worried that changing the entrance would make the building harder to find. 2577359 2068019 6560820 1425379 1431202 402888 9059683 2199887 5667957 3686313 2916089 3233276 8453753 8692087 7060082 4734160 5581694"
          },
          {
            "ref": "e",
            "text": "The register lists site-85471091-04. 3962986: After lunch, visitors could examine the notes next to the window near the staircase. 5826906: Older visitors wanted a bench beside the water so they could rest during the walk. 6691901: At first, the application arrived in a sealed envelope that someone left by the main door. 6731353 2790931 3112449 4698936 4613325 2741915 3221957 8333490 5726714 1670236 2687248 8448946 229791 1867780 2156937 8404101"
          },
          {
            "ref": "f",
            "text": "The register lists site-85471091-05. 5588421: The night staff disagreed with the decision and asked the director to leave the gate open. 1162313: After lunch, visitors could examine the notes next to the window near the staircase. 305344: People agreed to keep detailed records and come back before the end of the month. 8627121 1847409 361632 6118601 4082985 2954567 6513364 5284992 380546 4055724 7621755 3337855 6753402 8785680 4196086 9538389"
          },
          {
            "ref": "g",
            "text": "The register lists site-85471091-06. 3190998: After lunch, visitors could examine the notes next to the window near the staircase. 6102711: The manager cancelled the appointment and put the newspapers back on their original shelf. 2073275: At first, the application arrived in a sealed envelope that someone left by the main door. 8880553 4888059 2729280 9572463 9915985 3838620 4927869 7176467 8184909 2980737 5294000 4838108 2058322 6149472 8777892 3965578 6910672"
          },
          {
            "ref": "h",
            "text": "The register lists site-85471091-07. 897017: The manager cancelled the appointment and put the newspapers back on their original shelf. 961494: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 375545: Older visitors wanted a bench beside the water so they could rest during the walk. 1157385 6049693 2901666 9653103 5111235 8070659 5812088 7073849 7500805 2680748 6015196 9567595 5544338 2405445 8351022 6148227 35591"
          },
          {
            "ref": "i",
            "text": "The register lists site-85471091-08. 29291: After lunch, visitors could examine the notes next to the window near the staircase. 4534669: Older visitors wanted a bench beside the water so they could rest during the walk. 7905871: The manager cancelled the appointment and put the newspapers back on their original shelf. 6831755: Before the holidays, the committee asked residents to write one observation on a postcard. 3843595 6408676 9619183"
          },
          {
            "ref": "j",
            "text": "The register lists site-85471091-09. 4556703: Several neighbours hoped to share the equipment, although the old timetable made that hard. 6611605: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 3214287: The manager cancelled the appointment and put the newspapers back on their original shelf. 5263423: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3709476 4517064 2017198"
          },
          {
            "ref": "k",
            "text": "The register lists site-85471091-10. 1118376: The new assistant was patient with callers and always let them explain what had happened. 7063018: The new assistant was patient with callers and always let them explain what had happened. 5538215: Once the shelves were empty, people brought the books down to the tram stop together. 2709269 1380442 7583483 855934 9264758 5578009 4186526 6910241 6672672 1139629 6079681 6434425 8412368 2079245 1035315 3082088"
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

### 2026-12-31 04:29:18 +0330 · question_feasibility · decoded-response

[Event 19](events/000019-20261231-042918+0330-question_feasibility-decoded-response.json)

```
{
  "passage_version": "3145a77abc72a7bd4c4886a730b0bdb9a3c67edc97ee570d07d4422143fd2ee1",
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

### 2026-12-31 04:29:18 +0330 · question_feasibility · validated-response

[Event 20](events/000020-20261231-042918+0330-question_feasibility-validated-response.json)

```
{
  "passage_version": "3145a77abc72a7bd4c4886a730b0bdb9a3c67edc97ee570d07d4422143fd2ee1",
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

### 2026-12-31 04:29:18 +0330 · questions · opportunities-discovered

[Event 22](events/000022-20261231-042918+0330-questions-opportunities-discovered.json)

```
{
  "passage_version": "3145a77abc72a7bd4c4886a730b0bdb9a3c67edc97ee570d07d4422143fd2ee1",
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

### 2026-12-31 04:29:18 +0330 · opportunity_review · operation-started

[Event 24](events/000024-20261231-042918+0330-opportunity_review-operation-started.json)

```
{
  "module_id": "1f306791-2823-446e-9029-3cf1eaf07a08",
  "operation": "generate",
  "request": {
    "passage_version": "3145a77abc72a7bd4c4886a730b0bdb9a3c67edc97ee570d07d4422143fd2ee1",
    "title": "site-85471091",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "text": "The register lists site-85471091-00, site-85471091-01, site-85471091-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "text": "4451365: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "text": "9936023: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "text": "9550273: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "text": "7577418 2764490 5448576 6391028 3666278 129265 5784158 2395649 5318370 9272014 8470877 7288461 8700973 6372089 529943 6880362"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "text": "The register lists site-85471091-03."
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
        "text": "7738983: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "text": "2052894: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "text": "3041326: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "text": "5683094 6720787 3579327"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "text": "The register lists site-85471091-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "text": "4730223: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "text": "6106771: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "text": "8346593: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "text": "7591097: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "text": "6110118 6341616 5966355 4363475"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "text": "The register lists site-85471091-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "text": "1165059: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "text": "8796256: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "text": "5071595: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "text": "2577359 2068019 6560820 1425379 1431202 402888 9059683 2199887 5667957 3686313 2916089 3233276 8453753 8692087 7060082 4734160 5581694"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "text": "The register lists site-85471091-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "text": "3962986: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "text": "5826906: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "text": "6691901: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "text": "6731353 2790931 3112449 4698936 4613325 2741915 3221957 8333490 5726714 1670236 2687248 8448946 229791 1867780 2156937 8404101"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "text": "The register lists site-85471091-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "text": "5588421: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "text": "1162313: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "text": "305344: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "text": "8627121 1847409 361632 6118601 4082985 2954567 6513364 5284992 380546 4055724 7621755 3337855 6753402 8785680 4196086 9538389"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "text": "The register lists site-85471091-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "text": "3190998: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "text": "6102711: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "text": "2073275: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "text": "8880553 4888059 2729280 9572463 9915985 3838620 4927869 7176467 8184909 2980737 5294000 4838108 2058322 6149472 8777892 3965578 6910672"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "text": "The register lists site-85471091-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "text": "897017: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "text": "961494: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "text": "375545: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "text": "1157385 6049693 2901666 9653103 5111235 8070659 5812088 7073849 7500805 2680748 6015196 9567595 5544338 2405445 8351022 6148227 35591"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "text": "The register lists site-85471091-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "text": "29291: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "text": "4534669: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "text": "7905871: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "text": "6831755: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "text": "3843595 6408676 9619183"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "text": "The register lists site-85471091-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "text": "4556703: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "text": "6611605: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "text": "3214287: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "text": "5263423: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "j6",
        "paragraph": "j",
        "text": "3709476 4517064 2017198"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "text": "The register lists site-85471091-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "text": "1118376: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "text": "7063018: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "text": "5538215: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "text": "2709269 1380442 7583483 855934 9264758 5578009 4186526 6910241 6672672 1139629 6079681 6434425 8412368 2079245 1035315 3082088"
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

### 2026-12-31 04:29:18 +0330 · opportunity_review · decoded-response

[Event 25](events/000025-20261231-042918+0330-opportunity_review-decoded-response.json)

```
{
  "passage_version": "3145a77abc72a7bd4c4886a730b0bdb9a3c67edc97ee570d07d4422143fd2ee1",
  "verdicts": [
    {
      "id": "o-01",
      "answer": "site-85471091-00",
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
      "answer": "site-85471091-01",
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
      "answer": "site-85471091-alternate",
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

### 2026-12-31 04:29:19 +0330 · opportunity_review · validated-response

[Event 26](events/000026-20261231-042919+0330-opportunity_review-validated-response.json)

```
{
  "passage_version": "3145a77abc72a7bd4c4886a730b0bdb9a3c67edc97ee570d07d4422143fd2ee1",
  "opportunities": [],
  "verdicts": [
    {
      "id": "o-01",
      "answer": "site-85471091-00",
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
      "answer": "site-85471091-01",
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
      "answer": "site-85471091-alternate",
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

### 2026-12-31 04:29:19 +0330 · questions · opportunity-review

[Event 28](events/000028-20261231-042919+0330-questions-opportunity-review.json)

```
{
  "passage_version": "3145a77abc72a7bd4c4886a730b0bdb9a3c67edc97ee570d07d4422143fd2ee1",
  "verdicts": [
    {
      "id": "o-01",
      "answer": "site-85471091-00",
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
      "answer": "site-85471091-01",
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
      "answer": "site-85471091-alternate",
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
    "global_operations_remaining": 8,
    "global_http_requests_remaining": 12
  }
}
```

### 2026-12-31 04:29:19 +0330 · questions · opportunities-qualified

[Event 29](events/000029-20261231-042919+0330-questions-opportunities-qualified.json)

```
{
  "passage_version": "3145a77abc72a7bd4c4886a730b0bdb9a3c67edc97ee570d07d4422143fd2ee1",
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
        "answer": "site-85471091-00",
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
        "answer": "site-85471091-01",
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
        "answer": "site-85471091-alternate",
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

### 2026-12-31 04:29:19 +0330 · questions · allocation-succeeded

[Event 30](events/000030-20261231-042919+0330-questions-allocation-succeeded.json)

```
{
  "passage_version": "3145a77abc72a7bd4c4886a730b0bdb9a3c67edc97ee570d07d4422143fd2ee1",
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

### 2026-12-31 04:29:19 +0330 · questions · operation-started

[Event 35](events/000035-20261231-042919+0330-questions-operation-started.json)

```
{
  "module_id": "1f306791-2823-446e-9029-3cf1eaf07a08",
  "operation": "generate",
  "request": {
    "_candidate_id": "1f306791-2823-446e-9029-3cf1eaf07a08",
    "slots": [
      {
        "slot": "passage-a",
        "band": "B2",
        "genre": "feature_article",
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
        "title": "site-85471091",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-85471091-00, site-85471091-01, site-85471091-alternate. 4451365: People agreed to keep detailed records and come back before the end of the month. 9936023: The manager cancelled the appointment and put the newspapers back on their original shelf. 9550273: One director worried that changing the entrance would make the building harder to find. 7577418 2764490 5448576 6391028 3666278 129265 5784158 2395649 5318370 9272014 8470877 7288461 8700973 6372089 529943 6880362"
          },
          {
            "ref": "b",
            "text": "The register lists site-85471091-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 7738983: People agreed to keep detailed records and come back before the end of the month. 2052894: Before the holidays, the committee asked residents to write one observation on a postcard. 3041326: After lunch, visitors could examine the notes next to the window near the staircase. 5683094 6720787 3579327"
          },
          {
            "ref": "c",
            "text": "The register lists site-85471091-02. 4730223: People agreed to keep detailed records and come back before the end of the month. 6106771: The new assistant was patient with callers and always let them explain what had happened. 8346593: When the rain stopped, the younger volunteers carried every box back inside. 7591097: After lunch, visitors could examine the notes next to the window near the staircase. 6110118 6341616 5966355 4363475"
          },
          {
            "ref": "d",
            "text": "The register lists site-85471091-03. 1165059: After lunch, visitors could examine the notes next to the window near the staircase. 8796256: At first, the application arrived in a sealed envelope that someone left by the main door. 5071595: One director worried that changing the entrance would make the building harder to find. 2577359 2068019 6560820 1425379 1431202 402888 9059683 2199887 5667957 3686313 2916089 3233276 8453753 8692087 7060082 4734160 5581694"
          },
          {
            "ref": "e",
            "text": "The register lists site-85471091-04. 3962986: After lunch, visitors could examine the notes next to the window near the staircase. 5826906: Older visitors wanted a bench beside the water so they could rest during the walk. 6691901: At first, the application arrived in a sealed envelope that someone left by the main door. 6731353 2790931 3112449 4698936 4613325 2741915 3221957 8333490 5726714 1670236 2687248 8448946 229791 1867780 2156937 8404101"
          },
          {
            "ref": "f",
            "text": "The register lists site-85471091-05. 5588421: The night staff disagreed with the decision and asked the director to leave the gate open. 1162313: After lunch, visitors could examine the notes next to the window near the staircase. 305344: People agreed to keep detailed records and come back before the end of the month. 8627121 1847409 361632 6118601 4082985 2954567 6513364 5284992 380546 4055724 7621755 3337855 6753402 8785680 4196086 9538389"
          },
          {
            "ref": "g",
            "text": "The register lists site-85471091-06. 3190998: After lunch, visitors could examine the notes next to the window near the staircase. 6102711: The manager cancelled the appointment and put the newspapers back on their original shelf. 2073275: At first, the application arrived in a sealed envelope that someone left by the main door. 8880553 4888059 2729280 9572463 9915985 3838620 4927869 7176467 8184909 2980737 5294000 4838108 2058322 6149472 8777892 3965578 6910672"
          },
          {
            "ref": "h",
            "text": "The register lists site-85471091-07. 897017: The manager cancelled the appointment and put the newspapers back on their original shelf. 961494: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 375545: Older visitors wanted a bench beside the water so they could rest during the walk. 1157385 6049693 2901666 9653103 5111235 8070659 5812088 7073849 7500805 2680748 6015196 9567595 5544338 2405445 8351022 6148227 35591"
          },
          {
            "ref": "i",
            "text": "The register lists site-85471091-08. 29291: After lunch, visitors could examine the notes next to the window near the staircase. 4534669: Older visitors wanted a bench beside the water so they could rest during the walk. 7905871: The manager cancelled the appointment and put the newspapers back on their original shelf. 6831755: Before the holidays, the committee asked residents to write one observation on a postcard. 3843595 6408676 9619183"
          },
          {
            "ref": "j",
            "text": "The register lists site-85471091-09. 4556703: Several neighbours hoped to share the equipment, although the old timetable made that hard. 6611605: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 3214287: The manager cancelled the appointment and put the newspapers back on their original shelf. 5263423: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3709476 4517064 2017198"
          },
          {
            "ref": "k",
            "text": "The register lists site-85471091-10. 1118376: The new assistant was patient with callers and always let them explain what had happened. 7063018: The new assistant was patient with callers and always let them explain what had happened. 5538215: Once the shelves were empty, people brought the books down to the tram stop together. 2709269 1380442 7583483 855934 9264758 5578009 4186526 6910241 6672672 1139629 6079681 6434425 8412368 2079245 1035315 3082088"
          }
        ]
      }
    ],
    "passage_version": "3145a77abc72a7bd4c4886a730b0bdb9a3c67edc97ee570d07d4422143fd2ee1",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 79,
        "text": "The register lists site-85471091-00, site-85471091-01, site-85471091-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 80,
        "end": 170,
        "text": "4451365: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 171,
        "end": 270,
        "text": "9936023: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 271,
        "end": 367,
        "text": "9550273: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 368,
        "end": 493,
        "text": "7577418 2764490 5448576 6391028 3666278 129265 5784158 2395649 5318370 9272014 8470877 7288461 8700973 6372089 529943 6880362"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 36,
        "text": "The register lists site-85471091-03."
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
        "end": 210,
        "text": "7738983: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 211,
        "end": 310,
        "text": "2052894: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 311,
        "end": 404,
        "text": "3041326: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 405,
        "end": 428,
        "text": "5683094 6720787 3579327"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 36,
        "text": "The register lists site-85471091-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 37,
        "end": 127,
        "text": "4730223: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 128,
        "end": 226,
        "text": "6106771: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 227,
        "end": 312,
        "text": "8346593: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 313,
        "end": 406,
        "text": "7591097: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 407,
        "end": 438,
        "text": "6110118 6341616 5966355 4363475"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 36,
        "text": "The register lists site-85471091-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 37,
        "end": 130,
        "text": "1165059: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 131,
        "end": 230,
        "text": "8796256: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 231,
        "end": 327,
        "text": "5071595: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 328,
        "end": 462,
        "text": "2577359 2068019 6560820 1425379 1431202 402888 9059683 2199887 5667957 3686313 2916089 3233276 8453753 8692087 7060082 4734160 5581694"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 36,
        "text": "The register lists site-85471091-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 37,
        "end": 130,
        "text": "3962986: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 131,
        "end": 222,
        "text": "5826906: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 223,
        "end": 322,
        "text": "6691901: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 323,
        "end": 449,
        "text": "6731353 2790931 3112449 4698936 4613325 2741915 3221957 8333490 5726714 1670236 2687248 8448946 229791 1867780 2156937 8404101"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 36,
        "text": "The register lists site-85471091-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 37,
        "end": 136,
        "text": "5588421: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 137,
        "end": 230,
        "text": "1162313: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 231,
        "end": 320,
        "text": "305344: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 321,
        "end": 446,
        "text": "8627121 1847409 361632 6118601 4082985 2954567 6513364 5284992 380546 4055724 7621755 3337855 6753402 8785680 4196086 9538389"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 36,
        "text": "The register lists site-85471091-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 37,
        "end": 130,
        "text": "3190998: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 131,
        "end": 230,
        "text": "6102711: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 231,
        "end": 330,
        "text": "2073275: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 331,
        "end": 466,
        "text": "8880553 4888059 2729280 9572463 9915985 3838620 4927869 7176467 8184909 2980737 5294000 4838108 2058322 6149472 8777892 3965578 6910672"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 36,
        "text": "The register lists site-85471091-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 37,
        "end": 135,
        "text": "897017: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 136,
        "end": 233,
        "text": "961494: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 234,
        "end": 324,
        "text": "375545: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 325,
        "end": 458,
        "text": "1157385 6049693 2901666 9653103 5111235 8070659 5812088 7073849 7500805 2680748 6015196 9567595 5544338 2405445 8351022 6148227 35591"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 36,
        "text": "The register lists site-85471091-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 37,
        "end": 128,
        "text": "29291: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 129,
        "end": 220,
        "text": "4534669: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 221,
        "end": 320,
        "text": "7905871: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 321,
        "end": 420,
        "text": "6831755: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "start": 421,
        "end": 444,
        "text": "3843595 6408676 9619183"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "start": 0,
        "end": 36,
        "text": "The register lists site-85471091-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "start": 37,
        "end": 137,
        "text": "4556703: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "start": 138,
        "end": 236,
        "text": "6611605: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "start": 237,
        "end": 336,
        "text": "3214287: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "start": 337,
        "end": 437,
        "text": "5263423: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "j6",
        "paragraph": "j",
        "start": 438,
        "end": 461,
        "text": "3709476 4517064 2017198"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "start": 0,
        "end": 36,
        "text": "The register lists site-85471091-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "start": 37,
        "end": 135,
        "text": "1118376: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "start": 136,
        "end": 234,
        "text": "7063018: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "start": 235,
        "end": 329,
        "text": "5538215: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "start": 330,
        "end": 456,
        "text": "2709269 1380442 7583483 855934 9264758 5578009 4186526 6910241 6672672 1139629 6079681 6434425 8412368 2079245 1035315 3082088"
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
        "correct_answer": "site-85471091-00",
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
        "correct_answer": "site-85471091-01",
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
        "id": "s-f5823ff68ed40c1f5a35d5260932a9",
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

### 2026-12-31 04:29:19 +0330 · questions · decoded-response

[Event 36](events/000036-20261231-042919+0330-questions-decoded-response.json)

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
      "prompt": "What site-85471091 detail appears at number 1?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-85471091-00"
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
            "text": "site-85471091-00",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-2",
      "prompt": "What site-85471091 detail appears at number 2?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-85471091-01"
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
            "text": "site-85471091-01",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-3",
      "prompt": "What site-85471091 detail appears at number 3?",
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
            "text": "site-85471091-02",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-4",
      "prompt": "What site-85471091 detail appears at number 4?",
      "justification": "Fixture",
      "family": "REFERENCE_IDENTIFICATION",
      "candidate_id": "s-f5823ff68ed40c1f5a35d5260932a9",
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
      "prompt": "What site-85471091 detail appears at number 5?",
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
            "text": "site-85471091-04",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "g",
            "text": "The register lists site-85471091-06",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-6",
      "prompt": "What site-85471091 detail appears at number 6?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "site-85471091-05",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-7",
      "prompt": "What site-85471091 detail appears at number 7?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-85471091-06",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-8",
      "prompt": "What site-85471091 detail appears at number 8?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-85471091-07",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-9",
      "prompt": "What site-85471091 detail appears at number 9?",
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
            "text": "site-85471091-08",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-10",
      "prompt": "What site-85471091 detail appears at number 10?",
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
            "text": "site-85471091-09",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "a",
            "text": "The register lists site-85471091-00, site-85471091-01, site-85471091-alternate",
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

### 2026-12-31 04:29:19 +0330 · questions · validated-response

[Event 37](events/000037-20261231-042919+0330-questions-validated-response.json)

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
      "prompt": "What site-85471091 detail appears at number 1?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-85471091-00"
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
            "text": "site-85471091-00",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-2",
      "prompt": "What site-85471091 detail appears at number 2?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-85471091-01"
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
            "text": "site-85471091-01",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-3",
      "prompt": "What site-85471091 detail appears at number 3?",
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
            "text": "site-85471091-02",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-4",
      "prompt": "What site-85471091 detail appears at number 4?",
      "justification": "Fixture",
      "family": "REFERENCE_IDENTIFICATION",
      "candidate_id": "s-f5823ff68ed40c1f5a35d5260932a9",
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
      "prompt": "What site-85471091 detail appears at number 5?",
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
            "text": "site-85471091-04",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "g",
            "text": "The register lists site-85471091-06",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-6",
      "prompt": "What site-85471091 detail appears at number 6?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "site-85471091-05",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-7",
      "prompt": "What site-85471091 detail appears at number 7?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-85471091-06",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-8",
      "prompt": "What site-85471091 detail appears at number 8?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-85471091-07",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-9",
      "prompt": "What site-85471091 detail appears at number 9?",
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
            "text": "site-85471091-08",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-10",
      "prompt": "What site-85471091 detail appears at number 10?",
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
            "text": "site-85471091-09",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "a",
            "text": "The register lists site-85471091-00, site-85471091-01, site-85471091-alternate",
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

### 2026-12-31 04:29:19 +0330 · reference_resolution · reference-spans

[Event 39](events/000039-20261231-042919+0330-reference_resolution-reference-spans.json)

```
{
  "slot": "q-a-4",
  "opportunity_id": "o-04",
  "target_span_id": "s-f5823ff68ed40c1f5a35d5260932a9",
  "options": {
    "a": {
      "span_id": "s-9af7fd2f4f2b5c9f249ac1e4c89f93",
      "paragraph": "b",
      "text": "The register",
      "sentence_id": "b1",
      "context": null,
      "start": 0,
      "end": 12
    },
    "b": {
      "span_id": "s-8449630bb49c2514e628737cbd8999",
      "paragraph": "b",
      "text": "The cabinet",
      "sentence_id": "b3",
      "context": null,
      "start": 49,
      "end": 60
    },
    "c": {
      "span_id": "s-7c46aced46095227ef300053cbfd36",
      "paragraph": "b",
      "text": "the ledger",
      "sentence_id": "b3",
      "context": null,
      "start": 65,
      "end": 75
    },
    "d": {
      "span_id": "s-7575d565aa65ae0a009f29afa9940e",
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

### 2026-12-31 04:29:19 +0330 · questions · candidate-validated

[Event 40](events/000040-20261231-042919+0330-questions-candidate-validated.json)

```
{
  "questions": [
    {
      "difficulty": "A2",
      "id": "unit-566816e8634efbe397085c6ea174d9df",
      "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
      "target_band": "B2",
      "competency": "R02",
      "prompt": "What site-85471091 detail appears at number 1?",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 12
      }
    },
    {
      "difficulty": "B2",
      "id": "unit-e1dd7e2c380b59f10f55da95fdc2bc8e",
      "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
      "target_band": "B2",
      "competency": "R02",
      "prompt": "What site-85471091 detail appears at number 2?",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 12
      }
    },
    {
      "difficulty": "A2",
      "id": "unit-b6de5ca63628b6fc43a4727023d1ba30",
      "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
      "target_band": "B2",
      "competency": "R03",
      "prompt": "What site-85471091 detail appears at number 3?",
      "family": "VOCABULARY_IN_CONTEXT",
      "response": {
        "options": [
          {
            "id": "option-2f6db9f563cb88ab5ad00468b7ee907c",
            "text": "Detail 3 choice a"
          },
          {
            "id": "option-54528c1a39f433f67491f05207ebd10a",
            "text": "Detail 3 choice b"
          },
          {
            "id": "option-a1b156f52a74bfe3a0a19fa44d7c3117",
            "text": "Detail 3 choice c"
          },
          {
            "id": "option-df40d138d982200c78bdc514363d7b6b",
            "text": "Detail 3 choice d"
          }
        ]
      }
    },
    {
      "difficulty": "A2",
      "id": "unit-866d44d793d02d982e372d9f4ef4e839",
      "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
      "target_band": "B2",
      "competency": "R06",
      "prompt": "In paragraph B, what does “It” refer to?",
      "family": "REFERENCE_IDENTIFICATION",
      "response": {
        "options": [
          {
            "id": "option-57aa8016d8da9a24eeee96d01e60fbcc",
            "text": "The register"
          },
          {
            "id": "option-93a824a55286d41ac34fa0af677b9adf",
            "text": "The cabinet"
          },
          {
            "id": "option-a023538f17d336137008f46b962b1a12",
            "text": "the ledger"
          },
          {
            "id": "option-ad269ce7465773119fc2b8cb17ae2eb0",
            "text": "the noticeboard"
          }
        ],
        "expression": {
          "id": "expression-7913b073b19747ccf5282c760ef651f4",
          "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
          "paragraph_id": "para-a472418de002ec9fdc0e49cbddfb0654",
          "start": 37,
          "end": 39,
          "text": "It"
        }
      }
    },
    {
      "difficulty": "B1",
      "id": "unit-4d0b9522fcde50848c4837144294052d",
      "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
      "target_band": "B2",
      "competency": "R01",
      "prompt": "What site-85471091 detail appears at number 5?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-11c584a17e1f3ddb1a03d5f984ccf997",
            "text": "Detail 5 choice d"
          },
          {
            "id": "option-15a6fe572be25bde5c26fad49d471249",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-d131d6eb9e651c67f5bc72dde06dd813",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-f05af393373ef931a50acd12a961876b",
            "text": "Detail 5 choice a with different wording"
          }
        ]
      }
    },
    {
      "difficulty": "B1",
      "task_id": "group-7bc81c650433e95e5d3b8589ec137db8",
      "id": "unit-aa32a258d324cb8e98d3ca4db4a27704",
      "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
      "target_band": "B2",
      "competency": "R04",
      "prompt": "What site-85471091 detail appears at number 6?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-7bc81c650433e95e5d3b8589ec137db8"
      }
    },
    {
      "difficulty": "B2",
      "task_id": "group-7bc81c650433e95e5d3b8589ec137db8",
      "id": "unit-b7970bd4d9cd788e958d4b05448679a9",
      "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
      "target_band": "B2",
      "competency": "R08",
      "prompt": "What site-85471091 detail appears at number 7?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-7bc81c650433e95e5d3b8589ec137db8"
      }
    },
    {
      "difficulty": "C2",
      "task_id": "group-7bc81c650433e95e5d3b8589ec137db8",
      "id": "unit-f24f40fb6732636e89f9170aa3fe8ac3",
      "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
      "target_band": "B2",
      "competency": "R05",
      "prompt": "What site-85471091 detail appears at number 8?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-7bc81c650433e95e5d3b8589ec137db8"
      }
    },
    {
      "difficulty": "C1",
      "id": "unit-2c68405a3002267e79685749e1f00dcc",
      "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
      "target_band": "B2",
      "competency": "R07",
      "prompt": "What site-85471091 detail appears at number 9?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-41b1ebca3ca3aae54ad786a198411ed0",
            "text": "Detail 9 choice b"
          },
          {
            "id": "option-4c3e71b74d27028f2eb2198d7020eee6",
            "text": "Detail 9 choice c"
          },
          {
            "id": "option-bedd610c6a18120003359d6947a5d3b3",
            "text": "Detail 9 choice d"
          },
          {
            "id": "option-dd95c8e3ff0d1bf817d01fba0354f887",
            "text": "Detail 9 choice a"
          }
        ]
      }
    },
    {
      "difficulty": "C2",
      "id": "unit-68ec03410deb11613c69aaf783109b5f",
      "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
      "target_band": "B2",
      "competency": "R09",
      "prompt": "What site-85471091 detail appears at number 10?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-155510f7082dc719010540d00efd6454",
            "text": "Detail 10 choice a"
          },
          {
            "id": "option-3546825c302c15fc84885b87ab18cab0",
            "text": "Detail 10 choice c"
          },
          {
            "id": "option-39e1675658b345463d50ff55c7ea17b8",
            "text": "Detail 10 choice d"
          },
          {
            "id": "option-ef405d99b19fe4f7da884bc63007c256",
            "text": "Detail 10 choice b"
          }
        ]
      }
    }
  ],
  "author_answers": [
    {
      "unit_id": "unit-566816e8634efbe397085c6ea174d9df",
      "answer": [
        "site-85471091-00"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-8d67715d4b89ffed0b0dda379325e662",
            "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
            "paragraph_id": "para-114f855263becab4615c080464a00a7c",
            "start": 19,
            "end": 35,
            "text": "site-85471091-00"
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
      "unit_id": "unit-e1dd7e2c380b59f10f55da95fdc2bc8e",
      "answer": [
        "site-85471091-01"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-8835438606c3f77b42b464d387f84d03",
            "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
            "paragraph_id": "para-114f855263becab4615c080464a00a7c",
            "start": 37,
            "end": 53,
            "text": "site-85471091-01"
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
      "unit_id": "unit-b6de5ca63628b6fc43a4727023d1ba30",
      "answer": "option-2f6db9f563cb88ab5ad00468b7ee907c",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-214c9748a1e7333b03931ff1b7273310",
            "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
            "paragraph_id": "para-d33b1232850de34aca1d2debdecea2e9",
            "start": 19,
            "end": 35,
            "text": "site-85471091-02"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-866d44d793d02d982e372d9f4ef4e839",
      "answer": "option-57aa8016d8da9a24eeee96d01e60fbcc",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "expression-7913b073b19747ccf5282c760ef651f4",
            "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
            "paragraph_id": "para-a472418de002ec9fdc0e49cbddfb0654",
            "start": 37,
            "end": 39,
            "text": "It"
          },
          {
            "id": "option-57aa8016d8da9a24eeee96d01e60fbcc",
            "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
            "paragraph_id": "para-a472418de002ec9fdc0e49cbddfb0654",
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
      "unit_id": "unit-4d0b9522fcde50848c4837144294052d",
      "answer": "option-f05af393373ef931a50acd12a961876b",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-4302bc5ff5ff9198aa03e40475dc2126",
            "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
            "paragraph_id": "para-5b4e41730ad6ec3bb6bb3aaa149168e9",
            "start": 19,
            "end": 35,
            "text": "site-85471091-04"
          },
          {
            "id": "span-baac090dabc0bfb06fd039088bf74130",
            "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
            "paragraph_id": "para-88b0f14913d7c0f2e50681dfa5b91344",
            "start": 0,
            "end": 35,
            "text": "The register lists site-85471091-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-aa32a258d324cb8e98d3ca4db4a27704",
      "answer": "option-f7028f04ee38a2a6a3c4841ba9413f63",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-8ccfa792684fa10ee228c01b755e6842",
            "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
            "paragraph_id": "para-1e48ffd974586a6ffde9f2df41841718",
            "start": 19,
            "end": 35,
            "text": "site-85471091-05"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-b7970bd4d9cd788e958d4b05448679a9",
      "answer": "option-4525e9664dfa43d596483a7d79038c1d",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-a5bf897e2281109af6cf847ca0c99fb7",
            "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
            "paragraph_id": "para-88b0f14913d7c0f2e50681dfa5b91344",
            "start": 19,
            "end": 35,
            "text": "site-85471091-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-f24f40fb6732636e89f9170aa3fe8ac3",
      "answer": "option-423e3406a38883b626611653801f6396",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-beeb9581ff10972cbe4b58fea25c6e83",
            "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
            "paragraph_id": "para-cea579a17e9fc7a50f0b0886a516e8ed",
            "start": 19,
            "end": 35,
            "text": "site-85471091-07"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-2c68405a3002267e79685749e1f00dcc",
      "answer": "option-dd95c8e3ff0d1bf817d01fba0354f887",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-7ba17b6c8f1a707ea36fc84072272af7",
            "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
            "paragraph_id": "para-ff44fe09dd7bcc49528c89638c1b3756",
            "start": 19,
            "end": 35,
            "text": "site-85471091-08"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-68ec03410deb11613c69aaf783109b5f",
      "answer": "option-155510f7082dc719010540d00efd6454",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-d09f04dfe5bb45d3cd2e2008f0ac3b0e",
            "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
            "paragraph_id": "para-ab50e9ecefab24346c5eecaecb726fb0",
            "start": 19,
            "end": 35,
            "text": "site-85471091-09"
          },
          {
            "id": "span-562df68bdfb94787e789a7cd41a5d697",
            "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
            "paragraph_id": "para-114f855263becab4615c080464a00a7c",
            "start": 0,
            "end": 78,
            "text": "The register lists site-85471091-00, site-85471091-01, site-85471091-alternate"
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
      "id": "passage-153952a6fd24e95cd03135f7a6973270",
      "ordinal": 1,
      "target_band": "B2",
      "genre": "feature_article",
      "topic": "public services",
      "reading_purpose": "information_and_argument",
      "title": "site-85471091",
      "word_count": 748,
      "paragraphs": [
        {
          "id": "para-114f855263becab4615c080464a00a7c",
          "text": "The register lists site-85471091-00, site-85471091-01, site-85471091-alternate. 4451365: People agreed to keep detailed records and come back before the end of the month. 9936023: The manager cancelled the appointment and put the newspapers back on their original shelf. 9550273: One director worried that changing the entrance would make the building harder to find. 7577418 2764490 5448576 6391028 3666278 129265 5784158 2395649 5318370 9272014 8470877 7288461 8700973 6372089 529943 6880362"
        },
        {
          "id": "para-a472418de002ec9fdc0e49cbddfb0654",
          "text": "The register lists site-85471091-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 7738983: People agreed to keep detailed records and come back before the end of the month. 2052894: Before the holidays, the committee asked residents to write one observation on a postcard. 3041326: After lunch, visitors could examine the notes next to the window near the staircase. 5683094 6720787 3579327"
        },
        {
          "id": "para-d33b1232850de34aca1d2debdecea2e9",
          "text": "The register lists site-85471091-02. 4730223: People agreed to keep detailed records and come back before the end of the month. 6106771: The new assistant was patient with callers and always let them explain what had happened. 8346593: When the rain stopped, the younger volunteers carried every box back inside. 7591097: After lunch, visitors could examine the notes next to the window near the staircase. 6110118 6341616 5966355 4363475"
        },
        {
          "id": "para-55e5af1c243f330928a733501fa9d179",
          "text": "The register lists site-85471091-03. 1165059: After lunch, visitors could examine the notes next to the window near the staircase. 8796256: At first, the application arrived in a sealed envelope that someone left by the main door. 5071595: One director worried that changing the entrance would make the building harder to find. 2577359 2068019 6560820 1425379 1431202 402888 9059683 2199887 5667957 3686313 2916089 3233276 8453753 8692087 7060082 4734160 5581694"
        },
        {
          "id": "para-5b4e41730ad6ec3bb6bb3aaa149168e9",
          "text": "The register lists site-85471091-04. 3962986: After lunch, visitors could examine the notes next to the window near the staircase. 5826906: Older visitors wanted a bench beside the water so they could rest during the walk. 6691901: At first, the application arrived in a sealed envelope that someone left by the main door. 6731353 2790931 3112449 4698936 4613325 2741915 3221957 8333490 5726714 1670236 2687248 8448946 229791 1867780 2156937 8404101"
        },
        {
          "id": "para-1e48ffd974586a6ffde9f2df41841718",
          "text": "The register lists site-85471091-05. 5588421: The night staff disagreed with the decision and asked the director to leave the gate open. 1162313: After lunch, visitors could examine the notes next to the window near the staircase. 305344: People agreed to keep detailed records and come back before the end of the month. 8627121 1847409 361632 6118601 4082985 2954567 6513364 5284992 380546 4055724 7621755 3337855 6753402 8785680 4196086 9538389"
        },
        {
          "id": "para-88b0f14913d7c0f2e50681dfa5b91344",
          "text": "The register lists site-85471091-06. 3190998: After lunch, visitors could examine the notes next to the window near the staircase. 6102711: The manager cancelled the appointment and put the newspapers back on their original shelf. 2073275: At first, the application arrived in a sealed envelope that someone left by the main door. 8880553 4888059 2729280 9572463 9915985 3838620 4927869 7176467 8184909 2980737 5294000 4838108 2058322 6149472 8777892 3965578 6910672"
        },
        {
          "id": "para-cea579a17e9fc7a50f0b0886a516e8ed",
          "text": "The register lists site-85471091-07. 897017: The manager cancelled the appointment and put the newspapers back on their original shelf. 961494: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 375545: Older visitors wanted a bench beside the water so they could rest during the walk. 1157385 6049693 2901666 9653103 5111235 8070659 5812088 7073849 7500805 2680748 6015196 9567595 5544338 2405445 8351022 6148227 35591"
        },
        {
          "id": "para-ff44fe09dd7bcc49528c89638c1b3756",
          "text": "The register lists site-85471091-08. 29291: After lunch, visitors could examine the notes next to the window near the staircase. 4534669: Older visitors wanted a bench beside the water so they could rest during the walk. 7905871: The manager cancelled the appointment and put the newspapers back on their original shelf. 6831755: Before the holidays, the committee asked residents to write one observation on a postcard. 3843595 6408676 9619183"
        },
        {
          "id": "para-ab50e9ecefab24346c5eecaecb726fb0",
          "text": "The register lists site-85471091-09. 4556703: Several neighbours hoped to share the equipment, although the old timetable made that hard. 6611605: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 3214287: The manager cancelled the appointment and put the newspapers back on their original shelf. 5263423: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3709476 4517064 2017198"
        },
        {
          "id": "para-1434598fb7c60d38bc095dfd18d95706",
          "text": "The register lists site-85471091-10. 1118376: The new assistant was patient with callers and always let them explain what had happened. 7063018: The new assistant was patient with callers and always let them explain what had happened. 5538215: Once the shelves were empty, people brought the books down to the tram stop together. 2709269 1380442 7583483 855934 9264758 5578009 4186526 6910241 6672672 1139629 6079681 6434425 8412368 2079245 1035315 3082088"
        }
      ]
    }
  ],
  "allocation_slots": {
    "q-a-1": {
      "question_id": "unit-566816e8634efbe397085c6ea174d9df",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-2": {
      "question_id": "unit-e1dd7e2c380b59f10f55da95fdc2bc8e",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-3": {
      "question_id": "unit-b6de5ca63628b6fc43a4727023d1ba30",
      "reading_operation": "Use surrounding language to determine the intended sense of a word or phrase."
    },
    "q-a-4": {
      "question_id": "unit-866d44d793d02d982e372d9f4ef4e839",
      "reading_operation": "Resolve a referring expression or interpret a cohesive link."
    },
    "q-a-5": {
      "question_id": "unit-4d0b9522fcde50848c4837144294052d",
      "reading_operation": "Identify the main message or summarize the text as a whole."
    },
    "q-a-6": {
      "question_id": "unit-aa32a258d324cb8e98d3ca4db4a27704",
      "reading_operation": "Derive a warranted implication from textual clues."
    },
    "q-a-7": {
      "question_id": "unit-b7970bd4d9cd788e958d4b05448679a9",
      "reading_operation": "Explain the relationship between a claim, reason, and evidence using the text."
    },
    "q-a-8": {
      "question_id": "unit-f24f40fb6732636e89f9170aa3fe8ac3",
      "reading_operation": "Identify the function, order, or relationship of parts of the discourse."
    },
    "q-a-9": {
      "question_id": "unit-2c68405a3002267e79685749e1f00dcc",
      "reading_operation": "Identify the author's position or communicative intent from textual evidence."
    },
    "q-a-10": {
      "question_id": "unit-68ec03410deb11613c69aaf783109b5f",
      "reading_operation": "Integrate information from separated parts of the same passage into a single supported interpretation."
    }
  }
}
```

### 2026-12-31 04:29:20 +0330 · reference_resolution · reference-spans

[Event 68](events/000068-20261231-042920+0330-reference_resolution-reference-spans.json)

```
{
  "slot": "q-a-4",
  "opportunity_id": "o-04",
  "target_span_id": "s-f5823ff68ed40c1f5a35d5260932a9",
  "options": {
    "a": {
      "span_id": "s-9af7fd2f4f2b5c9f249ac1e4c89f93",
      "paragraph": "b",
      "text": "The register",
      "sentence_id": "b1",
      "context": null,
      "start": 0,
      "end": 12
    },
    "b": {
      "span_id": "s-8449630bb49c2514e628737cbd8999",
      "paragraph": "b",
      "text": "The cabinet",
      "sentence_id": "b3",
      "context": null,
      "start": 49,
      "end": 60
    },
    "c": {
      "span_id": "s-7c46aced46095227ef300053cbfd36",
      "paragraph": "b",
      "text": "the ledger",
      "sentence_id": "b3",
      "context": null,
      "start": 65,
      "end": 75
    },
    "d": {
      "span_id": "s-7575d565aa65ae0a009f29afa9940e",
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

### 2026-12-31 04:29:20 +0330 · questions · candidate-validated

[Event 69](events/000069-20261231-042920+0330-questions-candidate-validated.json)

```
{
  "questions": [
    {
      "difficulty": "A2",
      "id": "unit-566816e8634efbe397085c6ea174d9df",
      "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
      "target_band": "B2",
      "competency": "R02",
      "prompt": "What site-85471091 detail appears at number 1?",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 12
      }
    },
    {
      "difficulty": "B2",
      "id": "unit-e1dd7e2c380b59f10f55da95fdc2bc8e",
      "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
      "target_band": "B2",
      "competency": "R02",
      "prompt": "What site-85471091 detail appears at number 2?",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 12
      }
    },
    {
      "difficulty": "A2",
      "id": "unit-b6de5ca63628b6fc43a4727023d1ba30",
      "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
      "target_band": "B2",
      "competency": "R03",
      "prompt": "What site-85471091 detail appears at number 3?",
      "family": "VOCABULARY_IN_CONTEXT",
      "response": {
        "options": [
          {
            "id": "option-2f6db9f563cb88ab5ad00468b7ee907c",
            "text": "Detail 3 choice a"
          },
          {
            "id": "option-54528c1a39f433f67491f05207ebd10a",
            "text": "Detail 3 choice b"
          },
          {
            "id": "option-a1b156f52a74bfe3a0a19fa44d7c3117",
            "text": "Detail 3 choice c"
          },
          {
            "id": "option-df40d138d982200c78bdc514363d7b6b",
            "text": "Detail 3 choice d"
          }
        ]
      }
    },
    {
      "difficulty": "A2",
      "id": "unit-866d44d793d02d982e372d9f4ef4e839",
      "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
      "target_band": "B2",
      "competency": "R06",
      "prompt": "In paragraph B, what does “It” refer to?",
      "family": "REFERENCE_IDENTIFICATION",
      "response": {
        "options": [
          {
            "id": "option-57aa8016d8da9a24eeee96d01e60fbcc",
            "text": "The register"
          },
          {
            "id": "option-93a824a55286d41ac34fa0af677b9adf",
            "text": "The cabinet"
          },
          {
            "id": "option-a023538f17d336137008f46b962b1a12",
            "text": "the ledger"
          },
          {
            "id": "option-ad269ce7465773119fc2b8cb17ae2eb0",
            "text": "the noticeboard"
          }
        ],
        "expression": {
          "id": "expression-7913b073b19747ccf5282c760ef651f4",
          "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
          "paragraph_id": "para-a472418de002ec9fdc0e49cbddfb0654",
          "start": 37,
          "end": 39,
          "text": "It"
        }
      }
    },
    {
      "difficulty": "B1",
      "id": "unit-4d0b9522fcde50848c4837144294052d",
      "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
      "target_band": "B2",
      "competency": "R01",
      "prompt": "What site-85471091 detail appears at number 5?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-11c584a17e1f3ddb1a03d5f984ccf997",
            "text": "Detail 5 choice d"
          },
          {
            "id": "option-15a6fe572be25bde5c26fad49d471249",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-d131d6eb9e651c67f5bc72dde06dd813",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-f05af393373ef931a50acd12a961876b",
            "text": "Detail 5 choice a with different wording again"
          }
        ]
      }
    },
    {
      "difficulty": "B1",
      "task_id": "group-7bc81c650433e95e5d3b8589ec137db8",
      "id": "unit-aa32a258d324cb8e98d3ca4db4a27704",
      "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
      "target_band": "B2",
      "competency": "R04",
      "prompt": "What site-85471091 detail appears at number 6?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-7bc81c650433e95e5d3b8589ec137db8"
      }
    },
    {
      "difficulty": "B2",
      "task_id": "group-7bc81c650433e95e5d3b8589ec137db8",
      "id": "unit-b7970bd4d9cd788e958d4b05448679a9",
      "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
      "target_band": "B2",
      "competency": "R08",
      "prompt": "What site-85471091 detail appears at number 7?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-7bc81c650433e95e5d3b8589ec137db8"
      }
    },
    {
      "difficulty": "C2",
      "task_id": "group-7bc81c650433e95e5d3b8589ec137db8",
      "id": "unit-f24f40fb6732636e89f9170aa3fe8ac3",
      "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
      "target_band": "B2",
      "competency": "R05",
      "prompt": "What site-85471091 detail appears at number 8?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-7bc81c650433e95e5d3b8589ec137db8"
      }
    },
    {
      "difficulty": "C1",
      "id": "unit-2c68405a3002267e79685749e1f00dcc",
      "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
      "target_band": "B2",
      "competency": "R07",
      "prompt": "What site-85471091 detail appears at number 9?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-41b1ebca3ca3aae54ad786a198411ed0",
            "text": "Detail 9 choice b"
          },
          {
            "id": "option-4c3e71b74d27028f2eb2198d7020eee6",
            "text": "Detail 9 choice c"
          },
          {
            "id": "option-bedd610c6a18120003359d6947a5d3b3",
            "text": "Detail 9 choice d"
          },
          {
            "id": "option-dd95c8e3ff0d1bf817d01fba0354f887",
            "text": "Detail 9 choice a"
          }
        ]
      }
    },
    {
      "difficulty": "C2",
      "id": "unit-68ec03410deb11613c69aaf783109b5f",
      "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
      "target_band": "B2",
      "competency": "R09",
      "prompt": "What site-85471091 detail appears at number 10?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-155510f7082dc719010540d00efd6454",
            "text": "Detail 10 choice a"
          },
          {
            "id": "option-3546825c302c15fc84885b87ab18cab0",
            "text": "Detail 10 choice c"
          },
          {
            "id": "option-39e1675658b345463d50ff55c7ea17b8",
            "text": "Detail 10 choice d"
          },
          {
            "id": "option-ef405d99b19fe4f7da884bc63007c256",
            "text": "Detail 10 choice b"
          }
        ]
      }
    }
  ],
  "author_answers": [
    {
      "unit_id": "unit-566816e8634efbe397085c6ea174d9df",
      "answer": [
        "site-85471091-00"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-8d67715d4b89ffed0b0dda379325e662",
            "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
            "paragraph_id": "para-114f855263becab4615c080464a00a7c",
            "start": 19,
            "end": 35,
            "text": "site-85471091-00"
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
      "unit_id": "unit-e1dd7e2c380b59f10f55da95fdc2bc8e",
      "answer": [
        "site-85471091-01"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-8835438606c3f77b42b464d387f84d03",
            "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
            "paragraph_id": "para-114f855263becab4615c080464a00a7c",
            "start": 37,
            "end": 53,
            "text": "site-85471091-01"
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
      "unit_id": "unit-b6de5ca63628b6fc43a4727023d1ba30",
      "answer": "option-2f6db9f563cb88ab5ad00468b7ee907c",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-214c9748a1e7333b03931ff1b7273310",
            "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
            "paragraph_id": "para-d33b1232850de34aca1d2debdecea2e9",
            "start": 19,
            "end": 35,
            "text": "site-85471091-02"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-866d44d793d02d982e372d9f4ef4e839",
      "answer": "option-57aa8016d8da9a24eeee96d01e60fbcc",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "expression-7913b073b19747ccf5282c760ef651f4",
            "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
            "paragraph_id": "para-a472418de002ec9fdc0e49cbddfb0654",
            "start": 37,
            "end": 39,
            "text": "It"
          },
          {
            "id": "option-57aa8016d8da9a24eeee96d01e60fbcc",
            "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
            "paragraph_id": "para-a472418de002ec9fdc0e49cbddfb0654",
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
      "unit_id": "unit-4d0b9522fcde50848c4837144294052d",
      "answer": "option-f05af393373ef931a50acd12a961876b",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-4302bc5ff5ff9198aa03e40475dc2126",
            "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
            "paragraph_id": "para-5b4e41730ad6ec3bb6bb3aaa149168e9",
            "start": 19,
            "end": 35,
            "text": "site-85471091-04"
          },
          {
            "id": "span-baac090dabc0bfb06fd039088bf74130",
            "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
            "paragraph_id": "para-88b0f14913d7c0f2e50681dfa5b91344",
            "start": 0,
            "end": 35,
            "text": "The register lists site-85471091-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-aa32a258d324cb8e98d3ca4db4a27704",
      "answer": "option-f7028f04ee38a2a6a3c4841ba9413f63",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-8ccfa792684fa10ee228c01b755e6842",
            "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
            "paragraph_id": "para-1e48ffd974586a6ffde9f2df41841718",
            "start": 19,
            "end": 35,
            "text": "site-85471091-05"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-b7970bd4d9cd788e958d4b05448679a9",
      "answer": "option-4525e9664dfa43d596483a7d79038c1d",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-a5bf897e2281109af6cf847ca0c99fb7",
            "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
            "paragraph_id": "para-88b0f14913d7c0f2e50681dfa5b91344",
            "start": 19,
            "end": 35,
            "text": "site-85471091-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-f24f40fb6732636e89f9170aa3fe8ac3",
      "answer": "option-423e3406a38883b626611653801f6396",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-beeb9581ff10972cbe4b58fea25c6e83",
            "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
            "paragraph_id": "para-cea579a17e9fc7a50f0b0886a516e8ed",
            "start": 19,
            "end": 35,
            "text": "site-85471091-07"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-2c68405a3002267e79685749e1f00dcc",
      "answer": "option-dd95c8e3ff0d1bf817d01fba0354f887",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-7ba17b6c8f1a707ea36fc84072272af7",
            "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
            "paragraph_id": "para-ff44fe09dd7bcc49528c89638c1b3756",
            "start": 19,
            "end": 35,
            "text": "site-85471091-08"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-68ec03410deb11613c69aaf783109b5f",
      "answer": "option-155510f7082dc719010540d00efd6454",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-d09f04dfe5bb45d3cd2e2008f0ac3b0e",
            "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
            "paragraph_id": "para-ab50e9ecefab24346c5eecaecb726fb0",
            "start": 19,
            "end": 35,
            "text": "site-85471091-09"
          },
          {
            "id": "span-562df68bdfb94787e789a7cd41a5d697",
            "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
            "paragraph_id": "para-114f855263becab4615c080464a00a7c",
            "start": 0,
            "end": 78,
            "text": "The register lists site-85471091-00, site-85471091-01, site-85471091-alternate"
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
      "id": "passage-153952a6fd24e95cd03135f7a6973270",
      "ordinal": 1,
      "target_band": "B2",
      "genre": "feature_article",
      "topic": "public services",
      "reading_purpose": "information_and_argument",
      "title": "site-85471091",
      "word_count": 748,
      "paragraphs": [
        {
          "id": "para-114f855263becab4615c080464a00a7c",
          "text": "The register lists site-85471091-00, site-85471091-01, site-85471091-alternate. 4451365: People agreed to keep detailed records and come back before the end of the month. 9936023: The manager cancelled the appointment and put the newspapers back on their original shelf. 9550273: One director worried that changing the entrance would make the building harder to find. 7577418 2764490 5448576 6391028 3666278 129265 5784158 2395649 5318370 9272014 8470877 7288461 8700973 6372089 529943 6880362"
        },
        {
          "id": "para-a472418de002ec9fdc0e49cbddfb0654",
          "text": "The register lists site-85471091-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 7738983: People agreed to keep detailed records and come back before the end of the month. 2052894: Before the holidays, the committee asked residents to write one observation on a postcard. 3041326: After lunch, visitors could examine the notes next to the window near the staircase. 5683094 6720787 3579327"
        },
        {
          "id": "para-d33b1232850de34aca1d2debdecea2e9",
          "text": "The register lists site-85471091-02. 4730223: People agreed to keep detailed records and come back before the end of the month. 6106771: The new assistant was patient with callers and always let them explain what had happened. 8346593: When the rain stopped, the younger volunteers carried every box back inside. 7591097: After lunch, visitors could examine the notes next to the window near the staircase. 6110118 6341616 5966355 4363475"
        },
        {
          "id": "para-55e5af1c243f330928a733501fa9d179",
          "text": "The register lists site-85471091-03. 1165059: After lunch, visitors could examine the notes next to the window near the staircase. 8796256: At first, the application arrived in a sealed envelope that someone left by the main door. 5071595: One director worried that changing the entrance would make the building harder to find. 2577359 2068019 6560820 1425379 1431202 402888 9059683 2199887 5667957 3686313 2916089 3233276 8453753 8692087 7060082 4734160 5581694"
        },
        {
          "id": "para-5b4e41730ad6ec3bb6bb3aaa149168e9",
          "text": "The register lists site-85471091-04. 3962986: After lunch, visitors could examine the notes next to the window near the staircase. 5826906: Older visitors wanted a bench beside the water so they could rest during the walk. 6691901: At first, the application arrived in a sealed envelope that someone left by the main door. 6731353 2790931 3112449 4698936 4613325 2741915 3221957 8333490 5726714 1670236 2687248 8448946 229791 1867780 2156937 8404101"
        },
        {
          "id": "para-1e48ffd974586a6ffde9f2df41841718",
          "text": "The register lists site-85471091-05. 5588421: The night staff disagreed with the decision and asked the director to leave the gate open. 1162313: After lunch, visitors could examine the notes next to the window near the staircase. 305344: People agreed to keep detailed records and come back before the end of the month. 8627121 1847409 361632 6118601 4082985 2954567 6513364 5284992 380546 4055724 7621755 3337855 6753402 8785680 4196086 9538389"
        },
        {
          "id": "para-88b0f14913d7c0f2e50681dfa5b91344",
          "text": "The register lists site-85471091-06. 3190998: After lunch, visitors could examine the notes next to the window near the staircase. 6102711: The manager cancelled the appointment and put the newspapers back on their original shelf. 2073275: At first, the application arrived in a sealed envelope that someone left by the main door. 8880553 4888059 2729280 9572463 9915985 3838620 4927869 7176467 8184909 2980737 5294000 4838108 2058322 6149472 8777892 3965578 6910672"
        },
        {
          "id": "para-cea579a17e9fc7a50f0b0886a516e8ed",
          "text": "The register lists site-85471091-07. 897017: The manager cancelled the appointment and put the newspapers back on their original shelf. 961494: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 375545: Older visitors wanted a bench beside the water so they could rest during the walk. 1157385 6049693 2901666 9653103 5111235 8070659 5812088 7073849 7500805 2680748 6015196 9567595 5544338 2405445 8351022 6148227 35591"
        },
        {
          "id": "para-ff44fe09dd7bcc49528c89638c1b3756",
          "text": "The register lists site-85471091-08. 29291: After lunch, visitors could examine the notes next to the window near the staircase. 4534669: Older visitors wanted a bench beside the water so they could rest during the walk. 7905871: The manager cancelled the appointment and put the newspapers back on their original shelf. 6831755: Before the holidays, the committee asked residents to write one observation on a postcard. 3843595 6408676 9619183"
        },
        {
          "id": "para-ab50e9ecefab24346c5eecaecb726fb0",
          "text": "The register lists site-85471091-09. 4556703: Several neighbours hoped to share the equipment, although the old timetable made that hard. 6611605: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 3214287: The manager cancelled the appointment and put the newspapers back on their original shelf. 5263423: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3709476 4517064 2017198"
        },
        {
          "id": "para-1434598fb7c60d38bc095dfd18d95706",
          "text": "The register lists site-85471091-10. 1118376: The new assistant was patient with callers and always let them explain what had happened. 7063018: The new assistant was patient with callers and always let them explain what had happened. 5538215: Once the shelves were empty, people brought the books down to the tram stop together. 2709269 1380442 7583483 855934 9264758 5578009 4186526 6910241 6672672 1139629 6079681 6434425 8412368 2079245 1035315 3082088"
        }
      ]
    }
  ],
  "allocation_slots": {
    "q-a-1": {
      "question_id": "unit-566816e8634efbe397085c6ea174d9df",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-2": {
      "question_id": "unit-e1dd7e2c380b59f10f55da95fdc2bc8e",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-3": {
      "question_id": "unit-b6de5ca63628b6fc43a4727023d1ba30",
      "reading_operation": "Use surrounding language to determine the intended sense of a word or phrase."
    },
    "q-a-4": {
      "question_id": "unit-866d44d793d02d982e372d9f4ef4e839",
      "reading_operation": "Resolve a referring expression or interpret a cohesive link."
    },
    "q-a-5": {
      "question_id": "unit-4d0b9522fcde50848c4837144294052d",
      "reading_operation": "Identify the main message or summarize the text as a whole."
    },
    "q-a-6": {
      "question_id": "unit-aa32a258d324cb8e98d3ca4db4a27704",
      "reading_operation": "Derive a warranted implication from textual clues."
    },
    "q-a-7": {
      "question_id": "unit-b7970bd4d9cd788e958d4b05448679a9",
      "reading_operation": "Explain the relationship between a claim, reason, and evidence using the text."
    },
    "q-a-8": {
      "question_id": "unit-f24f40fb6732636e89f9170aa3fe8ac3",
      "reading_operation": "Identify the function, order, or relationship of parts of the discourse."
    },
    "q-a-9": {
      "question_id": "unit-2c68405a3002267e79685749e1f00dcc",
      "reading_operation": "Identify the author's position or communicative intent from textual evidence."
    },
    "q-a-10": {
      "question_id": "unit-68ec03410deb11613c69aaf783109b5f",
      "reading_operation": "Integrate information from separated parts of the same passage into a single supported interpretation."
    }
  }
}
```

## Reviews

### 2026-12-31 04:29:19 +0330 · answer_semantics · operation-started

[Event 48](events/000048-20261231-042919+0330-answer_semantics-operation-started.json)

```
{
  "module_id": "1f306791-2823-446e-9029-3cf1eaf07a08",
  "operation": "review",
  "request": {
    "segment": "answer_semantics",
    "passage_version": "3145a77abc72a7bd4c4886a730b0bdb9a3c67edc97ee570d07d4422143fd2ee1",
    "title": "site-85471091",
    "passage": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 79,
        "text": "The register lists site-85471091-00, site-85471091-01, site-85471091-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 80,
        "end": 170,
        "text": "4451365: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 171,
        "end": 270,
        "text": "9936023: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 271,
        "end": 367,
        "text": "9550273: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 368,
        "end": 493,
        "text": "7577418 2764490 5448576 6391028 3666278 129265 5784158 2395649 5318370 9272014 8470877 7288461 8700973 6372089 529943 6880362"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 36,
        "text": "The register lists site-85471091-03."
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
        "end": 210,
        "text": "7738983: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 211,
        "end": 310,
        "text": "2052894: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 311,
        "end": 404,
        "text": "3041326: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 405,
        "end": 428,
        "text": "5683094 6720787 3579327"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 36,
        "text": "The register lists site-85471091-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 37,
        "end": 127,
        "text": "4730223: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 128,
        "end": 226,
        "text": "6106771: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 227,
        "end": 312,
        "text": "8346593: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 313,
        "end": 406,
        "text": "7591097: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 407,
        "end": 438,
        "text": "6110118 6341616 5966355 4363475"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 36,
        "text": "The register lists site-85471091-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 37,
        "end": 130,
        "text": "1165059: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 131,
        "end": 230,
        "text": "8796256: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 231,
        "end": 327,
        "text": "5071595: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 328,
        "end": 462,
        "text": "2577359 2068019 6560820 1425379 1431202 402888 9059683 2199887 5667957 3686313 2916089 3233276 8453753 8692087 7060082 4734160 5581694"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 36,
        "text": "The register lists site-85471091-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 37,
        "end": 130,
        "text": "3962986: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 131,
        "end": 222,
        "text": "5826906: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 223,
        "end": 322,
        "text": "6691901: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 323,
        "end": 449,
        "text": "6731353 2790931 3112449 4698936 4613325 2741915 3221957 8333490 5726714 1670236 2687248 8448946 229791 1867780 2156937 8404101"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 36,
        "text": "The register lists site-85471091-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 37,
        "end": 136,
        "text": "5588421: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 137,
        "end": 230,
        "text": "1162313: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 231,
        "end": 320,
        "text": "305344: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 321,
        "end": 446,
        "text": "8627121 1847409 361632 6118601 4082985 2954567 6513364 5284992 380546 4055724 7621755 3337855 6753402 8785680 4196086 9538389"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 36,
        "text": "The register lists site-85471091-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 37,
        "end": 130,
        "text": "3190998: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 131,
        "end": 230,
        "text": "6102711: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 231,
        "end": 330,
        "text": "2073275: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 331,
        "end": 466,
        "text": "8880553 4888059 2729280 9572463 9915985 3838620 4927869 7176467 8184909 2980737 5294000 4838108 2058322 6149472 8777892 3965578 6910672"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 36,
        "text": "The register lists site-85471091-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 37,
        "end": 135,
        "text": "897017: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 136,
        "end": 233,
        "text": "961494: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 234,
        "end": 324,
        "text": "375545: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 325,
        "end": 458,
        "text": "1157385 6049693 2901666 9653103 5111235 8070659 5812088 7073849 7500805 2680748 6015196 9567595 5544338 2405445 8351022 6148227 35591"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 36,
        "text": "The register lists site-85471091-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 37,
        "end": 128,
        "text": "29291: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 129,
        "end": 220,
        "text": "4534669: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 221,
        "end": 320,
        "text": "7905871: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 321,
        "end": 420,
        "text": "6831755: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "start": 421,
        "end": 444,
        "text": "3843595 6408676 9619183"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "start": 0,
        "end": 36,
        "text": "The register lists site-85471091-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "start": 37,
        "end": 137,
        "text": "4556703: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "start": 138,
        "end": 236,
        "text": "6611605: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "start": 237,
        "end": 336,
        "text": "3214287: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "start": 337,
        "end": 437,
        "text": "5263423: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "j6",
        "paragraph": "j",
        "start": 438,
        "end": 461,
        "text": "3709476 4517064 2017198"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "start": 0,
        "end": 36,
        "text": "The register lists site-85471091-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "start": 37,
        "end": 135,
        "text": "1118376: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "start": 136,
        "end": 234,
        "text": "7063018: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "start": 235,
        "end": 329,
        "text": "5538215: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "start": 330,
        "end": 456,
        "text": "2709269 1380442 7583483 855934 9264758 5578009 4186526 6910241 6672672 1139629 6079681 6434425 8412368 2079245 1035315 3082088"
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
        "prompt": "What site-85471091 detail appears at number 5?",
        "options": [
          {
            "id": "option-11c584a17e1f3ddb1a03d5f984ccf997",
            "text": "Detail 5 choice d"
          },
          {
            "id": "option-15a6fe572be25bde5c26fad49d471249",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-d131d6eb9e651c67f5bc72dde06dd813",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-f05af393373ef931a50acd12a961876b",
            "text": "Detail 5 choice a with different wording"
          }
        ],
        "keyed_option": {
          "id": "option-f05af393373ef931a50acd12a961876b",
          "text": "Detail 5 choice a with different wording"
        },
        "keyed_answer": "option-f05af393373ef931a50acd12a961876b",
        "approved_answer": "Detail 5 choice a",
        "evidence_identifiers": [
          "e1",
          "g1"
        ],
        "authored_evidence": [
          {
            "id": "span-4302bc5ff5ff9198aa03e40475dc2126",
            "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
            "paragraph_id": "para-5b4e41730ad6ec3bb6bb3aaa149168e9",
            "paragraph_ref": "e",
            "sentence_ids": [
              "e1"
            ],
            "start": 19,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "site-85471091-04"
          },
          {
            "id": "span-baac090dabc0bfb06fd039088bf74130",
            "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
            "paragraph_id": "para-88b0f14913d7c0f2e50681dfa5b91344",
            "paragraph_ref": "g",
            "sentence_ids": [
              "g1"
            ],
            "start": 0,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "The register lists site-85471091-06"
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

### 2026-12-31 04:29:19 +0330 · answer_semantics · decoded-response

[Event 49](events/000049-20261231-042919+0330-answer_semantics-decoded-response.json)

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

### 2026-12-31 04:29:19 +0330 · answer_semantics · validated-response

[Event 50](events/000050-20261231-042919+0330-answer_semantics-validated-response.json)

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

### 2026-12-31 04:29:19 +0330 · rejection_adjudication · adjudication-request

[Event 53](events/000053-20261231-042919+0330-rejection_adjudication-adjudication-request.json)

```
{
  "segment": "rejection_adjudication",
  "adjudication_policy_version": 1,
  "passage_version": "3145a77abc72a7bd4c4886a730b0bdb9a3c67edc97ee570d07d4422143fd2ee1",
  "title": "site-85471091",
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
      "text": "The register lists site-85471091-00, site-85471091-01, site-85471091-alternate."
    },
    {
      "id": "a2",
      "paragraph": "a",
      "start": 80,
      "end": 170,
      "text": "4451365: People agreed to keep detailed records and come back before the end of the month."
    },
    {
      "id": "a3",
      "paragraph": "a",
      "start": 171,
      "end": 270,
      "text": "9936023: The manager cancelled the appointment and put the newspapers back on their original shelf."
    },
    {
      "id": "a4",
      "paragraph": "a",
      "start": 271,
      "end": 367,
      "text": "9550273: One director worried that changing the entrance would make the building harder to find."
    },
    {
      "id": "a5",
      "paragraph": "a",
      "start": 368,
      "end": 493,
      "text": "7577418 2764490 5448576 6391028 3666278 129265 5784158 2395649 5318370 9272014 8470877 7288461 8700973 6372089 529943 6880362"
    },
    {
      "id": "b1",
      "paragraph": "b",
      "start": 0,
      "end": 36,
      "text": "The register lists site-85471091-03."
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
      "end": 210,
      "text": "7738983: People agreed to keep detailed records and come back before the end of the month."
    },
    {
      "id": "b5",
      "paragraph": "b",
      "start": 211,
      "end": 310,
      "text": "2052894: Before the holidays, the committee asked residents to write one observation on a postcard."
    },
    {
      "id": "b6",
      "paragraph": "b",
      "start": 311,
      "end": 404,
      "text": "3041326: After lunch, visitors could examine the notes next to the window near the staircase."
    },
    {
      "id": "b7",
      "paragraph": "b",
      "start": 405,
      "end": 428,
      "text": "5683094 6720787 3579327"
    },
    {
      "id": "c1",
      "paragraph": "c",
      "start": 0,
      "end": 36,
      "text": "The register lists site-85471091-02."
    },
    {
      "id": "c2",
      "paragraph": "c",
      "start": 37,
      "end": 127,
      "text": "4730223: People agreed to keep detailed records and come back before the end of the month."
    },
    {
      "id": "c3",
      "paragraph": "c",
      "start": 128,
      "end": 226,
      "text": "6106771: The new assistant was patient with callers and always let them explain what had happened."
    },
    {
      "id": "c4",
      "paragraph": "c",
      "start": 227,
      "end": 312,
      "text": "8346593: When the rain stopped, the younger volunteers carried every box back inside."
    },
    {
      "id": "c5",
      "paragraph": "c",
      "start": 313,
      "end": 406,
      "text": "7591097: After lunch, visitors could examine the notes next to the window near the staircase."
    },
    {
      "id": "c6",
      "paragraph": "c",
      "start": 407,
      "end": 438,
      "text": "6110118 6341616 5966355 4363475"
    },
    {
      "id": "d1",
      "paragraph": "d",
      "start": 0,
      "end": 36,
      "text": "The register lists site-85471091-03."
    },
    {
      "id": "d2",
      "paragraph": "d",
      "start": 37,
      "end": 130,
      "text": "1165059: After lunch, visitors could examine the notes next to the window near the staircase."
    },
    {
      "id": "d3",
      "paragraph": "d",
      "start": 131,
      "end": 230,
      "text": "8796256: At first, the application arrived in a sealed envelope that someone left by the main door."
    },
    {
      "id": "d4",
      "paragraph": "d",
      "start": 231,
      "end": 327,
      "text": "5071595: One director worried that changing the entrance would make the building harder to find."
    },
    {
      "id": "d5",
      "paragraph": "d",
      "start": 328,
      "end": 462,
      "text": "2577359 2068019 6560820 1425379 1431202 402888 9059683 2199887 5667957 3686313 2916089 3233276 8453753 8692087 7060082 4734160 5581694"
    },
    {
      "id": "e1",
      "paragraph": "e",
      "start": 0,
      "end": 36,
      "text": "The register lists site-85471091-04."
    },
    {
      "id": "e2",
      "paragraph": "e",
      "start": 37,
      "end": 130,
      "text": "3962986: After lunch, visitors could examine the notes next to the window near the staircase."
    },
    {
      "id": "e3",
      "paragraph": "e",
      "start": 131,
      "end": 222,
      "text": "5826906: Older visitors wanted a bench beside the water so they could rest during the walk."
    },
    {
      "id": "e4",
      "paragraph": "e",
      "start": 223,
      "end": 322,
      "text": "6691901: At first, the application arrived in a sealed envelope that someone left by the main door."
    },
    {
      "id": "e5",
      "paragraph": "e",
      "start": 323,
      "end": 449,
      "text": "6731353 2790931 3112449 4698936 4613325 2741915 3221957 8333490 5726714 1670236 2687248 8448946 229791 1867780 2156937 8404101"
    },
    {
      "id": "f1",
      "paragraph": "f",
      "start": 0,
      "end": 36,
      "text": "The register lists site-85471091-05."
    },
    {
      "id": "f2",
      "paragraph": "f",
      "start": 37,
      "end": 136,
      "text": "5588421: The night staff disagreed with the decision and asked the director to leave the gate open."
    },
    {
      "id": "f3",
      "paragraph": "f",
      "start": 137,
      "end": 230,
      "text": "1162313: After lunch, visitors could examine the notes next to the window near the staircase."
    },
    {
      "id": "f4",
      "paragraph": "f",
      "start": 231,
      "end": 320,
      "text": "305344: People agreed to keep detailed records and come back before the end of the month."
    },
    {
      "id": "f5",
      "paragraph": "f",
      "start": 321,
      "end": 446,
      "text": "8627121 1847409 361632 6118601 4082985 2954567 6513364 5284992 380546 4055724 7621755 3337855 6753402 8785680 4196086 9538389"
    },
    {
      "id": "g1",
      "paragraph": "g",
      "start": 0,
      "end": 36,
      "text": "The register lists site-85471091-06."
    },
    {
      "id": "g2",
      "paragraph": "g",
      "start": 37,
      "end": 130,
      "text": "3190998: After lunch, visitors could examine the notes next to the window near the staircase."
    },
    {
      "id": "g3",
      "paragraph": "g",
      "start": 131,
      "end": 230,
      "text": "6102711: The manager cancelled the appointment and put the newspapers back on their original shelf."
    },
    {
      "id": "g4",
      "paragraph": "g",
      "start": 231,
      "end": 330,
      "text": "2073275: At first, the application arrived in a sealed envelope that someone left by the main door."
    },
    {
      "id": "g5",
      "paragraph": "g",
      "start": 331,
      "end": 466,
      "text": "8880553 4888059 2729280 9572463 9915985 3838620 4927869 7176467 8184909 2980737 5294000 4838108 2058322 6149472 8777892 3965578 6910672"
    },
    {
      "id": "h1",
      "paragraph": "h",
      "start": 0,
      "end": 36,
      "text": "The register lists site-85471091-07."
    },
    {
      "id": "h2",
      "paragraph": "h",
      "start": 37,
      "end": 135,
      "text": "897017: The manager cancelled the appointment and put the newspapers back on their original shelf."
    },
    {
      "id": "h3",
      "paragraph": "h",
      "start": 136,
      "end": 233,
      "text": "961494: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
    },
    {
      "id": "h4",
      "paragraph": "h",
      "start": 234,
      "end": 324,
      "text": "375545: Older visitors wanted a bench beside the water so they could rest during the walk."
    },
    {
      "id": "h5",
      "paragraph": "h",
      "start": 325,
      "end": 458,
      "text": "1157385 6049693 2901666 9653103 5111235 8070659 5812088 7073849 7500805 2680748 6015196 9567595 5544338 2405445 8351022 6148227 35591"
    },
    {
      "id": "i1",
      "paragraph": "i",
      "start": 0,
      "end": 36,
      "text": "The register lists site-85471091-08."
    },
    {
      "id": "i2",
      "paragraph": "i",
      "start": 37,
      "end": 128,
      "text": "29291: After lunch, visitors could examine the notes next to the window near the staircase."
    },
    {
      "id": "i3",
      "paragraph": "i",
      "start": 129,
      "end": 220,
      "text": "4534669: Older visitors wanted a bench beside the water so they could rest during the walk."
    },
    {
      "id": "i4",
      "paragraph": "i",
      "start": 221,
      "end": 320,
      "text": "7905871: The manager cancelled the appointment and put the newspapers back on their original shelf."
    },
    {
      "id": "i5",
      "paragraph": "i",
      "start": 321,
      "end": 420,
      "text": "6831755: Before the holidays, the committee asked residents to write one observation on a postcard."
    },
    {
      "id": "i6",
      "paragraph": "i",
      "start": 421,
      "end": 444,
      "text": "3843595 6408676 9619183"
    },
    {
      "id": "j1",
      "paragraph": "j",
      "start": 0,
      "end": 36,
      "text": "The register lists site-85471091-09."
    },
    {
      "id": "j2",
      "paragraph": "j",
      "start": 37,
      "end": 137,
      "text": "4556703: Several neighbours hoped to share the equipment, although the old timetable made that hard."
    },
    {
      "id": "j3",
      "paragraph": "j",
      "start": 138,
      "end": 236,
      "text": "6611605: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
    },
    {
      "id": "j4",
      "paragraph": "j",
      "start": 237,
      "end": 336,
      "text": "3214287: The manager cancelled the appointment and put the newspapers back on their original shelf."
    },
    {
      "id": "j5",
      "paragraph": "j",
      "start": 337,
      "end": 437,
      "text": "5263423: Several neighbours hoped to share the equipment, although the old timetable made that hard."
    },
    {
      "id": "j6",
      "paragraph": "j",
      "start": 438,
      "end": 461,
      "text": "3709476 4517064 2017198"
    },
    {
      "id": "k1",
      "paragraph": "k",
      "start": 0,
      "end": 36,
      "text": "The register lists site-85471091-10."
    },
    {
      "id": "k2",
      "paragraph": "k",
      "start": 37,
      "end": 135,
      "text": "1118376: The new assistant was patient with callers and always let them explain what had happened."
    },
    {
      "id": "k3",
      "paragraph": "k",
      "start": 136,
      "end": 234,
      "text": "7063018: The new assistant was patient with callers and always let them explain what had happened."
    },
    {
      "id": "k4",
      "paragraph": "k",
      "start": 235,
      "end": 329,
      "text": "5538215: Once the shelves were empty, people brought the books down to the tram stop together."
    },
    {
      "id": "k5",
      "paragraph": "k",
      "start": 330,
      "end": 456,
      "text": "2709269 1380442 7583483 855934 9264758 5578009 4186526 6910241 6672672 1139629 6079681 6434425 8412368 2079245 1035315 3082088"
    }
  ],
  "rejections": [
    {
      "id": "f97ea059b4b170fdbec6cebe916b07a864ad7dbe2db7f7ebb66deb27329ff449",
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
          "prompt": "What site-85471091 detail appears at number 5?",
          "options": [
            {
              "id": "option-11c584a17e1f3ddb1a03d5f984ccf997",
              "text": "Detail 5 choice d"
            },
            {
              "id": "option-15a6fe572be25bde5c26fad49d471249",
              "text": "Detail 5 choice c"
            },
            {
              "id": "option-d131d6eb9e651c67f5bc72dde06dd813",
              "text": "Detail 5 choice b"
            },
            {
              "id": "option-f05af393373ef931a50acd12a961876b",
              "text": "Detail 5 choice a with different wording"
            }
          ],
          "keyed_option": {
            "id": "option-f05af393373ef931a50acd12a961876b",
            "text": "Detail 5 choice a with different wording"
          },
          "keyed_answer": "option-f05af393373ef931a50acd12a961876b",
          "approved_answer": "Detail 5 choice a",
          "evidence_identifiers": [
            "e1",
            "g1"
          ],
          "authored_evidence": [
            {
              "id": "span-4302bc5ff5ff9198aa03e40475dc2126",
              "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
              "paragraph_id": "para-5b4e41730ad6ec3bb6bb3aaa149168e9",
              "paragraph_ref": "e",
              "sentence_ids": [
                "e1"
              ],
              "start": 19,
              "end": 35,
              "offset_unit": "paragraph_character",
              "text": "site-85471091-04"
            },
            {
              "id": "span-baac090dabc0bfb06fd039088bf74130",
              "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
              "paragraph_id": "para-88b0f14913d7c0f2e50681dfa5b91344",
              "paragraph_ref": "g",
              "sentence_ids": [
                "g1"
              ],
              "start": 0,
              "end": 35,
              "offset_unit": "paragraph_character",
              "text": "The register lists site-85471091-06"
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
          "prompt": "What site-85471091 detail appears at number 5?",
          "options": [
            {
              "id": "option-11c584a17e1f3ddb1a03d5f984ccf997",
              "text": "Detail 5 choice d"
            },
            {
              "id": "option-15a6fe572be25bde5c26fad49d471249",
              "text": "Detail 5 choice c"
            },
            {
              "id": "option-d131d6eb9e651c67f5bc72dde06dd813",
              "text": "Detail 5 choice b"
            },
            {
              "id": "option-f05af393373ef931a50acd12a961876b",
              "text": "Detail 5 choice a with different wording"
            }
          ],
          "keyed_option": {
            "id": "option-f05af393373ef931a50acd12a961876b",
            "text": "Detail 5 choice a with different wording"
          },
          "keyed_answer": "option-f05af393373ef931a50acd12a961876b",
          "approved_answer": "Detail 5 choice a",
          "evidence_identifiers": [
            "e1",
            "g1"
          ],
          "authored_evidence": [
            {
              "id": "span-4302bc5ff5ff9198aa03e40475dc2126",
              "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
              "paragraph_id": "para-5b4e41730ad6ec3bb6bb3aaa149168e9",
              "paragraph_ref": "e",
              "sentence_ids": [
                "e1"
              ],
              "start": 19,
              "end": 35,
              "offset_unit": "paragraph_character",
              "text": "site-85471091-04"
            },
            {
              "id": "span-baac090dabc0bfb06fd039088bf74130",
              "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
              "paragraph_id": "para-88b0f14913d7c0f2e50681dfa5b91344",
              "paragraph_ref": "g",
              "sentence_ids": [
                "g1"
              ],
              "start": 0,
              "end": 35,
              "offset_unit": "paragraph_character",
              "text": "The register lists site-85471091-06"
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
        "prompt": "What site-85471091 detail appears at number 5?",
        "options": [
          {
            "id": "option-11c584a17e1f3ddb1a03d5f984ccf997",
            "text": "Detail 5 choice d"
          },
          {
            "id": "option-15a6fe572be25bde5c26fad49d471249",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-d131d6eb9e651c67f5bc72dde06dd813",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-f05af393373ef931a50acd12a961876b",
            "text": "Detail 5 choice a with different wording"
          }
        ],
        "keyed_option": {
          "id": "option-f05af393373ef931a50acd12a961876b",
          "text": "Detail 5 choice a with different wording"
        },
        "keyed_answer": "option-f05af393373ef931a50acd12a961876b",
        "approved_answer": "Detail 5 choice a",
        "evidence_identifiers": [
          "e1",
          "g1"
        ],
        "authored_evidence": [
          {
            "id": "span-4302bc5ff5ff9198aa03e40475dc2126",
            "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
            "paragraph_id": "para-5b4e41730ad6ec3bb6bb3aaa149168e9",
            "paragraph_ref": "e",
            "sentence_ids": [
              "e1"
            ],
            "start": 19,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "site-85471091-04"
          },
          {
            "id": "span-baac090dabc0bfb06fd039088bf74130",
            "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
            "paragraph_id": "para-88b0f14913d7c0f2e50681dfa5b91344",
            "paragraph_ref": "g",
            "sentence_ids": [
              "g1"
            ],
            "start": 0,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "The register lists site-85471091-06"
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

### 2026-12-31 04:29:19 +0330 · rejection_adjudication · operation-started

[Event 54](events/000054-20261231-042919+0330-rejection_adjudication-operation-started.json)

```
{
  "module_id": "1f306791-2823-446e-9029-3cf1eaf07a08",
  "operation": "review",
  "request": {
    "segment": "rejection_adjudication",
    "adjudication_policy_version": 1,
    "passage_version": "3145a77abc72a7bd4c4886a730b0bdb9a3c67edc97ee570d07d4422143fd2ee1",
    "title": "site-85471091",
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
        "text": "The register lists site-85471091-00, site-85471091-01, site-85471091-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 80,
        "end": 170,
        "text": "4451365: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 171,
        "end": 270,
        "text": "9936023: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 271,
        "end": 367,
        "text": "9550273: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 368,
        "end": 493,
        "text": "7577418 2764490 5448576 6391028 3666278 129265 5784158 2395649 5318370 9272014 8470877 7288461 8700973 6372089 529943 6880362"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 36,
        "text": "The register lists site-85471091-03."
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
        "end": 210,
        "text": "7738983: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 211,
        "end": 310,
        "text": "2052894: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 311,
        "end": 404,
        "text": "3041326: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 405,
        "end": 428,
        "text": "5683094 6720787 3579327"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 36,
        "text": "The register lists site-85471091-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 37,
        "end": 127,
        "text": "4730223: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 128,
        "end": 226,
        "text": "6106771: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 227,
        "end": 312,
        "text": "8346593: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 313,
        "end": 406,
        "text": "7591097: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 407,
        "end": 438,
        "text": "6110118 6341616 5966355 4363475"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 36,
        "text": "The register lists site-85471091-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 37,
        "end": 130,
        "text": "1165059: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 131,
        "end": 230,
        "text": "8796256: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 231,
        "end": 327,
        "text": "5071595: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 328,
        "end": 462,
        "text": "2577359 2068019 6560820 1425379 1431202 402888 9059683 2199887 5667957 3686313 2916089 3233276 8453753 8692087 7060082 4734160 5581694"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 36,
        "text": "The register lists site-85471091-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 37,
        "end": 130,
        "text": "3962986: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 131,
        "end": 222,
        "text": "5826906: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 223,
        "end": 322,
        "text": "6691901: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 323,
        "end": 449,
        "text": "6731353 2790931 3112449 4698936 4613325 2741915 3221957 8333490 5726714 1670236 2687248 8448946 229791 1867780 2156937 8404101"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 36,
        "text": "The register lists site-85471091-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 37,
        "end": 136,
        "text": "5588421: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 137,
        "end": 230,
        "text": "1162313: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 231,
        "end": 320,
        "text": "305344: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 321,
        "end": 446,
        "text": "8627121 1847409 361632 6118601 4082985 2954567 6513364 5284992 380546 4055724 7621755 3337855 6753402 8785680 4196086 9538389"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 36,
        "text": "The register lists site-85471091-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 37,
        "end": 130,
        "text": "3190998: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 131,
        "end": 230,
        "text": "6102711: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 231,
        "end": 330,
        "text": "2073275: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 331,
        "end": 466,
        "text": "8880553 4888059 2729280 9572463 9915985 3838620 4927869 7176467 8184909 2980737 5294000 4838108 2058322 6149472 8777892 3965578 6910672"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 36,
        "text": "The register lists site-85471091-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 37,
        "end": 135,
        "text": "897017: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 136,
        "end": 233,
        "text": "961494: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 234,
        "end": 324,
        "text": "375545: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 325,
        "end": 458,
        "text": "1157385 6049693 2901666 9653103 5111235 8070659 5812088 7073849 7500805 2680748 6015196 9567595 5544338 2405445 8351022 6148227 35591"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 36,
        "text": "The register lists site-85471091-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 37,
        "end": 128,
        "text": "29291: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 129,
        "end": 220,
        "text": "4534669: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 221,
        "end": 320,
        "text": "7905871: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 321,
        "end": 420,
        "text": "6831755: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "start": 421,
        "end": 444,
        "text": "3843595 6408676 9619183"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "start": 0,
        "end": 36,
        "text": "The register lists site-85471091-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "start": 37,
        "end": 137,
        "text": "4556703: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "start": 138,
        "end": 236,
        "text": "6611605: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "start": 237,
        "end": 336,
        "text": "3214287: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "start": 337,
        "end": 437,
        "text": "5263423: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "j6",
        "paragraph": "j",
        "start": 438,
        "end": 461,
        "text": "3709476 4517064 2017198"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "start": 0,
        "end": 36,
        "text": "The register lists site-85471091-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "start": 37,
        "end": 135,
        "text": "1118376: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "start": 136,
        "end": 234,
        "text": "7063018: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "start": 235,
        "end": 329,
        "text": "5538215: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "start": 330,
        "end": 456,
        "text": "2709269 1380442 7583483 855934 9264758 5578009 4186526 6910241 6672672 1139629 6079681 6434425 8412368 2079245 1035315 3082088"
      }
    ],
    "rejections": [
      {
        "id": "f97ea059b4b170fdbec6cebe916b07a864ad7dbe2db7f7ebb66deb27329ff449",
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
            "prompt": "What site-85471091 detail appears at number 5?",
            "options": [
              {
                "id": "option-11c584a17e1f3ddb1a03d5f984ccf997",
                "text": "Detail 5 choice d"
              },
              {
                "id": "option-15a6fe572be25bde5c26fad49d471249",
                "text": "Detail 5 choice c"
              },
              {
                "id": "option-d131d6eb9e651c67f5bc72dde06dd813",
                "text": "Detail 5 choice b"
              },
              {
                "id": "option-f05af393373ef931a50acd12a961876b",
                "text": "Detail 5 choice a with different wording"
              }
            ],
            "keyed_option": {
              "id": "option-f05af393373ef931a50acd12a961876b",
              "text": "Detail 5 choice a with different wording"
            },
            "keyed_answer": "option-f05af393373ef931a50acd12a961876b",
            "approved_answer": "Detail 5 choice a",
            "evidence_identifiers": [
              "e1",
              "g1"
            ],
            "authored_evidence": [
              {
                "id": "span-4302bc5ff5ff9198aa03e40475dc2126",
                "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
                "paragraph_id": "para-5b4e41730ad6ec3bb6bb3aaa149168e9",
                "paragraph_ref": "e",
                "sentence_ids": [
                  "e1"
                ],
                "start": 19,
                "end": 35,
                "offset_unit": "paragraph_character",
                "text": "site-85471091-04"
              },
              {
                "id": "span-baac090dabc0bfb06fd039088bf74130",
                "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
                "paragraph_id": "para-88b0f14913d7c0f2e50681dfa5b91344",
                "paragraph_ref": "g",
                "sentence_ids": [
                  "g1"
                ],
                "start": 0,
                "end": 35,
                "offset_unit": "paragraph_character",
                "text": "The register lists site-85471091-06"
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
            "prompt": "What site-85471091 detail appears at number 5?",
            "options": [
              {
                "id": "option-11c584a17e1f3ddb1a03d5f984ccf997",
                "text": "Detail 5 choice d"
              },
              {
                "id": "option-15a6fe572be25bde5c26fad49d471249",
                "text": "Detail 5 choice c"
              },
              {
                "id": "option-d131d6eb9e651c67f5bc72dde06dd813",
                "text": "Detail 5 choice b"
              },
              {
                "id": "option-f05af393373ef931a50acd12a961876b",
                "text": "Detail 5 choice a with different wording"
              }
            ],
            "keyed_option": {
              "id": "option-f05af393373ef931a50acd12a961876b",
              "text": "Detail 5 choice a with different wording"
            },
            "keyed_answer": "option-f05af393373ef931a50acd12a961876b",
            "approved_answer": "Detail 5 choice a",
            "evidence_identifiers": [
              "e1",
              "g1"
            ],
            "authored_evidence": [
              {
                "id": "span-4302bc5ff5ff9198aa03e40475dc2126",
                "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
                "paragraph_id": "para-5b4e41730ad6ec3bb6bb3aaa149168e9",
                "paragraph_ref": "e",
                "sentence_ids": [
                  "e1"
                ],
                "start": 19,
                "end": 35,
                "offset_unit": "paragraph_character",
                "text": "site-85471091-04"
              },
              {
                "id": "span-baac090dabc0bfb06fd039088bf74130",
                "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
                "paragraph_id": "para-88b0f14913d7c0f2e50681dfa5b91344",
                "paragraph_ref": "g",
                "sentence_ids": [
                  "g1"
                ],
                "start": 0,
                "end": 35,
                "offset_unit": "paragraph_character",
                "text": "The register lists site-85471091-06"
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
          "prompt": "What site-85471091 detail appears at number 5?",
          "options": [
            {
              "id": "option-11c584a17e1f3ddb1a03d5f984ccf997",
              "text": "Detail 5 choice d"
            },
            {
              "id": "option-15a6fe572be25bde5c26fad49d471249",
              "text": "Detail 5 choice c"
            },
            {
              "id": "option-d131d6eb9e651c67f5bc72dde06dd813",
              "text": "Detail 5 choice b"
            },
            {
              "id": "option-f05af393373ef931a50acd12a961876b",
              "text": "Detail 5 choice a with different wording"
            }
          ],
          "keyed_option": {
            "id": "option-f05af393373ef931a50acd12a961876b",
            "text": "Detail 5 choice a with different wording"
          },
          "keyed_answer": "option-f05af393373ef931a50acd12a961876b",
          "approved_answer": "Detail 5 choice a",
          "evidence_identifiers": [
            "e1",
            "g1"
          ],
          "authored_evidence": [
            {
              "id": "span-4302bc5ff5ff9198aa03e40475dc2126",
              "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
              "paragraph_id": "para-5b4e41730ad6ec3bb6bb3aaa149168e9",
              "paragraph_ref": "e",
              "sentence_ids": [
                "e1"
              ],
              "start": 19,
              "end": 35,
              "offset_unit": "paragraph_character",
              "text": "site-85471091-04"
            },
            {
              "id": "span-baac090dabc0bfb06fd039088bf74130",
              "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
              "paragraph_id": "para-88b0f14913d7c0f2e50681dfa5b91344",
              "paragraph_ref": "g",
              "sentence_ids": [
                "g1"
              ],
              "start": 0,
              "end": 35,
              "offset_unit": "paragraph_character",
              "text": "The register lists site-85471091-06"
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

### 2026-12-31 04:29:20 +0330 · rejection_adjudication · decoded-response

[Event 55](events/000055-20261231-042920+0330-rejection_adjudication-decoded-response.json)

```
{
  "verdicts": [
    {
      "id": "f97ea059b4b170fdbec6cebe916b07a864ad7dbe2db7f7ebb66deb27329ff449",
      "verdict": "ambiguous",
      "evidence": [],
      "explanation": "No adjudication is recorded for this fixture rejection."
    }
  ]
}
```

### 2026-12-31 04:29:20 +0330 · rejection_adjudication · validated-response

[Event 56](events/000056-20261231-042920+0330-rejection_adjudication-validated-response.json)

```
{
  "verdicts": [
    {
      "id": "f97ea059b4b170fdbec6cebe916b07a864ad7dbe2db7f7ebb66deb27329ff449",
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

### 2026-12-31 04:29:20 +0330 · rejection_adjudication · adjudication-verdict

[Event 58](events/000058-20261231-042920+0330-rejection_adjudication-adjudication-verdict.json)

```
{
  "request": {
    "id": "f97ea059b4b170fdbec6cebe916b07a864ad7dbe2db7f7ebb66deb27329ff449",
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
        "prompt": "What site-85471091 detail appears at number 5?",
        "options": [
          {
            "id": "option-11c584a17e1f3ddb1a03d5f984ccf997",
            "text": "Detail 5 choice d"
          },
          {
            "id": "option-15a6fe572be25bde5c26fad49d471249",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-d131d6eb9e651c67f5bc72dde06dd813",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-f05af393373ef931a50acd12a961876b",
            "text": "Detail 5 choice a with different wording"
          }
        ],
        "keyed_option": {
          "id": "option-f05af393373ef931a50acd12a961876b",
          "text": "Detail 5 choice a with different wording"
        },
        "keyed_answer": "option-f05af393373ef931a50acd12a961876b",
        "approved_answer": "Detail 5 choice a",
        "evidence_identifiers": [
          "e1",
          "g1"
        ],
        "authored_evidence": [
          {
            "id": "span-4302bc5ff5ff9198aa03e40475dc2126",
            "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
            "paragraph_id": "para-5b4e41730ad6ec3bb6bb3aaa149168e9",
            "paragraph_ref": "e",
            "sentence_ids": [
              "e1"
            ],
            "start": 19,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "site-85471091-04"
          },
          {
            "id": "span-baac090dabc0bfb06fd039088bf74130",
            "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
            "paragraph_id": "para-88b0f14913d7c0f2e50681dfa5b91344",
            "paragraph_ref": "g",
            "sentence_ids": [
              "g1"
            ],
            "start": 0,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "The register lists site-85471091-06"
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
        "prompt": "What site-85471091 detail appears at number 5?",
        "options": [
          {
            "id": "option-11c584a17e1f3ddb1a03d5f984ccf997",
            "text": "Detail 5 choice d"
          },
          {
            "id": "option-15a6fe572be25bde5c26fad49d471249",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-d131d6eb9e651c67f5bc72dde06dd813",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-f05af393373ef931a50acd12a961876b",
            "text": "Detail 5 choice a with different wording"
          }
        ],
        "keyed_option": {
          "id": "option-f05af393373ef931a50acd12a961876b",
          "text": "Detail 5 choice a with different wording"
        },
        "keyed_answer": "option-f05af393373ef931a50acd12a961876b",
        "approved_answer": "Detail 5 choice a",
        "evidence_identifiers": [
          "e1",
          "g1"
        ],
        "authored_evidence": [
          {
            "id": "span-4302bc5ff5ff9198aa03e40475dc2126",
            "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
            "paragraph_id": "para-5b4e41730ad6ec3bb6bb3aaa149168e9",
            "paragraph_ref": "e",
            "sentence_ids": [
              "e1"
            ],
            "start": 19,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "site-85471091-04"
          },
          {
            "id": "span-baac090dabc0bfb06fd039088bf74130",
            "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
            "paragraph_id": "para-88b0f14913d7c0f2e50681dfa5b91344",
            "paragraph_ref": "g",
            "sentence_ids": [
              "g1"
            ],
            "start": 0,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "The register lists site-85471091-06"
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
      "prompt": "What site-85471091 detail appears at number 5?",
      "options": [
        {
          "id": "option-11c584a17e1f3ddb1a03d5f984ccf997",
          "text": "Detail 5 choice d"
        },
        {
          "id": "option-15a6fe572be25bde5c26fad49d471249",
          "text": "Detail 5 choice c"
        },
        {
          "id": "option-d131d6eb9e651c67f5bc72dde06dd813",
          "text": "Detail 5 choice b"
        },
        {
          "id": "option-f05af393373ef931a50acd12a961876b",
          "text": "Detail 5 choice a with different wording"
        }
      ],
      "keyed_option": {
        "id": "option-f05af393373ef931a50acd12a961876b",
        "text": "Detail 5 choice a with different wording"
      },
      "keyed_answer": "option-f05af393373ef931a50acd12a961876b",
      "approved_answer": "Detail 5 choice a",
      "evidence_identifiers": [
        "e1",
        "g1"
      ],
      "authored_evidence": [
        {
          "id": "span-4302bc5ff5ff9198aa03e40475dc2126",
          "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
          "paragraph_id": "para-5b4e41730ad6ec3bb6bb3aaa149168e9",
          "paragraph_ref": "e",
          "sentence_ids": [
            "e1"
          ],
          "start": 19,
          "end": 35,
          "offset_unit": "paragraph_character",
          "text": "site-85471091-04"
        },
        {
          "id": "span-baac090dabc0bfb06fd039088bf74130",
          "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
          "paragraph_id": "para-88b0f14913d7c0f2e50681dfa5b91344",
          "paragraph_ref": "g",
          "sentence_ids": [
            "g1"
          ],
          "start": 0,
          "end": 35,
          "offset_unit": "paragraph_character",
          "text": "The register lists site-85471091-06"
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
  "passage_version": "3145a77abc72a7bd4c4886a730b0bdb9a3c67edc97ee570d07d4422143fd2ee1",
  "classification": "semantically_adjudicable",
  "status": "ambiguous",
  "forced_approval": false,
  "final_outcome": "pending",
  "last_candidate_id": "1f306791-2823-446e-9029-3cf1eaf07a08",
  "provider": "injected",
  "model": "synthetic-v1",
  "response": {
    "id": "f97ea059b4b170fdbec6cebe916b07a864ad7dbe2db7f7ebb66deb27329ff449",
    "verdict": "ambiguous",
    "explanation": "No adjudication is recorded for this fixture rejection.",
    "evidence": [],
    "judgment_relation": null,
    "judgment_scope_matches": false,
    "searched_full_passage": false
  }
}
```

### 2026-12-31 04:29:20 +0330 · answer_semantics · operation-started

[Event 78](events/000078-20261231-042920+0330-answer_semantics-operation-started.json)

```
{
  "module_id": "64f13cdd-9829-4f0e-bc3b-71dc967b74fe",
  "operation": "review",
  "request": {
    "segment": "answer_semantics",
    "passage_version": "3145a77abc72a7bd4c4886a730b0bdb9a3c67edc97ee570d07d4422143fd2ee1",
    "title": "site-85471091",
    "passage": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 79,
        "text": "The register lists site-85471091-00, site-85471091-01, site-85471091-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 80,
        "end": 170,
        "text": "4451365: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 171,
        "end": 270,
        "text": "9936023: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 271,
        "end": 367,
        "text": "9550273: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 368,
        "end": 493,
        "text": "7577418 2764490 5448576 6391028 3666278 129265 5784158 2395649 5318370 9272014 8470877 7288461 8700973 6372089 529943 6880362"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 36,
        "text": "The register lists site-85471091-03."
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
        "end": 210,
        "text": "7738983: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 211,
        "end": 310,
        "text": "2052894: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 311,
        "end": 404,
        "text": "3041326: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 405,
        "end": 428,
        "text": "5683094 6720787 3579327"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 36,
        "text": "The register lists site-85471091-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 37,
        "end": 127,
        "text": "4730223: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 128,
        "end": 226,
        "text": "6106771: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 227,
        "end": 312,
        "text": "8346593: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 313,
        "end": 406,
        "text": "7591097: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 407,
        "end": 438,
        "text": "6110118 6341616 5966355 4363475"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 36,
        "text": "The register lists site-85471091-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 37,
        "end": 130,
        "text": "1165059: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 131,
        "end": 230,
        "text": "8796256: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 231,
        "end": 327,
        "text": "5071595: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 328,
        "end": 462,
        "text": "2577359 2068019 6560820 1425379 1431202 402888 9059683 2199887 5667957 3686313 2916089 3233276 8453753 8692087 7060082 4734160 5581694"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 36,
        "text": "The register lists site-85471091-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 37,
        "end": 130,
        "text": "3962986: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 131,
        "end": 222,
        "text": "5826906: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 223,
        "end": 322,
        "text": "6691901: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 323,
        "end": 449,
        "text": "6731353 2790931 3112449 4698936 4613325 2741915 3221957 8333490 5726714 1670236 2687248 8448946 229791 1867780 2156937 8404101"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 36,
        "text": "The register lists site-85471091-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 37,
        "end": 136,
        "text": "5588421: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 137,
        "end": 230,
        "text": "1162313: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 231,
        "end": 320,
        "text": "305344: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 321,
        "end": 446,
        "text": "8627121 1847409 361632 6118601 4082985 2954567 6513364 5284992 380546 4055724 7621755 3337855 6753402 8785680 4196086 9538389"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 36,
        "text": "The register lists site-85471091-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 37,
        "end": 130,
        "text": "3190998: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 131,
        "end": 230,
        "text": "6102711: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 231,
        "end": 330,
        "text": "2073275: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 331,
        "end": 466,
        "text": "8880553 4888059 2729280 9572463 9915985 3838620 4927869 7176467 8184909 2980737 5294000 4838108 2058322 6149472 8777892 3965578 6910672"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 36,
        "text": "The register lists site-85471091-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 37,
        "end": 135,
        "text": "897017: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 136,
        "end": 233,
        "text": "961494: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 234,
        "end": 324,
        "text": "375545: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 325,
        "end": 458,
        "text": "1157385 6049693 2901666 9653103 5111235 8070659 5812088 7073849 7500805 2680748 6015196 9567595 5544338 2405445 8351022 6148227 35591"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 36,
        "text": "The register lists site-85471091-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 37,
        "end": 128,
        "text": "29291: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 129,
        "end": 220,
        "text": "4534669: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 221,
        "end": 320,
        "text": "7905871: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 321,
        "end": 420,
        "text": "6831755: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "start": 421,
        "end": 444,
        "text": "3843595 6408676 9619183"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "start": 0,
        "end": 36,
        "text": "The register lists site-85471091-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "start": 37,
        "end": 137,
        "text": "4556703: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "start": 138,
        "end": 236,
        "text": "6611605: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "start": 237,
        "end": 336,
        "text": "3214287: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "start": 337,
        "end": 437,
        "text": "5263423: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "j6",
        "paragraph": "j",
        "start": 438,
        "end": 461,
        "text": "3709476 4517064 2017198"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "start": 0,
        "end": 36,
        "text": "The register lists site-85471091-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "start": 37,
        "end": 135,
        "text": "1118376: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "start": 136,
        "end": 234,
        "text": "7063018: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "start": 235,
        "end": 329,
        "text": "5538215: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "start": 330,
        "end": 456,
        "text": "2709269 1380442 7583483 855934 9264758 5578009 4186526 6910241 6672672 1139629 6079681 6434425 8412368 2079245 1035315 3082088"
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
        "prompt": "What site-85471091 detail appears at number 5?",
        "options": [
          {
            "id": "option-11c584a17e1f3ddb1a03d5f984ccf997",
            "text": "Detail 5 choice d"
          },
          {
            "id": "option-15a6fe572be25bde5c26fad49d471249",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-d131d6eb9e651c67f5bc72dde06dd813",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-f05af393373ef931a50acd12a961876b",
            "text": "Detail 5 choice a with different wording again"
          }
        ],
        "keyed_option": {
          "id": "option-f05af393373ef931a50acd12a961876b",
          "text": "Detail 5 choice a with different wording again"
        },
        "keyed_answer": "option-f05af393373ef931a50acd12a961876b",
        "approved_answer": "Detail 5 choice a",
        "evidence_identifiers": [
          "e1",
          "g1"
        ],
        "authored_evidence": [
          {
            "id": "span-4302bc5ff5ff9198aa03e40475dc2126",
            "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
            "paragraph_id": "para-5b4e41730ad6ec3bb6bb3aaa149168e9",
            "paragraph_ref": "e",
            "sentence_ids": [
              "e1"
            ],
            "start": 19,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "site-85471091-04"
          },
          {
            "id": "span-baac090dabc0bfb06fd039088bf74130",
            "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
            "paragraph_id": "para-88b0f14913d7c0f2e50681dfa5b91344",
            "paragraph_ref": "g",
            "sentence_ids": [
              "g1"
            ],
            "start": 0,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "The register lists site-85471091-06"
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

### 2026-12-31 04:29:21 +0330 · answer_semantics · decoded-response

[Event 79](events/000079-20261231-042921+0330-answer_semantics-decoded-response.json)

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

### 2026-12-31 04:29:21 +0330 · answer_semantics · validated-response

[Event 80](events/000080-20261231-042921+0330-answer_semantics-validated-response.json)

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

### 2026-12-31 04:29:21 +0330 · rejection_adjudication · adjudication-request

[Event 83](events/000083-20261231-042921+0330-rejection_adjudication-adjudication-request.json)

```
{
  "segment": "rejection_adjudication",
  "adjudication_policy_version": 1,
  "passage_version": "3145a77abc72a7bd4c4886a730b0bdb9a3c67edc97ee570d07d4422143fd2ee1",
  "title": "site-85471091",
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
      "text": "The register lists site-85471091-00, site-85471091-01, site-85471091-alternate."
    },
    {
      "id": "a2",
      "paragraph": "a",
      "start": 80,
      "end": 170,
      "text": "4451365: People agreed to keep detailed records and come back before the end of the month."
    },
    {
      "id": "a3",
      "paragraph": "a",
      "start": 171,
      "end": 270,
      "text": "9936023: The manager cancelled the appointment and put the newspapers back on their original shelf."
    },
    {
      "id": "a4",
      "paragraph": "a",
      "start": 271,
      "end": 367,
      "text": "9550273: One director worried that changing the entrance would make the building harder to find."
    },
    {
      "id": "a5",
      "paragraph": "a",
      "start": 368,
      "end": 493,
      "text": "7577418 2764490 5448576 6391028 3666278 129265 5784158 2395649 5318370 9272014 8470877 7288461 8700973 6372089 529943 6880362"
    },
    {
      "id": "b1",
      "paragraph": "b",
      "start": 0,
      "end": 36,
      "text": "The register lists site-85471091-03."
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
      "end": 210,
      "text": "7738983: People agreed to keep detailed records and come back before the end of the month."
    },
    {
      "id": "b5",
      "paragraph": "b",
      "start": 211,
      "end": 310,
      "text": "2052894: Before the holidays, the committee asked residents to write one observation on a postcard."
    },
    {
      "id": "b6",
      "paragraph": "b",
      "start": 311,
      "end": 404,
      "text": "3041326: After lunch, visitors could examine the notes next to the window near the staircase."
    },
    {
      "id": "b7",
      "paragraph": "b",
      "start": 405,
      "end": 428,
      "text": "5683094 6720787 3579327"
    },
    {
      "id": "c1",
      "paragraph": "c",
      "start": 0,
      "end": 36,
      "text": "The register lists site-85471091-02."
    },
    {
      "id": "c2",
      "paragraph": "c",
      "start": 37,
      "end": 127,
      "text": "4730223: People agreed to keep detailed records and come back before the end of the month."
    },
    {
      "id": "c3",
      "paragraph": "c",
      "start": 128,
      "end": 226,
      "text": "6106771: The new assistant was patient with callers and always let them explain what had happened."
    },
    {
      "id": "c4",
      "paragraph": "c",
      "start": 227,
      "end": 312,
      "text": "8346593: When the rain stopped, the younger volunteers carried every box back inside."
    },
    {
      "id": "c5",
      "paragraph": "c",
      "start": 313,
      "end": 406,
      "text": "7591097: After lunch, visitors could examine the notes next to the window near the staircase."
    },
    {
      "id": "c6",
      "paragraph": "c",
      "start": 407,
      "end": 438,
      "text": "6110118 6341616 5966355 4363475"
    },
    {
      "id": "d1",
      "paragraph": "d",
      "start": 0,
      "end": 36,
      "text": "The register lists site-85471091-03."
    },
    {
      "id": "d2",
      "paragraph": "d",
      "start": 37,
      "end": 130,
      "text": "1165059: After lunch, visitors could examine the notes next to the window near the staircase."
    },
    {
      "id": "d3",
      "paragraph": "d",
      "start": 131,
      "end": 230,
      "text": "8796256: At first, the application arrived in a sealed envelope that someone left by the main door."
    },
    {
      "id": "d4",
      "paragraph": "d",
      "start": 231,
      "end": 327,
      "text": "5071595: One director worried that changing the entrance would make the building harder to find."
    },
    {
      "id": "d5",
      "paragraph": "d",
      "start": 328,
      "end": 462,
      "text": "2577359 2068019 6560820 1425379 1431202 402888 9059683 2199887 5667957 3686313 2916089 3233276 8453753 8692087 7060082 4734160 5581694"
    },
    {
      "id": "e1",
      "paragraph": "e",
      "start": 0,
      "end": 36,
      "text": "The register lists site-85471091-04."
    },
    {
      "id": "e2",
      "paragraph": "e",
      "start": 37,
      "end": 130,
      "text": "3962986: After lunch, visitors could examine the notes next to the window near the staircase."
    },
    {
      "id": "e3",
      "paragraph": "e",
      "start": 131,
      "end": 222,
      "text": "5826906: Older visitors wanted a bench beside the water so they could rest during the walk."
    },
    {
      "id": "e4",
      "paragraph": "e",
      "start": 223,
      "end": 322,
      "text": "6691901: At first, the application arrived in a sealed envelope that someone left by the main door."
    },
    {
      "id": "e5",
      "paragraph": "e",
      "start": 323,
      "end": 449,
      "text": "6731353 2790931 3112449 4698936 4613325 2741915 3221957 8333490 5726714 1670236 2687248 8448946 229791 1867780 2156937 8404101"
    },
    {
      "id": "f1",
      "paragraph": "f",
      "start": 0,
      "end": 36,
      "text": "The register lists site-85471091-05."
    },
    {
      "id": "f2",
      "paragraph": "f",
      "start": 37,
      "end": 136,
      "text": "5588421: The night staff disagreed with the decision and asked the director to leave the gate open."
    },
    {
      "id": "f3",
      "paragraph": "f",
      "start": 137,
      "end": 230,
      "text": "1162313: After lunch, visitors could examine the notes next to the window near the staircase."
    },
    {
      "id": "f4",
      "paragraph": "f",
      "start": 231,
      "end": 320,
      "text": "305344: People agreed to keep detailed records and come back before the end of the month."
    },
    {
      "id": "f5",
      "paragraph": "f",
      "start": 321,
      "end": 446,
      "text": "8627121 1847409 361632 6118601 4082985 2954567 6513364 5284992 380546 4055724 7621755 3337855 6753402 8785680 4196086 9538389"
    },
    {
      "id": "g1",
      "paragraph": "g",
      "start": 0,
      "end": 36,
      "text": "The register lists site-85471091-06."
    },
    {
      "id": "g2",
      "paragraph": "g",
      "start": 37,
      "end": 130,
      "text": "3190998: After lunch, visitors could examine the notes next to the window near the staircase."
    },
    {
      "id": "g3",
      "paragraph": "g",
      "start": 131,
      "end": 230,
      "text": "6102711: The manager cancelled the appointment and put the newspapers back on their original shelf."
    },
    {
      "id": "g4",
      "paragraph": "g",
      "start": 231,
      "end": 330,
      "text": "2073275: At first, the application arrived in a sealed envelope that someone left by the main door."
    },
    {
      "id": "g5",
      "paragraph": "g",
      "start": 331,
      "end": 466,
      "text": "8880553 4888059 2729280 9572463 9915985 3838620 4927869 7176467 8184909 2980737 5294000 4838108 2058322 6149472 8777892 3965578 6910672"
    },
    {
      "id": "h1",
      "paragraph": "h",
      "start": 0,
      "end": 36,
      "text": "The register lists site-85471091-07."
    },
    {
      "id": "h2",
      "paragraph": "h",
      "start": 37,
      "end": 135,
      "text": "897017: The manager cancelled the appointment and put the newspapers back on their original shelf."
    },
    {
      "id": "h3",
      "paragraph": "h",
      "start": 136,
      "end": 233,
      "text": "961494: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
    },
    {
      "id": "h4",
      "paragraph": "h",
      "start": 234,
      "end": 324,
      "text": "375545: Older visitors wanted a bench beside the water so they could rest during the walk."
    },
    {
      "id": "h5",
      "paragraph": "h",
      "start": 325,
      "end": 458,
      "text": "1157385 6049693 2901666 9653103 5111235 8070659 5812088 7073849 7500805 2680748 6015196 9567595 5544338 2405445 8351022 6148227 35591"
    },
    {
      "id": "i1",
      "paragraph": "i",
      "start": 0,
      "end": 36,
      "text": "The register lists site-85471091-08."
    },
    {
      "id": "i2",
      "paragraph": "i",
      "start": 37,
      "end": 128,
      "text": "29291: After lunch, visitors could examine the notes next to the window near the staircase."
    },
    {
      "id": "i3",
      "paragraph": "i",
      "start": 129,
      "end": 220,
      "text": "4534669: Older visitors wanted a bench beside the water so they could rest during the walk."
    },
    {
      "id": "i4",
      "paragraph": "i",
      "start": 221,
      "end": 320,
      "text": "7905871: The manager cancelled the appointment and put the newspapers back on their original shelf."
    },
    {
      "id": "i5",
      "paragraph": "i",
      "start": 321,
      "end": 420,
      "text": "6831755: Before the holidays, the committee asked residents to write one observation on a postcard."
    },
    {
      "id": "i6",
      "paragraph": "i",
      "start": 421,
      "end": 444,
      "text": "3843595 6408676 9619183"
    },
    {
      "id": "j1",
      "paragraph": "j",
      "start": 0,
      "end": 36,
      "text": "The register lists site-85471091-09."
    },
    {
      "id": "j2",
      "paragraph": "j",
      "start": 37,
      "end": 137,
      "text": "4556703: Several neighbours hoped to share the equipment, although the old timetable made that hard."
    },
    {
      "id": "j3",
      "paragraph": "j",
      "start": 138,
      "end": 236,
      "text": "6611605: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
    },
    {
      "id": "j4",
      "paragraph": "j",
      "start": 237,
      "end": 336,
      "text": "3214287: The manager cancelled the appointment and put the newspapers back on their original shelf."
    },
    {
      "id": "j5",
      "paragraph": "j",
      "start": 337,
      "end": 437,
      "text": "5263423: Several neighbours hoped to share the equipment, although the old timetable made that hard."
    },
    {
      "id": "j6",
      "paragraph": "j",
      "start": 438,
      "end": 461,
      "text": "3709476 4517064 2017198"
    },
    {
      "id": "k1",
      "paragraph": "k",
      "start": 0,
      "end": 36,
      "text": "The register lists site-85471091-10."
    },
    {
      "id": "k2",
      "paragraph": "k",
      "start": 37,
      "end": 135,
      "text": "1118376: The new assistant was patient with callers and always let them explain what had happened."
    },
    {
      "id": "k3",
      "paragraph": "k",
      "start": 136,
      "end": 234,
      "text": "7063018: The new assistant was patient with callers and always let them explain what had happened."
    },
    {
      "id": "k4",
      "paragraph": "k",
      "start": 235,
      "end": 329,
      "text": "5538215: Once the shelves were empty, people brought the books down to the tram stop together."
    },
    {
      "id": "k5",
      "paragraph": "k",
      "start": 330,
      "end": 456,
      "text": "2709269 1380442 7583483 855934 9264758 5578009 4186526 6910241 6672672 1139629 6079681 6434425 8412368 2079245 1035315 3082088"
    }
  ],
  "rejections": [
    {
      "id": "cf7c83efd53a1f8dc15e529bdbc1565777585eb22b3dc2978b6f2119edd49a5b",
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
          "prompt": "What site-85471091 detail appears at number 5?",
          "options": [
            {
              "id": "option-11c584a17e1f3ddb1a03d5f984ccf997",
              "text": "Detail 5 choice d"
            },
            {
              "id": "option-15a6fe572be25bde5c26fad49d471249",
              "text": "Detail 5 choice c"
            },
            {
              "id": "option-d131d6eb9e651c67f5bc72dde06dd813",
              "text": "Detail 5 choice b"
            },
            {
              "id": "option-f05af393373ef931a50acd12a961876b",
              "text": "Detail 5 choice a with different wording again"
            }
          ],
          "keyed_option": {
            "id": "option-f05af393373ef931a50acd12a961876b",
            "text": "Detail 5 choice a with different wording again"
          },
          "keyed_answer": "option-f05af393373ef931a50acd12a961876b",
          "approved_answer": "Detail 5 choice a",
          "evidence_identifiers": [
            "e1",
            "g1"
          ],
          "authored_evidence": [
            {
              "id": "span-4302bc5ff5ff9198aa03e40475dc2126",
              "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
              "paragraph_id": "para-5b4e41730ad6ec3bb6bb3aaa149168e9",
              "paragraph_ref": "e",
              "sentence_ids": [
                "e1"
              ],
              "start": 19,
              "end": 35,
              "offset_unit": "paragraph_character",
              "text": "site-85471091-04"
            },
            {
              "id": "span-baac090dabc0bfb06fd039088bf74130",
              "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
              "paragraph_id": "para-88b0f14913d7c0f2e50681dfa5b91344",
              "paragraph_ref": "g",
              "sentence_ids": [
                "g1"
              ],
              "start": 0,
              "end": 35,
              "offset_unit": "paragraph_character",
              "text": "The register lists site-85471091-06"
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
          "prompt": "What site-85471091 detail appears at number 5?",
          "options": [
            {
              "id": "option-11c584a17e1f3ddb1a03d5f984ccf997",
              "text": "Detail 5 choice d"
            },
            {
              "id": "option-15a6fe572be25bde5c26fad49d471249",
              "text": "Detail 5 choice c"
            },
            {
              "id": "option-d131d6eb9e651c67f5bc72dde06dd813",
              "text": "Detail 5 choice b"
            },
            {
              "id": "option-f05af393373ef931a50acd12a961876b",
              "text": "Detail 5 choice a with different wording again"
            }
          ],
          "keyed_option": {
            "id": "option-f05af393373ef931a50acd12a961876b",
            "text": "Detail 5 choice a with different wording again"
          },
          "keyed_answer": "option-f05af393373ef931a50acd12a961876b",
          "approved_answer": "Detail 5 choice a",
          "evidence_identifiers": [
            "e1",
            "g1"
          ],
          "authored_evidence": [
            {
              "id": "span-4302bc5ff5ff9198aa03e40475dc2126",
              "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
              "paragraph_id": "para-5b4e41730ad6ec3bb6bb3aaa149168e9",
              "paragraph_ref": "e",
              "sentence_ids": [
                "e1"
              ],
              "start": 19,
              "end": 35,
              "offset_unit": "paragraph_character",
              "text": "site-85471091-04"
            },
            {
              "id": "span-baac090dabc0bfb06fd039088bf74130",
              "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
              "paragraph_id": "para-88b0f14913d7c0f2e50681dfa5b91344",
              "paragraph_ref": "g",
              "sentence_ids": [
                "g1"
              ],
              "start": 0,
              "end": 35,
              "offset_unit": "paragraph_character",
              "text": "The register lists site-85471091-06"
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
        "prompt": "What site-85471091 detail appears at number 5?",
        "options": [
          {
            "id": "option-11c584a17e1f3ddb1a03d5f984ccf997",
            "text": "Detail 5 choice d"
          },
          {
            "id": "option-15a6fe572be25bde5c26fad49d471249",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-d131d6eb9e651c67f5bc72dde06dd813",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-f05af393373ef931a50acd12a961876b",
            "text": "Detail 5 choice a with different wording again"
          }
        ],
        "keyed_option": {
          "id": "option-f05af393373ef931a50acd12a961876b",
          "text": "Detail 5 choice a with different wording again"
        },
        "keyed_answer": "option-f05af393373ef931a50acd12a961876b",
        "approved_answer": "Detail 5 choice a",
        "evidence_identifiers": [
          "e1",
          "g1"
        ],
        "authored_evidence": [
          {
            "id": "span-4302bc5ff5ff9198aa03e40475dc2126",
            "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
            "paragraph_id": "para-5b4e41730ad6ec3bb6bb3aaa149168e9",
            "paragraph_ref": "e",
            "sentence_ids": [
              "e1"
            ],
            "start": 19,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "site-85471091-04"
          },
          {
            "id": "span-baac090dabc0bfb06fd039088bf74130",
            "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
            "paragraph_id": "para-88b0f14913d7c0f2e50681dfa5b91344",
            "paragraph_ref": "g",
            "sentence_ids": [
              "g1"
            ],
            "start": 0,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "The register lists site-85471091-06"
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

### 2026-12-31 04:29:21 +0330 · rejection_adjudication · operation-started

[Event 84](events/000084-20261231-042921+0330-rejection_adjudication-operation-started.json)

```
{
  "module_id": "64f13cdd-9829-4f0e-bc3b-71dc967b74fe",
  "operation": "review",
  "request": {
    "segment": "rejection_adjudication",
    "adjudication_policy_version": 1,
    "passage_version": "3145a77abc72a7bd4c4886a730b0bdb9a3c67edc97ee570d07d4422143fd2ee1",
    "title": "site-85471091",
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
        "text": "The register lists site-85471091-00, site-85471091-01, site-85471091-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 80,
        "end": 170,
        "text": "4451365: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 171,
        "end": 270,
        "text": "9936023: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 271,
        "end": 367,
        "text": "9550273: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 368,
        "end": 493,
        "text": "7577418 2764490 5448576 6391028 3666278 129265 5784158 2395649 5318370 9272014 8470877 7288461 8700973 6372089 529943 6880362"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 36,
        "text": "The register lists site-85471091-03."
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
        "end": 210,
        "text": "7738983: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 211,
        "end": 310,
        "text": "2052894: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 311,
        "end": 404,
        "text": "3041326: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 405,
        "end": 428,
        "text": "5683094 6720787 3579327"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 36,
        "text": "The register lists site-85471091-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 37,
        "end": 127,
        "text": "4730223: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 128,
        "end": 226,
        "text": "6106771: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 227,
        "end": 312,
        "text": "8346593: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 313,
        "end": 406,
        "text": "7591097: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 407,
        "end": 438,
        "text": "6110118 6341616 5966355 4363475"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 36,
        "text": "The register lists site-85471091-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 37,
        "end": 130,
        "text": "1165059: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 131,
        "end": 230,
        "text": "8796256: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 231,
        "end": 327,
        "text": "5071595: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 328,
        "end": 462,
        "text": "2577359 2068019 6560820 1425379 1431202 402888 9059683 2199887 5667957 3686313 2916089 3233276 8453753 8692087 7060082 4734160 5581694"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 36,
        "text": "The register lists site-85471091-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 37,
        "end": 130,
        "text": "3962986: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 131,
        "end": 222,
        "text": "5826906: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 223,
        "end": 322,
        "text": "6691901: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 323,
        "end": 449,
        "text": "6731353 2790931 3112449 4698936 4613325 2741915 3221957 8333490 5726714 1670236 2687248 8448946 229791 1867780 2156937 8404101"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 36,
        "text": "The register lists site-85471091-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 37,
        "end": 136,
        "text": "5588421: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 137,
        "end": 230,
        "text": "1162313: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 231,
        "end": 320,
        "text": "305344: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 321,
        "end": 446,
        "text": "8627121 1847409 361632 6118601 4082985 2954567 6513364 5284992 380546 4055724 7621755 3337855 6753402 8785680 4196086 9538389"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 36,
        "text": "The register lists site-85471091-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 37,
        "end": 130,
        "text": "3190998: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 131,
        "end": 230,
        "text": "6102711: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 231,
        "end": 330,
        "text": "2073275: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 331,
        "end": 466,
        "text": "8880553 4888059 2729280 9572463 9915985 3838620 4927869 7176467 8184909 2980737 5294000 4838108 2058322 6149472 8777892 3965578 6910672"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 36,
        "text": "The register lists site-85471091-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 37,
        "end": 135,
        "text": "897017: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 136,
        "end": 233,
        "text": "961494: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 234,
        "end": 324,
        "text": "375545: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 325,
        "end": 458,
        "text": "1157385 6049693 2901666 9653103 5111235 8070659 5812088 7073849 7500805 2680748 6015196 9567595 5544338 2405445 8351022 6148227 35591"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 36,
        "text": "The register lists site-85471091-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 37,
        "end": 128,
        "text": "29291: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 129,
        "end": 220,
        "text": "4534669: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 221,
        "end": 320,
        "text": "7905871: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 321,
        "end": 420,
        "text": "6831755: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "start": 421,
        "end": 444,
        "text": "3843595 6408676 9619183"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "start": 0,
        "end": 36,
        "text": "The register lists site-85471091-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "start": 37,
        "end": 137,
        "text": "4556703: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "start": 138,
        "end": 236,
        "text": "6611605: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "start": 237,
        "end": 336,
        "text": "3214287: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "start": 337,
        "end": 437,
        "text": "5263423: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "j6",
        "paragraph": "j",
        "start": 438,
        "end": 461,
        "text": "3709476 4517064 2017198"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "start": 0,
        "end": 36,
        "text": "The register lists site-85471091-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "start": 37,
        "end": 135,
        "text": "1118376: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "start": 136,
        "end": 234,
        "text": "7063018: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "start": 235,
        "end": 329,
        "text": "5538215: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "start": 330,
        "end": 456,
        "text": "2709269 1380442 7583483 855934 9264758 5578009 4186526 6910241 6672672 1139629 6079681 6434425 8412368 2079245 1035315 3082088"
      }
    ],
    "rejections": [
      {
        "id": "cf7c83efd53a1f8dc15e529bdbc1565777585eb22b3dc2978b6f2119edd49a5b",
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
            "prompt": "What site-85471091 detail appears at number 5?",
            "options": [
              {
                "id": "option-11c584a17e1f3ddb1a03d5f984ccf997",
                "text": "Detail 5 choice d"
              },
              {
                "id": "option-15a6fe572be25bde5c26fad49d471249",
                "text": "Detail 5 choice c"
              },
              {
                "id": "option-d131d6eb9e651c67f5bc72dde06dd813",
                "text": "Detail 5 choice b"
              },
              {
                "id": "option-f05af393373ef931a50acd12a961876b",
                "text": "Detail 5 choice a with different wording again"
              }
            ],
            "keyed_option": {
              "id": "option-f05af393373ef931a50acd12a961876b",
              "text": "Detail 5 choice a with different wording again"
            },
            "keyed_answer": "option-f05af393373ef931a50acd12a961876b",
            "approved_answer": "Detail 5 choice a",
            "evidence_identifiers": [
              "e1",
              "g1"
            ],
            "authored_evidence": [
              {
                "id": "span-4302bc5ff5ff9198aa03e40475dc2126",
                "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
                "paragraph_id": "para-5b4e41730ad6ec3bb6bb3aaa149168e9",
                "paragraph_ref": "e",
                "sentence_ids": [
                  "e1"
                ],
                "start": 19,
                "end": 35,
                "offset_unit": "paragraph_character",
                "text": "site-85471091-04"
              },
              {
                "id": "span-baac090dabc0bfb06fd039088bf74130",
                "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
                "paragraph_id": "para-88b0f14913d7c0f2e50681dfa5b91344",
                "paragraph_ref": "g",
                "sentence_ids": [
                  "g1"
                ],
                "start": 0,
                "end": 35,
                "offset_unit": "paragraph_character",
                "text": "The register lists site-85471091-06"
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
            "prompt": "What site-85471091 detail appears at number 5?",
            "options": [
              {
                "id": "option-11c584a17e1f3ddb1a03d5f984ccf997",
                "text": "Detail 5 choice d"
              },
              {
                "id": "option-15a6fe572be25bde5c26fad49d471249",
                "text": "Detail 5 choice c"
              },
              {
                "id": "option-d131d6eb9e651c67f5bc72dde06dd813",
                "text": "Detail 5 choice b"
              },
              {
                "id": "option-f05af393373ef931a50acd12a961876b",
                "text": "Detail 5 choice a with different wording again"
              }
            ],
            "keyed_option": {
              "id": "option-f05af393373ef931a50acd12a961876b",
              "text": "Detail 5 choice a with different wording again"
            },
            "keyed_answer": "option-f05af393373ef931a50acd12a961876b",
            "approved_answer": "Detail 5 choice a",
            "evidence_identifiers": [
              "e1",
              "g1"
            ],
            "authored_evidence": [
              {
                "id": "span-4302bc5ff5ff9198aa03e40475dc2126",
                "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
                "paragraph_id": "para-5b4e41730ad6ec3bb6bb3aaa149168e9",
                "paragraph_ref": "e",
                "sentence_ids": [
                  "e1"
                ],
                "start": 19,
                "end": 35,
                "offset_unit": "paragraph_character",
                "text": "site-85471091-04"
              },
              {
                "id": "span-baac090dabc0bfb06fd039088bf74130",
                "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
                "paragraph_id": "para-88b0f14913d7c0f2e50681dfa5b91344",
                "paragraph_ref": "g",
                "sentence_ids": [
                  "g1"
                ],
                "start": 0,
                "end": 35,
                "offset_unit": "paragraph_character",
                "text": "The register lists site-85471091-06"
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
          "prompt": "What site-85471091 detail appears at number 5?",
          "options": [
            {
              "id": "option-11c584a17e1f3ddb1a03d5f984ccf997",
              "text": "Detail 5 choice d"
            },
            {
              "id": "option-15a6fe572be25bde5c26fad49d471249",
              "text": "Detail 5 choice c"
            },
            {
              "id": "option-d131d6eb9e651c67f5bc72dde06dd813",
              "text": "Detail 5 choice b"
            },
            {
              "id": "option-f05af393373ef931a50acd12a961876b",
              "text": "Detail 5 choice a with different wording again"
            }
          ],
          "keyed_option": {
            "id": "option-f05af393373ef931a50acd12a961876b",
            "text": "Detail 5 choice a with different wording again"
          },
          "keyed_answer": "option-f05af393373ef931a50acd12a961876b",
          "approved_answer": "Detail 5 choice a",
          "evidence_identifiers": [
            "e1",
            "g1"
          ],
          "authored_evidence": [
            {
              "id": "span-4302bc5ff5ff9198aa03e40475dc2126",
              "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
              "paragraph_id": "para-5b4e41730ad6ec3bb6bb3aaa149168e9",
              "paragraph_ref": "e",
              "sentence_ids": [
                "e1"
              ],
              "start": 19,
              "end": 35,
              "offset_unit": "paragraph_character",
              "text": "site-85471091-04"
            },
            {
              "id": "span-baac090dabc0bfb06fd039088bf74130",
              "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
              "paragraph_id": "para-88b0f14913d7c0f2e50681dfa5b91344",
              "paragraph_ref": "g",
              "sentence_ids": [
                "g1"
              ],
              "start": 0,
              "end": 35,
              "offset_unit": "paragraph_character",
              "text": "The register lists site-85471091-06"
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

### 2026-12-31 04:29:21 +0330 · rejection_adjudication · decoded-response

[Event 85](events/000085-20261231-042921+0330-rejection_adjudication-decoded-response.json)

```
{
  "verdicts": [
    {
      "id": "cf7c83efd53a1f8dc15e529bdbc1565777585eb22b3dc2978b6f2119edd49a5b",
      "verdict": "ambiguous",
      "evidence": [],
      "explanation": "No adjudication is recorded for this fixture rejection."
    }
  ]
}
```

### 2026-12-31 04:29:21 +0330 · rejection_adjudication · validated-response

[Event 86](events/000086-20261231-042921+0330-rejection_adjudication-validated-response.json)

```
{
  "verdicts": [
    {
      "id": "cf7c83efd53a1f8dc15e529bdbc1565777585eb22b3dc2978b6f2119edd49a5b",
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

### 2026-12-31 04:29:21 +0330 · rejection_adjudication · adjudication-verdict

[Event 88](events/000088-20261231-042921+0330-rejection_adjudication-adjudication-verdict.json)

```
{
  "request": {
    "id": "cf7c83efd53a1f8dc15e529bdbc1565777585eb22b3dc2978b6f2119edd49a5b",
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
        "prompt": "What site-85471091 detail appears at number 5?",
        "options": [
          {
            "id": "option-11c584a17e1f3ddb1a03d5f984ccf997",
            "text": "Detail 5 choice d"
          },
          {
            "id": "option-15a6fe572be25bde5c26fad49d471249",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-d131d6eb9e651c67f5bc72dde06dd813",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-f05af393373ef931a50acd12a961876b",
            "text": "Detail 5 choice a with different wording again"
          }
        ],
        "keyed_option": {
          "id": "option-f05af393373ef931a50acd12a961876b",
          "text": "Detail 5 choice a with different wording again"
        },
        "keyed_answer": "option-f05af393373ef931a50acd12a961876b",
        "approved_answer": "Detail 5 choice a",
        "evidence_identifiers": [
          "e1",
          "g1"
        ],
        "authored_evidence": [
          {
            "id": "span-4302bc5ff5ff9198aa03e40475dc2126",
            "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
            "paragraph_id": "para-5b4e41730ad6ec3bb6bb3aaa149168e9",
            "paragraph_ref": "e",
            "sentence_ids": [
              "e1"
            ],
            "start": 19,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "site-85471091-04"
          },
          {
            "id": "span-baac090dabc0bfb06fd039088bf74130",
            "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
            "paragraph_id": "para-88b0f14913d7c0f2e50681dfa5b91344",
            "paragraph_ref": "g",
            "sentence_ids": [
              "g1"
            ],
            "start": 0,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "The register lists site-85471091-06"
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
        "prompt": "What site-85471091 detail appears at number 5?",
        "options": [
          {
            "id": "option-11c584a17e1f3ddb1a03d5f984ccf997",
            "text": "Detail 5 choice d"
          },
          {
            "id": "option-15a6fe572be25bde5c26fad49d471249",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-d131d6eb9e651c67f5bc72dde06dd813",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-f05af393373ef931a50acd12a961876b",
            "text": "Detail 5 choice a with different wording again"
          }
        ],
        "keyed_option": {
          "id": "option-f05af393373ef931a50acd12a961876b",
          "text": "Detail 5 choice a with different wording again"
        },
        "keyed_answer": "option-f05af393373ef931a50acd12a961876b",
        "approved_answer": "Detail 5 choice a",
        "evidence_identifiers": [
          "e1",
          "g1"
        ],
        "authored_evidence": [
          {
            "id": "span-4302bc5ff5ff9198aa03e40475dc2126",
            "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
            "paragraph_id": "para-5b4e41730ad6ec3bb6bb3aaa149168e9",
            "paragraph_ref": "e",
            "sentence_ids": [
              "e1"
            ],
            "start": 19,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "site-85471091-04"
          },
          {
            "id": "span-baac090dabc0bfb06fd039088bf74130",
            "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
            "paragraph_id": "para-88b0f14913d7c0f2e50681dfa5b91344",
            "paragraph_ref": "g",
            "sentence_ids": [
              "g1"
            ],
            "start": 0,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "The register lists site-85471091-06"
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
      "prompt": "What site-85471091 detail appears at number 5?",
      "options": [
        {
          "id": "option-11c584a17e1f3ddb1a03d5f984ccf997",
          "text": "Detail 5 choice d"
        },
        {
          "id": "option-15a6fe572be25bde5c26fad49d471249",
          "text": "Detail 5 choice c"
        },
        {
          "id": "option-d131d6eb9e651c67f5bc72dde06dd813",
          "text": "Detail 5 choice b"
        },
        {
          "id": "option-f05af393373ef931a50acd12a961876b",
          "text": "Detail 5 choice a with different wording again"
        }
      ],
      "keyed_option": {
        "id": "option-f05af393373ef931a50acd12a961876b",
        "text": "Detail 5 choice a with different wording again"
      },
      "keyed_answer": "option-f05af393373ef931a50acd12a961876b",
      "approved_answer": "Detail 5 choice a",
      "evidence_identifiers": [
        "e1",
        "g1"
      ],
      "authored_evidence": [
        {
          "id": "span-4302bc5ff5ff9198aa03e40475dc2126",
          "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
          "paragraph_id": "para-5b4e41730ad6ec3bb6bb3aaa149168e9",
          "paragraph_ref": "e",
          "sentence_ids": [
            "e1"
          ],
          "start": 19,
          "end": 35,
          "offset_unit": "paragraph_character",
          "text": "site-85471091-04"
        },
        {
          "id": "span-baac090dabc0bfb06fd039088bf74130",
          "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
          "paragraph_id": "para-88b0f14913d7c0f2e50681dfa5b91344",
          "paragraph_ref": "g",
          "sentence_ids": [
            "g1"
          ],
          "start": 0,
          "end": 35,
          "offset_unit": "paragraph_character",
          "text": "The register lists site-85471091-06"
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
  "passage_version": "3145a77abc72a7bd4c4886a730b0bdb9a3c67edc97ee570d07d4422143fd2ee1",
  "classification": "semantically_adjudicable",
  "status": "ambiguous",
  "forced_approval": false,
  "final_outcome": "pending",
  "last_candidate_id": "64f13cdd-9829-4f0e-bc3b-71dc967b74fe",
  "provider": "injected",
  "model": "synthetic-v1",
  "response": {
    "id": "cf7c83efd53a1f8dc15e529bdbc1565777585eb22b3dc2978b6f2119edd49a5b",
    "verdict": "ambiguous",
    "explanation": "No adjudication is recorded for this fixture rejection.",
    "evidence": [],
    "judgment_relation": null,
    "judgment_scope_matches": false,
    "searched_full_passage": false
  }
}
```

## Rejection reasons

### 2026-12-31 04:29:20 +0330 · answer_semantics · validation-rejected

[Event 59](events/000059-20261231-042920+0330-answer_semantics-validation-rejected.json)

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
        "prompt": "What site-85471091 detail appears at number 5?",
        "options": [
          {
            "id": "option-11c584a17e1f3ddb1a03d5f984ccf997",
            "text": "Detail 5 choice d"
          },
          {
            "id": "option-15a6fe572be25bde5c26fad49d471249",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-d131d6eb9e651c67f5bc72dde06dd813",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-f05af393373ef931a50acd12a961876b",
            "text": "Detail 5 choice a with different wording"
          }
        ],
        "keyed_option": {
          "id": "option-f05af393373ef931a50acd12a961876b",
          "text": "Detail 5 choice a with different wording"
        },
        "keyed_answer": "option-f05af393373ef931a50acd12a961876b",
        "approved_answer": "Detail 5 choice a",
        "evidence_identifiers": [
          "e1",
          "g1"
        ],
        "authored_evidence": [
          {
            "id": "span-4302bc5ff5ff9198aa03e40475dc2126",
            "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
            "paragraph_id": "para-5b4e41730ad6ec3bb6bb3aaa149168e9",
            "paragraph_ref": "e",
            "sentence_ids": [
              "e1"
            ],
            "start": 19,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "site-85471091-04"
          },
          {
            "id": "span-baac090dabc0bfb06fd039088bf74130",
            "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
            "paragraph_id": "para-88b0f14913d7c0f2e50681dfa5b91344",
            "paragraph_ref": "g",
            "sentence_ids": [
              "g1"
            ],
            "start": 0,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "The register lists site-85471091-06"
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
        "prompt": "What site-85471091 detail appears at number 5?",
        "options": [
          {
            "id": "option-11c584a17e1f3ddb1a03d5f984ccf997",
            "text": "Detail 5 choice d"
          },
          {
            "id": "option-15a6fe572be25bde5c26fad49d471249",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-d131d6eb9e651c67f5bc72dde06dd813",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-f05af393373ef931a50acd12a961876b",
            "text": "Detail 5 choice a with different wording"
          }
        ],
        "keyed_option": {
          "id": "option-f05af393373ef931a50acd12a961876b",
          "text": "Detail 5 choice a with different wording"
        },
        "keyed_answer": "option-f05af393373ef931a50acd12a961876b",
        "approved_answer": "Detail 5 choice a",
        "evidence_identifiers": [
          "e1",
          "g1"
        ],
        "authored_evidence": [
          {
            "id": "span-4302bc5ff5ff9198aa03e40475dc2126",
            "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
            "paragraph_id": "para-5b4e41730ad6ec3bb6bb3aaa149168e9",
            "paragraph_ref": "e",
            "sentence_ids": [
              "e1"
            ],
            "start": 19,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "site-85471091-04"
          },
          {
            "id": "span-baac090dabc0bfb06fd039088bf74130",
            "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
            "paragraph_id": "para-88b0f14913d7c0f2e50681dfa5b91344",
            "paragraph_ref": "g",
            "sentence_ids": [
              "g1"
            ],
            "start": 0,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "The register lists site-85471091-06"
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
        "i1",
        "i2",
        "i3",
        "i4",
        "i5",
        "i6",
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
        "question_prompt": "What site-85471091 detail appears at number 5?",
        "paragraphs": [
          {
            "ref": "e",
            "text": "The register lists site-85471091-04. 3962986: After lunch, visitors could examine the notes next to the window near the staircase. 5826906: Older visitors wanted a bench beside the water so they could rest during the walk. 6691901: At first, the application arrived in a sealed envelope that someone left by the main door. 6731353 2790931 3112449 4698936 4613325 2741915 3221957 8333490 5726714 1670236 2687248 8448946 229791 1867780 2156937 8404101"
          },
          {
            "ref": "g",
            "text": "The register lists site-85471091-06. 3190998: After lunch, visitors could examine the notes next to the window near the staircase. 6102711: The manager cancelled the appointment and put the newspapers back on their original shelf. 2073275: At first, the application arrived in a sealed envelope that someone left by the main door. 8880553 4888059 2729280 9572463 9915985 3838620 4927869 7176467 8184909 2980737 5294000 4838108 2058322 6149472 8777892 3965578 6910672"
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

### 2026-12-31 04:29:21 +0330 · answer_semantics · validation-rejected

[Event 89](events/000089-20261231-042921+0330-answer_semantics-validation-rejected.json)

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
        "prompt": "What site-85471091 detail appears at number 5?",
        "options": [
          {
            "id": "option-11c584a17e1f3ddb1a03d5f984ccf997",
            "text": "Detail 5 choice d"
          },
          {
            "id": "option-15a6fe572be25bde5c26fad49d471249",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-d131d6eb9e651c67f5bc72dde06dd813",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-f05af393373ef931a50acd12a961876b",
            "text": "Detail 5 choice a with different wording again"
          }
        ],
        "keyed_option": {
          "id": "option-f05af393373ef931a50acd12a961876b",
          "text": "Detail 5 choice a with different wording again"
        },
        "keyed_answer": "option-f05af393373ef931a50acd12a961876b",
        "approved_answer": "Detail 5 choice a",
        "evidence_identifiers": [
          "e1",
          "g1"
        ],
        "authored_evidence": [
          {
            "id": "span-4302bc5ff5ff9198aa03e40475dc2126",
            "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
            "paragraph_id": "para-5b4e41730ad6ec3bb6bb3aaa149168e9",
            "paragraph_ref": "e",
            "sentence_ids": [
              "e1"
            ],
            "start": 19,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "site-85471091-04"
          },
          {
            "id": "span-baac090dabc0bfb06fd039088bf74130",
            "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
            "paragraph_id": "para-88b0f14913d7c0f2e50681dfa5b91344",
            "paragraph_ref": "g",
            "sentence_ids": [
              "g1"
            ],
            "start": 0,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "The register lists site-85471091-06"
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
        "prompt": "What site-85471091 detail appears at number 5?",
        "options": [
          {
            "id": "option-11c584a17e1f3ddb1a03d5f984ccf997",
            "text": "Detail 5 choice d"
          },
          {
            "id": "option-15a6fe572be25bde5c26fad49d471249",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-d131d6eb9e651c67f5bc72dde06dd813",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-f05af393373ef931a50acd12a961876b",
            "text": "Detail 5 choice a with different wording again"
          }
        ],
        "keyed_option": {
          "id": "option-f05af393373ef931a50acd12a961876b",
          "text": "Detail 5 choice a with different wording again"
        },
        "keyed_answer": "option-f05af393373ef931a50acd12a961876b",
        "approved_answer": "Detail 5 choice a",
        "evidence_identifiers": [
          "e1",
          "g1"
        ],
        "authored_evidence": [
          {
            "id": "span-4302bc5ff5ff9198aa03e40475dc2126",
            "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
            "paragraph_id": "para-5b4e41730ad6ec3bb6bb3aaa149168e9",
            "paragraph_ref": "e",
            "sentence_ids": [
              "e1"
            ],
            "start": 19,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "site-85471091-04"
          },
          {
            "id": "span-baac090dabc0bfb06fd039088bf74130",
            "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
            "paragraph_id": "para-88b0f14913d7c0f2e50681dfa5b91344",
            "paragraph_ref": "g",
            "sentence_ids": [
              "g1"
            ],
            "start": 0,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "The register lists site-85471091-06"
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
        "i1",
        "i2",
        "i3",
        "i4",
        "i5",
        "i6",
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
        "question_prompt": "What site-85471091 detail appears at number 5?",
        "paragraphs": [
          {
            "ref": "e",
            "text": "The register lists site-85471091-04. 3962986: After lunch, visitors could examine the notes next to the window near the staircase. 5826906: Older visitors wanted a bench beside the water so they could rest during the walk. 6691901: At first, the application arrived in a sealed envelope that someone left by the main door. 6731353 2790931 3112449 4698936 4613325 2741915 3221957 8333490 5726714 1670236 2687248 8448946 229791 1867780 2156937 8404101"
          },
          {
            "ref": "g",
            "text": "The register lists site-85471091-06. 3190998: After lunch, visitors could examine the notes next to the window near the staircase. 6102711: The manager cancelled the appointment and put the newspapers back on their original shelf. 2073275: At first, the application arrived in a sealed envelope that someone left by the main door. 8880553 4888059 2729280 9572463 9915985 3838620 4927869 7176467 8184909 2980737 5294000 4838108 2058322 6149472 8777892 3965578 6910672"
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

### 2026-12-31 04:29:20 +0330 · refine · before-refinement

[Event 63](events/000063-20261231-042920+0330-refine-before-refinement.json)

```
{
  "draft": {
    "passages": [
      {
        "slot": "passage-a",
        "title": "site-85471091",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-85471091-00, site-85471091-01, site-85471091-alternate. 4451365: People agreed to keep detailed records and come back before the end of the month. 9936023: The manager cancelled the appointment and put the newspapers back on their original shelf. 9550273: One director worried that changing the entrance would make the building harder to find. 7577418 2764490 5448576 6391028 3666278 129265 5784158 2395649 5318370 9272014 8470877 7288461 8700973 6372089 529943 6880362"
          },
          {
            "ref": "b",
            "text": "The register lists site-85471091-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 7738983: People agreed to keep detailed records and come back before the end of the month. 2052894: Before the holidays, the committee asked residents to write one observation on a postcard. 3041326: After lunch, visitors could examine the notes next to the window near the staircase. 5683094 6720787 3579327"
          },
          {
            "ref": "c",
            "text": "The register lists site-85471091-02. 4730223: People agreed to keep detailed records and come back before the end of the month. 6106771: The new assistant was patient with callers and always let them explain what had happened. 8346593: When the rain stopped, the younger volunteers carried every box back inside. 7591097: After lunch, visitors could examine the notes next to the window near the staircase. 6110118 6341616 5966355 4363475"
          },
          {
            "ref": "d",
            "text": "The register lists site-85471091-03. 1165059: After lunch, visitors could examine the notes next to the window near the staircase. 8796256: At first, the application arrived in a sealed envelope that someone left by the main door. 5071595: One director worried that changing the entrance would make the building harder to find. 2577359 2068019 6560820 1425379 1431202 402888 9059683 2199887 5667957 3686313 2916089 3233276 8453753 8692087 7060082 4734160 5581694"
          },
          {
            "ref": "e",
            "text": "The register lists site-85471091-04. 3962986: After lunch, visitors could examine the notes next to the window near the staircase. 5826906: Older visitors wanted a bench beside the water so they could rest during the walk. 6691901: At first, the application arrived in a sealed envelope that someone left by the main door. 6731353 2790931 3112449 4698936 4613325 2741915 3221957 8333490 5726714 1670236 2687248 8448946 229791 1867780 2156937 8404101"
          },
          {
            "ref": "f",
            "text": "The register lists site-85471091-05. 5588421: The night staff disagreed with the decision and asked the director to leave the gate open. 1162313: After lunch, visitors could examine the notes next to the window near the staircase. 305344: People agreed to keep detailed records and come back before the end of the month. 8627121 1847409 361632 6118601 4082985 2954567 6513364 5284992 380546 4055724 7621755 3337855 6753402 8785680 4196086 9538389"
          },
          {
            "ref": "g",
            "text": "The register lists site-85471091-06. 3190998: After lunch, visitors could examine the notes next to the window near the staircase. 6102711: The manager cancelled the appointment and put the newspapers back on their original shelf. 2073275: At first, the application arrived in a sealed envelope that someone left by the main door. 8880553 4888059 2729280 9572463 9915985 3838620 4927869 7176467 8184909 2980737 5294000 4838108 2058322 6149472 8777892 3965578 6910672"
          },
          {
            "ref": "h",
            "text": "The register lists site-85471091-07. 897017: The manager cancelled the appointment and put the newspapers back on their original shelf. 961494: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 375545: Older visitors wanted a bench beside the water so they could rest during the walk. 1157385 6049693 2901666 9653103 5111235 8070659 5812088 7073849 7500805 2680748 6015196 9567595 5544338 2405445 8351022 6148227 35591"
          },
          {
            "ref": "i",
            "text": "The register lists site-85471091-08. 29291: After lunch, visitors could examine the notes next to the window near the staircase. 4534669: Older visitors wanted a bench beside the water so they could rest during the walk. 7905871: The manager cancelled the appointment and put the newspapers back on their original shelf. 6831755: Before the holidays, the committee asked residents to write one observation on a postcard. 3843595 6408676 9619183"
          },
          {
            "ref": "j",
            "text": "The register lists site-85471091-09. 4556703: Several neighbours hoped to share the equipment, although the old timetable made that hard. 6611605: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 3214287: The manager cancelled the appointment and put the newspapers back on their original shelf. 5263423: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3709476 4517064 2017198"
          },
          {
            "ref": "k",
            "text": "The register lists site-85471091-10. 1118376: The new assistant was patient with callers and always let them explain what had happened. 7063018: The new assistant was patient with callers and always let them explain what had happened. 5538215: Once the shelves were empty, people brought the books down to the tram stop together. 2709269 1380442 7583483 855934 9264758 5578009 4186526 6910241 6672672 1139629 6079681 6434425 8412368 2079245 1035315 3082088"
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
        "prompt": "What site-85471091 detail appears at number 1?",
        "justification": "Fixture",
        "family": "SHORT_ANSWER",
        "answer": [
          "site-85471091-00"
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
              "text": "site-85471091-00",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-2",
        "prompt": "What site-85471091 detail appears at number 2?",
        "justification": "Fixture",
        "family": "SHORT_ANSWER",
        "answer": [
          "site-85471091-01"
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
              "text": "site-85471091-01",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-3",
        "prompt": "What site-85471091 detail appears at number 3?",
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
              "text": "site-85471091-02",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-4",
        "prompt": "What site-85471091 detail appears at number 4?",
        "justification": "Fixture",
        "family": "REFERENCE_IDENTIFICATION",
        "candidate_id": "s-f5823ff68ed40c1f5a35d5260932a9",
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
        "prompt": "What site-85471091 detail appears at number 5?",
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
              "text": "site-85471091-04",
              "sentence_id": null,
              "context": null
            },
            {
              "paragraph": "g",
              "text": "The register lists site-85471091-06",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-6",
        "prompt": "What site-85471091 detail appears at number 6?",
        "justification": "Fixture",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "group": "g-a",
        "answer": "b",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "f",
              "text": "site-85471091-05",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-7",
        "prompt": "What site-85471091 detail appears at number 7?",
        "justification": "Fixture",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "group": "g-a",
        "answer": "c",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "g",
              "text": "site-85471091-06",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-8",
        "prompt": "What site-85471091 detail appears at number 8?",
        "justification": "Fixture",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "group": "g-a",
        "answer": "d",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "h",
              "text": "site-85471091-07",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-9",
        "prompt": "What site-85471091 detail appears at number 9?",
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
              "text": "site-85471091-08",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-10",
        "prompt": "What site-85471091 detail appears at number 10?",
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
              "text": "site-85471091-09",
              "sentence_id": null,
              "context": null
            },
            {
              "paragraph": "a",
              "text": "The register lists site-85471091-00, site-85471091-01, site-85471091-alternate",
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
        "prompt": "What site-85471091 detail appears at number 5?",
        "options": [
          {
            "id": "option-11c584a17e1f3ddb1a03d5f984ccf997",
            "text": "Detail 5 choice d"
          },
          {
            "id": "option-15a6fe572be25bde5c26fad49d471249",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-d131d6eb9e651c67f5bc72dde06dd813",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-f05af393373ef931a50acd12a961876b",
            "text": "Detail 5 choice a with different wording"
          }
        ],
        "keyed_option": {
          "id": "option-f05af393373ef931a50acd12a961876b",
          "text": "Detail 5 choice a with different wording"
        },
        "keyed_answer": "option-f05af393373ef931a50acd12a961876b",
        "approved_answer": "Detail 5 choice a",
        "evidence_identifiers": [
          "e1",
          "g1"
        ],
        "authored_evidence": [
          {
            "id": "span-4302bc5ff5ff9198aa03e40475dc2126",
            "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
            "paragraph_id": "para-5b4e41730ad6ec3bb6bb3aaa149168e9",
            "paragraph_ref": "e",
            "sentence_ids": [
              "e1"
            ],
            "start": 19,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "site-85471091-04"
          },
          {
            "id": "span-baac090dabc0bfb06fd039088bf74130",
            "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
            "paragraph_id": "para-88b0f14913d7c0f2e50681dfa5b91344",
            "paragraph_ref": "g",
            "sentence_ids": [
              "g1"
            ],
            "start": 0,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "The register lists site-85471091-06"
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
        "prompt": "What site-85471091 detail appears at number 5?",
        "options": [
          {
            "id": "option-11c584a17e1f3ddb1a03d5f984ccf997",
            "text": "Detail 5 choice d"
          },
          {
            "id": "option-15a6fe572be25bde5c26fad49d471249",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-d131d6eb9e651c67f5bc72dde06dd813",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-f05af393373ef931a50acd12a961876b",
            "text": "Detail 5 choice a with different wording"
          }
        ],
        "keyed_option": {
          "id": "option-f05af393373ef931a50acd12a961876b",
          "text": "Detail 5 choice a with different wording"
        },
        "keyed_answer": "option-f05af393373ef931a50acd12a961876b",
        "approved_answer": "Detail 5 choice a",
        "evidence_identifiers": [
          "e1",
          "g1"
        ],
        "authored_evidence": [
          {
            "id": "span-4302bc5ff5ff9198aa03e40475dc2126",
            "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
            "paragraph_id": "para-5b4e41730ad6ec3bb6bb3aaa149168e9",
            "paragraph_ref": "e",
            "sentence_ids": [
              "e1"
            ],
            "start": 19,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "site-85471091-04"
          },
          {
            "id": "span-baac090dabc0bfb06fd039088bf74130",
            "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
            "paragraph_id": "para-88b0f14913d7c0f2e50681dfa5b91344",
            "paragraph_ref": "g",
            "sentence_ids": [
              "g1"
            ],
            "start": 0,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "The register lists site-85471091-06"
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
        "i1",
        "i2",
        "i3",
        "i4",
        "i5",
        "i6",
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
        "question_prompt": "What site-85471091 detail appears at number 5?",
        "paragraphs": [
          {
            "ref": "e",
            "text": "The register lists site-85471091-04. 3962986: After lunch, visitors could examine the notes next to the window near the staircase. 5826906: Older visitors wanted a bench beside the water so they could rest during the walk. 6691901: At first, the application arrived in a sealed envelope that someone left by the main door. 6731353 2790931 3112449 4698936 4613325 2741915 3221957 8333490 5726714 1670236 2687248 8448946 229791 1867780 2156937 8404101"
          },
          {
            "ref": "g",
            "text": "The register lists site-85471091-06. 3190998: After lunch, visitors could examine the notes next to the window near the staircase. 6102711: The manager cancelled the appointment and put the newspapers back on their original shelf. 2073275: At first, the application arrived in a sealed envelope that someone left by the main door. 8880553 4888059 2729280 9572463 9915985 3838620 4927869 7176467 8184909 2980737 5294000 4838108 2058322 6149472 8777892 3965578 6910672"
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
      "question_id": "unit-4d0b9522fcde50848c4837144294052d",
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
              "text": "site-85471091-04",
              "sentence_id": null,
              "context": null
            },
            {
              "paragraph": "g",
              "text": "The register lists site-85471091-06",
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
        "prompt": "What site-85471091 detail appears at number 5?",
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
              "text": "site-85471091-04",
              "sentence_id": null,
              "context": null
            },
            {
              "paragraph": "g",
              "text": "The register lists site-85471091-06",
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
  "frozen_passage_fingerprint": "d3fdf28480d6ed19dc9072f314a215018030256e7662e78404fe776f5b90479e"
}
```

### 2026-12-31 04:29:20 +0330 · refine · operation-started

[Event 64](events/000064-20261231-042920+0330-refine-operation-started.json)

```
{
  "module_id": "64f13cdd-9829-4f0e-bc3b-71dc967b74fe",
  "operation": "refine",
  "request": {
    "_candidate_id": "64f13cdd-9829-4f0e-bc3b-71dc967b74fe",
    "slots": [
      {
        "slot": "passage-a",
        "band": "B2",
        "genre": "feature_article",
        "topic": "public services",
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
          "prompt": "What site-85471091 detail appears at number 5?",
          "options": [
            {
              "id": "option-11c584a17e1f3ddb1a03d5f984ccf997",
              "text": "Detail 5 choice d"
            },
            {
              "id": "option-15a6fe572be25bde5c26fad49d471249",
              "text": "Detail 5 choice c"
            },
            {
              "id": "option-d131d6eb9e651c67f5bc72dde06dd813",
              "text": "Detail 5 choice b"
            },
            {
              "id": "option-f05af393373ef931a50acd12a961876b",
              "text": "Detail 5 choice a with different wording"
            }
          ],
          "keyed_option": {
            "id": "option-f05af393373ef931a50acd12a961876b",
            "text": "Detail 5 choice a with different wording"
          },
          "keyed_answer": "option-f05af393373ef931a50acd12a961876b",
          "approved_answer": "Detail 5 choice a",
          "evidence_identifiers": [
            "e1",
            "g1"
          ],
          "authored_evidence": [
            {
              "id": "span-4302bc5ff5ff9198aa03e40475dc2126",
              "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
              "paragraph_id": "para-5b4e41730ad6ec3bb6bb3aaa149168e9",
              "paragraph_ref": "e",
              "sentence_ids": [
                "e1"
              ],
              "start": 19,
              "end": 35,
              "offset_unit": "paragraph_character",
              "text": "site-85471091-04"
            },
            {
              "id": "span-baac090dabc0bfb06fd039088bf74130",
              "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
              "paragraph_id": "para-88b0f14913d7c0f2e50681dfa5b91344",
              "paragraph_ref": "g",
              "sentence_ids": [
                "g1"
              ],
              "start": 0,
              "end": 35,
              "offset_unit": "paragraph_character",
              "text": "The register lists site-85471091-06"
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
          "prompt": "What site-85471091 detail appears at number 5?",
          "options": [
            {
              "id": "option-11c584a17e1f3ddb1a03d5f984ccf997",
              "text": "Detail 5 choice d"
            },
            {
              "id": "option-15a6fe572be25bde5c26fad49d471249",
              "text": "Detail 5 choice c"
            },
            {
              "id": "option-d131d6eb9e651c67f5bc72dde06dd813",
              "text": "Detail 5 choice b"
            },
            {
              "id": "option-f05af393373ef931a50acd12a961876b",
              "text": "Detail 5 choice a with different wording"
            }
          ],
          "keyed_option": {
            "id": "option-f05af393373ef931a50acd12a961876b",
            "text": "Detail 5 choice a with different wording"
          },
          "keyed_answer": "option-f05af393373ef931a50acd12a961876b",
          "approved_answer": "Detail 5 choice a",
          "evidence_identifiers": [
            "e1",
            "g1"
          ],
          "authored_evidence": [
            {
              "id": "span-4302bc5ff5ff9198aa03e40475dc2126",
              "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
              "paragraph_id": "para-5b4e41730ad6ec3bb6bb3aaa149168e9",
              "paragraph_ref": "e",
              "sentence_ids": [
                "e1"
              ],
              "start": 19,
              "end": 35,
              "offset_unit": "paragraph_character",
              "text": "site-85471091-04"
            },
            {
              "id": "span-baac090dabc0bfb06fd039088bf74130",
              "passage_id": "passage-153952a6fd24e95cd03135f7a6973270",
              "paragraph_id": "para-88b0f14913d7c0f2e50681dfa5b91344",
              "paragraph_ref": "g",
              "sentence_ids": [
                "g1"
              ],
              "start": 0,
              "end": 35,
              "offset_unit": "paragraph_character",
              "text": "The register lists site-85471091-06"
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
          "i1",
          "i2",
          "i3",
          "i4",
          "i5",
          "i6",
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
          "question_prompt": "What site-85471091 detail appears at number 5?",
          "paragraphs": [
            {
              "ref": "e",
              "text": "The register lists site-85471091-04. 3962986: After lunch, visitors could examine the notes next to the window near the staircase. 5826906: Older visitors wanted a bench beside the water so they could rest during the walk. 6691901: At first, the application arrived in a sealed envelope that someone left by the main door. 6731353 2790931 3112449 4698936 4613325 2741915 3221957 8333490 5726714 1670236 2687248 8448946 229791 1867780 2156937 8404101"
            },
            {
              "ref": "g",
              "text": "The register lists site-85471091-06. 3190998: After lunch, visitors could examine the notes next to the window near the staircase. 6102711: The manager cancelled the appointment and put the newspapers back on their original shelf. 2073275: At first, the application arrived in a sealed envelope that someone left by the main door. 8880553 4888059 2729280 9572463 9915985 3838620 4927869 7176467 8184909 2980737 5294000 4838108 2058322 6149472 8777892 3965578 6910672"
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
        "question_id": "unit-4d0b9522fcde50848c4837144294052d",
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
                "text": "site-85471091-04",
                "sentence_id": null,
                "context": null
              },
              {
                "paragraph": "g",
                "text": "The register lists site-85471091-06",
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
          "prompt": "What site-85471091 detail appears at number 5?",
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
                "text": "site-85471091-04",
                "sentence_id": null,
                "context": null
              },
              {
                "paragraph": "g",
                "text": "The register lists site-85471091-06",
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
          "title": "site-85471091",
          "paragraphs": [
            {
              "ref": "a",
              "text": "The register lists site-85471091-00, site-85471091-01, site-85471091-alternate. 4451365: People agreed to keep detailed records and come back before the end of the month. 9936023: The manager cancelled the appointment and put the newspapers back on their original shelf. 9550273: One director worried that changing the entrance would make the building harder to find. 7577418 2764490 5448576 6391028 3666278 129265 5784158 2395649 5318370 9272014 8470877 7288461 8700973 6372089 529943 6880362"
            },
            {
              "ref": "b",
              "text": "The register lists site-85471091-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 7738983: People agreed to keep detailed records and come back before the end of the month. 2052894: Before the holidays, the committee asked residents to write one observation on a postcard. 3041326: After lunch, visitors could examine the notes next to the window near the staircase. 5683094 6720787 3579327"
            },
            {
              "ref": "c",
              "text": "The register lists site-85471091-02. 4730223: People agreed to keep detailed records and come back before the end of the month. 6106771: The new assistant was patient with callers and always let them explain what had happened. 8346593: When the rain stopped, the younger volunteers carried every box back inside. 7591097: After lunch, visitors could examine the notes next to the window near the staircase. 6110118 6341616 5966355 4363475"
            },
            {
              "ref": "d",
              "text": "The register lists site-85471091-03. 1165059: After lunch, visitors could examine the notes next to the window near the staircase. 8796256: At first, the application arrived in a sealed envelope that someone left by the main door. 5071595: One director worried that changing the entrance would make the building harder to find. 2577359 2068019 6560820 1425379 1431202 402888 9059683 2199887 5667957 3686313 2916089 3233276 8453753 8692087 7060082 4734160 5581694"
            },
            {
              "ref": "e",
              "text": "The register lists site-85471091-04. 3962986: After lunch, visitors could examine the notes next to the window near the staircase. 5826906: Older visitors wanted a bench beside the water so they could rest during the walk. 6691901: At first, the application arrived in a sealed envelope that someone left by the main door. 6731353 2790931 3112449 4698936 4613325 2741915 3221957 8333490 5726714 1670236 2687248 8448946 229791 1867780 2156937 8404101"
            },
            {
              "ref": "f",
              "text": "The register lists site-85471091-05. 5588421: The night staff disagreed with the decision and asked the director to leave the gate open. 1162313: After lunch, visitors could examine the notes next to the window near the staircase. 305344: People agreed to keep detailed records and come back before the end of the month. 8627121 1847409 361632 6118601 4082985 2954567 6513364 5284992 380546 4055724 7621755 3337855 6753402 8785680 4196086 9538389"
            },
            {
              "ref": "g",
              "text": "The register lists site-85471091-06. 3190998: After lunch, visitors could examine the notes next to the window near the staircase. 6102711: The manager cancelled the appointment and put the newspapers back on their original shelf. 2073275: At first, the application arrived in a sealed envelope that someone left by the main door. 8880553 4888059 2729280 9572463 9915985 3838620 4927869 7176467 8184909 2980737 5294000 4838108 2058322 6149472 8777892 3965578 6910672"
            },
            {
              "ref": "h",
              "text": "The register lists site-85471091-07. 897017: The manager cancelled the appointment and put the newspapers back on their original shelf. 961494: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 375545: Older visitors wanted a bench beside the water so they could rest during the walk. 1157385 6049693 2901666 9653103 5111235 8070659 5812088 7073849 7500805 2680748 6015196 9567595 5544338 2405445 8351022 6148227 35591"
            },
            {
              "ref": "i",
              "text": "The register lists site-85471091-08. 29291: After lunch, visitors could examine the notes next to the window near the staircase. 4534669: Older visitors wanted a bench beside the water so they could rest during the walk. 7905871: The manager cancelled the appointment and put the newspapers back on their original shelf. 6831755: Before the holidays, the committee asked residents to write one observation on a postcard. 3843595 6408676 9619183"
            },
            {
              "ref": "j",
              "text": "The register lists site-85471091-09. 4556703: Several neighbours hoped to share the equipment, although the old timetable made that hard. 6611605: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 3214287: The manager cancelled the appointment and put the newspapers back on their original shelf. 5263423: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3709476 4517064 2017198"
            },
            {
              "ref": "k",
              "text": "The register lists site-85471091-10. 1118376: The new assistant was patient with callers and always let them explain what had happened. 7063018: The new assistant was patient with callers and always let them explain what had happened. 5538215: Once the shelves were empty, people brought the books down to the tram stop together. 2709269 1380442 7583483 855934 9264758 5578009 4186526 6910241 6672672 1139629 6079681 6434425 8412368 2079245 1035315 3082088"
            }
          ],
          "groups": []
        }
      ],
      "questions": [
        {
          "slot": "q-a-5",
          "prompt": "What site-85471091 detail appears at number 5?",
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
                "text": "site-85471091-04",
                "sentence_id": null,
                "context": null
              },
              {
                "paragraph": "g",
                "text": "The register lists site-85471091-06",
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
        "text": "[a1] The register lists site-85471091-00, site-85471091-01, site-85471091-alternate. [a2] 4451365: People agreed to keep detailed records and come back before the end of the month. [a3] 9936023: The manager cancelled the appointment and put the newspapers back on their original shelf. [a4] 9550273: One director worried that changing the entrance would make the building harder to find. [a5] 7577418 2764490 5448576 6391028 3666278 129265 5784158 2395649 5318370 9272014 8470877 7288461 8700973 6372089 529943 6880362"
      },
      {
        "ref": "b",
        "text": "[b1] The register lists site-85471091-03. [b2] It is open. [b3] The cabinet and the ledger are locked, and the noticeboard is covered. [b4] 7738983: People agreed to keep detailed records and come back before the end of the month. [b5] 2052894: Before the holidays, the committee asked residents to write one observation on a postcard. [b6] 3041326: After lunch, visitors could examine the notes next to the window near the staircase. [b7] 5683094 6720787 3579327"
      },
      {
        "ref": "c",
        "text": "[c1] The register lists site-85471091-02. [c2] 4730223: People agreed to keep detailed records and come back before the end of the month. [c3] 6106771: The new assistant was patient with callers and always let them explain what had happened. [c4] 8346593: When the rain stopped, the younger volunteers carried every box back inside. [c5] 7591097: After lunch, visitors could examine the notes next to the window near the staircase. [c6] 6110118 6341616 5966355 4363475"
      },
      {
        "ref": "d",
        "text": "[d1] The register lists site-85471091-03. [d2] 1165059: After lunch, visitors could examine the notes next to the window near the staircase. [d3] 8796256: At first, the application arrived in a sealed envelope that someone left by the main door. [d4] 5071595: One director worried that changing the entrance would make the building harder to find. [d5] 2577359 2068019 6560820 1425379 1431202 402888 9059683 2199887 5667957 3686313 2916089 3233276 8453753 8692087 7060082 4734160 5581694"
      },
      {
        "ref": "e",
        "text": "[e1] The register lists site-85471091-04. [e2] 3962986: After lunch, visitors could examine the notes next to the window near the staircase. [e3] 5826906: Older visitors wanted a bench beside the water so they could rest during the walk. [e4] 6691901: At first, the application arrived in a sealed envelope that someone left by the main door. [e5] 6731353 2790931 3112449 4698936 4613325 2741915 3221957 8333490 5726714 1670236 2687248 8448946 229791 1867780 2156937 8404101"
      },
      {
        "ref": "f",
        "text": "[f1] The register lists site-85471091-05. [f2] 5588421: The night staff disagreed with the decision and asked the director to leave the gate open. [f3] 1162313: After lunch, visitors could examine the notes next to the window near the staircase. [f4] 305344: People agreed to keep detailed records and come back before the end of the month. [f5] 8627121 1847409 361632 6118601 4082985 2954567 6513364 5284992 380546 4055724 7621755 3337855 6753402 8785680 4196086 9538389"
      },
      {
        "ref": "g",
        "text": "[g1] The register lists site-85471091-06. [g2] 3190998: After lunch, visitors could examine the notes next to the window near the staircase. [g3] 6102711: The manager cancelled the appointment and put the newspapers back on their original shelf. [g4] 2073275: At first, the application arrived in a sealed envelope that someone left by the main door. [g5] 8880553 4888059 2729280 9572463 9915985 3838620 4927869 7176467 8184909 2980737 5294000 4838108 2058322 6149472 8777892 3965578 6910672"
      },
      {
        "ref": "h",
        "text": "[h1] The register lists site-85471091-07. [h2] 897017: The manager cancelled the appointment and put the newspapers back on their original shelf. [h3] 961494: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. [h4] 375545: Older visitors wanted a bench beside the water so they could rest during the walk. [h5] 1157385 6049693 2901666 9653103 5111235 8070659 5812088 7073849 7500805 2680748 6015196 9567595 5544338 2405445 8351022 6148227 35591"
      },
      {
        "ref": "i",
        "text": "[i1] The register lists site-85471091-08. [i2] 29291: After lunch, visitors could examine the notes next to the window near the staircase. [i3] 4534669: Older visitors wanted a bench beside the water so they could rest during the walk. [i4] 7905871: The manager cancelled the appointment and put the newspapers back on their original shelf. [i5] 6831755: Before the holidays, the committee asked residents to write one observation on a postcard. [i6] 3843595 6408676 9619183"
      },
      {
        "ref": "j",
        "text": "[j1] The register lists site-85471091-09. [j2] 4556703: Several neighbours hoped to share the equipment, although the old timetable made that hard. [j3] 6611605: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. [j4] 3214287: The manager cancelled the appointment and put the newspapers back on their original shelf. [j5] 5263423: Several neighbours hoped to share the equipment, although the old timetable made that hard. [j6] 3709476 4517064 2017198"
      },
      {
        "ref": "k",
        "text": "[k1] The register lists site-85471091-10. [k2] 1118376: The new assistant was patient with callers and always let them explain what had happened. [k3] 7063018: The new assistant was patient with callers and always let them explain what had happened. [k4] 5538215: Once the shelves were empty, people brought the books down to the tram stop together. [k5] 2709269 1380442 7583483 855934 9264758 5578009 4186526 6910241 6672672 1139629 6079681 6434425 8412368 2079245 1035315 3082088"
      }
    ],
    "passage_version": "3145a77abc72a7bd4c4886a730b0bdb9a3c67edc97ee570d07d4422143fd2ee1",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 79,
        "text": "The register lists site-85471091-00, site-85471091-01, site-85471091-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 80,
        "end": 170,
        "text": "4451365: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 171,
        "end": 270,
        "text": "9936023: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 271,
        "end": 367,
        "text": "9550273: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 368,
        "end": 493,
        "text": "7577418 2764490 5448576 6391028 3666278 129265 5784158 2395649 5318370 9272014 8470877 7288461 8700973 6372089 529943 6880362"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 36,
        "text": "The register lists site-85471091-03."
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
        "end": 210,
        "text": "7738983: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 211,
        "end": 310,
        "text": "2052894: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 311,
        "end": 404,
        "text": "3041326: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 405,
        "end": 428,
        "text": "5683094 6720787 3579327"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 36,
        "text": "The register lists site-85471091-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 37,
        "end": 127,
        "text": "4730223: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 128,
        "end": 226,
        "text": "6106771: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 227,
        "end": 312,
        "text": "8346593: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 313,
        "end": 406,
        "text": "7591097: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 407,
        "end": 438,
        "text": "6110118 6341616 5966355 4363475"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 36,
        "text": "The register lists site-85471091-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 37,
        "end": 130,
        "text": "1165059: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 131,
        "end": 230,
        "text": "8796256: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 231,
        "end": 327,
        "text": "5071595: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 328,
        "end": 462,
        "text": "2577359 2068019 6560820 1425379 1431202 402888 9059683 2199887 5667957 3686313 2916089 3233276 8453753 8692087 7060082 4734160 5581694"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 36,
        "text": "The register lists site-85471091-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 37,
        "end": 130,
        "text": "3962986: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 131,
        "end": 222,
        "text": "5826906: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 223,
        "end": 322,
        "text": "6691901: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 323,
        "end": 449,
        "text": "6731353 2790931 3112449 4698936 4613325 2741915 3221957 8333490 5726714 1670236 2687248 8448946 229791 1867780 2156937 8404101"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 36,
        "text": "The register lists site-85471091-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 37,
        "end": 136,
        "text": "5588421: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 137,
        "end": 230,
        "text": "1162313: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 231,
        "end": 320,
        "text": "305344: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 321,
        "end": 446,
        "text": "8627121 1847409 361632 6118601 4082985 2954567 6513364 5284992 380546 4055724 7621755 3337855 6753402 8785680 4196086 9538389"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 36,
        "text": "The register lists site-85471091-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 37,
        "end": 130,
        "text": "3190998: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 131,
        "end": 230,
        "text": "6102711: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 231,
        "end": 330,
        "text": "2073275: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 331,
        "end": 466,
        "text": "8880553 4888059 2729280 9572463 9915985 3838620 4927869 7176467 8184909 2980737 5294000 4838108 2058322 6149472 8777892 3965578 6910672"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 36,
        "text": "The register lists site-85471091-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 37,
        "end": 135,
        "text": "897017: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 136,
        "end": 233,
        "text": "961494: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 234,
        "end": 324,
        "text": "375545: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 325,
        "end": 458,
        "text": "1157385 6049693 2901666 9653103 5111235 8070659 5812088 7073849 7500805 2680748 6015196 9567595 5544338 2405445 8351022 6148227 35591"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 36,
        "text": "The register lists site-85471091-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 37,
        "end": 128,
        "text": "29291: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 129,
        "end": 220,
        "text": "4534669: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 221,
        "end": 320,
        "text": "7905871: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 321,
        "end": 420,
        "text": "6831755: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "start": 421,
        "end": 444,
        "text": "3843595 6408676 9619183"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "start": 0,
        "end": 36,
        "text": "The register lists site-85471091-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "start": 37,
        "end": 137,
        "text": "4556703: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "start": 138,
        "end": 236,
        "text": "6611605: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "start": 237,
        "end": 336,
        "text": "3214287: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "start": 337,
        "end": 437,
        "text": "5263423: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "j6",
        "paragraph": "j",
        "start": 438,
        "end": 461,
        "text": "3709476 4517064 2017198"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "start": 0,
        "end": 36,
        "text": "The register lists site-85471091-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "start": 37,
        "end": 135,
        "text": "1118376: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "start": 136,
        "end": 234,
        "text": "7063018: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "start": 235,
        "end": 329,
        "text": "5538215: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "start": 330,
        "end": 456,
        "text": "2709269 1380442 7583483 855934 9264758 5578009 4186526 6910241 6672672 1139629 6079681 6434425 8412368 2079245 1035315 3082088"
      }
    ]
  }
}
```

### 2026-12-31 04:29:20 +0330 · refine · decoded-response

[Event 65](events/000065-20261231-042920+0330-refine-decoded-response.json)

```
{
  "questions": {
    "q-a-5": {
      "slot": "q-a-5",
      "prompt": "What site-85471091 detail appears at number 5?",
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
            "text": "site-85471091-04",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "g",
            "text": "The register lists site-85471091-06",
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

### 2026-12-31 04:29:20 +0330 · refine · validated-response

[Event 66](events/000066-20261231-042920+0330-refine-validated-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "site-85471091",
      "paragraphs": [
        {
          "ref": "a",
          "text": "The register lists site-85471091-00, site-85471091-01, site-85471091-alternate. 4451365: People agreed to keep detailed records and come back before the end of the month. 9936023: The manager cancelled the appointment and put the newspapers back on their original shelf. 9550273: One director worried that changing the entrance would make the building harder to find. 7577418 2764490 5448576 6391028 3666278 129265 5784158 2395649 5318370 9272014 8470877 7288461 8700973 6372089 529943 6880362"
        },
        {
          "ref": "b",
          "text": "The register lists site-85471091-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 7738983: People agreed to keep detailed records and come back before the end of the month. 2052894: Before the holidays, the committee asked residents to write one observation on a postcard. 3041326: After lunch, visitors could examine the notes next to the window near the staircase. 5683094 6720787 3579327"
        },
        {
          "ref": "c",
          "text": "The register lists site-85471091-02. 4730223: People agreed to keep detailed records and come back before the end of the month. 6106771: The new assistant was patient with callers and always let them explain what had happened. 8346593: When the rain stopped, the younger volunteers carried every box back inside. 7591097: After lunch, visitors could examine the notes next to the window near the staircase. 6110118 6341616 5966355 4363475"
        },
        {
          "ref": "d",
          "text": "The register lists site-85471091-03. 1165059: After lunch, visitors could examine the notes next to the window near the staircase. 8796256: At first, the application arrived in a sealed envelope that someone left by the main door. 5071595: One director worried that changing the entrance would make the building harder to find. 2577359 2068019 6560820 1425379 1431202 402888 9059683 2199887 5667957 3686313 2916089 3233276 8453753 8692087 7060082 4734160 5581694"
        },
        {
          "ref": "e",
          "text": "The register lists site-85471091-04. 3962986: After lunch, visitors could examine the notes next to the window near the staircase. 5826906: Older visitors wanted a bench beside the water so they could rest during the walk. 6691901: At first, the application arrived in a sealed envelope that someone left by the main door. 6731353 2790931 3112449 4698936 4613325 2741915 3221957 8333490 5726714 1670236 2687248 8448946 229791 1867780 2156937 8404101"
        },
        {
          "ref": "f",
          "text": "The register lists site-85471091-05. 5588421: The night staff disagreed with the decision and asked the director to leave the gate open. 1162313: After lunch, visitors could examine the notes next to the window near the staircase. 305344: People agreed to keep detailed records and come back before the end of the month. 8627121 1847409 361632 6118601 4082985 2954567 6513364 5284992 380546 4055724 7621755 3337855 6753402 8785680 4196086 9538389"
        },
        {
          "ref": "g",
          "text": "The register lists site-85471091-06. 3190998: After lunch, visitors could examine the notes next to the window near the staircase. 6102711: The manager cancelled the appointment and put the newspapers back on their original shelf. 2073275: At first, the application arrived in a sealed envelope that someone left by the main door. 8880553 4888059 2729280 9572463 9915985 3838620 4927869 7176467 8184909 2980737 5294000 4838108 2058322 6149472 8777892 3965578 6910672"
        },
        {
          "ref": "h",
          "text": "The register lists site-85471091-07. 897017: The manager cancelled the appointment and put the newspapers back on their original shelf. 961494: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 375545: Older visitors wanted a bench beside the water so they could rest during the walk. 1157385 6049693 2901666 9653103 5111235 8070659 5812088 7073849 7500805 2680748 6015196 9567595 5544338 2405445 8351022 6148227 35591"
        },
        {
          "ref": "i",
          "text": "The register lists site-85471091-08. 29291: After lunch, visitors could examine the notes next to the window near the staircase. 4534669: Older visitors wanted a bench beside the water so they could rest during the walk. 7905871: The manager cancelled the appointment and put the newspapers back on their original shelf. 6831755: Before the holidays, the committee asked residents to write one observation on a postcard. 3843595 6408676 9619183"
        },
        {
          "ref": "j",
          "text": "The register lists site-85471091-09. 4556703: Several neighbours hoped to share the equipment, although the old timetable made that hard. 6611605: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 3214287: The manager cancelled the appointment and put the newspapers back on their original shelf. 5263423: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3709476 4517064 2017198"
        },
        {
          "ref": "k",
          "text": "The register lists site-85471091-10. 1118376: The new assistant was patient with callers and always let them explain what had happened. 7063018: The new assistant was patient with callers and always let them explain what had happened. 5538215: Once the shelves were empty, people brought the books down to the tram stop together. 2709269 1380442 7583483 855934 9264758 5578009 4186526 6910241 6672672 1139629 6079681 6434425 8412368 2079245 1035315 3082088"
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
      "prompt": "What site-85471091 detail appears at number 1?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-85471091-00"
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
            "text": "site-85471091-00",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-2",
      "prompt": "What site-85471091 detail appears at number 2?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-85471091-01"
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
            "text": "site-85471091-01",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-3",
      "prompt": "What site-85471091 detail appears at number 3?",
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
            "text": "site-85471091-02",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-4",
      "prompt": "What site-85471091 detail appears at number 4?",
      "justification": "Fixture",
      "family": "REFERENCE_IDENTIFICATION",
      "candidate_id": "s-f5823ff68ed40c1f5a35d5260932a9",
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
      "prompt": "What site-85471091 detail appears at number 5?",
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
            "text": "site-85471091-04",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "g",
            "text": "The register lists site-85471091-06",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-6",
      "prompt": "What site-85471091 detail appears at number 6?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "site-85471091-05",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-7",
      "prompt": "What site-85471091 detail appears at number 7?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-85471091-06",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-8",
      "prompt": "What site-85471091 detail appears at number 8?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-85471091-07",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-9",
      "prompt": "What site-85471091 detail appears at number 9?",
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
            "text": "site-85471091-08",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-10",
      "prompt": "What site-85471091 detail appears at number 10?",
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
            "text": "site-85471091-09",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "a",
            "text": "The register lists site-85471091-00, site-85471091-01, site-85471091-alternate",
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

### 2026-12-31 04:29:20 +0330 · refine · refinement-validated

[Event 70](events/000070-20261231-042920+0330-refine-refinement-validated.json)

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
        "prompt": "What site-85471091 detail appears at number 5?",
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
              "text": "site-85471091-04",
              "sentence_id": null,
              "context": null
            },
            {
              "paragraph": "g",
              "text": "The register lists site-85471091-06",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      "after": {
        "slot": "q-a-5",
        "prompt": "What site-85471091 detail appears at number 5?",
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
              "text": "site-85471091-04",
              "sentence_id": null,
              "context": null
            },
            {
              "paragraph": "g",
              "text": "The register lists site-85471091-06",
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
  "frozen_passage_fingerprint": "55ae0f5d6adb65243188c4b525563022420f648bb95ea56e56fb1a4baaf7bc49",
  "requires_fresh_review": true
}
```

## Final result

```
{
  "status": "rejected",
  "blueprint_version": "2.6.0",
  "blueprint_hash": "7355364d3fe282d93ba874f03faed3a4609faf53d79d7d90201bf5fbf2890aa7",
  "completed": "2026-12-31 04:29:21 +0330",
  "last_completed_stage": "rejection_adjudication",
  "final_rejection_reason": "opportunity_answer_changed",
  "retry_number": 0,
  "recovery_count": 0,
  "inference_operations_started": 10,
  "generation_started_at": "2026-12-31T00:59:18.190556Z",
  "generation_completed_at": "2026-12-31T00:59:21.620072Z",
  "generation_duration_ms": 3418,
  "generation_duration_seconds": 3.418,
  "reason": "opportunity_answer_changed",
  "chain_operations": 10,
  "elapsed_ms": 3594,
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
    "answer_semantics_draft": "passed",
    "rejection_adjudication_draft": "passed",
    "answer_semantics": "failed"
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
    "f97ea059b4b170fdbec6cebe916b07a864ad7dbe2db7f7ebb66deb27329ff449": "rejected",
    "cf7c83efd53a1f8dc15e529bdbc1565777585eb22b3dc2978b6f2119edd49a5b": "rejected"
  },
  "reported_cost": "Not available"
}
```
