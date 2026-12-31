# Reading attempt

## Attempt overview

Created 2026-12-31 04:29:13 +0330 (Asia/Tehran). Noted status: rejected.

```
{
  "logging_schema_version": 1,
  "attempt_id": "45b16343-b6a9-494f-ab4a-6e1e80fa6bc7",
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
  "session_id": "263eefea-ed2f-4863-be01-790f01597e8c",
  "provider_and_model": {
    "provider": "injected"
  }
}
```

[Timeline](timeline.md) · [Attempt metadata](attempt.json)

## Generation configuration

### 2026-12-31 04:29:13 +0330 · configuration · assessment-contract

[Event 2](events/000002-20261231-042913+0330-configuration-assessment-contract.json)

```
{
  "module_id": "d24c2750-2f10-44a8-93d4-f4cd7cfdf29c",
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
    "deadline_at": "2026-12-31T01:14:13.896782+00:00"
  }
}
```

### 2026-12-31 04:29:16 +0330 · configuration · assessment-contract

[Event 62](events/000062-20261231-042916+0330-configuration-assessment-contract.json)

```
{
  "module_id": "83ecfddd-43ac-42b4-96c2-dd1daba45b41",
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
    "deadline_at": "2026-12-31T01:14:13.896782+00:00"
  }
}
```

## Passage generation

### 2026-12-31 04:29:13 +0330 · passage · operation-started

[Event 5](events/000005-20261231-042913+0330-passage-operation-started.json)

```
{
  "module_id": "d24c2750-2f10-44a8-93d4-f4cd7cfdf29c",
  "operation": "generate",
  "request": {
    "_candidate_id": "d24c2750-2f10-44a8-93d4-f4cd7cfdf29c",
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

### 2026-12-31 04:29:14 +0330 · passage · decoded-response

[Event 6](events/000006-20261231-042914+0330-passage-decoded-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "site-43621652",
      "paragraphs": [
        {
          "ref": "a",
          "text": "The register lists site-43621652-00, site-43621652-01, site-43621652-alternate. 4803913: During the second visit, each child received a card with a picture of the garden. 8085403: During the second visit, each child received a card with a picture of the garden. 7599001: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3889440 2305182 2277365 5795350 6308866 6896123 7374461 1104857 7569122 1823521 4053573 9206593 905771 6476707 6445012"
        },
        {
          "ref": "b",
          "text": "The register lists site-43621652-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 368647: One director worried that changing the entrance would make the building harder to find. 3513442: During the second visit, each child received a card with a picture of the garden. 3392234: The new assistant was patient with callers and always let them explain what had happened. 4319940 972179"
        },
        {
          "ref": "c",
          "text": "The register lists site-43621652-02. 9882115: Once the shelves were empty, people brought the books down to the tram stop together. 4701623: The manager cancelled the appointment and put the newspapers back on their original shelf. 1523198: Once the shelves were empty, people brought the books down to the tram stop together. 8229945 7384713 3553319 3893514 2004999 6422451 5398330 8494838 9335364 5432079 5081946 8924865 4102280 7445168 8788763 7472564 8987991"
        },
        {
          "ref": "d",
          "text": "The register lists site-43621652-03. 6208099: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 5886867: The manager cancelled the appointment and put the newspapers back on their original shelf. 9294331: At first, the application arrived in a sealed envelope that someone left by the main door. 4877082 4647487 88584 6323236 8911519 6801013 6450030 681257 9589447 9239736 1133042 3538994 9056768 7101413 5053808 2904622"
        },
        {
          "ref": "e",
          "text": "The register lists site-43621652-04. 262589: The group met without a formal chair, since nobody had offered to lead the discussion. 6897798: The manager cancelled the appointment and put the newspapers back on their original shelf. 4778842: Once the shelves were empty, people brought the books down to the tram stop together. 8529822 5718955 5348263 9754866 5402016 527039 8465189 7083525 8117523 7377438 1542661 1132916 2725131 3435374 7416207 3353075 6545166"
        },
        {
          "ref": "f",
          "text": "The register lists site-43621652-05. 5492283: One director worried that changing the entrance would make the building harder to find. 947071: Before the holidays, the committee asked residents to write one observation on a postcard. 6600223: Once the shelves were empty, people brought the books down to the tram stop together. 5414126: The new assistant was patient with callers and always let them explain what had happened. 9948846 7822222"
        },
        {
          "ref": "g",
          "text": "The register lists site-43621652-06. 2896046: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 1404678: People agreed to keep detailed records and come back before the end of the month. 7244063: After lunch, visitors could examine the notes next to the window near the staircase. 3605082 6641775 6184442 6313039 8033945 9814802 8054229 2806309 7500876 2822660 3653492 2816735 7008331 2731598 4905375 2201527 25325"
        },
        {
          "ref": "h",
          "text": "The register lists site-43621652-07. 679651: People agreed to keep detailed records and come back before the end of the month. 4191577: One director worried that changing the entrance would make the building harder to find. 4467054: After lunch, visitors could examine the notes next to the window near the staircase. 8098000: Before the holidays, the committee asked residents to write one observation on a postcard. 1121057 8781055 1893387"
        },
        {
          "ref": "i",
          "text": "The register lists site-43621652-08. 7375539: At first, the application arrived in a sealed envelope that someone left by the main door. 1683488: A month earlier, these changes would have seemed impossible to everyone in the room. 3442769: When the rain stopped, the younger volunteers carried every box back inside. 8648412: At first, the application arrived in a sealed envelope that someone left by the main door. 2272999 7308863"
        },
        {
          "ref": "j",
          "text": "The register lists site-43621652-09. 1807213: The night staff disagreed with the decision and asked the director to leave the gate open. 5886001: Before the holidays, the committee asked residents to write one observation on a postcard. 158862: At first, the application arrived in a sealed envelope that someone left by the main door. 3087100 835436 4237938 3267337 6874708 4647913 3619177 3391338 7505863 7517484 8413286 5453656 8497357 6132620 8879142"
        },
        {
          "ref": "k",
          "text": "The register lists site-43621652-10. 4520379: The group met without a formal chair, since nobody had offered to lead the discussion. 5462805: The night staff disagreed with the decision and asked the director to leave the gate open. 153126: People agreed to keep detailed records and come back before the end of the month. 3593648 5958690 3856731 2913101 8706247 7691070 6732918 4957919 465067 6469352 3719414 3576974 9657989 4965942 307321"
        }
      ]
    }
  ]
}
```

### 2026-12-31 04:29:14 +0330 · passage · validated-response

[Event 7](events/000007-20261231-042914+0330-passage-validated-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "site-43621652",
      "paragraphs": [
        {
          "ref": "a",
          "text": "The register lists site-43621652-00, site-43621652-01, site-43621652-alternate. 4803913: During the second visit, each child received a card with a picture of the garden. 8085403: During the second visit, each child received a card with a picture of the garden. 7599001: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3889440 2305182 2277365 5795350 6308866 6896123 7374461 1104857 7569122 1823521 4053573 9206593 905771 6476707 6445012"
        },
        {
          "ref": "b",
          "text": "The register lists site-43621652-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 368647: One director worried that changing the entrance would make the building harder to find. 3513442: During the second visit, each child received a card with a picture of the garden. 3392234: The new assistant was patient with callers and always let them explain what had happened. 4319940 972179"
        },
        {
          "ref": "c",
          "text": "The register lists site-43621652-02. 9882115: Once the shelves were empty, people brought the books down to the tram stop together. 4701623: The manager cancelled the appointment and put the newspapers back on their original shelf. 1523198: Once the shelves were empty, people brought the books down to the tram stop together. 8229945 7384713 3553319 3893514 2004999 6422451 5398330 8494838 9335364 5432079 5081946 8924865 4102280 7445168 8788763 7472564 8987991"
        },
        {
          "ref": "d",
          "text": "The register lists site-43621652-03. 6208099: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 5886867: The manager cancelled the appointment and put the newspapers back on their original shelf. 9294331: At first, the application arrived in a sealed envelope that someone left by the main door. 4877082 4647487 88584 6323236 8911519 6801013 6450030 681257 9589447 9239736 1133042 3538994 9056768 7101413 5053808 2904622"
        },
        {
          "ref": "e",
          "text": "The register lists site-43621652-04. 262589: The group met without a formal chair, since nobody had offered to lead the discussion. 6897798: The manager cancelled the appointment and put the newspapers back on their original shelf. 4778842: Once the shelves were empty, people brought the books down to the tram stop together. 8529822 5718955 5348263 9754866 5402016 527039 8465189 7083525 8117523 7377438 1542661 1132916 2725131 3435374 7416207 3353075 6545166"
        },
        {
          "ref": "f",
          "text": "The register lists site-43621652-05. 5492283: One director worried that changing the entrance would make the building harder to find. 947071: Before the holidays, the committee asked residents to write one observation on a postcard. 6600223: Once the shelves were empty, people brought the books down to the tram stop together. 5414126: The new assistant was patient with callers and always let them explain what had happened. 9948846 7822222"
        },
        {
          "ref": "g",
          "text": "The register lists site-43621652-06. 2896046: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 1404678: People agreed to keep detailed records and come back before the end of the month. 7244063: After lunch, visitors could examine the notes next to the window near the staircase. 3605082 6641775 6184442 6313039 8033945 9814802 8054229 2806309 7500876 2822660 3653492 2816735 7008331 2731598 4905375 2201527 25325"
        },
        {
          "ref": "h",
          "text": "The register lists site-43621652-07. 679651: People agreed to keep detailed records and come back before the end of the month. 4191577: One director worried that changing the entrance would make the building harder to find. 4467054: After lunch, visitors could examine the notes next to the window near the staircase. 8098000: Before the holidays, the committee asked residents to write one observation on a postcard. 1121057 8781055 1893387"
        },
        {
          "ref": "i",
          "text": "The register lists site-43621652-08. 7375539: At first, the application arrived in a sealed envelope that someone left by the main door. 1683488: A month earlier, these changes would have seemed impossible to everyone in the room. 3442769: When the rain stopped, the younger volunteers carried every box back inside. 8648412: At first, the application arrived in a sealed envelope that someone left by the main door. 2272999 7308863"
        },
        {
          "ref": "j",
          "text": "The register lists site-43621652-09. 1807213: The night staff disagreed with the decision and asked the director to leave the gate open. 5886001: Before the holidays, the committee asked residents to write one observation on a postcard. 158862: At first, the application arrived in a sealed envelope that someone left by the main door. 3087100 835436 4237938 3267337 6874708 4647913 3619177 3391338 7505863 7517484 8413286 5453656 8497357 6132620 8879142"
        },
        {
          "ref": "k",
          "text": "The register lists site-43621652-10. 4520379: The group met without a formal chair, since nobody had offered to lead the discussion. 5462805: The night staff disagreed with the decision and asked the director to leave the gate open. 153126: People agreed to keep detailed records and come back before the end of the month. 3593648 5958690 3856731 2913101 8706247 7691070 6732918 4957919 465067 6469352 3719414 3576974 9657989 4965942 307321"
        }
      ]
    }
  ]
}
```

### 2026-12-31 04:29:14 +0330 · passage · passage-validation

[Event 9](events/000009-20261231-042914+0330-passage-passage-validation.json)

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

### 2026-12-31 04:29:14 +0330 · passage_suitability · operation-started

[Event 11](events/000011-20261231-042914+0330-passage_suitability-operation-started.json)

```
{
  "module_id": "d24c2750-2f10-44a8-93d4-f4cd7cfdf29c",
  "operation": "generate",
  "request": {
    "passage_version": "ab38c43130fdd3c589ef6ce6578d6e5b8082a1169de568350766e4ec79ee3ec5",
    "title": "site-43621652",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "text": "The register lists site-43621652-00, site-43621652-01, site-43621652-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "text": "4803913: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "text": "8085403: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "text": "7599001: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "text": "3889440 2305182 2277365 5795350 6308866 6896123 7374461 1104857 7569122 1823521 4053573 9206593 905771 6476707 6445012"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "text": "The register lists site-43621652-03."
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
        "text": "368647: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "text": "3513442: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "text": "3392234: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "text": "4319940 972179"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "text": "The register lists site-43621652-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "text": "9882115: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "text": "4701623: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "text": "1523198: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "text": "8229945 7384713 3553319 3893514 2004999 6422451 5398330 8494838 9335364 5432079 5081946 8924865 4102280 7445168 8788763 7472564 8987991"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "text": "The register lists site-43621652-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "text": "6208099: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "text": "5886867: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "text": "9294331: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "text": "4877082 4647487 88584 6323236 8911519 6801013 6450030 681257 9589447 9239736 1133042 3538994 9056768 7101413 5053808 2904622"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "text": "The register lists site-43621652-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "text": "262589: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "text": "6897798: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "text": "4778842: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "text": "8529822 5718955 5348263 9754866 5402016 527039 8465189 7083525 8117523 7377438 1542661 1132916 2725131 3435374 7416207 3353075 6545166"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "text": "The register lists site-43621652-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "text": "5492283: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "text": "947071: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "text": "6600223: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "text": "5414126: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "f6",
        "paragraph": "f",
        "text": "9948846 7822222"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "text": "The register lists site-43621652-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "text": "2896046: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "text": "1404678: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "text": "7244063: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "text": "3605082 6641775 6184442 6313039 8033945 9814802 8054229 2806309 7500876 2822660 3653492 2816735 7008331 2731598 4905375 2201527 25325"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "text": "The register lists site-43621652-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "text": "679651: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "text": "4191577: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "text": "4467054: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "text": "8098000: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "text": "1121057 8781055 1893387"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "text": "The register lists site-43621652-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "text": "7375539: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "text": "1683488: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "text": "3442769: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "text": "8648412: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "text": "2272999 7308863"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "text": "The register lists site-43621652-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "text": "1807213: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "text": "5886001: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "text": "158862: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "text": "3087100 835436 4237938 3267337 6874708 4647913 3619177 3391338 7505863 7517484 8413286 5453656 8497357 6132620 8879142"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "text": "The register lists site-43621652-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "text": "4520379: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "text": "5462805: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "text": "153126: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "text": "3593648 5958690 3856731 2913101 8706247 7691070 6732918 4957919 465067 6469352 3719414 3576974 9657989 4965942 307321"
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
        "title": "site-43621652",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-43621652-00, site-43621652-01, site-43621652-alternate. 4803913: During the second visit, each child received a card with a picture of the garden. 8085403: During the second visit, each child received a card with a picture of the garden. 7599001: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3889440 2305182 2277365 5795350 6308866 6896123 7374461 1104857 7569122 1823521 4053573 9206593 905771 6476707 6445012"
          },
          {
            "ref": "b",
            "text": "The register lists site-43621652-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 368647: One director worried that changing the entrance would make the building harder to find. 3513442: During the second visit, each child received a card with a picture of the garden. 3392234: The new assistant was patient with callers and always let them explain what had happened. 4319940 972179"
          },
          {
            "ref": "c",
            "text": "The register lists site-43621652-02. 9882115: Once the shelves were empty, people brought the books down to the tram stop together. 4701623: The manager cancelled the appointment and put the newspapers back on their original shelf. 1523198: Once the shelves were empty, people brought the books down to the tram stop together. 8229945 7384713 3553319 3893514 2004999 6422451 5398330 8494838 9335364 5432079 5081946 8924865 4102280 7445168 8788763 7472564 8987991"
          },
          {
            "ref": "d",
            "text": "The register lists site-43621652-03. 6208099: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 5886867: The manager cancelled the appointment and put the newspapers back on their original shelf. 9294331: At first, the application arrived in a sealed envelope that someone left by the main door. 4877082 4647487 88584 6323236 8911519 6801013 6450030 681257 9589447 9239736 1133042 3538994 9056768 7101413 5053808 2904622"
          },
          {
            "ref": "e",
            "text": "The register lists site-43621652-04. 262589: The group met without a formal chair, since nobody had offered to lead the discussion. 6897798: The manager cancelled the appointment and put the newspapers back on their original shelf. 4778842: Once the shelves were empty, people brought the books down to the tram stop together. 8529822 5718955 5348263 9754866 5402016 527039 8465189 7083525 8117523 7377438 1542661 1132916 2725131 3435374 7416207 3353075 6545166"
          },
          {
            "ref": "f",
            "text": "The register lists site-43621652-05. 5492283: One director worried that changing the entrance would make the building harder to find. 947071: Before the holidays, the committee asked residents to write one observation on a postcard. 6600223: Once the shelves were empty, people brought the books down to the tram stop together. 5414126: The new assistant was patient with callers and always let them explain what had happened. 9948846 7822222"
          },
          {
            "ref": "g",
            "text": "The register lists site-43621652-06. 2896046: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 1404678: People agreed to keep detailed records and come back before the end of the month. 7244063: After lunch, visitors could examine the notes next to the window near the staircase. 3605082 6641775 6184442 6313039 8033945 9814802 8054229 2806309 7500876 2822660 3653492 2816735 7008331 2731598 4905375 2201527 25325"
          },
          {
            "ref": "h",
            "text": "The register lists site-43621652-07. 679651: People agreed to keep detailed records and come back before the end of the month. 4191577: One director worried that changing the entrance would make the building harder to find. 4467054: After lunch, visitors could examine the notes next to the window near the staircase. 8098000: Before the holidays, the committee asked residents to write one observation on a postcard. 1121057 8781055 1893387"
          },
          {
            "ref": "i",
            "text": "The register lists site-43621652-08. 7375539: At first, the application arrived in a sealed envelope that someone left by the main door. 1683488: A month earlier, these changes would have seemed impossible to everyone in the room. 3442769: When the rain stopped, the younger volunteers carried every box back inside. 8648412: At first, the application arrived in a sealed envelope that someone left by the main door. 2272999 7308863"
          },
          {
            "ref": "j",
            "text": "The register lists site-43621652-09. 1807213: The night staff disagreed with the decision and asked the director to leave the gate open. 5886001: Before the holidays, the committee asked residents to write one observation on a postcard. 158862: At first, the application arrived in a sealed envelope that someone left by the main door. 3087100 835436 4237938 3267337 6874708 4647913 3619177 3391338 7505863 7517484 8413286 5453656 8497357 6132620 8879142"
          },
          {
            "ref": "k",
            "text": "The register lists site-43621652-10. 4520379: The group met without a formal chair, since nobody had offered to lead the discussion. 5462805: The night staff disagreed with the decision and asked the director to leave the gate open. 153126: People agreed to keep detailed records and come back before the end of the month. 3593648 5958690 3856731 2913101 8706247 7691070 6732918 4957919 465067 6469352 3719414 3576974 9657989 4965942 307321"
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

### 2026-12-31 04:29:14 +0330 · passage_suitability · decoded-response

[Event 12](events/000012-20261231-042914+0330-passage_suitability-decoded-response.json)

```
{
  "passage_version": "ab38c43130fdd3c589ef6ce6578d6e5b8082a1169de568350766e4ec79ee3ec5",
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

### 2026-12-31 04:29:14 +0330 · passage_suitability · validated-response

[Event 13](events/000013-20261231-042914+0330-passage_suitability-validated-response.json)

```
{
  "passage_version": "ab38c43130fdd3c589ef6ce6578d6e5b8082a1169de568350766e4ec79ee3ec5",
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

### 2026-12-31 04:29:14 +0330 · passage_suitability · suitability-record-validation

[Event 15](events/000015-20261231-042914+0330-passage_suitability-suitability-record-validation.json)

```
{
  "attempt": 1,
  "passage_version": "ab38c43130fdd3c589ef6ce6578d6e5b8082a1169de568350766e4ec79ee3ec5",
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

### 2026-12-31 04:29:14 +0330 · passage_suitability · suitability-disposition

[Event 16](events/000016-20261231-042914+0330-passage_suitability-suitability-disposition.json)

```
{
  "passage_version": "ab38c43130fdd3c589ef6ce6578d6e5b8082a1169de568350766e4ec79ee3ec5",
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

### 2026-12-31 04:29:15 +0330 · passage · passage-retained

[Event 31](events/000031-20261231-042915+0330-passage-passage-retained.json)

```
{
  "passage_version": "ab38c43130fdd3c589ef6ce6578d6e5b8082a1169de568350766e4ec79ee3ec5",
  "reason": "approved_opportunities_satisfy_blueprint"
}
```

### 2026-12-31 04:29:15 +0330 · passage · passage-frozen

[Event 33](events/000033-20261231-042915+0330-passage-passage-frozen.json)

```
[
  {
    "slot": "passage-a",
    "title": "site-43621652",
    "paragraphs": [
      {
        "ref": "a",
        "text": "The register lists site-43621652-00, site-43621652-01, site-43621652-alternate. 4803913: During the second visit, each child received a card with a picture of the garden. 8085403: During the second visit, each child received a card with a picture of the garden. 7599001: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3889440 2305182 2277365 5795350 6308866 6896123 7374461 1104857 7569122 1823521 4053573 9206593 905771 6476707 6445012"
      },
      {
        "ref": "b",
        "text": "The register lists site-43621652-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 368647: One director worried that changing the entrance would make the building harder to find. 3513442: During the second visit, each child received a card with a picture of the garden. 3392234: The new assistant was patient with callers and always let them explain what had happened. 4319940 972179"
      },
      {
        "ref": "c",
        "text": "The register lists site-43621652-02. 9882115: Once the shelves were empty, people brought the books down to the tram stop together. 4701623: The manager cancelled the appointment and put the newspapers back on their original shelf. 1523198: Once the shelves were empty, people brought the books down to the tram stop together. 8229945 7384713 3553319 3893514 2004999 6422451 5398330 8494838 9335364 5432079 5081946 8924865 4102280 7445168 8788763 7472564 8987991"
      },
      {
        "ref": "d",
        "text": "The register lists site-43621652-03. 6208099: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 5886867: The manager cancelled the appointment and put the newspapers back on their original shelf. 9294331: At first, the application arrived in a sealed envelope that someone left by the main door. 4877082 4647487 88584 6323236 8911519 6801013 6450030 681257 9589447 9239736 1133042 3538994 9056768 7101413 5053808 2904622"
      },
      {
        "ref": "e",
        "text": "The register lists site-43621652-04. 262589: The group met without a formal chair, since nobody had offered to lead the discussion. 6897798: The manager cancelled the appointment and put the newspapers back on their original shelf. 4778842: Once the shelves were empty, people brought the books down to the tram stop together. 8529822 5718955 5348263 9754866 5402016 527039 8465189 7083525 8117523 7377438 1542661 1132916 2725131 3435374 7416207 3353075 6545166"
      },
      {
        "ref": "f",
        "text": "The register lists site-43621652-05. 5492283: One director worried that changing the entrance would make the building harder to find. 947071: Before the holidays, the committee asked residents to write one observation on a postcard. 6600223: Once the shelves were empty, people brought the books down to the tram stop together. 5414126: The new assistant was patient with callers and always let them explain what had happened. 9948846 7822222"
      },
      {
        "ref": "g",
        "text": "The register lists site-43621652-06. 2896046: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 1404678: People agreed to keep detailed records and come back before the end of the month. 7244063: After lunch, visitors could examine the notes next to the window near the staircase. 3605082 6641775 6184442 6313039 8033945 9814802 8054229 2806309 7500876 2822660 3653492 2816735 7008331 2731598 4905375 2201527 25325"
      },
      {
        "ref": "h",
        "text": "The register lists site-43621652-07. 679651: People agreed to keep detailed records and come back before the end of the month. 4191577: One director worried that changing the entrance would make the building harder to find. 4467054: After lunch, visitors could examine the notes next to the window near the staircase. 8098000: Before the holidays, the committee asked residents to write one observation on a postcard. 1121057 8781055 1893387"
      },
      {
        "ref": "i",
        "text": "The register lists site-43621652-08. 7375539: At first, the application arrived in a sealed envelope that someone left by the main door. 1683488: A month earlier, these changes would have seemed impossible to everyone in the room. 3442769: When the rain stopped, the younger volunteers carried every box back inside. 8648412: At first, the application arrived in a sealed envelope that someone left by the main door. 2272999 7308863"
      },
      {
        "ref": "j",
        "text": "The register lists site-43621652-09. 1807213: The night staff disagreed with the decision and asked the director to leave the gate open. 5886001: Before the holidays, the committee asked residents to write one observation on a postcard. 158862: At first, the application arrived in a sealed envelope that someone left by the main door. 3087100 835436 4237938 3267337 6874708 4647913 3619177 3391338 7505863 7517484 8413286 5453656 8497357 6132620 8879142"
      },
      {
        "ref": "k",
        "text": "The register lists site-43621652-10. 4520379: The group met without a formal chair, since nobody had offered to lead the discussion. 5462805: The night staff disagreed with the decision and asked the director to leave the gate open. 153126: People agreed to keep detailed records and come back before the end of the month. 3593648 5958690 3856731 2913101 8706247 7691070 6732918 4957919 465067 6469352 3719414 3576974 9657989 4965942 307321"
      }
    ]
  }
]
```

## Question generation

### 2026-12-31 04:29:14 +0330 · question_feasibility · operation-started

[Event 18](events/000018-20261231-042914+0330-question_feasibility-operation-started.json)

```
{
  "module_id": "d24c2750-2f10-44a8-93d4-f4cd7cfdf29c",
  "operation": "generate",
  "request": {
    "passage_version": "ab38c43130fdd3c589ef6ce6578d6e5b8082a1169de568350766e4ec79ee3ec5",
    "title": "site-43621652",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "text": "The register lists site-43621652-00, site-43621652-01, site-43621652-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "text": "4803913: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "text": "8085403: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "text": "7599001: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "text": "3889440 2305182 2277365 5795350 6308866 6896123 7374461 1104857 7569122 1823521 4053573 9206593 905771 6476707 6445012"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "text": "The register lists site-43621652-03."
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
        "text": "368647: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "text": "3513442: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "text": "3392234: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "text": "4319940 972179"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "text": "The register lists site-43621652-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "text": "9882115: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "text": "4701623: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "text": "1523198: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "text": "8229945 7384713 3553319 3893514 2004999 6422451 5398330 8494838 9335364 5432079 5081946 8924865 4102280 7445168 8788763 7472564 8987991"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "text": "The register lists site-43621652-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "text": "6208099: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "text": "5886867: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "text": "9294331: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "text": "4877082 4647487 88584 6323236 8911519 6801013 6450030 681257 9589447 9239736 1133042 3538994 9056768 7101413 5053808 2904622"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "text": "The register lists site-43621652-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "text": "262589: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "text": "6897798: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "text": "4778842: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "text": "8529822 5718955 5348263 9754866 5402016 527039 8465189 7083525 8117523 7377438 1542661 1132916 2725131 3435374 7416207 3353075 6545166"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "text": "The register lists site-43621652-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "text": "5492283: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "text": "947071: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "text": "6600223: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "text": "5414126: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "f6",
        "paragraph": "f",
        "text": "9948846 7822222"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "text": "The register lists site-43621652-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "text": "2896046: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "text": "1404678: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "text": "7244063: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "text": "3605082 6641775 6184442 6313039 8033945 9814802 8054229 2806309 7500876 2822660 3653492 2816735 7008331 2731598 4905375 2201527 25325"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "text": "The register lists site-43621652-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "text": "679651: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "text": "4191577: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "text": "4467054: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "text": "8098000: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "text": "1121057 8781055 1893387"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "text": "The register lists site-43621652-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "text": "7375539: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "text": "1683488: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "text": "3442769: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "text": "8648412: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "text": "2272999 7308863"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "text": "The register lists site-43621652-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "text": "1807213: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "text": "5886001: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "text": "158862: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "text": "3087100 835436 4237938 3267337 6874708 4647913 3619177 3391338 7505863 7517484 8413286 5453656 8497357 6132620 8879142"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "text": "The register lists site-43621652-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "text": "4520379: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "text": "5462805: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "text": "153126: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "text": "3593648 5958690 3856731 2913101 8706247 7691070 6732918 4957919 465067 6469352 3719414 3576974 9657989 4965942 307321"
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
        "title": "site-43621652",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-43621652-00, site-43621652-01, site-43621652-alternate. 4803913: During the second visit, each child received a card with a picture of the garden. 8085403: During the second visit, each child received a card with a picture of the garden. 7599001: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3889440 2305182 2277365 5795350 6308866 6896123 7374461 1104857 7569122 1823521 4053573 9206593 905771 6476707 6445012"
          },
          {
            "ref": "b",
            "text": "The register lists site-43621652-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 368647: One director worried that changing the entrance would make the building harder to find. 3513442: During the second visit, each child received a card with a picture of the garden. 3392234: The new assistant was patient with callers and always let them explain what had happened. 4319940 972179"
          },
          {
            "ref": "c",
            "text": "The register lists site-43621652-02. 9882115: Once the shelves were empty, people brought the books down to the tram stop together. 4701623: The manager cancelled the appointment and put the newspapers back on their original shelf. 1523198: Once the shelves were empty, people brought the books down to the tram stop together. 8229945 7384713 3553319 3893514 2004999 6422451 5398330 8494838 9335364 5432079 5081946 8924865 4102280 7445168 8788763 7472564 8987991"
          },
          {
            "ref": "d",
            "text": "The register lists site-43621652-03. 6208099: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 5886867: The manager cancelled the appointment and put the newspapers back on their original shelf. 9294331: At first, the application arrived in a sealed envelope that someone left by the main door. 4877082 4647487 88584 6323236 8911519 6801013 6450030 681257 9589447 9239736 1133042 3538994 9056768 7101413 5053808 2904622"
          },
          {
            "ref": "e",
            "text": "The register lists site-43621652-04. 262589: The group met without a formal chair, since nobody had offered to lead the discussion. 6897798: The manager cancelled the appointment and put the newspapers back on their original shelf. 4778842: Once the shelves were empty, people brought the books down to the tram stop together. 8529822 5718955 5348263 9754866 5402016 527039 8465189 7083525 8117523 7377438 1542661 1132916 2725131 3435374 7416207 3353075 6545166"
          },
          {
            "ref": "f",
            "text": "The register lists site-43621652-05. 5492283: One director worried that changing the entrance would make the building harder to find. 947071: Before the holidays, the committee asked residents to write one observation on a postcard. 6600223: Once the shelves were empty, people brought the books down to the tram stop together. 5414126: The new assistant was patient with callers and always let them explain what had happened. 9948846 7822222"
          },
          {
            "ref": "g",
            "text": "The register lists site-43621652-06. 2896046: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 1404678: People agreed to keep detailed records and come back before the end of the month. 7244063: After lunch, visitors could examine the notes next to the window near the staircase. 3605082 6641775 6184442 6313039 8033945 9814802 8054229 2806309 7500876 2822660 3653492 2816735 7008331 2731598 4905375 2201527 25325"
          },
          {
            "ref": "h",
            "text": "The register lists site-43621652-07. 679651: People agreed to keep detailed records and come back before the end of the month. 4191577: One director worried that changing the entrance would make the building harder to find. 4467054: After lunch, visitors could examine the notes next to the window near the staircase. 8098000: Before the holidays, the committee asked residents to write one observation on a postcard. 1121057 8781055 1893387"
          },
          {
            "ref": "i",
            "text": "The register lists site-43621652-08. 7375539: At first, the application arrived in a sealed envelope that someone left by the main door. 1683488: A month earlier, these changes would have seemed impossible to everyone in the room. 3442769: When the rain stopped, the younger volunteers carried every box back inside. 8648412: At first, the application arrived in a sealed envelope that someone left by the main door. 2272999 7308863"
          },
          {
            "ref": "j",
            "text": "The register lists site-43621652-09. 1807213: The night staff disagreed with the decision and asked the director to leave the gate open. 5886001: Before the holidays, the committee asked residents to write one observation on a postcard. 158862: At first, the application arrived in a sealed envelope that someone left by the main door. 3087100 835436 4237938 3267337 6874708 4647913 3619177 3391338 7505863 7517484 8413286 5453656 8497357 6132620 8879142"
          },
          {
            "ref": "k",
            "text": "The register lists site-43621652-10. 4520379: The group met without a formal chair, since nobody had offered to lead the discussion. 5462805: The night staff disagreed with the decision and asked the director to leave the gate open. 153126: People agreed to keep detailed records and come back before the end of the month. 3593648 5958690 3856731 2913101 8706247 7691070 6732918 4957919 465067 6469352 3719414 3576974 9657989 4965942 307321"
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

### 2026-12-31 04:29:14 +0330 · question_feasibility · decoded-response

[Event 19](events/000019-20261231-042914+0330-question_feasibility-decoded-response.json)

```
{
  "passage_version": "ab38c43130fdd3c589ef6ce6578d6e5b8082a1169de568350766e4ec79ee3ec5",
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

### 2026-12-31 04:29:14 +0330 · question_feasibility · validated-response

[Event 20](events/000020-20261231-042914+0330-question_feasibility-validated-response.json)

```
{
  "passage_version": "ab38c43130fdd3c589ef6ce6578d6e5b8082a1169de568350766e4ec79ee3ec5",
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

### 2026-12-31 04:29:15 +0330 · questions · opportunities-discovered

[Event 22](events/000022-20261231-042915+0330-questions-opportunities-discovered.json)

```
{
  "passage_version": "ab38c43130fdd3c589ef6ce6578d6e5b8082a1169de568350766e4ec79ee3ec5",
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

### 2026-12-31 04:29:15 +0330 · opportunity_review · operation-started

[Event 24](events/000024-20261231-042915+0330-opportunity_review-operation-started.json)

```
{
  "module_id": "d24c2750-2f10-44a8-93d4-f4cd7cfdf29c",
  "operation": "generate",
  "request": {
    "passage_version": "ab38c43130fdd3c589ef6ce6578d6e5b8082a1169de568350766e4ec79ee3ec5",
    "title": "site-43621652",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "text": "The register lists site-43621652-00, site-43621652-01, site-43621652-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "text": "4803913: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "text": "8085403: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "text": "7599001: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "text": "3889440 2305182 2277365 5795350 6308866 6896123 7374461 1104857 7569122 1823521 4053573 9206593 905771 6476707 6445012"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "text": "The register lists site-43621652-03."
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
        "text": "368647: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "text": "3513442: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "text": "3392234: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "text": "4319940 972179"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "text": "The register lists site-43621652-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "text": "9882115: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "text": "4701623: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "text": "1523198: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "text": "8229945 7384713 3553319 3893514 2004999 6422451 5398330 8494838 9335364 5432079 5081946 8924865 4102280 7445168 8788763 7472564 8987991"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "text": "The register lists site-43621652-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "text": "6208099: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "text": "5886867: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "text": "9294331: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "text": "4877082 4647487 88584 6323236 8911519 6801013 6450030 681257 9589447 9239736 1133042 3538994 9056768 7101413 5053808 2904622"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "text": "The register lists site-43621652-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "text": "262589: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "text": "6897798: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "text": "4778842: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "text": "8529822 5718955 5348263 9754866 5402016 527039 8465189 7083525 8117523 7377438 1542661 1132916 2725131 3435374 7416207 3353075 6545166"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "text": "The register lists site-43621652-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "text": "5492283: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "text": "947071: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "text": "6600223: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "text": "5414126: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "f6",
        "paragraph": "f",
        "text": "9948846 7822222"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "text": "The register lists site-43621652-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "text": "2896046: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "text": "1404678: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "text": "7244063: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "text": "3605082 6641775 6184442 6313039 8033945 9814802 8054229 2806309 7500876 2822660 3653492 2816735 7008331 2731598 4905375 2201527 25325"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "text": "The register lists site-43621652-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "text": "679651: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "text": "4191577: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "text": "4467054: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "text": "8098000: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "text": "1121057 8781055 1893387"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "text": "The register lists site-43621652-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "text": "7375539: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "text": "1683488: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "text": "3442769: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "text": "8648412: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "text": "2272999 7308863"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "text": "The register lists site-43621652-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "text": "1807213: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "text": "5886001: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "text": "158862: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "text": "3087100 835436 4237938 3267337 6874708 4647913 3619177 3391338 7505863 7517484 8413286 5453656 8497357 6132620 8879142"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "text": "The register lists site-43621652-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "text": "4520379: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "text": "5462805: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "text": "153126: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "text": "3593648 5958690 3856731 2913101 8706247 7691070 6732918 4957919 465067 6469352 3719414 3576974 9657989 4965942 307321"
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

### 2026-12-31 04:29:15 +0330 · opportunity_review · decoded-response

[Event 25](events/000025-20261231-042915+0330-opportunity_review-decoded-response.json)

```
{
  "passage_version": "ab38c43130fdd3c589ef6ce6578d6e5b8082a1169de568350766e4ec79ee3ec5",
  "verdicts": [
    {
      "id": "o-01",
      "answer": "site-43621652-00",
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
      "answer": "site-43621652-01",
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
      "answer": "site-43621652-alternate",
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

### 2026-12-31 04:29:15 +0330 · opportunity_review · validated-response

[Event 26](events/000026-20261231-042915+0330-opportunity_review-validated-response.json)

```
{
  "passage_version": "ab38c43130fdd3c589ef6ce6578d6e5b8082a1169de568350766e4ec79ee3ec5",
  "opportunities": [],
  "verdicts": [
    {
      "id": "o-01",
      "answer": "site-43621652-00",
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
      "answer": "site-43621652-01",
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
      "answer": "site-43621652-alternate",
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

### 2026-12-31 04:29:15 +0330 · questions · opportunity-review

[Event 28](events/000028-20261231-042915+0330-questions-opportunity-review.json)

```
{
  "passage_version": "ab38c43130fdd3c589ef6ce6578d6e5b8082a1169de568350766e4ec79ee3ec5",
  "verdicts": [
    {
      "id": "o-01",
      "answer": "site-43621652-00",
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
      "answer": "site-43621652-01",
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
      "answer": "site-43621652-alternate",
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

### 2026-12-31 04:29:15 +0330 · questions · opportunities-qualified

[Event 29](events/000029-20261231-042915+0330-questions-opportunities-qualified.json)

```
{
  "passage_version": "ab38c43130fdd3c589ef6ce6578d6e5b8082a1169de568350766e4ec79ee3ec5",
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
        "answer": "site-43621652-00",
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
        "answer": "site-43621652-01",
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
        "answer": "site-43621652-alternate",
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

### 2026-12-31 04:29:15 +0330 · questions · allocation-succeeded

[Event 30](events/000030-20261231-042915+0330-questions-allocation-succeeded.json)

```
{
  "passage_version": "ab38c43130fdd3c589ef6ce6578d6e5b8082a1169de568350766e4ec79ee3ec5",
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

### 2026-12-31 04:29:15 +0330 · questions · operation-started

[Event 35](events/000035-20261231-042915+0330-questions-operation-started.json)

```
{
  "module_id": "d24c2750-2f10-44a8-93d4-f4cd7cfdf29c",
  "operation": "generate",
  "request": {
    "_candidate_id": "d24c2750-2f10-44a8-93d4-f4cd7cfdf29c",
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
        "title": "site-43621652",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-43621652-00, site-43621652-01, site-43621652-alternate. 4803913: During the second visit, each child received a card with a picture of the garden. 8085403: During the second visit, each child received a card with a picture of the garden. 7599001: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3889440 2305182 2277365 5795350 6308866 6896123 7374461 1104857 7569122 1823521 4053573 9206593 905771 6476707 6445012"
          },
          {
            "ref": "b",
            "text": "The register lists site-43621652-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 368647: One director worried that changing the entrance would make the building harder to find. 3513442: During the second visit, each child received a card with a picture of the garden. 3392234: The new assistant was patient with callers and always let them explain what had happened. 4319940 972179"
          },
          {
            "ref": "c",
            "text": "The register lists site-43621652-02. 9882115: Once the shelves were empty, people brought the books down to the tram stop together. 4701623: The manager cancelled the appointment and put the newspapers back on their original shelf. 1523198: Once the shelves were empty, people brought the books down to the tram stop together. 8229945 7384713 3553319 3893514 2004999 6422451 5398330 8494838 9335364 5432079 5081946 8924865 4102280 7445168 8788763 7472564 8987991"
          },
          {
            "ref": "d",
            "text": "The register lists site-43621652-03. 6208099: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 5886867: The manager cancelled the appointment and put the newspapers back on their original shelf. 9294331: At first, the application arrived in a sealed envelope that someone left by the main door. 4877082 4647487 88584 6323236 8911519 6801013 6450030 681257 9589447 9239736 1133042 3538994 9056768 7101413 5053808 2904622"
          },
          {
            "ref": "e",
            "text": "The register lists site-43621652-04. 262589: The group met without a formal chair, since nobody had offered to lead the discussion. 6897798: The manager cancelled the appointment and put the newspapers back on their original shelf. 4778842: Once the shelves were empty, people brought the books down to the tram stop together. 8529822 5718955 5348263 9754866 5402016 527039 8465189 7083525 8117523 7377438 1542661 1132916 2725131 3435374 7416207 3353075 6545166"
          },
          {
            "ref": "f",
            "text": "The register lists site-43621652-05. 5492283: One director worried that changing the entrance would make the building harder to find. 947071: Before the holidays, the committee asked residents to write one observation on a postcard. 6600223: Once the shelves were empty, people brought the books down to the tram stop together. 5414126: The new assistant was patient with callers and always let them explain what had happened. 9948846 7822222"
          },
          {
            "ref": "g",
            "text": "The register lists site-43621652-06. 2896046: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 1404678: People agreed to keep detailed records and come back before the end of the month. 7244063: After lunch, visitors could examine the notes next to the window near the staircase. 3605082 6641775 6184442 6313039 8033945 9814802 8054229 2806309 7500876 2822660 3653492 2816735 7008331 2731598 4905375 2201527 25325"
          },
          {
            "ref": "h",
            "text": "The register lists site-43621652-07. 679651: People agreed to keep detailed records and come back before the end of the month. 4191577: One director worried that changing the entrance would make the building harder to find. 4467054: After lunch, visitors could examine the notes next to the window near the staircase. 8098000: Before the holidays, the committee asked residents to write one observation on a postcard. 1121057 8781055 1893387"
          },
          {
            "ref": "i",
            "text": "The register lists site-43621652-08. 7375539: At first, the application arrived in a sealed envelope that someone left by the main door. 1683488: A month earlier, these changes would have seemed impossible to everyone in the room. 3442769: When the rain stopped, the younger volunteers carried every box back inside. 8648412: At first, the application arrived in a sealed envelope that someone left by the main door. 2272999 7308863"
          },
          {
            "ref": "j",
            "text": "The register lists site-43621652-09. 1807213: The night staff disagreed with the decision and asked the director to leave the gate open. 5886001: Before the holidays, the committee asked residents to write one observation on a postcard. 158862: At first, the application arrived in a sealed envelope that someone left by the main door. 3087100 835436 4237938 3267337 6874708 4647913 3619177 3391338 7505863 7517484 8413286 5453656 8497357 6132620 8879142"
          },
          {
            "ref": "k",
            "text": "The register lists site-43621652-10. 4520379: The group met without a formal chair, since nobody had offered to lead the discussion. 5462805: The night staff disagreed with the decision and asked the director to leave the gate open. 153126: People agreed to keep detailed records and come back before the end of the month. 3593648 5958690 3856731 2913101 8706247 7691070 6732918 4957919 465067 6469352 3719414 3576974 9657989 4965942 307321"
          }
        ]
      }
    ],
    "passage_version": "ab38c43130fdd3c589ef6ce6578d6e5b8082a1169de568350766e4ec79ee3ec5",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 79,
        "text": "The register lists site-43621652-00, site-43621652-01, site-43621652-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 80,
        "end": 170,
        "text": "4803913: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 171,
        "end": 261,
        "text": "8085403: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 262,
        "end": 362,
        "text": "7599001: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 363,
        "end": 481,
        "text": "3889440 2305182 2277365 5795350 6308866 6896123 7374461 1104857 7569122 1823521 4053573 9206593 905771 6476707 6445012"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 36,
        "text": "The register lists site-43621652-03."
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
        "end": 215,
        "text": "368647: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 216,
        "end": 306,
        "text": "3513442: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 307,
        "end": 405,
        "text": "3392234: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 406,
        "end": 420,
        "text": "4319940 972179"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 36,
        "text": "The register lists site-43621652-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 37,
        "end": 131,
        "text": "9882115: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 132,
        "end": 231,
        "text": "4701623: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 232,
        "end": 326,
        "text": "1523198: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 327,
        "end": 462,
        "text": "8229945 7384713 3553319 3893514 2004999 6422451 5398330 8494838 9335364 5432079 5081946 8924865 4102280 7445168 8788763 7472564 8987991"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 36,
        "text": "The register lists site-43621652-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 37,
        "end": 135,
        "text": "6208099: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 136,
        "end": 235,
        "text": "5886867: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 236,
        "end": 335,
        "text": "9294331: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 336,
        "end": 460,
        "text": "4877082 4647487 88584 6323236 8911519 6801013 6450030 681257 9589447 9239736 1133042 3538994 9056768 7101413 5053808 2904622"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 36,
        "text": "The register lists site-43621652-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 37,
        "end": 131,
        "text": "262589: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 132,
        "end": 231,
        "text": "6897798: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 232,
        "end": 326,
        "text": "4778842: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 327,
        "end": 461,
        "text": "8529822 5718955 5348263 9754866 5402016 527039 8465189 7083525 8117523 7377438 1542661 1132916 2725131 3435374 7416207 3353075 6545166"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 36,
        "text": "The register lists site-43621652-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 37,
        "end": 133,
        "text": "5492283: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 134,
        "end": 232,
        "text": "947071: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 233,
        "end": 327,
        "text": "6600223: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 328,
        "end": 426,
        "text": "5414126: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "f6",
        "paragraph": "f",
        "start": 427,
        "end": 442,
        "text": "9948846 7822222"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 36,
        "text": "The register lists site-43621652-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 37,
        "end": 135,
        "text": "2896046: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 136,
        "end": 226,
        "text": "1404678: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 227,
        "end": 320,
        "text": "7244063: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 321,
        "end": 454,
        "text": "3605082 6641775 6184442 6313039 8033945 9814802 8054229 2806309 7500876 2822660 3653492 2816735 7008331 2731598 4905375 2201527 25325"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 36,
        "text": "The register lists site-43621652-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 37,
        "end": 126,
        "text": "679651: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 127,
        "end": 223,
        "text": "4191577: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 224,
        "end": 317,
        "text": "4467054: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 318,
        "end": 417,
        "text": "8098000: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "start": 418,
        "end": 441,
        "text": "1121057 8781055 1893387"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 36,
        "text": "The register lists site-43621652-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 37,
        "end": 136,
        "text": "7375539: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 137,
        "end": 230,
        "text": "1683488: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 231,
        "end": 316,
        "text": "3442769: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 317,
        "end": 416,
        "text": "8648412: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "start": 417,
        "end": 432,
        "text": "2272999 7308863"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "start": 0,
        "end": 36,
        "text": "The register lists site-43621652-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "start": 37,
        "end": 136,
        "text": "1807213: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "start": 137,
        "end": 236,
        "text": "5886001: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "start": 237,
        "end": 335,
        "text": "158862: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "start": 336,
        "end": 454,
        "text": "3087100 835436 4237938 3267337 6874708 4647913 3619177 3391338 7505863 7517484 8413286 5453656 8497357 6132620 8879142"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "start": 0,
        "end": 36,
        "text": "The register lists site-43621652-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "start": 37,
        "end": 132,
        "text": "4520379: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "start": 133,
        "end": 232,
        "text": "5462805: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "start": 233,
        "end": 322,
        "text": "153126: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "start": 323,
        "end": 440,
        "text": "3593648 5958690 3856731 2913101 8706247 7691070 6732918 4957919 465067 6469352 3719414 3576974 9657989 4965942 307321"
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
        "correct_answer": "site-43621652-00",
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
        "correct_answer": "site-43621652-01",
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
        "id": "s-16cea1fe0378207f684da729af1058",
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

### 2026-12-31 04:29:15 +0330 · questions · decoded-response

[Event 36](events/000036-20261231-042915+0330-questions-decoded-response.json)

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
      "prompt": "What site-43621652 detail appears at number 1?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-43621652-00"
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
            "text": "site-43621652-00",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-2",
      "prompt": "What site-43621652 detail appears at number 2?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-43621652-01"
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
            "text": "site-43621652-01",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-3",
      "prompt": "What site-43621652 detail appears at number 3?",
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
            "text": "site-43621652-02",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-4",
      "prompt": "What site-43621652 detail appears at number 4?",
      "justification": "Fixture",
      "family": "REFERENCE_IDENTIFICATION",
      "candidate_id": "s-16cea1fe0378207f684da729af1058",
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
      "prompt": "What site-43621652 detail appears at number 5?",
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
            "text": "site-43621652-04",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "g",
            "text": "The register lists site-43621652-06",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-6",
      "prompt": "What site-43621652 detail appears at number 6?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "site-43621652-05",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-7",
      "prompt": "What site-43621652 detail appears at number 7?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-43621652-06",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-8",
      "prompt": "What site-43621652 detail appears at number 8?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-43621652-07",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-9",
      "prompt": "What site-43621652 detail appears at number 9?",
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
            "text": "site-43621652-08",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-10",
      "prompt": "What site-43621652 detail appears at number 10?",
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
            "text": "site-43621652-09",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "a",
            "text": "The register lists site-43621652-00, site-43621652-01, site-43621652-alternate",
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

### 2026-12-31 04:29:15 +0330 · questions · validated-response

[Event 37](events/000037-20261231-042915+0330-questions-validated-response.json)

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
      "prompt": "What site-43621652 detail appears at number 1?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-43621652-00"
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
            "text": "site-43621652-00",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-2",
      "prompt": "What site-43621652 detail appears at number 2?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-43621652-01"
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
            "text": "site-43621652-01",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-3",
      "prompt": "What site-43621652 detail appears at number 3?",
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
            "text": "site-43621652-02",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-4",
      "prompt": "What site-43621652 detail appears at number 4?",
      "justification": "Fixture",
      "family": "REFERENCE_IDENTIFICATION",
      "candidate_id": "s-16cea1fe0378207f684da729af1058",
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
      "prompt": "What site-43621652 detail appears at number 5?",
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
            "text": "site-43621652-04",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "g",
            "text": "The register lists site-43621652-06",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-6",
      "prompt": "What site-43621652 detail appears at number 6?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "site-43621652-05",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-7",
      "prompt": "What site-43621652 detail appears at number 7?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-43621652-06",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-8",
      "prompt": "What site-43621652 detail appears at number 8?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-43621652-07",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-9",
      "prompt": "What site-43621652 detail appears at number 9?",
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
            "text": "site-43621652-08",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-10",
      "prompt": "What site-43621652 detail appears at number 10?",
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
            "text": "site-43621652-09",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "a",
            "text": "The register lists site-43621652-00, site-43621652-01, site-43621652-alternate",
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

### 2026-12-31 04:29:15 +0330 · reference_resolution · reference-spans

[Event 39](events/000039-20261231-042915+0330-reference_resolution-reference-spans.json)

```
{
  "slot": "q-a-4",
  "opportunity_id": "o-04",
  "target_span_id": "s-16cea1fe0378207f684da729af1058",
  "options": {
    "a": {
      "span_id": "s-5047e00849ccfde70cf6177707dfbb",
      "paragraph": "b",
      "text": "The register",
      "sentence_id": "b1",
      "context": null,
      "start": 0,
      "end": 12
    },
    "b": {
      "span_id": "s-253f2db1f183450f1495c6d4018503",
      "paragraph": "b",
      "text": "The cabinet",
      "sentence_id": "b3",
      "context": null,
      "start": 49,
      "end": 60
    },
    "c": {
      "span_id": "s-9787d3fce15b27949ef650f3fab20a",
      "paragraph": "b",
      "text": "the ledger",
      "sentence_id": "b3",
      "context": null,
      "start": 65,
      "end": 75
    },
    "d": {
      "span_id": "s-43eeaa7d11ea2fd77a331ca4fbcd20",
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

### 2026-12-31 04:29:15 +0330 · questions · candidate-validated

[Event 40](events/000040-20261231-042915+0330-questions-candidate-validated.json)

```
{
  "questions": [
    {
      "difficulty": "A2",
      "id": "unit-cd167640d350c8064bfa97a2c113e75f",
      "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
      "target_band": "B2",
      "competency": "R02",
      "prompt": "What site-43621652 detail appears at number 1?",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 12
      }
    },
    {
      "difficulty": "B2",
      "id": "unit-600f8f310a6afaf1e74dc56fe96a11a1",
      "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
      "target_band": "B2",
      "competency": "R02",
      "prompt": "What site-43621652 detail appears at number 2?",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 12
      }
    },
    {
      "difficulty": "A2",
      "id": "unit-db208f174cf0554ee6e62e1cafa4a871",
      "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
      "target_band": "B2",
      "competency": "R03",
      "prompt": "What site-43621652 detail appears at number 3?",
      "family": "VOCABULARY_IN_CONTEXT",
      "response": {
        "options": [
          {
            "id": "option-5517bd95dfb53bcb6575e8c668af38a1",
            "text": "Detail 3 choice a"
          },
          {
            "id": "option-966b1c345521ee1c43fe400b59f11cbb",
            "text": "Detail 3 choice c"
          },
          {
            "id": "option-d50704b27499081de839e81b33053b26",
            "text": "Detail 3 choice b"
          },
          {
            "id": "option-fd8a1e41c171f907712343cbd93e7a22",
            "text": "Detail 3 choice d"
          }
        ]
      }
    },
    {
      "difficulty": "A2",
      "id": "unit-567104404ca3f389c302d85c9089025b",
      "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
      "target_band": "B2",
      "competency": "R06",
      "prompt": "In paragraph B, what does “It” refer to?",
      "family": "REFERENCE_IDENTIFICATION",
      "response": {
        "options": [
          {
            "id": "option-23b8d83c889b282b24be74a661318821",
            "text": "The register"
          },
          {
            "id": "option-4e6b04fddd63da0a246a4508e6a3bab0",
            "text": "the ledger"
          },
          {
            "id": "option-96d8cc3668bdda4a6134c52705a9ab2f",
            "text": "the noticeboard"
          },
          {
            "id": "option-ef351eac0daba583f17348a5c3d0332b",
            "text": "The cabinet"
          }
        ],
        "expression": {
          "id": "expression-347976eb5f2ad434bc567c5c879a9c2d",
          "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
          "paragraph_id": "para-6ac1578f3df609d23d9fc9de1ccd6ef2",
          "start": 37,
          "end": 39,
          "text": "It"
        }
      }
    },
    {
      "difficulty": "B1",
      "id": "unit-195ea8f83132ebaa0a331bb8b34139fd",
      "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
      "target_band": "B2",
      "competency": "R01",
      "prompt": "What site-43621652 detail appears at number 5?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-405e86d5b6a806f7d83436ed865620de",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-856062ec5961955f9deae0e23e5898b8",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-9a358d749daef388b8b278496d7311a6",
            "text": "Detail 5 choice a with different wording"
          },
          {
            "id": "option-f415ffb5055cc51dcb5f59917c99b7b9",
            "text": "Detail 5 choice d"
          }
        ]
      }
    },
    {
      "difficulty": "B1",
      "task_id": "group-4953680eaf7521039fd5c3176cc814b3",
      "id": "unit-ec875b6007562febc8a2557fccb03f30",
      "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
      "target_band": "B2",
      "competency": "R04",
      "prompt": "What site-43621652 detail appears at number 6?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-4953680eaf7521039fd5c3176cc814b3"
      }
    },
    {
      "difficulty": "B2",
      "task_id": "group-4953680eaf7521039fd5c3176cc814b3",
      "id": "unit-7c28fe491dbdac2eae3a487a5d1ca6a4",
      "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
      "target_band": "B2",
      "competency": "R08",
      "prompt": "What site-43621652 detail appears at number 7?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-4953680eaf7521039fd5c3176cc814b3"
      }
    },
    {
      "difficulty": "C2",
      "task_id": "group-4953680eaf7521039fd5c3176cc814b3",
      "id": "unit-b1d60bfa9f3583830ceaa065b96bb00d",
      "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
      "target_band": "B2",
      "competency": "R05",
      "prompt": "What site-43621652 detail appears at number 8?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-4953680eaf7521039fd5c3176cc814b3"
      }
    },
    {
      "difficulty": "C1",
      "id": "unit-2d55c0eca012752148ff0e83d452f9f5",
      "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
      "target_band": "B2",
      "competency": "R07",
      "prompt": "What site-43621652 detail appears at number 9?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-0bd4f5759427346a4287a9f8746d1254",
            "text": "Detail 9 choice d"
          },
          {
            "id": "option-621f0a3c9cb5a41be999b37b97dbe56b",
            "text": "Detail 9 choice c"
          },
          {
            "id": "option-869b5714c40d90840eeee8027b226e80",
            "text": "Detail 9 choice b"
          },
          {
            "id": "option-e4d1a59d819c97c7c1eccc58a74caec6",
            "text": "Detail 9 choice a"
          }
        ]
      }
    },
    {
      "difficulty": "C2",
      "id": "unit-a2a24d670fbc79b320fa25c3cd408fb0",
      "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
      "target_band": "B2",
      "competency": "R09",
      "prompt": "What site-43621652 detail appears at number 10?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-39013be590a3c698ef47b6e4afebbd70",
            "text": "Detail 10 choice d"
          },
          {
            "id": "option-583807f9b94f3d3bb663e5f3851ebdc3",
            "text": "Detail 10 choice c"
          },
          {
            "id": "option-e2e8a311d97b4ed06fd6347e3ac69f7b",
            "text": "Detail 10 choice a"
          },
          {
            "id": "option-f0ac9d637423725fd7c82132450ab255",
            "text": "Detail 10 choice b"
          }
        ]
      }
    }
  ],
  "author_answers": [
    {
      "unit_id": "unit-cd167640d350c8064bfa97a2c113e75f",
      "answer": [
        "site-43621652-00"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-ed9cefd7b54a4ab094827b346fd8cba2",
            "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
            "paragraph_id": "para-6026e6a5feebdbbd3a2e52207e042878",
            "start": 19,
            "end": 35,
            "text": "site-43621652-00"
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
      "unit_id": "unit-600f8f310a6afaf1e74dc56fe96a11a1",
      "answer": [
        "site-43621652-01"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-7c73f6c3b3a4c3eaa829007537ea160c",
            "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
            "paragraph_id": "para-6026e6a5feebdbbd3a2e52207e042878",
            "start": 37,
            "end": 53,
            "text": "site-43621652-01"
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
      "unit_id": "unit-db208f174cf0554ee6e62e1cafa4a871",
      "answer": "option-5517bd95dfb53bcb6575e8c668af38a1",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-801a4cff6e8fa2d322b09fcce65dbf0a",
            "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
            "paragraph_id": "para-2ad42f77b33a59539f4e0d96fa2b6ddb",
            "start": 19,
            "end": 35,
            "text": "site-43621652-02"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-567104404ca3f389c302d85c9089025b",
      "answer": "option-23b8d83c889b282b24be74a661318821",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "expression-347976eb5f2ad434bc567c5c879a9c2d",
            "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
            "paragraph_id": "para-6ac1578f3df609d23d9fc9de1ccd6ef2",
            "start": 37,
            "end": 39,
            "text": "It"
          },
          {
            "id": "option-23b8d83c889b282b24be74a661318821",
            "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
            "paragraph_id": "para-6ac1578f3df609d23d9fc9de1ccd6ef2",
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
      "unit_id": "unit-195ea8f83132ebaa0a331bb8b34139fd",
      "answer": "option-9a358d749daef388b8b278496d7311a6",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-bc180656c74b16364874233afd5bec18",
            "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
            "paragraph_id": "para-cb9d49b4a9d1b55bd2348323864d78dc",
            "start": 19,
            "end": 35,
            "text": "site-43621652-04"
          },
          {
            "id": "span-af05815520e74c8f612e4239ad29eade",
            "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
            "paragraph_id": "para-60352e7eb4291cd681ce9b3a362b3d8e",
            "start": 0,
            "end": 35,
            "text": "The register lists site-43621652-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-ec875b6007562febc8a2557fccb03f30",
      "answer": "option-79495c408043b04fc78a22682af04a5c",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-2cdb9a2b60d170e7e00395ba80c5e090",
            "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
            "paragraph_id": "para-7680f8a035d07f8681eedaed48acda09",
            "start": 19,
            "end": 35,
            "text": "site-43621652-05"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-7c28fe491dbdac2eae3a487a5d1ca6a4",
      "answer": "option-09aa388f8243eae9fcdec650d1f71b74",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-ed339266e02176890863d9393c0ce448",
            "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
            "paragraph_id": "para-60352e7eb4291cd681ce9b3a362b3d8e",
            "start": 19,
            "end": 35,
            "text": "site-43621652-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-b1d60bfa9f3583830ceaa065b96bb00d",
      "answer": "option-b7fc6378af85f63dca54f6d17b27b211",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-209046f63378e2fa8f483c63a3c59f3a",
            "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
            "paragraph_id": "para-67ea5d2a8bc114ebe951fd06b0e5de14",
            "start": 19,
            "end": 35,
            "text": "site-43621652-07"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-2d55c0eca012752148ff0e83d452f9f5",
      "answer": "option-e4d1a59d819c97c7c1eccc58a74caec6",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-24b229653c3dc852c690c7a24f673251",
            "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
            "paragraph_id": "para-be8c712a7e14ae2bfec5c0d673a1cb1e",
            "start": 19,
            "end": 35,
            "text": "site-43621652-08"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-a2a24d670fbc79b320fa25c3cd408fb0",
      "answer": "option-e2e8a311d97b4ed06fd6347e3ac69f7b",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-2274c3c61d84fc97d0e260ef050a4060",
            "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
            "paragraph_id": "para-2b347ed14abbdbdc3ae7071a747a1367",
            "start": 19,
            "end": 35,
            "text": "site-43621652-09"
          },
          {
            "id": "span-74cdcf4dec0e661a09c02535f797bef9",
            "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
            "paragraph_id": "para-6026e6a5feebdbbd3a2e52207e042878",
            "start": 0,
            "end": 78,
            "text": "The register lists site-43621652-00, site-43621652-01, site-43621652-alternate"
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
      "id": "passage-921eafb39bc20a99d25738b95480b996",
      "ordinal": 1,
      "target_band": "B2",
      "genre": "feature_article",
      "topic": "public services",
      "reading_purpose": "information_and_argument",
      "title": "site-43621652",
      "word_count": 748,
      "paragraphs": [
        {
          "id": "para-6026e6a5feebdbbd3a2e52207e042878",
          "text": "The register lists site-43621652-00, site-43621652-01, site-43621652-alternate. 4803913: During the second visit, each child received a card with a picture of the garden. 8085403: During the second visit, each child received a card with a picture of the garden. 7599001: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3889440 2305182 2277365 5795350 6308866 6896123 7374461 1104857 7569122 1823521 4053573 9206593 905771 6476707 6445012"
        },
        {
          "id": "para-6ac1578f3df609d23d9fc9de1ccd6ef2",
          "text": "The register lists site-43621652-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 368647: One director worried that changing the entrance would make the building harder to find. 3513442: During the second visit, each child received a card with a picture of the garden. 3392234: The new assistant was patient with callers and always let them explain what had happened. 4319940 972179"
        },
        {
          "id": "para-2ad42f77b33a59539f4e0d96fa2b6ddb",
          "text": "The register lists site-43621652-02. 9882115: Once the shelves were empty, people brought the books down to the tram stop together. 4701623: The manager cancelled the appointment and put the newspapers back on their original shelf. 1523198: Once the shelves were empty, people brought the books down to the tram stop together. 8229945 7384713 3553319 3893514 2004999 6422451 5398330 8494838 9335364 5432079 5081946 8924865 4102280 7445168 8788763 7472564 8987991"
        },
        {
          "id": "para-2066b8a7e66d69a5a35cc79cc99963f3",
          "text": "The register lists site-43621652-03. 6208099: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 5886867: The manager cancelled the appointment and put the newspapers back on their original shelf. 9294331: At first, the application arrived in a sealed envelope that someone left by the main door. 4877082 4647487 88584 6323236 8911519 6801013 6450030 681257 9589447 9239736 1133042 3538994 9056768 7101413 5053808 2904622"
        },
        {
          "id": "para-cb9d49b4a9d1b55bd2348323864d78dc",
          "text": "The register lists site-43621652-04. 262589: The group met without a formal chair, since nobody had offered to lead the discussion. 6897798: The manager cancelled the appointment and put the newspapers back on their original shelf. 4778842: Once the shelves were empty, people brought the books down to the tram stop together. 8529822 5718955 5348263 9754866 5402016 527039 8465189 7083525 8117523 7377438 1542661 1132916 2725131 3435374 7416207 3353075 6545166"
        },
        {
          "id": "para-7680f8a035d07f8681eedaed48acda09",
          "text": "The register lists site-43621652-05. 5492283: One director worried that changing the entrance would make the building harder to find. 947071: Before the holidays, the committee asked residents to write one observation on a postcard. 6600223: Once the shelves were empty, people brought the books down to the tram stop together. 5414126: The new assistant was patient with callers and always let them explain what had happened. 9948846 7822222"
        },
        {
          "id": "para-60352e7eb4291cd681ce9b3a362b3d8e",
          "text": "The register lists site-43621652-06. 2896046: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 1404678: People agreed to keep detailed records and come back before the end of the month. 7244063: After lunch, visitors could examine the notes next to the window near the staircase. 3605082 6641775 6184442 6313039 8033945 9814802 8054229 2806309 7500876 2822660 3653492 2816735 7008331 2731598 4905375 2201527 25325"
        },
        {
          "id": "para-67ea5d2a8bc114ebe951fd06b0e5de14",
          "text": "The register lists site-43621652-07. 679651: People agreed to keep detailed records and come back before the end of the month. 4191577: One director worried that changing the entrance would make the building harder to find. 4467054: After lunch, visitors could examine the notes next to the window near the staircase. 8098000: Before the holidays, the committee asked residents to write one observation on a postcard. 1121057 8781055 1893387"
        },
        {
          "id": "para-be8c712a7e14ae2bfec5c0d673a1cb1e",
          "text": "The register lists site-43621652-08. 7375539: At first, the application arrived in a sealed envelope that someone left by the main door. 1683488: A month earlier, these changes would have seemed impossible to everyone in the room. 3442769: When the rain stopped, the younger volunteers carried every box back inside. 8648412: At first, the application arrived in a sealed envelope that someone left by the main door. 2272999 7308863"
        },
        {
          "id": "para-2b347ed14abbdbdc3ae7071a747a1367",
          "text": "The register lists site-43621652-09. 1807213: The night staff disagreed with the decision and asked the director to leave the gate open. 5886001: Before the holidays, the committee asked residents to write one observation on a postcard. 158862: At first, the application arrived in a sealed envelope that someone left by the main door. 3087100 835436 4237938 3267337 6874708 4647913 3619177 3391338 7505863 7517484 8413286 5453656 8497357 6132620 8879142"
        },
        {
          "id": "para-41521b0f03c639f97fb7c55ae611e989",
          "text": "The register lists site-43621652-10. 4520379: The group met without a formal chair, since nobody had offered to lead the discussion. 5462805: The night staff disagreed with the decision and asked the director to leave the gate open. 153126: People agreed to keep detailed records and come back before the end of the month. 3593648 5958690 3856731 2913101 8706247 7691070 6732918 4957919 465067 6469352 3719414 3576974 9657989 4965942 307321"
        }
      ]
    }
  ],
  "allocation_slots": {
    "q-a-1": {
      "question_id": "unit-cd167640d350c8064bfa97a2c113e75f",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-2": {
      "question_id": "unit-600f8f310a6afaf1e74dc56fe96a11a1",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-3": {
      "question_id": "unit-db208f174cf0554ee6e62e1cafa4a871",
      "reading_operation": "Use surrounding language to determine the intended sense of a word or phrase."
    },
    "q-a-4": {
      "question_id": "unit-567104404ca3f389c302d85c9089025b",
      "reading_operation": "Resolve a referring expression or interpret a cohesive link."
    },
    "q-a-5": {
      "question_id": "unit-195ea8f83132ebaa0a331bb8b34139fd",
      "reading_operation": "Identify the main message or summarize the text as a whole."
    },
    "q-a-6": {
      "question_id": "unit-ec875b6007562febc8a2557fccb03f30",
      "reading_operation": "Derive a warranted implication from textual clues."
    },
    "q-a-7": {
      "question_id": "unit-7c28fe491dbdac2eae3a487a5d1ca6a4",
      "reading_operation": "Explain the relationship between a claim, reason, and evidence using the text."
    },
    "q-a-8": {
      "question_id": "unit-b1d60bfa9f3583830ceaa065b96bb00d",
      "reading_operation": "Identify the function, order, or relationship of parts of the discourse."
    },
    "q-a-9": {
      "question_id": "unit-2d55c0eca012752148ff0e83d452f9f5",
      "reading_operation": "Identify the author's position or communicative intent from textual evidence."
    },
    "q-a-10": {
      "question_id": "unit-a2a24d670fbc79b320fa25c3cd408fb0",
      "reading_operation": "Integrate information from separated parts of the same passage into a single supported interpretation."
    }
  }
}
```

### 2026-12-31 04:29:16 +0330 · reference_resolution · reference-spans

[Event 68](events/000068-20261231-042916+0330-reference_resolution-reference-spans.json)

```
{
  "slot": "q-a-4",
  "opportunity_id": "o-04",
  "target_span_id": "s-16cea1fe0378207f684da729af1058",
  "options": {
    "a": {
      "span_id": "s-5047e00849ccfde70cf6177707dfbb",
      "paragraph": "b",
      "text": "The register",
      "sentence_id": "b1",
      "context": null,
      "start": 0,
      "end": 12
    },
    "b": {
      "span_id": "s-253f2db1f183450f1495c6d4018503",
      "paragraph": "b",
      "text": "The cabinet",
      "sentence_id": "b3",
      "context": null,
      "start": 49,
      "end": 60
    },
    "c": {
      "span_id": "s-9787d3fce15b27949ef650f3fab20a",
      "paragraph": "b",
      "text": "the ledger",
      "sentence_id": "b3",
      "context": null,
      "start": 65,
      "end": 75
    },
    "d": {
      "span_id": "s-43eeaa7d11ea2fd77a331ca4fbcd20",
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

### 2026-12-31 04:29:16 +0330 · questions · candidate-validated

[Event 69](events/000069-20261231-042916+0330-questions-candidate-validated.json)

```
{
  "questions": [
    {
      "difficulty": "A2",
      "id": "unit-cd167640d350c8064bfa97a2c113e75f",
      "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
      "target_band": "B2",
      "competency": "R02",
      "prompt": "What site-43621652 detail appears at number 1?",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 12
      }
    },
    {
      "difficulty": "B2",
      "id": "unit-600f8f310a6afaf1e74dc56fe96a11a1",
      "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
      "target_band": "B2",
      "competency": "R02",
      "prompt": "What site-43621652 detail appears at number 2?",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 12
      }
    },
    {
      "difficulty": "A2",
      "id": "unit-db208f174cf0554ee6e62e1cafa4a871",
      "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
      "target_band": "B2",
      "competency": "R03",
      "prompt": "What site-43621652 detail appears at number 3?",
      "family": "VOCABULARY_IN_CONTEXT",
      "response": {
        "options": [
          {
            "id": "option-5517bd95dfb53bcb6575e8c668af38a1",
            "text": "Detail 3 choice a"
          },
          {
            "id": "option-966b1c345521ee1c43fe400b59f11cbb",
            "text": "Detail 3 choice c"
          },
          {
            "id": "option-d50704b27499081de839e81b33053b26",
            "text": "Detail 3 choice b"
          },
          {
            "id": "option-fd8a1e41c171f907712343cbd93e7a22",
            "text": "Detail 3 choice d"
          }
        ]
      }
    },
    {
      "difficulty": "A2",
      "id": "unit-567104404ca3f389c302d85c9089025b",
      "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
      "target_band": "B2",
      "competency": "R06",
      "prompt": "In paragraph B, what does “It” refer to?",
      "family": "REFERENCE_IDENTIFICATION",
      "response": {
        "options": [
          {
            "id": "option-23b8d83c889b282b24be74a661318821",
            "text": "The register"
          },
          {
            "id": "option-4e6b04fddd63da0a246a4508e6a3bab0",
            "text": "the ledger"
          },
          {
            "id": "option-96d8cc3668bdda4a6134c52705a9ab2f",
            "text": "the noticeboard"
          },
          {
            "id": "option-ef351eac0daba583f17348a5c3d0332b",
            "text": "The cabinet"
          }
        ],
        "expression": {
          "id": "expression-347976eb5f2ad434bc567c5c879a9c2d",
          "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
          "paragraph_id": "para-6ac1578f3df609d23d9fc9de1ccd6ef2",
          "start": 37,
          "end": 39,
          "text": "It"
        }
      }
    },
    {
      "difficulty": "B1",
      "id": "unit-195ea8f83132ebaa0a331bb8b34139fd",
      "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
      "target_band": "B2",
      "competency": "R01",
      "prompt": "What site-43621652 detail appears at number 5?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-405e86d5b6a806f7d83436ed865620de",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-856062ec5961955f9deae0e23e5898b8",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-9a358d749daef388b8b278496d7311a6",
            "text": "Detail 5 choice a with different wording again"
          },
          {
            "id": "option-f415ffb5055cc51dcb5f59917c99b7b9",
            "text": "Detail 5 choice d"
          }
        ]
      }
    },
    {
      "difficulty": "B1",
      "task_id": "group-4953680eaf7521039fd5c3176cc814b3",
      "id": "unit-ec875b6007562febc8a2557fccb03f30",
      "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
      "target_band": "B2",
      "competency": "R04",
      "prompt": "What site-43621652 detail appears at number 6?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-4953680eaf7521039fd5c3176cc814b3"
      }
    },
    {
      "difficulty": "B2",
      "task_id": "group-4953680eaf7521039fd5c3176cc814b3",
      "id": "unit-7c28fe491dbdac2eae3a487a5d1ca6a4",
      "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
      "target_band": "B2",
      "competency": "R08",
      "prompt": "What site-43621652 detail appears at number 7?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-4953680eaf7521039fd5c3176cc814b3"
      }
    },
    {
      "difficulty": "C2",
      "task_id": "group-4953680eaf7521039fd5c3176cc814b3",
      "id": "unit-b1d60bfa9f3583830ceaa065b96bb00d",
      "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
      "target_band": "B2",
      "competency": "R05",
      "prompt": "What site-43621652 detail appears at number 8?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-4953680eaf7521039fd5c3176cc814b3"
      }
    },
    {
      "difficulty": "C1",
      "id": "unit-2d55c0eca012752148ff0e83d452f9f5",
      "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
      "target_band": "B2",
      "competency": "R07",
      "prompt": "What site-43621652 detail appears at number 9?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-0bd4f5759427346a4287a9f8746d1254",
            "text": "Detail 9 choice d"
          },
          {
            "id": "option-621f0a3c9cb5a41be999b37b97dbe56b",
            "text": "Detail 9 choice c"
          },
          {
            "id": "option-869b5714c40d90840eeee8027b226e80",
            "text": "Detail 9 choice b"
          },
          {
            "id": "option-e4d1a59d819c97c7c1eccc58a74caec6",
            "text": "Detail 9 choice a"
          }
        ]
      }
    },
    {
      "difficulty": "C2",
      "id": "unit-a2a24d670fbc79b320fa25c3cd408fb0",
      "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
      "target_band": "B2",
      "competency": "R09",
      "prompt": "What site-43621652 detail appears at number 10?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-39013be590a3c698ef47b6e4afebbd70",
            "text": "Detail 10 choice d"
          },
          {
            "id": "option-583807f9b94f3d3bb663e5f3851ebdc3",
            "text": "Detail 10 choice c"
          },
          {
            "id": "option-e2e8a311d97b4ed06fd6347e3ac69f7b",
            "text": "Detail 10 choice a"
          },
          {
            "id": "option-f0ac9d637423725fd7c82132450ab255",
            "text": "Detail 10 choice b"
          }
        ]
      }
    }
  ],
  "author_answers": [
    {
      "unit_id": "unit-cd167640d350c8064bfa97a2c113e75f",
      "answer": [
        "site-43621652-00"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-ed9cefd7b54a4ab094827b346fd8cba2",
            "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
            "paragraph_id": "para-6026e6a5feebdbbd3a2e52207e042878",
            "start": 19,
            "end": 35,
            "text": "site-43621652-00"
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
      "unit_id": "unit-600f8f310a6afaf1e74dc56fe96a11a1",
      "answer": [
        "site-43621652-01"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-7c73f6c3b3a4c3eaa829007537ea160c",
            "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
            "paragraph_id": "para-6026e6a5feebdbbd3a2e52207e042878",
            "start": 37,
            "end": 53,
            "text": "site-43621652-01"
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
      "unit_id": "unit-db208f174cf0554ee6e62e1cafa4a871",
      "answer": "option-5517bd95dfb53bcb6575e8c668af38a1",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-801a4cff6e8fa2d322b09fcce65dbf0a",
            "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
            "paragraph_id": "para-2ad42f77b33a59539f4e0d96fa2b6ddb",
            "start": 19,
            "end": 35,
            "text": "site-43621652-02"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-567104404ca3f389c302d85c9089025b",
      "answer": "option-23b8d83c889b282b24be74a661318821",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "expression-347976eb5f2ad434bc567c5c879a9c2d",
            "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
            "paragraph_id": "para-6ac1578f3df609d23d9fc9de1ccd6ef2",
            "start": 37,
            "end": 39,
            "text": "It"
          },
          {
            "id": "option-23b8d83c889b282b24be74a661318821",
            "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
            "paragraph_id": "para-6ac1578f3df609d23d9fc9de1ccd6ef2",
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
      "unit_id": "unit-195ea8f83132ebaa0a331bb8b34139fd",
      "answer": "option-9a358d749daef388b8b278496d7311a6",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-bc180656c74b16364874233afd5bec18",
            "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
            "paragraph_id": "para-cb9d49b4a9d1b55bd2348323864d78dc",
            "start": 19,
            "end": 35,
            "text": "site-43621652-04"
          },
          {
            "id": "span-af05815520e74c8f612e4239ad29eade",
            "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
            "paragraph_id": "para-60352e7eb4291cd681ce9b3a362b3d8e",
            "start": 0,
            "end": 35,
            "text": "The register lists site-43621652-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-ec875b6007562febc8a2557fccb03f30",
      "answer": "option-79495c408043b04fc78a22682af04a5c",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-2cdb9a2b60d170e7e00395ba80c5e090",
            "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
            "paragraph_id": "para-7680f8a035d07f8681eedaed48acda09",
            "start": 19,
            "end": 35,
            "text": "site-43621652-05"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-7c28fe491dbdac2eae3a487a5d1ca6a4",
      "answer": "option-09aa388f8243eae9fcdec650d1f71b74",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-ed339266e02176890863d9393c0ce448",
            "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
            "paragraph_id": "para-60352e7eb4291cd681ce9b3a362b3d8e",
            "start": 19,
            "end": 35,
            "text": "site-43621652-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-b1d60bfa9f3583830ceaa065b96bb00d",
      "answer": "option-b7fc6378af85f63dca54f6d17b27b211",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-209046f63378e2fa8f483c63a3c59f3a",
            "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
            "paragraph_id": "para-67ea5d2a8bc114ebe951fd06b0e5de14",
            "start": 19,
            "end": 35,
            "text": "site-43621652-07"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-2d55c0eca012752148ff0e83d452f9f5",
      "answer": "option-e4d1a59d819c97c7c1eccc58a74caec6",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-24b229653c3dc852c690c7a24f673251",
            "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
            "paragraph_id": "para-be8c712a7e14ae2bfec5c0d673a1cb1e",
            "start": 19,
            "end": 35,
            "text": "site-43621652-08"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-a2a24d670fbc79b320fa25c3cd408fb0",
      "answer": "option-e2e8a311d97b4ed06fd6347e3ac69f7b",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-2274c3c61d84fc97d0e260ef050a4060",
            "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
            "paragraph_id": "para-2b347ed14abbdbdc3ae7071a747a1367",
            "start": 19,
            "end": 35,
            "text": "site-43621652-09"
          },
          {
            "id": "span-74cdcf4dec0e661a09c02535f797bef9",
            "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
            "paragraph_id": "para-6026e6a5feebdbbd3a2e52207e042878",
            "start": 0,
            "end": 78,
            "text": "The register lists site-43621652-00, site-43621652-01, site-43621652-alternate"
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
      "id": "passage-921eafb39bc20a99d25738b95480b996",
      "ordinal": 1,
      "target_band": "B2",
      "genre": "feature_article",
      "topic": "public services",
      "reading_purpose": "information_and_argument",
      "title": "site-43621652",
      "word_count": 748,
      "paragraphs": [
        {
          "id": "para-6026e6a5feebdbbd3a2e52207e042878",
          "text": "The register lists site-43621652-00, site-43621652-01, site-43621652-alternate. 4803913: During the second visit, each child received a card with a picture of the garden. 8085403: During the second visit, each child received a card with a picture of the garden. 7599001: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3889440 2305182 2277365 5795350 6308866 6896123 7374461 1104857 7569122 1823521 4053573 9206593 905771 6476707 6445012"
        },
        {
          "id": "para-6ac1578f3df609d23d9fc9de1ccd6ef2",
          "text": "The register lists site-43621652-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 368647: One director worried that changing the entrance would make the building harder to find. 3513442: During the second visit, each child received a card with a picture of the garden. 3392234: The new assistant was patient with callers and always let them explain what had happened. 4319940 972179"
        },
        {
          "id": "para-2ad42f77b33a59539f4e0d96fa2b6ddb",
          "text": "The register lists site-43621652-02. 9882115: Once the shelves were empty, people brought the books down to the tram stop together. 4701623: The manager cancelled the appointment and put the newspapers back on their original shelf. 1523198: Once the shelves were empty, people brought the books down to the tram stop together. 8229945 7384713 3553319 3893514 2004999 6422451 5398330 8494838 9335364 5432079 5081946 8924865 4102280 7445168 8788763 7472564 8987991"
        },
        {
          "id": "para-2066b8a7e66d69a5a35cc79cc99963f3",
          "text": "The register lists site-43621652-03. 6208099: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 5886867: The manager cancelled the appointment and put the newspapers back on their original shelf. 9294331: At first, the application arrived in a sealed envelope that someone left by the main door. 4877082 4647487 88584 6323236 8911519 6801013 6450030 681257 9589447 9239736 1133042 3538994 9056768 7101413 5053808 2904622"
        },
        {
          "id": "para-cb9d49b4a9d1b55bd2348323864d78dc",
          "text": "The register lists site-43621652-04. 262589: The group met without a formal chair, since nobody had offered to lead the discussion. 6897798: The manager cancelled the appointment and put the newspapers back on their original shelf. 4778842: Once the shelves were empty, people brought the books down to the tram stop together. 8529822 5718955 5348263 9754866 5402016 527039 8465189 7083525 8117523 7377438 1542661 1132916 2725131 3435374 7416207 3353075 6545166"
        },
        {
          "id": "para-7680f8a035d07f8681eedaed48acda09",
          "text": "The register lists site-43621652-05. 5492283: One director worried that changing the entrance would make the building harder to find. 947071: Before the holidays, the committee asked residents to write one observation on a postcard. 6600223: Once the shelves were empty, people brought the books down to the tram stop together. 5414126: The new assistant was patient with callers and always let them explain what had happened. 9948846 7822222"
        },
        {
          "id": "para-60352e7eb4291cd681ce9b3a362b3d8e",
          "text": "The register lists site-43621652-06. 2896046: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 1404678: People agreed to keep detailed records and come back before the end of the month. 7244063: After lunch, visitors could examine the notes next to the window near the staircase. 3605082 6641775 6184442 6313039 8033945 9814802 8054229 2806309 7500876 2822660 3653492 2816735 7008331 2731598 4905375 2201527 25325"
        },
        {
          "id": "para-67ea5d2a8bc114ebe951fd06b0e5de14",
          "text": "The register lists site-43621652-07. 679651: People agreed to keep detailed records and come back before the end of the month. 4191577: One director worried that changing the entrance would make the building harder to find. 4467054: After lunch, visitors could examine the notes next to the window near the staircase. 8098000: Before the holidays, the committee asked residents to write one observation on a postcard. 1121057 8781055 1893387"
        },
        {
          "id": "para-be8c712a7e14ae2bfec5c0d673a1cb1e",
          "text": "The register lists site-43621652-08. 7375539: At first, the application arrived in a sealed envelope that someone left by the main door. 1683488: A month earlier, these changes would have seemed impossible to everyone in the room. 3442769: When the rain stopped, the younger volunteers carried every box back inside. 8648412: At first, the application arrived in a sealed envelope that someone left by the main door. 2272999 7308863"
        },
        {
          "id": "para-2b347ed14abbdbdc3ae7071a747a1367",
          "text": "The register lists site-43621652-09. 1807213: The night staff disagreed with the decision and asked the director to leave the gate open. 5886001: Before the holidays, the committee asked residents to write one observation on a postcard. 158862: At first, the application arrived in a sealed envelope that someone left by the main door. 3087100 835436 4237938 3267337 6874708 4647913 3619177 3391338 7505863 7517484 8413286 5453656 8497357 6132620 8879142"
        },
        {
          "id": "para-41521b0f03c639f97fb7c55ae611e989",
          "text": "The register lists site-43621652-10. 4520379: The group met without a formal chair, since nobody had offered to lead the discussion. 5462805: The night staff disagreed with the decision and asked the director to leave the gate open. 153126: People agreed to keep detailed records and come back before the end of the month. 3593648 5958690 3856731 2913101 8706247 7691070 6732918 4957919 465067 6469352 3719414 3576974 9657989 4965942 307321"
        }
      ]
    }
  ],
  "allocation_slots": {
    "q-a-1": {
      "question_id": "unit-cd167640d350c8064bfa97a2c113e75f",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-2": {
      "question_id": "unit-600f8f310a6afaf1e74dc56fe96a11a1",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-3": {
      "question_id": "unit-db208f174cf0554ee6e62e1cafa4a871",
      "reading_operation": "Use surrounding language to determine the intended sense of a word or phrase."
    },
    "q-a-4": {
      "question_id": "unit-567104404ca3f389c302d85c9089025b",
      "reading_operation": "Resolve a referring expression or interpret a cohesive link."
    },
    "q-a-5": {
      "question_id": "unit-195ea8f83132ebaa0a331bb8b34139fd",
      "reading_operation": "Identify the main message or summarize the text as a whole."
    },
    "q-a-6": {
      "question_id": "unit-ec875b6007562febc8a2557fccb03f30",
      "reading_operation": "Derive a warranted implication from textual clues."
    },
    "q-a-7": {
      "question_id": "unit-7c28fe491dbdac2eae3a487a5d1ca6a4",
      "reading_operation": "Explain the relationship between a claim, reason, and evidence using the text."
    },
    "q-a-8": {
      "question_id": "unit-b1d60bfa9f3583830ceaa065b96bb00d",
      "reading_operation": "Identify the function, order, or relationship of parts of the discourse."
    },
    "q-a-9": {
      "question_id": "unit-2d55c0eca012752148ff0e83d452f9f5",
      "reading_operation": "Identify the author's position or communicative intent from textual evidence."
    },
    "q-a-10": {
      "question_id": "unit-a2a24d670fbc79b320fa25c3cd408fb0",
      "reading_operation": "Integrate information from separated parts of the same passage into a single supported interpretation."
    }
  }
}
```

## Reviews

### 2026-12-31 04:29:15 +0330 · answer_semantics · operation-started

[Event 48](events/000048-20261231-042915+0330-answer_semantics-operation-started.json)

```
{
  "module_id": "d24c2750-2f10-44a8-93d4-f4cd7cfdf29c",
  "operation": "review",
  "request": {
    "segment": "answer_semantics",
    "passage_version": "ab38c43130fdd3c589ef6ce6578d6e5b8082a1169de568350766e4ec79ee3ec5",
    "title": "site-43621652",
    "passage": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 79,
        "text": "The register lists site-43621652-00, site-43621652-01, site-43621652-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 80,
        "end": 170,
        "text": "4803913: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 171,
        "end": 261,
        "text": "8085403: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 262,
        "end": 362,
        "text": "7599001: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 363,
        "end": 481,
        "text": "3889440 2305182 2277365 5795350 6308866 6896123 7374461 1104857 7569122 1823521 4053573 9206593 905771 6476707 6445012"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 36,
        "text": "The register lists site-43621652-03."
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
        "end": 215,
        "text": "368647: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 216,
        "end": 306,
        "text": "3513442: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 307,
        "end": 405,
        "text": "3392234: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 406,
        "end": 420,
        "text": "4319940 972179"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 36,
        "text": "The register lists site-43621652-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 37,
        "end": 131,
        "text": "9882115: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 132,
        "end": 231,
        "text": "4701623: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 232,
        "end": 326,
        "text": "1523198: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 327,
        "end": 462,
        "text": "8229945 7384713 3553319 3893514 2004999 6422451 5398330 8494838 9335364 5432079 5081946 8924865 4102280 7445168 8788763 7472564 8987991"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 36,
        "text": "The register lists site-43621652-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 37,
        "end": 135,
        "text": "6208099: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 136,
        "end": 235,
        "text": "5886867: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 236,
        "end": 335,
        "text": "9294331: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 336,
        "end": 460,
        "text": "4877082 4647487 88584 6323236 8911519 6801013 6450030 681257 9589447 9239736 1133042 3538994 9056768 7101413 5053808 2904622"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 36,
        "text": "The register lists site-43621652-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 37,
        "end": 131,
        "text": "262589: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 132,
        "end": 231,
        "text": "6897798: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 232,
        "end": 326,
        "text": "4778842: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 327,
        "end": 461,
        "text": "8529822 5718955 5348263 9754866 5402016 527039 8465189 7083525 8117523 7377438 1542661 1132916 2725131 3435374 7416207 3353075 6545166"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 36,
        "text": "The register lists site-43621652-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 37,
        "end": 133,
        "text": "5492283: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 134,
        "end": 232,
        "text": "947071: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 233,
        "end": 327,
        "text": "6600223: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 328,
        "end": 426,
        "text": "5414126: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "f6",
        "paragraph": "f",
        "start": 427,
        "end": 442,
        "text": "9948846 7822222"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 36,
        "text": "The register lists site-43621652-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 37,
        "end": 135,
        "text": "2896046: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 136,
        "end": 226,
        "text": "1404678: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 227,
        "end": 320,
        "text": "7244063: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 321,
        "end": 454,
        "text": "3605082 6641775 6184442 6313039 8033945 9814802 8054229 2806309 7500876 2822660 3653492 2816735 7008331 2731598 4905375 2201527 25325"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 36,
        "text": "The register lists site-43621652-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 37,
        "end": 126,
        "text": "679651: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 127,
        "end": 223,
        "text": "4191577: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 224,
        "end": 317,
        "text": "4467054: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 318,
        "end": 417,
        "text": "8098000: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "start": 418,
        "end": 441,
        "text": "1121057 8781055 1893387"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 36,
        "text": "The register lists site-43621652-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 37,
        "end": 136,
        "text": "7375539: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 137,
        "end": 230,
        "text": "1683488: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 231,
        "end": 316,
        "text": "3442769: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 317,
        "end": 416,
        "text": "8648412: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "start": 417,
        "end": 432,
        "text": "2272999 7308863"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "start": 0,
        "end": 36,
        "text": "The register lists site-43621652-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "start": 37,
        "end": 136,
        "text": "1807213: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "start": 137,
        "end": 236,
        "text": "5886001: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "start": 237,
        "end": 335,
        "text": "158862: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "start": 336,
        "end": 454,
        "text": "3087100 835436 4237938 3267337 6874708 4647913 3619177 3391338 7505863 7517484 8413286 5453656 8497357 6132620 8879142"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "start": 0,
        "end": 36,
        "text": "The register lists site-43621652-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "start": 37,
        "end": 132,
        "text": "4520379: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "start": 133,
        "end": 232,
        "text": "5462805: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "start": 233,
        "end": 322,
        "text": "153126: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "start": 323,
        "end": 440,
        "text": "3593648 5958690 3856731 2913101 8706247 7691070 6732918 4957919 465067 6469352 3719414 3576974 9657989 4965942 307321"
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
        "prompt": "What site-43621652 detail appears at number 5?",
        "options": [
          {
            "id": "option-405e86d5b6a806f7d83436ed865620de",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-856062ec5961955f9deae0e23e5898b8",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-9a358d749daef388b8b278496d7311a6",
            "text": "Detail 5 choice a with different wording"
          },
          {
            "id": "option-f415ffb5055cc51dcb5f59917c99b7b9",
            "text": "Detail 5 choice d"
          }
        ],
        "keyed_option": {
          "id": "option-9a358d749daef388b8b278496d7311a6",
          "text": "Detail 5 choice a with different wording"
        },
        "keyed_answer": "option-9a358d749daef388b8b278496d7311a6",
        "approved_answer": "Detail 5 choice a",
        "evidence_identifiers": [
          "e1",
          "g1"
        ],
        "authored_evidence": [
          {
            "id": "span-bc180656c74b16364874233afd5bec18",
            "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
            "paragraph_id": "para-cb9d49b4a9d1b55bd2348323864d78dc",
            "paragraph_ref": "e",
            "sentence_ids": [
              "e1"
            ],
            "start": 19,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "site-43621652-04"
          },
          {
            "id": "span-af05815520e74c8f612e4239ad29eade",
            "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
            "paragraph_id": "para-60352e7eb4291cd681ce9b3a362b3d8e",
            "paragraph_ref": "g",
            "sentence_ids": [
              "g1"
            ],
            "start": 0,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "The register lists site-43621652-06"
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

### 2026-12-31 04:29:15 +0330 · answer_semantics · decoded-response

[Event 49](events/000049-20261231-042915+0330-answer_semantics-decoded-response.json)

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

### 2026-12-31 04:29:15 +0330 · answer_semantics · validated-response

[Event 50](events/000050-20261231-042915+0330-answer_semantics-validated-response.json)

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

### 2026-12-31 04:29:16 +0330 · rejection_adjudication · adjudication-request

[Event 53](events/000053-20261231-042916+0330-rejection_adjudication-adjudication-request.json)

```
{
  "segment": "rejection_adjudication",
  "adjudication_policy_version": 1,
  "passage_version": "ab38c43130fdd3c589ef6ce6578d6e5b8082a1169de568350766e4ec79ee3ec5",
  "title": "site-43621652",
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
      "text": "The register lists site-43621652-00, site-43621652-01, site-43621652-alternate."
    },
    {
      "id": "a2",
      "paragraph": "a",
      "start": 80,
      "end": 170,
      "text": "4803913: During the second visit, each child received a card with a picture of the garden."
    },
    {
      "id": "a3",
      "paragraph": "a",
      "start": 171,
      "end": 261,
      "text": "8085403: During the second visit, each child received a card with a picture of the garden."
    },
    {
      "id": "a4",
      "paragraph": "a",
      "start": 262,
      "end": 362,
      "text": "7599001: Several neighbours hoped to share the equipment, although the old timetable made that hard."
    },
    {
      "id": "a5",
      "paragraph": "a",
      "start": 363,
      "end": 481,
      "text": "3889440 2305182 2277365 5795350 6308866 6896123 7374461 1104857 7569122 1823521 4053573 9206593 905771 6476707 6445012"
    },
    {
      "id": "b1",
      "paragraph": "b",
      "start": 0,
      "end": 36,
      "text": "The register lists site-43621652-03."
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
      "end": 215,
      "text": "368647: One director worried that changing the entrance would make the building harder to find."
    },
    {
      "id": "b5",
      "paragraph": "b",
      "start": 216,
      "end": 306,
      "text": "3513442: During the second visit, each child received a card with a picture of the garden."
    },
    {
      "id": "b6",
      "paragraph": "b",
      "start": 307,
      "end": 405,
      "text": "3392234: The new assistant was patient with callers and always let them explain what had happened."
    },
    {
      "id": "b7",
      "paragraph": "b",
      "start": 406,
      "end": 420,
      "text": "4319940 972179"
    },
    {
      "id": "c1",
      "paragraph": "c",
      "start": 0,
      "end": 36,
      "text": "The register lists site-43621652-02."
    },
    {
      "id": "c2",
      "paragraph": "c",
      "start": 37,
      "end": 131,
      "text": "9882115: Once the shelves were empty, people brought the books down to the tram stop together."
    },
    {
      "id": "c3",
      "paragraph": "c",
      "start": 132,
      "end": 231,
      "text": "4701623: The manager cancelled the appointment and put the newspapers back on their original shelf."
    },
    {
      "id": "c4",
      "paragraph": "c",
      "start": 232,
      "end": 326,
      "text": "1523198: Once the shelves were empty, people brought the books down to the tram stop together."
    },
    {
      "id": "c5",
      "paragraph": "c",
      "start": 327,
      "end": 462,
      "text": "8229945 7384713 3553319 3893514 2004999 6422451 5398330 8494838 9335364 5432079 5081946 8924865 4102280 7445168 8788763 7472564 8987991"
    },
    {
      "id": "d1",
      "paragraph": "d",
      "start": 0,
      "end": 36,
      "text": "The register lists site-43621652-03."
    },
    {
      "id": "d2",
      "paragraph": "d",
      "start": 37,
      "end": 135,
      "text": "6208099: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
    },
    {
      "id": "d3",
      "paragraph": "d",
      "start": 136,
      "end": 235,
      "text": "5886867: The manager cancelled the appointment and put the newspapers back on their original shelf."
    },
    {
      "id": "d4",
      "paragraph": "d",
      "start": 236,
      "end": 335,
      "text": "9294331: At first, the application arrived in a sealed envelope that someone left by the main door."
    },
    {
      "id": "d5",
      "paragraph": "d",
      "start": 336,
      "end": 460,
      "text": "4877082 4647487 88584 6323236 8911519 6801013 6450030 681257 9589447 9239736 1133042 3538994 9056768 7101413 5053808 2904622"
    },
    {
      "id": "e1",
      "paragraph": "e",
      "start": 0,
      "end": 36,
      "text": "The register lists site-43621652-04."
    },
    {
      "id": "e2",
      "paragraph": "e",
      "start": 37,
      "end": 131,
      "text": "262589: The group met without a formal chair, since nobody had offered to lead the discussion."
    },
    {
      "id": "e3",
      "paragraph": "e",
      "start": 132,
      "end": 231,
      "text": "6897798: The manager cancelled the appointment and put the newspapers back on their original shelf."
    },
    {
      "id": "e4",
      "paragraph": "e",
      "start": 232,
      "end": 326,
      "text": "4778842: Once the shelves were empty, people brought the books down to the tram stop together."
    },
    {
      "id": "e5",
      "paragraph": "e",
      "start": 327,
      "end": 461,
      "text": "8529822 5718955 5348263 9754866 5402016 527039 8465189 7083525 8117523 7377438 1542661 1132916 2725131 3435374 7416207 3353075 6545166"
    },
    {
      "id": "f1",
      "paragraph": "f",
      "start": 0,
      "end": 36,
      "text": "The register lists site-43621652-05."
    },
    {
      "id": "f2",
      "paragraph": "f",
      "start": 37,
      "end": 133,
      "text": "5492283: One director worried that changing the entrance would make the building harder to find."
    },
    {
      "id": "f3",
      "paragraph": "f",
      "start": 134,
      "end": 232,
      "text": "947071: Before the holidays, the committee asked residents to write one observation on a postcard."
    },
    {
      "id": "f4",
      "paragraph": "f",
      "start": 233,
      "end": 327,
      "text": "6600223: Once the shelves were empty, people brought the books down to the tram stop together."
    },
    {
      "id": "f5",
      "paragraph": "f",
      "start": 328,
      "end": 426,
      "text": "5414126: The new assistant was patient with callers and always let them explain what had happened."
    },
    {
      "id": "f6",
      "paragraph": "f",
      "start": 427,
      "end": 442,
      "text": "9948846 7822222"
    },
    {
      "id": "g1",
      "paragraph": "g",
      "start": 0,
      "end": 36,
      "text": "The register lists site-43621652-06."
    },
    {
      "id": "g2",
      "paragraph": "g",
      "start": 37,
      "end": 135,
      "text": "2896046: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
    },
    {
      "id": "g3",
      "paragraph": "g",
      "start": 136,
      "end": 226,
      "text": "1404678: People agreed to keep detailed records and come back before the end of the month."
    },
    {
      "id": "g4",
      "paragraph": "g",
      "start": 227,
      "end": 320,
      "text": "7244063: After lunch, visitors could examine the notes next to the window near the staircase."
    },
    {
      "id": "g5",
      "paragraph": "g",
      "start": 321,
      "end": 454,
      "text": "3605082 6641775 6184442 6313039 8033945 9814802 8054229 2806309 7500876 2822660 3653492 2816735 7008331 2731598 4905375 2201527 25325"
    },
    {
      "id": "h1",
      "paragraph": "h",
      "start": 0,
      "end": 36,
      "text": "The register lists site-43621652-07."
    },
    {
      "id": "h2",
      "paragraph": "h",
      "start": 37,
      "end": 126,
      "text": "679651: People agreed to keep detailed records and come back before the end of the month."
    },
    {
      "id": "h3",
      "paragraph": "h",
      "start": 127,
      "end": 223,
      "text": "4191577: One director worried that changing the entrance would make the building harder to find."
    },
    {
      "id": "h4",
      "paragraph": "h",
      "start": 224,
      "end": 317,
      "text": "4467054: After lunch, visitors could examine the notes next to the window near the staircase."
    },
    {
      "id": "h5",
      "paragraph": "h",
      "start": 318,
      "end": 417,
      "text": "8098000: Before the holidays, the committee asked residents to write one observation on a postcard."
    },
    {
      "id": "h6",
      "paragraph": "h",
      "start": 418,
      "end": 441,
      "text": "1121057 8781055 1893387"
    },
    {
      "id": "i1",
      "paragraph": "i",
      "start": 0,
      "end": 36,
      "text": "The register lists site-43621652-08."
    },
    {
      "id": "i2",
      "paragraph": "i",
      "start": 37,
      "end": 136,
      "text": "7375539: At first, the application arrived in a sealed envelope that someone left by the main door."
    },
    {
      "id": "i3",
      "paragraph": "i",
      "start": 137,
      "end": 230,
      "text": "1683488: A month earlier, these changes would have seemed impossible to everyone in the room."
    },
    {
      "id": "i4",
      "paragraph": "i",
      "start": 231,
      "end": 316,
      "text": "3442769: When the rain stopped, the younger volunteers carried every box back inside."
    },
    {
      "id": "i5",
      "paragraph": "i",
      "start": 317,
      "end": 416,
      "text": "8648412: At first, the application arrived in a sealed envelope that someone left by the main door."
    },
    {
      "id": "i6",
      "paragraph": "i",
      "start": 417,
      "end": 432,
      "text": "2272999 7308863"
    },
    {
      "id": "j1",
      "paragraph": "j",
      "start": 0,
      "end": 36,
      "text": "The register lists site-43621652-09."
    },
    {
      "id": "j2",
      "paragraph": "j",
      "start": 37,
      "end": 136,
      "text": "1807213: The night staff disagreed with the decision and asked the director to leave the gate open."
    },
    {
      "id": "j3",
      "paragraph": "j",
      "start": 137,
      "end": 236,
      "text": "5886001: Before the holidays, the committee asked residents to write one observation on a postcard."
    },
    {
      "id": "j4",
      "paragraph": "j",
      "start": 237,
      "end": 335,
      "text": "158862: At first, the application arrived in a sealed envelope that someone left by the main door."
    },
    {
      "id": "j5",
      "paragraph": "j",
      "start": 336,
      "end": 454,
      "text": "3087100 835436 4237938 3267337 6874708 4647913 3619177 3391338 7505863 7517484 8413286 5453656 8497357 6132620 8879142"
    },
    {
      "id": "k1",
      "paragraph": "k",
      "start": 0,
      "end": 36,
      "text": "The register lists site-43621652-10."
    },
    {
      "id": "k2",
      "paragraph": "k",
      "start": 37,
      "end": 132,
      "text": "4520379: The group met without a formal chair, since nobody had offered to lead the discussion."
    },
    {
      "id": "k3",
      "paragraph": "k",
      "start": 133,
      "end": 232,
      "text": "5462805: The night staff disagreed with the decision and asked the director to leave the gate open."
    },
    {
      "id": "k4",
      "paragraph": "k",
      "start": 233,
      "end": 322,
      "text": "153126: People agreed to keep detailed records and come back before the end of the month."
    },
    {
      "id": "k5",
      "paragraph": "k",
      "start": 323,
      "end": 440,
      "text": "3593648 5958690 3856731 2913101 8706247 7691070 6732918 4957919 465067 6469352 3719414 3576974 9657989 4965942 307321"
    }
  ],
  "rejections": [
    {
      "id": "45ed58fdd9a13bcc8476c25575c3d02b0c47ff8b6bd755414779c8ea94aa3c64",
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
          "prompt": "What site-43621652 detail appears at number 5?",
          "options": [
            {
              "id": "option-405e86d5b6a806f7d83436ed865620de",
              "text": "Detail 5 choice b"
            },
            {
              "id": "option-856062ec5961955f9deae0e23e5898b8",
              "text": "Detail 5 choice c"
            },
            {
              "id": "option-9a358d749daef388b8b278496d7311a6",
              "text": "Detail 5 choice a with different wording"
            },
            {
              "id": "option-f415ffb5055cc51dcb5f59917c99b7b9",
              "text": "Detail 5 choice d"
            }
          ],
          "keyed_option": {
            "id": "option-9a358d749daef388b8b278496d7311a6",
            "text": "Detail 5 choice a with different wording"
          },
          "keyed_answer": "option-9a358d749daef388b8b278496d7311a6",
          "approved_answer": "Detail 5 choice a",
          "evidence_identifiers": [
            "e1",
            "g1"
          ],
          "authored_evidence": [
            {
              "id": "span-bc180656c74b16364874233afd5bec18",
              "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
              "paragraph_id": "para-cb9d49b4a9d1b55bd2348323864d78dc",
              "paragraph_ref": "e",
              "sentence_ids": [
                "e1"
              ],
              "start": 19,
              "end": 35,
              "offset_unit": "paragraph_character",
              "text": "site-43621652-04"
            },
            {
              "id": "span-af05815520e74c8f612e4239ad29eade",
              "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
              "paragraph_id": "para-60352e7eb4291cd681ce9b3a362b3d8e",
              "paragraph_ref": "g",
              "sentence_ids": [
                "g1"
              ],
              "start": 0,
              "end": 35,
              "offset_unit": "paragraph_character",
              "text": "The register lists site-43621652-06"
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
          "prompt": "What site-43621652 detail appears at number 5?",
          "options": [
            {
              "id": "option-405e86d5b6a806f7d83436ed865620de",
              "text": "Detail 5 choice b"
            },
            {
              "id": "option-856062ec5961955f9deae0e23e5898b8",
              "text": "Detail 5 choice c"
            },
            {
              "id": "option-9a358d749daef388b8b278496d7311a6",
              "text": "Detail 5 choice a with different wording"
            },
            {
              "id": "option-f415ffb5055cc51dcb5f59917c99b7b9",
              "text": "Detail 5 choice d"
            }
          ],
          "keyed_option": {
            "id": "option-9a358d749daef388b8b278496d7311a6",
            "text": "Detail 5 choice a with different wording"
          },
          "keyed_answer": "option-9a358d749daef388b8b278496d7311a6",
          "approved_answer": "Detail 5 choice a",
          "evidence_identifiers": [
            "e1",
            "g1"
          ],
          "authored_evidence": [
            {
              "id": "span-bc180656c74b16364874233afd5bec18",
              "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
              "paragraph_id": "para-cb9d49b4a9d1b55bd2348323864d78dc",
              "paragraph_ref": "e",
              "sentence_ids": [
                "e1"
              ],
              "start": 19,
              "end": 35,
              "offset_unit": "paragraph_character",
              "text": "site-43621652-04"
            },
            {
              "id": "span-af05815520e74c8f612e4239ad29eade",
              "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
              "paragraph_id": "para-60352e7eb4291cd681ce9b3a362b3d8e",
              "paragraph_ref": "g",
              "sentence_ids": [
                "g1"
              ],
              "start": 0,
              "end": 35,
              "offset_unit": "paragraph_character",
              "text": "The register lists site-43621652-06"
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
        "prompt": "What site-43621652 detail appears at number 5?",
        "options": [
          {
            "id": "option-405e86d5b6a806f7d83436ed865620de",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-856062ec5961955f9deae0e23e5898b8",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-9a358d749daef388b8b278496d7311a6",
            "text": "Detail 5 choice a with different wording"
          },
          {
            "id": "option-f415ffb5055cc51dcb5f59917c99b7b9",
            "text": "Detail 5 choice d"
          }
        ],
        "keyed_option": {
          "id": "option-9a358d749daef388b8b278496d7311a6",
          "text": "Detail 5 choice a with different wording"
        },
        "keyed_answer": "option-9a358d749daef388b8b278496d7311a6",
        "approved_answer": "Detail 5 choice a",
        "evidence_identifiers": [
          "e1",
          "g1"
        ],
        "authored_evidence": [
          {
            "id": "span-bc180656c74b16364874233afd5bec18",
            "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
            "paragraph_id": "para-cb9d49b4a9d1b55bd2348323864d78dc",
            "paragraph_ref": "e",
            "sentence_ids": [
              "e1"
            ],
            "start": 19,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "site-43621652-04"
          },
          {
            "id": "span-af05815520e74c8f612e4239ad29eade",
            "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
            "paragraph_id": "para-60352e7eb4291cd681ce9b3a362b3d8e",
            "paragraph_ref": "g",
            "sentence_ids": [
              "g1"
            ],
            "start": 0,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "The register lists site-43621652-06"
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

### 2026-12-31 04:29:16 +0330 · rejection_adjudication · operation-started

[Event 54](events/000054-20261231-042916+0330-rejection_adjudication-operation-started.json)

```
{
  "module_id": "d24c2750-2f10-44a8-93d4-f4cd7cfdf29c",
  "operation": "review",
  "request": {
    "segment": "rejection_adjudication",
    "adjudication_policy_version": 1,
    "passage_version": "ab38c43130fdd3c589ef6ce6578d6e5b8082a1169de568350766e4ec79ee3ec5",
    "title": "site-43621652",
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
        "text": "The register lists site-43621652-00, site-43621652-01, site-43621652-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 80,
        "end": 170,
        "text": "4803913: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 171,
        "end": 261,
        "text": "8085403: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 262,
        "end": 362,
        "text": "7599001: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 363,
        "end": 481,
        "text": "3889440 2305182 2277365 5795350 6308866 6896123 7374461 1104857 7569122 1823521 4053573 9206593 905771 6476707 6445012"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 36,
        "text": "The register lists site-43621652-03."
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
        "end": 215,
        "text": "368647: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 216,
        "end": 306,
        "text": "3513442: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 307,
        "end": 405,
        "text": "3392234: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 406,
        "end": 420,
        "text": "4319940 972179"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 36,
        "text": "The register lists site-43621652-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 37,
        "end": 131,
        "text": "9882115: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 132,
        "end": 231,
        "text": "4701623: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 232,
        "end": 326,
        "text": "1523198: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 327,
        "end": 462,
        "text": "8229945 7384713 3553319 3893514 2004999 6422451 5398330 8494838 9335364 5432079 5081946 8924865 4102280 7445168 8788763 7472564 8987991"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 36,
        "text": "The register lists site-43621652-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 37,
        "end": 135,
        "text": "6208099: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 136,
        "end": 235,
        "text": "5886867: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 236,
        "end": 335,
        "text": "9294331: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 336,
        "end": 460,
        "text": "4877082 4647487 88584 6323236 8911519 6801013 6450030 681257 9589447 9239736 1133042 3538994 9056768 7101413 5053808 2904622"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 36,
        "text": "The register lists site-43621652-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 37,
        "end": 131,
        "text": "262589: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 132,
        "end": 231,
        "text": "6897798: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 232,
        "end": 326,
        "text": "4778842: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 327,
        "end": 461,
        "text": "8529822 5718955 5348263 9754866 5402016 527039 8465189 7083525 8117523 7377438 1542661 1132916 2725131 3435374 7416207 3353075 6545166"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 36,
        "text": "The register lists site-43621652-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 37,
        "end": 133,
        "text": "5492283: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 134,
        "end": 232,
        "text": "947071: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 233,
        "end": 327,
        "text": "6600223: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 328,
        "end": 426,
        "text": "5414126: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "f6",
        "paragraph": "f",
        "start": 427,
        "end": 442,
        "text": "9948846 7822222"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 36,
        "text": "The register lists site-43621652-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 37,
        "end": 135,
        "text": "2896046: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 136,
        "end": 226,
        "text": "1404678: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 227,
        "end": 320,
        "text": "7244063: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 321,
        "end": 454,
        "text": "3605082 6641775 6184442 6313039 8033945 9814802 8054229 2806309 7500876 2822660 3653492 2816735 7008331 2731598 4905375 2201527 25325"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 36,
        "text": "The register lists site-43621652-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 37,
        "end": 126,
        "text": "679651: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 127,
        "end": 223,
        "text": "4191577: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 224,
        "end": 317,
        "text": "4467054: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 318,
        "end": 417,
        "text": "8098000: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "start": 418,
        "end": 441,
        "text": "1121057 8781055 1893387"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 36,
        "text": "The register lists site-43621652-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 37,
        "end": 136,
        "text": "7375539: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 137,
        "end": 230,
        "text": "1683488: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 231,
        "end": 316,
        "text": "3442769: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 317,
        "end": 416,
        "text": "8648412: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "start": 417,
        "end": 432,
        "text": "2272999 7308863"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "start": 0,
        "end": 36,
        "text": "The register lists site-43621652-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "start": 37,
        "end": 136,
        "text": "1807213: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "start": 137,
        "end": 236,
        "text": "5886001: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "start": 237,
        "end": 335,
        "text": "158862: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "start": 336,
        "end": 454,
        "text": "3087100 835436 4237938 3267337 6874708 4647913 3619177 3391338 7505863 7517484 8413286 5453656 8497357 6132620 8879142"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "start": 0,
        "end": 36,
        "text": "The register lists site-43621652-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "start": 37,
        "end": 132,
        "text": "4520379: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "start": 133,
        "end": 232,
        "text": "5462805: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "start": 233,
        "end": 322,
        "text": "153126: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "start": 323,
        "end": 440,
        "text": "3593648 5958690 3856731 2913101 8706247 7691070 6732918 4957919 465067 6469352 3719414 3576974 9657989 4965942 307321"
      }
    ],
    "rejections": [
      {
        "id": "45ed58fdd9a13bcc8476c25575c3d02b0c47ff8b6bd755414779c8ea94aa3c64",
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
            "prompt": "What site-43621652 detail appears at number 5?",
            "options": [
              {
                "id": "option-405e86d5b6a806f7d83436ed865620de",
                "text": "Detail 5 choice b"
              },
              {
                "id": "option-856062ec5961955f9deae0e23e5898b8",
                "text": "Detail 5 choice c"
              },
              {
                "id": "option-9a358d749daef388b8b278496d7311a6",
                "text": "Detail 5 choice a with different wording"
              },
              {
                "id": "option-f415ffb5055cc51dcb5f59917c99b7b9",
                "text": "Detail 5 choice d"
              }
            ],
            "keyed_option": {
              "id": "option-9a358d749daef388b8b278496d7311a6",
              "text": "Detail 5 choice a with different wording"
            },
            "keyed_answer": "option-9a358d749daef388b8b278496d7311a6",
            "approved_answer": "Detail 5 choice a",
            "evidence_identifiers": [
              "e1",
              "g1"
            ],
            "authored_evidence": [
              {
                "id": "span-bc180656c74b16364874233afd5bec18",
                "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
                "paragraph_id": "para-cb9d49b4a9d1b55bd2348323864d78dc",
                "paragraph_ref": "e",
                "sentence_ids": [
                  "e1"
                ],
                "start": 19,
                "end": 35,
                "offset_unit": "paragraph_character",
                "text": "site-43621652-04"
              },
              {
                "id": "span-af05815520e74c8f612e4239ad29eade",
                "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
                "paragraph_id": "para-60352e7eb4291cd681ce9b3a362b3d8e",
                "paragraph_ref": "g",
                "sentence_ids": [
                  "g1"
                ],
                "start": 0,
                "end": 35,
                "offset_unit": "paragraph_character",
                "text": "The register lists site-43621652-06"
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
            "prompt": "What site-43621652 detail appears at number 5?",
            "options": [
              {
                "id": "option-405e86d5b6a806f7d83436ed865620de",
                "text": "Detail 5 choice b"
              },
              {
                "id": "option-856062ec5961955f9deae0e23e5898b8",
                "text": "Detail 5 choice c"
              },
              {
                "id": "option-9a358d749daef388b8b278496d7311a6",
                "text": "Detail 5 choice a with different wording"
              },
              {
                "id": "option-f415ffb5055cc51dcb5f59917c99b7b9",
                "text": "Detail 5 choice d"
              }
            ],
            "keyed_option": {
              "id": "option-9a358d749daef388b8b278496d7311a6",
              "text": "Detail 5 choice a with different wording"
            },
            "keyed_answer": "option-9a358d749daef388b8b278496d7311a6",
            "approved_answer": "Detail 5 choice a",
            "evidence_identifiers": [
              "e1",
              "g1"
            ],
            "authored_evidence": [
              {
                "id": "span-bc180656c74b16364874233afd5bec18",
                "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
                "paragraph_id": "para-cb9d49b4a9d1b55bd2348323864d78dc",
                "paragraph_ref": "e",
                "sentence_ids": [
                  "e1"
                ],
                "start": 19,
                "end": 35,
                "offset_unit": "paragraph_character",
                "text": "site-43621652-04"
              },
              {
                "id": "span-af05815520e74c8f612e4239ad29eade",
                "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
                "paragraph_id": "para-60352e7eb4291cd681ce9b3a362b3d8e",
                "paragraph_ref": "g",
                "sentence_ids": [
                  "g1"
                ],
                "start": 0,
                "end": 35,
                "offset_unit": "paragraph_character",
                "text": "The register lists site-43621652-06"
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
          "prompt": "What site-43621652 detail appears at number 5?",
          "options": [
            {
              "id": "option-405e86d5b6a806f7d83436ed865620de",
              "text": "Detail 5 choice b"
            },
            {
              "id": "option-856062ec5961955f9deae0e23e5898b8",
              "text": "Detail 5 choice c"
            },
            {
              "id": "option-9a358d749daef388b8b278496d7311a6",
              "text": "Detail 5 choice a with different wording"
            },
            {
              "id": "option-f415ffb5055cc51dcb5f59917c99b7b9",
              "text": "Detail 5 choice d"
            }
          ],
          "keyed_option": {
            "id": "option-9a358d749daef388b8b278496d7311a6",
            "text": "Detail 5 choice a with different wording"
          },
          "keyed_answer": "option-9a358d749daef388b8b278496d7311a6",
          "approved_answer": "Detail 5 choice a",
          "evidence_identifiers": [
            "e1",
            "g1"
          ],
          "authored_evidence": [
            {
              "id": "span-bc180656c74b16364874233afd5bec18",
              "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
              "paragraph_id": "para-cb9d49b4a9d1b55bd2348323864d78dc",
              "paragraph_ref": "e",
              "sentence_ids": [
                "e1"
              ],
              "start": 19,
              "end": 35,
              "offset_unit": "paragraph_character",
              "text": "site-43621652-04"
            },
            {
              "id": "span-af05815520e74c8f612e4239ad29eade",
              "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
              "paragraph_id": "para-60352e7eb4291cd681ce9b3a362b3d8e",
              "paragraph_ref": "g",
              "sentence_ids": [
                "g1"
              ],
              "start": 0,
              "end": 35,
              "offset_unit": "paragraph_character",
              "text": "The register lists site-43621652-06"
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

### 2026-12-31 04:29:16 +0330 · rejection_adjudication · decoded-response

[Event 55](events/000055-20261231-042916+0330-rejection_adjudication-decoded-response.json)

```
{
  "verdicts": [
    {
      "id": "45ed58fdd9a13bcc8476c25575c3d02b0c47ff8b6bd755414779c8ea94aa3c64",
      "verdict": "ambiguous",
      "evidence": [],
      "explanation": "No adjudication is recorded for this fixture rejection."
    }
  ]
}
```

### 2026-12-31 04:29:16 +0330 · rejection_adjudication · validated-response

[Event 56](events/000056-20261231-042916+0330-rejection_adjudication-validated-response.json)

```
{
  "verdicts": [
    {
      "id": "45ed58fdd9a13bcc8476c25575c3d02b0c47ff8b6bd755414779c8ea94aa3c64",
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

### 2026-12-31 04:29:16 +0330 · rejection_adjudication · adjudication-verdict

[Event 58](events/000058-20261231-042916+0330-rejection_adjudication-adjudication-verdict.json)

```
{
  "request": {
    "id": "45ed58fdd9a13bcc8476c25575c3d02b0c47ff8b6bd755414779c8ea94aa3c64",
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
        "prompt": "What site-43621652 detail appears at number 5?",
        "options": [
          {
            "id": "option-405e86d5b6a806f7d83436ed865620de",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-856062ec5961955f9deae0e23e5898b8",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-9a358d749daef388b8b278496d7311a6",
            "text": "Detail 5 choice a with different wording"
          },
          {
            "id": "option-f415ffb5055cc51dcb5f59917c99b7b9",
            "text": "Detail 5 choice d"
          }
        ],
        "keyed_option": {
          "id": "option-9a358d749daef388b8b278496d7311a6",
          "text": "Detail 5 choice a with different wording"
        },
        "keyed_answer": "option-9a358d749daef388b8b278496d7311a6",
        "approved_answer": "Detail 5 choice a",
        "evidence_identifiers": [
          "e1",
          "g1"
        ],
        "authored_evidence": [
          {
            "id": "span-bc180656c74b16364874233afd5bec18",
            "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
            "paragraph_id": "para-cb9d49b4a9d1b55bd2348323864d78dc",
            "paragraph_ref": "e",
            "sentence_ids": [
              "e1"
            ],
            "start": 19,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "site-43621652-04"
          },
          {
            "id": "span-af05815520e74c8f612e4239ad29eade",
            "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
            "paragraph_id": "para-60352e7eb4291cd681ce9b3a362b3d8e",
            "paragraph_ref": "g",
            "sentence_ids": [
              "g1"
            ],
            "start": 0,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "The register lists site-43621652-06"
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
        "prompt": "What site-43621652 detail appears at number 5?",
        "options": [
          {
            "id": "option-405e86d5b6a806f7d83436ed865620de",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-856062ec5961955f9deae0e23e5898b8",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-9a358d749daef388b8b278496d7311a6",
            "text": "Detail 5 choice a with different wording"
          },
          {
            "id": "option-f415ffb5055cc51dcb5f59917c99b7b9",
            "text": "Detail 5 choice d"
          }
        ],
        "keyed_option": {
          "id": "option-9a358d749daef388b8b278496d7311a6",
          "text": "Detail 5 choice a with different wording"
        },
        "keyed_answer": "option-9a358d749daef388b8b278496d7311a6",
        "approved_answer": "Detail 5 choice a",
        "evidence_identifiers": [
          "e1",
          "g1"
        ],
        "authored_evidence": [
          {
            "id": "span-bc180656c74b16364874233afd5bec18",
            "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
            "paragraph_id": "para-cb9d49b4a9d1b55bd2348323864d78dc",
            "paragraph_ref": "e",
            "sentence_ids": [
              "e1"
            ],
            "start": 19,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "site-43621652-04"
          },
          {
            "id": "span-af05815520e74c8f612e4239ad29eade",
            "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
            "paragraph_id": "para-60352e7eb4291cd681ce9b3a362b3d8e",
            "paragraph_ref": "g",
            "sentence_ids": [
              "g1"
            ],
            "start": 0,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "The register lists site-43621652-06"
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
      "prompt": "What site-43621652 detail appears at number 5?",
      "options": [
        {
          "id": "option-405e86d5b6a806f7d83436ed865620de",
          "text": "Detail 5 choice b"
        },
        {
          "id": "option-856062ec5961955f9deae0e23e5898b8",
          "text": "Detail 5 choice c"
        },
        {
          "id": "option-9a358d749daef388b8b278496d7311a6",
          "text": "Detail 5 choice a with different wording"
        },
        {
          "id": "option-f415ffb5055cc51dcb5f59917c99b7b9",
          "text": "Detail 5 choice d"
        }
      ],
      "keyed_option": {
        "id": "option-9a358d749daef388b8b278496d7311a6",
        "text": "Detail 5 choice a with different wording"
      },
      "keyed_answer": "option-9a358d749daef388b8b278496d7311a6",
      "approved_answer": "Detail 5 choice a",
      "evidence_identifiers": [
        "e1",
        "g1"
      ],
      "authored_evidence": [
        {
          "id": "span-bc180656c74b16364874233afd5bec18",
          "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
          "paragraph_id": "para-cb9d49b4a9d1b55bd2348323864d78dc",
          "paragraph_ref": "e",
          "sentence_ids": [
            "e1"
          ],
          "start": 19,
          "end": 35,
          "offset_unit": "paragraph_character",
          "text": "site-43621652-04"
        },
        {
          "id": "span-af05815520e74c8f612e4239ad29eade",
          "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
          "paragraph_id": "para-60352e7eb4291cd681ce9b3a362b3d8e",
          "paragraph_ref": "g",
          "sentence_ids": [
            "g1"
          ],
          "start": 0,
          "end": 35,
          "offset_unit": "paragraph_character",
          "text": "The register lists site-43621652-06"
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
  "passage_version": "ab38c43130fdd3c589ef6ce6578d6e5b8082a1169de568350766e4ec79ee3ec5",
  "classification": "semantically_adjudicable",
  "status": "ambiguous",
  "forced_approval": false,
  "final_outcome": "pending",
  "last_candidate_id": "d24c2750-2f10-44a8-93d4-f4cd7cfdf29c",
  "provider": "injected",
  "model": "synthetic-v1",
  "response": {
    "id": "45ed58fdd9a13bcc8476c25575c3d02b0c47ff8b6bd755414779c8ea94aa3c64",
    "verdict": "ambiguous",
    "explanation": "No adjudication is recorded for this fixture rejection.",
    "evidence": [],
    "judgment_relation": null,
    "judgment_scope_matches": false,
    "searched_full_passage": false
  }
}
```

### 2026-12-31 04:29:17 +0330 · answer_semantics · operation-started

[Event 78](events/000078-20261231-042917+0330-answer_semantics-operation-started.json)

```
{
  "module_id": "83ecfddd-43ac-42b4-96c2-dd1daba45b41",
  "operation": "review",
  "request": {
    "segment": "answer_semantics",
    "passage_version": "ab38c43130fdd3c589ef6ce6578d6e5b8082a1169de568350766e4ec79ee3ec5",
    "title": "site-43621652",
    "passage": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 79,
        "text": "The register lists site-43621652-00, site-43621652-01, site-43621652-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 80,
        "end": 170,
        "text": "4803913: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 171,
        "end": 261,
        "text": "8085403: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 262,
        "end": 362,
        "text": "7599001: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 363,
        "end": 481,
        "text": "3889440 2305182 2277365 5795350 6308866 6896123 7374461 1104857 7569122 1823521 4053573 9206593 905771 6476707 6445012"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 36,
        "text": "The register lists site-43621652-03."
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
        "end": 215,
        "text": "368647: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 216,
        "end": 306,
        "text": "3513442: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 307,
        "end": 405,
        "text": "3392234: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 406,
        "end": 420,
        "text": "4319940 972179"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 36,
        "text": "The register lists site-43621652-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 37,
        "end": 131,
        "text": "9882115: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 132,
        "end": 231,
        "text": "4701623: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 232,
        "end": 326,
        "text": "1523198: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 327,
        "end": 462,
        "text": "8229945 7384713 3553319 3893514 2004999 6422451 5398330 8494838 9335364 5432079 5081946 8924865 4102280 7445168 8788763 7472564 8987991"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 36,
        "text": "The register lists site-43621652-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 37,
        "end": 135,
        "text": "6208099: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 136,
        "end": 235,
        "text": "5886867: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 236,
        "end": 335,
        "text": "9294331: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 336,
        "end": 460,
        "text": "4877082 4647487 88584 6323236 8911519 6801013 6450030 681257 9589447 9239736 1133042 3538994 9056768 7101413 5053808 2904622"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 36,
        "text": "The register lists site-43621652-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 37,
        "end": 131,
        "text": "262589: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 132,
        "end": 231,
        "text": "6897798: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 232,
        "end": 326,
        "text": "4778842: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 327,
        "end": 461,
        "text": "8529822 5718955 5348263 9754866 5402016 527039 8465189 7083525 8117523 7377438 1542661 1132916 2725131 3435374 7416207 3353075 6545166"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 36,
        "text": "The register lists site-43621652-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 37,
        "end": 133,
        "text": "5492283: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 134,
        "end": 232,
        "text": "947071: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 233,
        "end": 327,
        "text": "6600223: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 328,
        "end": 426,
        "text": "5414126: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "f6",
        "paragraph": "f",
        "start": 427,
        "end": 442,
        "text": "9948846 7822222"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 36,
        "text": "The register lists site-43621652-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 37,
        "end": 135,
        "text": "2896046: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 136,
        "end": 226,
        "text": "1404678: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 227,
        "end": 320,
        "text": "7244063: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 321,
        "end": 454,
        "text": "3605082 6641775 6184442 6313039 8033945 9814802 8054229 2806309 7500876 2822660 3653492 2816735 7008331 2731598 4905375 2201527 25325"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 36,
        "text": "The register lists site-43621652-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 37,
        "end": 126,
        "text": "679651: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 127,
        "end": 223,
        "text": "4191577: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 224,
        "end": 317,
        "text": "4467054: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 318,
        "end": 417,
        "text": "8098000: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "start": 418,
        "end": 441,
        "text": "1121057 8781055 1893387"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 36,
        "text": "The register lists site-43621652-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 37,
        "end": 136,
        "text": "7375539: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 137,
        "end": 230,
        "text": "1683488: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 231,
        "end": 316,
        "text": "3442769: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 317,
        "end": 416,
        "text": "8648412: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "start": 417,
        "end": 432,
        "text": "2272999 7308863"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "start": 0,
        "end": 36,
        "text": "The register lists site-43621652-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "start": 37,
        "end": 136,
        "text": "1807213: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "start": 137,
        "end": 236,
        "text": "5886001: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "start": 237,
        "end": 335,
        "text": "158862: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "start": 336,
        "end": 454,
        "text": "3087100 835436 4237938 3267337 6874708 4647913 3619177 3391338 7505863 7517484 8413286 5453656 8497357 6132620 8879142"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "start": 0,
        "end": 36,
        "text": "The register lists site-43621652-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "start": 37,
        "end": 132,
        "text": "4520379: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "start": 133,
        "end": 232,
        "text": "5462805: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "start": 233,
        "end": 322,
        "text": "153126: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "start": 323,
        "end": 440,
        "text": "3593648 5958690 3856731 2913101 8706247 7691070 6732918 4957919 465067 6469352 3719414 3576974 9657989 4965942 307321"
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
        "prompt": "What site-43621652 detail appears at number 5?",
        "options": [
          {
            "id": "option-405e86d5b6a806f7d83436ed865620de",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-856062ec5961955f9deae0e23e5898b8",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-9a358d749daef388b8b278496d7311a6",
            "text": "Detail 5 choice a with different wording again"
          },
          {
            "id": "option-f415ffb5055cc51dcb5f59917c99b7b9",
            "text": "Detail 5 choice d"
          }
        ],
        "keyed_option": {
          "id": "option-9a358d749daef388b8b278496d7311a6",
          "text": "Detail 5 choice a with different wording again"
        },
        "keyed_answer": "option-9a358d749daef388b8b278496d7311a6",
        "approved_answer": "Detail 5 choice a",
        "evidence_identifiers": [
          "e1",
          "g1"
        ],
        "authored_evidence": [
          {
            "id": "span-bc180656c74b16364874233afd5bec18",
            "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
            "paragraph_id": "para-cb9d49b4a9d1b55bd2348323864d78dc",
            "paragraph_ref": "e",
            "sentence_ids": [
              "e1"
            ],
            "start": 19,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "site-43621652-04"
          },
          {
            "id": "span-af05815520e74c8f612e4239ad29eade",
            "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
            "paragraph_id": "para-60352e7eb4291cd681ce9b3a362b3d8e",
            "paragraph_ref": "g",
            "sentence_ids": [
              "g1"
            ],
            "start": 0,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "The register lists site-43621652-06"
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

### 2026-12-31 04:29:17 +0330 · answer_semantics · decoded-response

[Event 79](events/000079-20261231-042917+0330-answer_semantics-decoded-response.json)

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

### 2026-12-31 04:29:17 +0330 · answer_semantics · validated-response

[Event 80](events/000080-20261231-042917+0330-answer_semantics-validated-response.json)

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

### 2026-12-31 04:29:17 +0330 · rejection_adjudication · adjudication-request

[Event 83](events/000083-20261231-042917+0330-rejection_adjudication-adjudication-request.json)

```
{
  "segment": "rejection_adjudication",
  "adjudication_policy_version": 1,
  "passage_version": "ab38c43130fdd3c589ef6ce6578d6e5b8082a1169de568350766e4ec79ee3ec5",
  "title": "site-43621652",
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
      "text": "The register lists site-43621652-00, site-43621652-01, site-43621652-alternate."
    },
    {
      "id": "a2",
      "paragraph": "a",
      "start": 80,
      "end": 170,
      "text": "4803913: During the second visit, each child received a card with a picture of the garden."
    },
    {
      "id": "a3",
      "paragraph": "a",
      "start": 171,
      "end": 261,
      "text": "8085403: During the second visit, each child received a card with a picture of the garden."
    },
    {
      "id": "a4",
      "paragraph": "a",
      "start": 262,
      "end": 362,
      "text": "7599001: Several neighbours hoped to share the equipment, although the old timetable made that hard."
    },
    {
      "id": "a5",
      "paragraph": "a",
      "start": 363,
      "end": 481,
      "text": "3889440 2305182 2277365 5795350 6308866 6896123 7374461 1104857 7569122 1823521 4053573 9206593 905771 6476707 6445012"
    },
    {
      "id": "b1",
      "paragraph": "b",
      "start": 0,
      "end": 36,
      "text": "The register lists site-43621652-03."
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
      "end": 215,
      "text": "368647: One director worried that changing the entrance would make the building harder to find."
    },
    {
      "id": "b5",
      "paragraph": "b",
      "start": 216,
      "end": 306,
      "text": "3513442: During the second visit, each child received a card with a picture of the garden."
    },
    {
      "id": "b6",
      "paragraph": "b",
      "start": 307,
      "end": 405,
      "text": "3392234: The new assistant was patient with callers and always let them explain what had happened."
    },
    {
      "id": "b7",
      "paragraph": "b",
      "start": 406,
      "end": 420,
      "text": "4319940 972179"
    },
    {
      "id": "c1",
      "paragraph": "c",
      "start": 0,
      "end": 36,
      "text": "The register lists site-43621652-02."
    },
    {
      "id": "c2",
      "paragraph": "c",
      "start": 37,
      "end": 131,
      "text": "9882115: Once the shelves were empty, people brought the books down to the tram stop together."
    },
    {
      "id": "c3",
      "paragraph": "c",
      "start": 132,
      "end": 231,
      "text": "4701623: The manager cancelled the appointment and put the newspapers back on their original shelf."
    },
    {
      "id": "c4",
      "paragraph": "c",
      "start": 232,
      "end": 326,
      "text": "1523198: Once the shelves were empty, people brought the books down to the tram stop together."
    },
    {
      "id": "c5",
      "paragraph": "c",
      "start": 327,
      "end": 462,
      "text": "8229945 7384713 3553319 3893514 2004999 6422451 5398330 8494838 9335364 5432079 5081946 8924865 4102280 7445168 8788763 7472564 8987991"
    },
    {
      "id": "d1",
      "paragraph": "d",
      "start": 0,
      "end": 36,
      "text": "The register lists site-43621652-03."
    },
    {
      "id": "d2",
      "paragraph": "d",
      "start": 37,
      "end": 135,
      "text": "6208099: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
    },
    {
      "id": "d3",
      "paragraph": "d",
      "start": 136,
      "end": 235,
      "text": "5886867: The manager cancelled the appointment and put the newspapers back on their original shelf."
    },
    {
      "id": "d4",
      "paragraph": "d",
      "start": 236,
      "end": 335,
      "text": "9294331: At first, the application arrived in a sealed envelope that someone left by the main door."
    },
    {
      "id": "d5",
      "paragraph": "d",
      "start": 336,
      "end": 460,
      "text": "4877082 4647487 88584 6323236 8911519 6801013 6450030 681257 9589447 9239736 1133042 3538994 9056768 7101413 5053808 2904622"
    },
    {
      "id": "e1",
      "paragraph": "e",
      "start": 0,
      "end": 36,
      "text": "The register lists site-43621652-04."
    },
    {
      "id": "e2",
      "paragraph": "e",
      "start": 37,
      "end": 131,
      "text": "262589: The group met without a formal chair, since nobody had offered to lead the discussion."
    },
    {
      "id": "e3",
      "paragraph": "e",
      "start": 132,
      "end": 231,
      "text": "6897798: The manager cancelled the appointment and put the newspapers back on their original shelf."
    },
    {
      "id": "e4",
      "paragraph": "e",
      "start": 232,
      "end": 326,
      "text": "4778842: Once the shelves were empty, people brought the books down to the tram stop together."
    },
    {
      "id": "e5",
      "paragraph": "e",
      "start": 327,
      "end": 461,
      "text": "8529822 5718955 5348263 9754866 5402016 527039 8465189 7083525 8117523 7377438 1542661 1132916 2725131 3435374 7416207 3353075 6545166"
    },
    {
      "id": "f1",
      "paragraph": "f",
      "start": 0,
      "end": 36,
      "text": "The register lists site-43621652-05."
    },
    {
      "id": "f2",
      "paragraph": "f",
      "start": 37,
      "end": 133,
      "text": "5492283: One director worried that changing the entrance would make the building harder to find."
    },
    {
      "id": "f3",
      "paragraph": "f",
      "start": 134,
      "end": 232,
      "text": "947071: Before the holidays, the committee asked residents to write one observation on a postcard."
    },
    {
      "id": "f4",
      "paragraph": "f",
      "start": 233,
      "end": 327,
      "text": "6600223: Once the shelves were empty, people brought the books down to the tram stop together."
    },
    {
      "id": "f5",
      "paragraph": "f",
      "start": 328,
      "end": 426,
      "text": "5414126: The new assistant was patient with callers and always let them explain what had happened."
    },
    {
      "id": "f6",
      "paragraph": "f",
      "start": 427,
      "end": 442,
      "text": "9948846 7822222"
    },
    {
      "id": "g1",
      "paragraph": "g",
      "start": 0,
      "end": 36,
      "text": "The register lists site-43621652-06."
    },
    {
      "id": "g2",
      "paragraph": "g",
      "start": 37,
      "end": 135,
      "text": "2896046: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
    },
    {
      "id": "g3",
      "paragraph": "g",
      "start": 136,
      "end": 226,
      "text": "1404678: People agreed to keep detailed records and come back before the end of the month."
    },
    {
      "id": "g4",
      "paragraph": "g",
      "start": 227,
      "end": 320,
      "text": "7244063: After lunch, visitors could examine the notes next to the window near the staircase."
    },
    {
      "id": "g5",
      "paragraph": "g",
      "start": 321,
      "end": 454,
      "text": "3605082 6641775 6184442 6313039 8033945 9814802 8054229 2806309 7500876 2822660 3653492 2816735 7008331 2731598 4905375 2201527 25325"
    },
    {
      "id": "h1",
      "paragraph": "h",
      "start": 0,
      "end": 36,
      "text": "The register lists site-43621652-07."
    },
    {
      "id": "h2",
      "paragraph": "h",
      "start": 37,
      "end": 126,
      "text": "679651: People agreed to keep detailed records and come back before the end of the month."
    },
    {
      "id": "h3",
      "paragraph": "h",
      "start": 127,
      "end": 223,
      "text": "4191577: One director worried that changing the entrance would make the building harder to find."
    },
    {
      "id": "h4",
      "paragraph": "h",
      "start": 224,
      "end": 317,
      "text": "4467054: After lunch, visitors could examine the notes next to the window near the staircase."
    },
    {
      "id": "h5",
      "paragraph": "h",
      "start": 318,
      "end": 417,
      "text": "8098000: Before the holidays, the committee asked residents to write one observation on a postcard."
    },
    {
      "id": "h6",
      "paragraph": "h",
      "start": 418,
      "end": 441,
      "text": "1121057 8781055 1893387"
    },
    {
      "id": "i1",
      "paragraph": "i",
      "start": 0,
      "end": 36,
      "text": "The register lists site-43621652-08."
    },
    {
      "id": "i2",
      "paragraph": "i",
      "start": 37,
      "end": 136,
      "text": "7375539: At first, the application arrived in a sealed envelope that someone left by the main door."
    },
    {
      "id": "i3",
      "paragraph": "i",
      "start": 137,
      "end": 230,
      "text": "1683488: A month earlier, these changes would have seemed impossible to everyone in the room."
    },
    {
      "id": "i4",
      "paragraph": "i",
      "start": 231,
      "end": 316,
      "text": "3442769: When the rain stopped, the younger volunteers carried every box back inside."
    },
    {
      "id": "i5",
      "paragraph": "i",
      "start": 317,
      "end": 416,
      "text": "8648412: At first, the application arrived in a sealed envelope that someone left by the main door."
    },
    {
      "id": "i6",
      "paragraph": "i",
      "start": 417,
      "end": 432,
      "text": "2272999 7308863"
    },
    {
      "id": "j1",
      "paragraph": "j",
      "start": 0,
      "end": 36,
      "text": "The register lists site-43621652-09."
    },
    {
      "id": "j2",
      "paragraph": "j",
      "start": 37,
      "end": 136,
      "text": "1807213: The night staff disagreed with the decision and asked the director to leave the gate open."
    },
    {
      "id": "j3",
      "paragraph": "j",
      "start": 137,
      "end": 236,
      "text": "5886001: Before the holidays, the committee asked residents to write one observation on a postcard."
    },
    {
      "id": "j4",
      "paragraph": "j",
      "start": 237,
      "end": 335,
      "text": "158862: At first, the application arrived in a sealed envelope that someone left by the main door."
    },
    {
      "id": "j5",
      "paragraph": "j",
      "start": 336,
      "end": 454,
      "text": "3087100 835436 4237938 3267337 6874708 4647913 3619177 3391338 7505863 7517484 8413286 5453656 8497357 6132620 8879142"
    },
    {
      "id": "k1",
      "paragraph": "k",
      "start": 0,
      "end": 36,
      "text": "The register lists site-43621652-10."
    },
    {
      "id": "k2",
      "paragraph": "k",
      "start": 37,
      "end": 132,
      "text": "4520379: The group met without a formal chair, since nobody had offered to lead the discussion."
    },
    {
      "id": "k3",
      "paragraph": "k",
      "start": 133,
      "end": 232,
      "text": "5462805: The night staff disagreed with the decision and asked the director to leave the gate open."
    },
    {
      "id": "k4",
      "paragraph": "k",
      "start": 233,
      "end": 322,
      "text": "153126: People agreed to keep detailed records and come back before the end of the month."
    },
    {
      "id": "k5",
      "paragraph": "k",
      "start": 323,
      "end": 440,
      "text": "3593648 5958690 3856731 2913101 8706247 7691070 6732918 4957919 465067 6469352 3719414 3576974 9657989 4965942 307321"
    }
  ],
  "rejections": [
    {
      "id": "40b6ad0537db26eb21376e3176457e274455f420b1601cb3c7e54c27df57eea6",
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
          "prompt": "What site-43621652 detail appears at number 5?",
          "options": [
            {
              "id": "option-405e86d5b6a806f7d83436ed865620de",
              "text": "Detail 5 choice b"
            },
            {
              "id": "option-856062ec5961955f9deae0e23e5898b8",
              "text": "Detail 5 choice c"
            },
            {
              "id": "option-9a358d749daef388b8b278496d7311a6",
              "text": "Detail 5 choice a with different wording again"
            },
            {
              "id": "option-f415ffb5055cc51dcb5f59917c99b7b9",
              "text": "Detail 5 choice d"
            }
          ],
          "keyed_option": {
            "id": "option-9a358d749daef388b8b278496d7311a6",
            "text": "Detail 5 choice a with different wording again"
          },
          "keyed_answer": "option-9a358d749daef388b8b278496d7311a6",
          "approved_answer": "Detail 5 choice a",
          "evidence_identifiers": [
            "e1",
            "g1"
          ],
          "authored_evidence": [
            {
              "id": "span-bc180656c74b16364874233afd5bec18",
              "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
              "paragraph_id": "para-cb9d49b4a9d1b55bd2348323864d78dc",
              "paragraph_ref": "e",
              "sentence_ids": [
                "e1"
              ],
              "start": 19,
              "end": 35,
              "offset_unit": "paragraph_character",
              "text": "site-43621652-04"
            },
            {
              "id": "span-af05815520e74c8f612e4239ad29eade",
              "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
              "paragraph_id": "para-60352e7eb4291cd681ce9b3a362b3d8e",
              "paragraph_ref": "g",
              "sentence_ids": [
                "g1"
              ],
              "start": 0,
              "end": 35,
              "offset_unit": "paragraph_character",
              "text": "The register lists site-43621652-06"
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
          "prompt": "What site-43621652 detail appears at number 5?",
          "options": [
            {
              "id": "option-405e86d5b6a806f7d83436ed865620de",
              "text": "Detail 5 choice b"
            },
            {
              "id": "option-856062ec5961955f9deae0e23e5898b8",
              "text": "Detail 5 choice c"
            },
            {
              "id": "option-9a358d749daef388b8b278496d7311a6",
              "text": "Detail 5 choice a with different wording again"
            },
            {
              "id": "option-f415ffb5055cc51dcb5f59917c99b7b9",
              "text": "Detail 5 choice d"
            }
          ],
          "keyed_option": {
            "id": "option-9a358d749daef388b8b278496d7311a6",
            "text": "Detail 5 choice a with different wording again"
          },
          "keyed_answer": "option-9a358d749daef388b8b278496d7311a6",
          "approved_answer": "Detail 5 choice a",
          "evidence_identifiers": [
            "e1",
            "g1"
          ],
          "authored_evidence": [
            {
              "id": "span-bc180656c74b16364874233afd5bec18",
              "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
              "paragraph_id": "para-cb9d49b4a9d1b55bd2348323864d78dc",
              "paragraph_ref": "e",
              "sentence_ids": [
                "e1"
              ],
              "start": 19,
              "end": 35,
              "offset_unit": "paragraph_character",
              "text": "site-43621652-04"
            },
            {
              "id": "span-af05815520e74c8f612e4239ad29eade",
              "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
              "paragraph_id": "para-60352e7eb4291cd681ce9b3a362b3d8e",
              "paragraph_ref": "g",
              "sentence_ids": [
                "g1"
              ],
              "start": 0,
              "end": 35,
              "offset_unit": "paragraph_character",
              "text": "The register lists site-43621652-06"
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
        "prompt": "What site-43621652 detail appears at number 5?",
        "options": [
          {
            "id": "option-405e86d5b6a806f7d83436ed865620de",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-856062ec5961955f9deae0e23e5898b8",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-9a358d749daef388b8b278496d7311a6",
            "text": "Detail 5 choice a with different wording again"
          },
          {
            "id": "option-f415ffb5055cc51dcb5f59917c99b7b9",
            "text": "Detail 5 choice d"
          }
        ],
        "keyed_option": {
          "id": "option-9a358d749daef388b8b278496d7311a6",
          "text": "Detail 5 choice a with different wording again"
        },
        "keyed_answer": "option-9a358d749daef388b8b278496d7311a6",
        "approved_answer": "Detail 5 choice a",
        "evidence_identifiers": [
          "e1",
          "g1"
        ],
        "authored_evidence": [
          {
            "id": "span-bc180656c74b16364874233afd5bec18",
            "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
            "paragraph_id": "para-cb9d49b4a9d1b55bd2348323864d78dc",
            "paragraph_ref": "e",
            "sentence_ids": [
              "e1"
            ],
            "start": 19,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "site-43621652-04"
          },
          {
            "id": "span-af05815520e74c8f612e4239ad29eade",
            "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
            "paragraph_id": "para-60352e7eb4291cd681ce9b3a362b3d8e",
            "paragraph_ref": "g",
            "sentence_ids": [
              "g1"
            ],
            "start": 0,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "The register lists site-43621652-06"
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

### 2026-12-31 04:29:17 +0330 · rejection_adjudication · operation-started

[Event 84](events/000084-20261231-042917+0330-rejection_adjudication-operation-started.json)

```
{
  "module_id": "83ecfddd-43ac-42b4-96c2-dd1daba45b41",
  "operation": "review",
  "request": {
    "segment": "rejection_adjudication",
    "adjudication_policy_version": 1,
    "passage_version": "ab38c43130fdd3c589ef6ce6578d6e5b8082a1169de568350766e4ec79ee3ec5",
    "title": "site-43621652",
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
        "text": "The register lists site-43621652-00, site-43621652-01, site-43621652-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 80,
        "end": 170,
        "text": "4803913: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 171,
        "end": 261,
        "text": "8085403: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 262,
        "end": 362,
        "text": "7599001: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 363,
        "end": 481,
        "text": "3889440 2305182 2277365 5795350 6308866 6896123 7374461 1104857 7569122 1823521 4053573 9206593 905771 6476707 6445012"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 36,
        "text": "The register lists site-43621652-03."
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
        "end": 215,
        "text": "368647: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 216,
        "end": 306,
        "text": "3513442: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 307,
        "end": 405,
        "text": "3392234: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 406,
        "end": 420,
        "text": "4319940 972179"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 36,
        "text": "The register lists site-43621652-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 37,
        "end": 131,
        "text": "9882115: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 132,
        "end": 231,
        "text": "4701623: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 232,
        "end": 326,
        "text": "1523198: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 327,
        "end": 462,
        "text": "8229945 7384713 3553319 3893514 2004999 6422451 5398330 8494838 9335364 5432079 5081946 8924865 4102280 7445168 8788763 7472564 8987991"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 36,
        "text": "The register lists site-43621652-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 37,
        "end": 135,
        "text": "6208099: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 136,
        "end": 235,
        "text": "5886867: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 236,
        "end": 335,
        "text": "9294331: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 336,
        "end": 460,
        "text": "4877082 4647487 88584 6323236 8911519 6801013 6450030 681257 9589447 9239736 1133042 3538994 9056768 7101413 5053808 2904622"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 36,
        "text": "The register lists site-43621652-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 37,
        "end": 131,
        "text": "262589: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 132,
        "end": 231,
        "text": "6897798: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 232,
        "end": 326,
        "text": "4778842: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 327,
        "end": 461,
        "text": "8529822 5718955 5348263 9754866 5402016 527039 8465189 7083525 8117523 7377438 1542661 1132916 2725131 3435374 7416207 3353075 6545166"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 36,
        "text": "The register lists site-43621652-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 37,
        "end": 133,
        "text": "5492283: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 134,
        "end": 232,
        "text": "947071: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 233,
        "end": 327,
        "text": "6600223: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 328,
        "end": 426,
        "text": "5414126: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "f6",
        "paragraph": "f",
        "start": 427,
        "end": 442,
        "text": "9948846 7822222"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 36,
        "text": "The register lists site-43621652-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 37,
        "end": 135,
        "text": "2896046: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 136,
        "end": 226,
        "text": "1404678: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 227,
        "end": 320,
        "text": "7244063: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 321,
        "end": 454,
        "text": "3605082 6641775 6184442 6313039 8033945 9814802 8054229 2806309 7500876 2822660 3653492 2816735 7008331 2731598 4905375 2201527 25325"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 36,
        "text": "The register lists site-43621652-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 37,
        "end": 126,
        "text": "679651: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 127,
        "end": 223,
        "text": "4191577: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 224,
        "end": 317,
        "text": "4467054: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 318,
        "end": 417,
        "text": "8098000: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "start": 418,
        "end": 441,
        "text": "1121057 8781055 1893387"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 36,
        "text": "The register lists site-43621652-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 37,
        "end": 136,
        "text": "7375539: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 137,
        "end": 230,
        "text": "1683488: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 231,
        "end": 316,
        "text": "3442769: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 317,
        "end": 416,
        "text": "8648412: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "start": 417,
        "end": 432,
        "text": "2272999 7308863"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "start": 0,
        "end": 36,
        "text": "The register lists site-43621652-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "start": 37,
        "end": 136,
        "text": "1807213: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "start": 137,
        "end": 236,
        "text": "5886001: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "start": 237,
        "end": 335,
        "text": "158862: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "start": 336,
        "end": 454,
        "text": "3087100 835436 4237938 3267337 6874708 4647913 3619177 3391338 7505863 7517484 8413286 5453656 8497357 6132620 8879142"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "start": 0,
        "end": 36,
        "text": "The register lists site-43621652-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "start": 37,
        "end": 132,
        "text": "4520379: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "start": 133,
        "end": 232,
        "text": "5462805: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "start": 233,
        "end": 322,
        "text": "153126: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "start": 323,
        "end": 440,
        "text": "3593648 5958690 3856731 2913101 8706247 7691070 6732918 4957919 465067 6469352 3719414 3576974 9657989 4965942 307321"
      }
    ],
    "rejections": [
      {
        "id": "40b6ad0537db26eb21376e3176457e274455f420b1601cb3c7e54c27df57eea6",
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
            "prompt": "What site-43621652 detail appears at number 5?",
            "options": [
              {
                "id": "option-405e86d5b6a806f7d83436ed865620de",
                "text": "Detail 5 choice b"
              },
              {
                "id": "option-856062ec5961955f9deae0e23e5898b8",
                "text": "Detail 5 choice c"
              },
              {
                "id": "option-9a358d749daef388b8b278496d7311a6",
                "text": "Detail 5 choice a with different wording again"
              },
              {
                "id": "option-f415ffb5055cc51dcb5f59917c99b7b9",
                "text": "Detail 5 choice d"
              }
            ],
            "keyed_option": {
              "id": "option-9a358d749daef388b8b278496d7311a6",
              "text": "Detail 5 choice a with different wording again"
            },
            "keyed_answer": "option-9a358d749daef388b8b278496d7311a6",
            "approved_answer": "Detail 5 choice a",
            "evidence_identifiers": [
              "e1",
              "g1"
            ],
            "authored_evidence": [
              {
                "id": "span-bc180656c74b16364874233afd5bec18",
                "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
                "paragraph_id": "para-cb9d49b4a9d1b55bd2348323864d78dc",
                "paragraph_ref": "e",
                "sentence_ids": [
                  "e1"
                ],
                "start": 19,
                "end": 35,
                "offset_unit": "paragraph_character",
                "text": "site-43621652-04"
              },
              {
                "id": "span-af05815520e74c8f612e4239ad29eade",
                "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
                "paragraph_id": "para-60352e7eb4291cd681ce9b3a362b3d8e",
                "paragraph_ref": "g",
                "sentence_ids": [
                  "g1"
                ],
                "start": 0,
                "end": 35,
                "offset_unit": "paragraph_character",
                "text": "The register lists site-43621652-06"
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
            "prompt": "What site-43621652 detail appears at number 5?",
            "options": [
              {
                "id": "option-405e86d5b6a806f7d83436ed865620de",
                "text": "Detail 5 choice b"
              },
              {
                "id": "option-856062ec5961955f9deae0e23e5898b8",
                "text": "Detail 5 choice c"
              },
              {
                "id": "option-9a358d749daef388b8b278496d7311a6",
                "text": "Detail 5 choice a with different wording again"
              },
              {
                "id": "option-f415ffb5055cc51dcb5f59917c99b7b9",
                "text": "Detail 5 choice d"
              }
            ],
            "keyed_option": {
              "id": "option-9a358d749daef388b8b278496d7311a6",
              "text": "Detail 5 choice a with different wording again"
            },
            "keyed_answer": "option-9a358d749daef388b8b278496d7311a6",
            "approved_answer": "Detail 5 choice a",
            "evidence_identifiers": [
              "e1",
              "g1"
            ],
            "authored_evidence": [
              {
                "id": "span-bc180656c74b16364874233afd5bec18",
                "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
                "paragraph_id": "para-cb9d49b4a9d1b55bd2348323864d78dc",
                "paragraph_ref": "e",
                "sentence_ids": [
                  "e1"
                ],
                "start": 19,
                "end": 35,
                "offset_unit": "paragraph_character",
                "text": "site-43621652-04"
              },
              {
                "id": "span-af05815520e74c8f612e4239ad29eade",
                "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
                "paragraph_id": "para-60352e7eb4291cd681ce9b3a362b3d8e",
                "paragraph_ref": "g",
                "sentence_ids": [
                  "g1"
                ],
                "start": 0,
                "end": 35,
                "offset_unit": "paragraph_character",
                "text": "The register lists site-43621652-06"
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
          "prompt": "What site-43621652 detail appears at number 5?",
          "options": [
            {
              "id": "option-405e86d5b6a806f7d83436ed865620de",
              "text": "Detail 5 choice b"
            },
            {
              "id": "option-856062ec5961955f9deae0e23e5898b8",
              "text": "Detail 5 choice c"
            },
            {
              "id": "option-9a358d749daef388b8b278496d7311a6",
              "text": "Detail 5 choice a with different wording again"
            },
            {
              "id": "option-f415ffb5055cc51dcb5f59917c99b7b9",
              "text": "Detail 5 choice d"
            }
          ],
          "keyed_option": {
            "id": "option-9a358d749daef388b8b278496d7311a6",
            "text": "Detail 5 choice a with different wording again"
          },
          "keyed_answer": "option-9a358d749daef388b8b278496d7311a6",
          "approved_answer": "Detail 5 choice a",
          "evidence_identifiers": [
            "e1",
            "g1"
          ],
          "authored_evidence": [
            {
              "id": "span-bc180656c74b16364874233afd5bec18",
              "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
              "paragraph_id": "para-cb9d49b4a9d1b55bd2348323864d78dc",
              "paragraph_ref": "e",
              "sentence_ids": [
                "e1"
              ],
              "start": 19,
              "end": 35,
              "offset_unit": "paragraph_character",
              "text": "site-43621652-04"
            },
            {
              "id": "span-af05815520e74c8f612e4239ad29eade",
              "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
              "paragraph_id": "para-60352e7eb4291cd681ce9b3a362b3d8e",
              "paragraph_ref": "g",
              "sentence_ids": [
                "g1"
              ],
              "start": 0,
              "end": 35,
              "offset_unit": "paragraph_character",
              "text": "The register lists site-43621652-06"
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

### 2026-12-31 04:29:17 +0330 · rejection_adjudication · decoded-response

[Event 85](events/000085-20261231-042917+0330-rejection_adjudication-decoded-response.json)

```
{
  "verdicts": [
    {
      "id": "40b6ad0537db26eb21376e3176457e274455f420b1601cb3c7e54c27df57eea6",
      "verdict": "ambiguous",
      "evidence": [],
      "explanation": "No adjudication is recorded for this fixture rejection."
    }
  ]
}
```

### 2026-12-31 04:29:17 +0330 · rejection_adjudication · validated-response

[Event 86](events/000086-20261231-042917+0330-rejection_adjudication-validated-response.json)

```
{
  "verdicts": [
    {
      "id": "40b6ad0537db26eb21376e3176457e274455f420b1601cb3c7e54c27df57eea6",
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

### 2026-12-31 04:29:17 +0330 · rejection_adjudication · adjudication-verdict

[Event 88](events/000088-20261231-042917+0330-rejection_adjudication-adjudication-verdict.json)

```
{
  "request": {
    "id": "40b6ad0537db26eb21376e3176457e274455f420b1601cb3c7e54c27df57eea6",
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
        "prompt": "What site-43621652 detail appears at number 5?",
        "options": [
          {
            "id": "option-405e86d5b6a806f7d83436ed865620de",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-856062ec5961955f9deae0e23e5898b8",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-9a358d749daef388b8b278496d7311a6",
            "text": "Detail 5 choice a with different wording again"
          },
          {
            "id": "option-f415ffb5055cc51dcb5f59917c99b7b9",
            "text": "Detail 5 choice d"
          }
        ],
        "keyed_option": {
          "id": "option-9a358d749daef388b8b278496d7311a6",
          "text": "Detail 5 choice a with different wording again"
        },
        "keyed_answer": "option-9a358d749daef388b8b278496d7311a6",
        "approved_answer": "Detail 5 choice a",
        "evidence_identifiers": [
          "e1",
          "g1"
        ],
        "authored_evidence": [
          {
            "id": "span-bc180656c74b16364874233afd5bec18",
            "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
            "paragraph_id": "para-cb9d49b4a9d1b55bd2348323864d78dc",
            "paragraph_ref": "e",
            "sentence_ids": [
              "e1"
            ],
            "start": 19,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "site-43621652-04"
          },
          {
            "id": "span-af05815520e74c8f612e4239ad29eade",
            "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
            "paragraph_id": "para-60352e7eb4291cd681ce9b3a362b3d8e",
            "paragraph_ref": "g",
            "sentence_ids": [
              "g1"
            ],
            "start": 0,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "The register lists site-43621652-06"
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
        "prompt": "What site-43621652 detail appears at number 5?",
        "options": [
          {
            "id": "option-405e86d5b6a806f7d83436ed865620de",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-856062ec5961955f9deae0e23e5898b8",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-9a358d749daef388b8b278496d7311a6",
            "text": "Detail 5 choice a with different wording again"
          },
          {
            "id": "option-f415ffb5055cc51dcb5f59917c99b7b9",
            "text": "Detail 5 choice d"
          }
        ],
        "keyed_option": {
          "id": "option-9a358d749daef388b8b278496d7311a6",
          "text": "Detail 5 choice a with different wording again"
        },
        "keyed_answer": "option-9a358d749daef388b8b278496d7311a6",
        "approved_answer": "Detail 5 choice a",
        "evidence_identifiers": [
          "e1",
          "g1"
        ],
        "authored_evidence": [
          {
            "id": "span-bc180656c74b16364874233afd5bec18",
            "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
            "paragraph_id": "para-cb9d49b4a9d1b55bd2348323864d78dc",
            "paragraph_ref": "e",
            "sentence_ids": [
              "e1"
            ],
            "start": 19,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "site-43621652-04"
          },
          {
            "id": "span-af05815520e74c8f612e4239ad29eade",
            "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
            "paragraph_id": "para-60352e7eb4291cd681ce9b3a362b3d8e",
            "paragraph_ref": "g",
            "sentence_ids": [
              "g1"
            ],
            "start": 0,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "The register lists site-43621652-06"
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
      "prompt": "What site-43621652 detail appears at number 5?",
      "options": [
        {
          "id": "option-405e86d5b6a806f7d83436ed865620de",
          "text": "Detail 5 choice b"
        },
        {
          "id": "option-856062ec5961955f9deae0e23e5898b8",
          "text": "Detail 5 choice c"
        },
        {
          "id": "option-9a358d749daef388b8b278496d7311a6",
          "text": "Detail 5 choice a with different wording again"
        },
        {
          "id": "option-f415ffb5055cc51dcb5f59917c99b7b9",
          "text": "Detail 5 choice d"
        }
      ],
      "keyed_option": {
        "id": "option-9a358d749daef388b8b278496d7311a6",
        "text": "Detail 5 choice a with different wording again"
      },
      "keyed_answer": "option-9a358d749daef388b8b278496d7311a6",
      "approved_answer": "Detail 5 choice a",
      "evidence_identifiers": [
        "e1",
        "g1"
      ],
      "authored_evidence": [
        {
          "id": "span-bc180656c74b16364874233afd5bec18",
          "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
          "paragraph_id": "para-cb9d49b4a9d1b55bd2348323864d78dc",
          "paragraph_ref": "e",
          "sentence_ids": [
            "e1"
          ],
          "start": 19,
          "end": 35,
          "offset_unit": "paragraph_character",
          "text": "site-43621652-04"
        },
        {
          "id": "span-af05815520e74c8f612e4239ad29eade",
          "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
          "paragraph_id": "para-60352e7eb4291cd681ce9b3a362b3d8e",
          "paragraph_ref": "g",
          "sentence_ids": [
            "g1"
          ],
          "start": 0,
          "end": 35,
          "offset_unit": "paragraph_character",
          "text": "The register lists site-43621652-06"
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
  "passage_version": "ab38c43130fdd3c589ef6ce6578d6e5b8082a1169de568350766e4ec79ee3ec5",
  "classification": "semantically_adjudicable",
  "status": "ambiguous",
  "forced_approval": false,
  "final_outcome": "pending",
  "last_candidate_id": "83ecfddd-43ac-42b4-96c2-dd1daba45b41",
  "provider": "injected",
  "model": "synthetic-v1",
  "response": {
    "id": "40b6ad0537db26eb21376e3176457e274455f420b1601cb3c7e54c27df57eea6",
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

### 2026-12-31 04:29:16 +0330 · answer_semantics · validation-rejected

[Event 59](events/000059-20261231-042916+0330-answer_semantics-validation-rejected.json)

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
        "prompt": "What site-43621652 detail appears at number 5?",
        "options": [
          {
            "id": "option-405e86d5b6a806f7d83436ed865620de",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-856062ec5961955f9deae0e23e5898b8",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-9a358d749daef388b8b278496d7311a6",
            "text": "Detail 5 choice a with different wording"
          },
          {
            "id": "option-f415ffb5055cc51dcb5f59917c99b7b9",
            "text": "Detail 5 choice d"
          }
        ],
        "keyed_option": {
          "id": "option-9a358d749daef388b8b278496d7311a6",
          "text": "Detail 5 choice a with different wording"
        },
        "keyed_answer": "option-9a358d749daef388b8b278496d7311a6",
        "approved_answer": "Detail 5 choice a",
        "evidence_identifiers": [
          "e1",
          "g1"
        ],
        "authored_evidence": [
          {
            "id": "span-bc180656c74b16364874233afd5bec18",
            "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
            "paragraph_id": "para-cb9d49b4a9d1b55bd2348323864d78dc",
            "paragraph_ref": "e",
            "sentence_ids": [
              "e1"
            ],
            "start": 19,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "site-43621652-04"
          },
          {
            "id": "span-af05815520e74c8f612e4239ad29eade",
            "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
            "paragraph_id": "para-60352e7eb4291cd681ce9b3a362b3d8e",
            "paragraph_ref": "g",
            "sentence_ids": [
              "g1"
            ],
            "start": 0,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "The register lists site-43621652-06"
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
        "prompt": "What site-43621652 detail appears at number 5?",
        "options": [
          {
            "id": "option-405e86d5b6a806f7d83436ed865620de",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-856062ec5961955f9deae0e23e5898b8",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-9a358d749daef388b8b278496d7311a6",
            "text": "Detail 5 choice a with different wording"
          },
          {
            "id": "option-f415ffb5055cc51dcb5f59917c99b7b9",
            "text": "Detail 5 choice d"
          }
        ],
        "keyed_option": {
          "id": "option-9a358d749daef388b8b278496d7311a6",
          "text": "Detail 5 choice a with different wording"
        },
        "keyed_answer": "option-9a358d749daef388b8b278496d7311a6",
        "approved_answer": "Detail 5 choice a",
        "evidence_identifiers": [
          "e1",
          "g1"
        ],
        "authored_evidence": [
          {
            "id": "span-bc180656c74b16364874233afd5bec18",
            "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
            "paragraph_id": "para-cb9d49b4a9d1b55bd2348323864d78dc",
            "paragraph_ref": "e",
            "sentence_ids": [
              "e1"
            ],
            "start": 19,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "site-43621652-04"
          },
          {
            "id": "span-af05815520e74c8f612e4239ad29eade",
            "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
            "paragraph_id": "para-60352e7eb4291cd681ce9b3a362b3d8e",
            "paragraph_ref": "g",
            "sentence_ids": [
              "g1"
            ],
            "start": 0,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "The register lists site-43621652-06"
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
        "f6",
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
        "i6",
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
        "question_prompt": "What site-43621652 detail appears at number 5?",
        "paragraphs": [
          {
            "ref": "e",
            "text": "The register lists site-43621652-04. 262589: The group met without a formal chair, since nobody had offered to lead the discussion. 6897798: The manager cancelled the appointment and put the newspapers back on their original shelf. 4778842: Once the shelves were empty, people brought the books down to the tram stop together. 8529822 5718955 5348263 9754866 5402016 527039 8465189 7083525 8117523 7377438 1542661 1132916 2725131 3435374 7416207 3353075 6545166"
          },
          {
            "ref": "g",
            "text": "The register lists site-43621652-06. 2896046: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 1404678: People agreed to keep detailed records and come back before the end of the month. 7244063: After lunch, visitors could examine the notes next to the window near the staircase. 3605082 6641775 6184442 6313039 8033945 9814802 8054229 2806309 7500876 2822660 3653492 2816735 7008331 2731598 4905375 2201527 25325"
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

### 2026-12-31 04:29:17 +0330 · answer_semantics · validation-rejected

[Event 89](events/000089-20261231-042917+0330-answer_semantics-validation-rejected.json)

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
        "prompt": "What site-43621652 detail appears at number 5?",
        "options": [
          {
            "id": "option-405e86d5b6a806f7d83436ed865620de",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-856062ec5961955f9deae0e23e5898b8",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-9a358d749daef388b8b278496d7311a6",
            "text": "Detail 5 choice a with different wording again"
          },
          {
            "id": "option-f415ffb5055cc51dcb5f59917c99b7b9",
            "text": "Detail 5 choice d"
          }
        ],
        "keyed_option": {
          "id": "option-9a358d749daef388b8b278496d7311a6",
          "text": "Detail 5 choice a with different wording again"
        },
        "keyed_answer": "option-9a358d749daef388b8b278496d7311a6",
        "approved_answer": "Detail 5 choice a",
        "evidence_identifiers": [
          "e1",
          "g1"
        ],
        "authored_evidence": [
          {
            "id": "span-bc180656c74b16364874233afd5bec18",
            "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
            "paragraph_id": "para-cb9d49b4a9d1b55bd2348323864d78dc",
            "paragraph_ref": "e",
            "sentence_ids": [
              "e1"
            ],
            "start": 19,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "site-43621652-04"
          },
          {
            "id": "span-af05815520e74c8f612e4239ad29eade",
            "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
            "paragraph_id": "para-60352e7eb4291cd681ce9b3a362b3d8e",
            "paragraph_ref": "g",
            "sentence_ids": [
              "g1"
            ],
            "start": 0,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "The register lists site-43621652-06"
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
        "prompt": "What site-43621652 detail appears at number 5?",
        "options": [
          {
            "id": "option-405e86d5b6a806f7d83436ed865620de",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-856062ec5961955f9deae0e23e5898b8",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-9a358d749daef388b8b278496d7311a6",
            "text": "Detail 5 choice a with different wording again"
          },
          {
            "id": "option-f415ffb5055cc51dcb5f59917c99b7b9",
            "text": "Detail 5 choice d"
          }
        ],
        "keyed_option": {
          "id": "option-9a358d749daef388b8b278496d7311a6",
          "text": "Detail 5 choice a with different wording again"
        },
        "keyed_answer": "option-9a358d749daef388b8b278496d7311a6",
        "approved_answer": "Detail 5 choice a",
        "evidence_identifiers": [
          "e1",
          "g1"
        ],
        "authored_evidence": [
          {
            "id": "span-bc180656c74b16364874233afd5bec18",
            "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
            "paragraph_id": "para-cb9d49b4a9d1b55bd2348323864d78dc",
            "paragraph_ref": "e",
            "sentence_ids": [
              "e1"
            ],
            "start": 19,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "site-43621652-04"
          },
          {
            "id": "span-af05815520e74c8f612e4239ad29eade",
            "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
            "paragraph_id": "para-60352e7eb4291cd681ce9b3a362b3d8e",
            "paragraph_ref": "g",
            "sentence_ids": [
              "g1"
            ],
            "start": 0,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "The register lists site-43621652-06"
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
        "f6",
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
        "i6",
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
        "question_prompt": "What site-43621652 detail appears at number 5?",
        "paragraphs": [
          {
            "ref": "e",
            "text": "The register lists site-43621652-04. 262589: The group met without a formal chair, since nobody had offered to lead the discussion. 6897798: The manager cancelled the appointment and put the newspapers back on their original shelf. 4778842: Once the shelves were empty, people brought the books down to the tram stop together. 8529822 5718955 5348263 9754866 5402016 527039 8465189 7083525 8117523 7377438 1542661 1132916 2725131 3435374 7416207 3353075 6545166"
          },
          {
            "ref": "g",
            "text": "The register lists site-43621652-06. 2896046: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 1404678: People agreed to keep detailed records and come back before the end of the month. 7244063: After lunch, visitors could examine the notes next to the window near the staircase. 3605082 6641775 6184442 6313039 8033945 9814802 8054229 2806309 7500876 2822660 3653492 2816735 7008331 2731598 4905375 2201527 25325"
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

### 2026-12-31 04:29:16 +0330 · refine · before-refinement

[Event 63](events/000063-20261231-042916+0330-refine-before-refinement.json)

```
{
  "draft": {
    "passages": [
      {
        "slot": "passage-a",
        "title": "site-43621652",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-43621652-00, site-43621652-01, site-43621652-alternate. 4803913: During the second visit, each child received a card with a picture of the garden. 8085403: During the second visit, each child received a card with a picture of the garden. 7599001: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3889440 2305182 2277365 5795350 6308866 6896123 7374461 1104857 7569122 1823521 4053573 9206593 905771 6476707 6445012"
          },
          {
            "ref": "b",
            "text": "The register lists site-43621652-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 368647: One director worried that changing the entrance would make the building harder to find. 3513442: During the second visit, each child received a card with a picture of the garden. 3392234: The new assistant was patient with callers and always let them explain what had happened. 4319940 972179"
          },
          {
            "ref": "c",
            "text": "The register lists site-43621652-02. 9882115: Once the shelves were empty, people brought the books down to the tram stop together. 4701623: The manager cancelled the appointment and put the newspapers back on their original shelf. 1523198: Once the shelves were empty, people brought the books down to the tram stop together. 8229945 7384713 3553319 3893514 2004999 6422451 5398330 8494838 9335364 5432079 5081946 8924865 4102280 7445168 8788763 7472564 8987991"
          },
          {
            "ref": "d",
            "text": "The register lists site-43621652-03. 6208099: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 5886867: The manager cancelled the appointment and put the newspapers back on their original shelf. 9294331: At first, the application arrived in a sealed envelope that someone left by the main door. 4877082 4647487 88584 6323236 8911519 6801013 6450030 681257 9589447 9239736 1133042 3538994 9056768 7101413 5053808 2904622"
          },
          {
            "ref": "e",
            "text": "The register lists site-43621652-04. 262589: The group met without a formal chair, since nobody had offered to lead the discussion. 6897798: The manager cancelled the appointment and put the newspapers back on their original shelf. 4778842: Once the shelves were empty, people brought the books down to the tram stop together. 8529822 5718955 5348263 9754866 5402016 527039 8465189 7083525 8117523 7377438 1542661 1132916 2725131 3435374 7416207 3353075 6545166"
          },
          {
            "ref": "f",
            "text": "The register lists site-43621652-05. 5492283: One director worried that changing the entrance would make the building harder to find. 947071: Before the holidays, the committee asked residents to write one observation on a postcard. 6600223: Once the shelves were empty, people brought the books down to the tram stop together. 5414126: The new assistant was patient with callers and always let them explain what had happened. 9948846 7822222"
          },
          {
            "ref": "g",
            "text": "The register lists site-43621652-06. 2896046: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 1404678: People agreed to keep detailed records and come back before the end of the month. 7244063: After lunch, visitors could examine the notes next to the window near the staircase. 3605082 6641775 6184442 6313039 8033945 9814802 8054229 2806309 7500876 2822660 3653492 2816735 7008331 2731598 4905375 2201527 25325"
          },
          {
            "ref": "h",
            "text": "The register lists site-43621652-07. 679651: People agreed to keep detailed records and come back before the end of the month. 4191577: One director worried that changing the entrance would make the building harder to find. 4467054: After lunch, visitors could examine the notes next to the window near the staircase. 8098000: Before the holidays, the committee asked residents to write one observation on a postcard. 1121057 8781055 1893387"
          },
          {
            "ref": "i",
            "text": "The register lists site-43621652-08. 7375539: At first, the application arrived in a sealed envelope that someone left by the main door. 1683488: A month earlier, these changes would have seemed impossible to everyone in the room. 3442769: When the rain stopped, the younger volunteers carried every box back inside. 8648412: At first, the application arrived in a sealed envelope that someone left by the main door. 2272999 7308863"
          },
          {
            "ref": "j",
            "text": "The register lists site-43621652-09. 1807213: The night staff disagreed with the decision and asked the director to leave the gate open. 5886001: Before the holidays, the committee asked residents to write one observation on a postcard. 158862: At first, the application arrived in a sealed envelope that someone left by the main door. 3087100 835436 4237938 3267337 6874708 4647913 3619177 3391338 7505863 7517484 8413286 5453656 8497357 6132620 8879142"
          },
          {
            "ref": "k",
            "text": "The register lists site-43621652-10. 4520379: The group met without a formal chair, since nobody had offered to lead the discussion. 5462805: The night staff disagreed with the decision and asked the director to leave the gate open. 153126: People agreed to keep detailed records and come back before the end of the month. 3593648 5958690 3856731 2913101 8706247 7691070 6732918 4957919 465067 6469352 3719414 3576974 9657989 4965942 307321"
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
        "prompt": "What site-43621652 detail appears at number 1?",
        "justification": "Fixture",
        "family": "SHORT_ANSWER",
        "answer": [
          "site-43621652-00"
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
              "text": "site-43621652-00",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-2",
        "prompt": "What site-43621652 detail appears at number 2?",
        "justification": "Fixture",
        "family": "SHORT_ANSWER",
        "answer": [
          "site-43621652-01"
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
              "text": "site-43621652-01",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-3",
        "prompt": "What site-43621652 detail appears at number 3?",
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
              "text": "site-43621652-02",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-4",
        "prompt": "What site-43621652 detail appears at number 4?",
        "justification": "Fixture",
        "family": "REFERENCE_IDENTIFICATION",
        "candidate_id": "s-16cea1fe0378207f684da729af1058",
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
        "prompt": "What site-43621652 detail appears at number 5?",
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
              "text": "site-43621652-04",
              "sentence_id": null,
              "context": null
            },
            {
              "paragraph": "g",
              "text": "The register lists site-43621652-06",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-6",
        "prompt": "What site-43621652 detail appears at number 6?",
        "justification": "Fixture",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "group": "g-a",
        "answer": "b",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "f",
              "text": "site-43621652-05",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-7",
        "prompt": "What site-43621652 detail appears at number 7?",
        "justification": "Fixture",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "group": "g-a",
        "answer": "c",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "g",
              "text": "site-43621652-06",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-8",
        "prompt": "What site-43621652 detail appears at number 8?",
        "justification": "Fixture",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "group": "g-a",
        "answer": "d",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "h",
              "text": "site-43621652-07",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-9",
        "prompt": "What site-43621652 detail appears at number 9?",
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
              "text": "site-43621652-08",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-10",
        "prompt": "What site-43621652 detail appears at number 10?",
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
              "text": "site-43621652-09",
              "sentence_id": null,
              "context": null
            },
            {
              "paragraph": "a",
              "text": "The register lists site-43621652-00, site-43621652-01, site-43621652-alternate",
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
        "prompt": "What site-43621652 detail appears at number 5?",
        "options": [
          {
            "id": "option-405e86d5b6a806f7d83436ed865620de",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-856062ec5961955f9deae0e23e5898b8",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-9a358d749daef388b8b278496d7311a6",
            "text": "Detail 5 choice a with different wording"
          },
          {
            "id": "option-f415ffb5055cc51dcb5f59917c99b7b9",
            "text": "Detail 5 choice d"
          }
        ],
        "keyed_option": {
          "id": "option-9a358d749daef388b8b278496d7311a6",
          "text": "Detail 5 choice a with different wording"
        },
        "keyed_answer": "option-9a358d749daef388b8b278496d7311a6",
        "approved_answer": "Detail 5 choice a",
        "evidence_identifiers": [
          "e1",
          "g1"
        ],
        "authored_evidence": [
          {
            "id": "span-bc180656c74b16364874233afd5bec18",
            "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
            "paragraph_id": "para-cb9d49b4a9d1b55bd2348323864d78dc",
            "paragraph_ref": "e",
            "sentence_ids": [
              "e1"
            ],
            "start": 19,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "site-43621652-04"
          },
          {
            "id": "span-af05815520e74c8f612e4239ad29eade",
            "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
            "paragraph_id": "para-60352e7eb4291cd681ce9b3a362b3d8e",
            "paragraph_ref": "g",
            "sentence_ids": [
              "g1"
            ],
            "start": 0,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "The register lists site-43621652-06"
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
        "prompt": "What site-43621652 detail appears at number 5?",
        "options": [
          {
            "id": "option-405e86d5b6a806f7d83436ed865620de",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-856062ec5961955f9deae0e23e5898b8",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-9a358d749daef388b8b278496d7311a6",
            "text": "Detail 5 choice a with different wording"
          },
          {
            "id": "option-f415ffb5055cc51dcb5f59917c99b7b9",
            "text": "Detail 5 choice d"
          }
        ],
        "keyed_option": {
          "id": "option-9a358d749daef388b8b278496d7311a6",
          "text": "Detail 5 choice a with different wording"
        },
        "keyed_answer": "option-9a358d749daef388b8b278496d7311a6",
        "approved_answer": "Detail 5 choice a",
        "evidence_identifiers": [
          "e1",
          "g1"
        ],
        "authored_evidence": [
          {
            "id": "span-bc180656c74b16364874233afd5bec18",
            "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
            "paragraph_id": "para-cb9d49b4a9d1b55bd2348323864d78dc",
            "paragraph_ref": "e",
            "sentence_ids": [
              "e1"
            ],
            "start": 19,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "site-43621652-04"
          },
          {
            "id": "span-af05815520e74c8f612e4239ad29eade",
            "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
            "paragraph_id": "para-60352e7eb4291cd681ce9b3a362b3d8e",
            "paragraph_ref": "g",
            "sentence_ids": [
              "g1"
            ],
            "start": 0,
            "end": 35,
            "offset_unit": "paragraph_character",
            "text": "The register lists site-43621652-06"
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
        "f6",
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
        "i6",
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
        "question_prompt": "What site-43621652 detail appears at number 5?",
        "paragraphs": [
          {
            "ref": "e",
            "text": "The register lists site-43621652-04. 262589: The group met without a formal chair, since nobody had offered to lead the discussion. 6897798: The manager cancelled the appointment and put the newspapers back on their original shelf. 4778842: Once the shelves were empty, people brought the books down to the tram stop together. 8529822 5718955 5348263 9754866 5402016 527039 8465189 7083525 8117523 7377438 1542661 1132916 2725131 3435374 7416207 3353075 6545166"
          },
          {
            "ref": "g",
            "text": "The register lists site-43621652-06. 2896046: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 1404678: People agreed to keep detailed records and come back before the end of the month. 7244063: After lunch, visitors could examine the notes next to the window near the staircase. 3605082 6641775 6184442 6313039 8033945 9814802 8054229 2806309 7500876 2822660 3653492 2816735 7008331 2731598 4905375 2201527 25325"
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
      "question_id": "unit-195ea8f83132ebaa0a331bb8b34139fd",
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
              "text": "site-43621652-04",
              "sentence_id": null,
              "context": null
            },
            {
              "paragraph": "g",
              "text": "The register lists site-43621652-06",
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
        "prompt": "What site-43621652 detail appears at number 5?",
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
              "text": "site-43621652-04",
              "sentence_id": null,
              "context": null
            },
            {
              "paragraph": "g",
              "text": "The register lists site-43621652-06",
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
  "frozen_passage_fingerprint": "0e9c6caed8f3329608d5271b566d0d70f6780281efc5139c4ecbfa994526f2b7"
}
```

### 2026-12-31 04:29:16 +0330 · refine · operation-started

[Event 64](events/000064-20261231-042916+0330-refine-operation-started.json)

```
{
  "module_id": "83ecfddd-43ac-42b4-96c2-dd1daba45b41",
  "operation": "refine",
  "request": {
    "_candidate_id": "83ecfddd-43ac-42b4-96c2-dd1daba45b41",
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
          "prompt": "What site-43621652 detail appears at number 5?",
          "options": [
            {
              "id": "option-405e86d5b6a806f7d83436ed865620de",
              "text": "Detail 5 choice b"
            },
            {
              "id": "option-856062ec5961955f9deae0e23e5898b8",
              "text": "Detail 5 choice c"
            },
            {
              "id": "option-9a358d749daef388b8b278496d7311a6",
              "text": "Detail 5 choice a with different wording"
            },
            {
              "id": "option-f415ffb5055cc51dcb5f59917c99b7b9",
              "text": "Detail 5 choice d"
            }
          ],
          "keyed_option": {
            "id": "option-9a358d749daef388b8b278496d7311a6",
            "text": "Detail 5 choice a with different wording"
          },
          "keyed_answer": "option-9a358d749daef388b8b278496d7311a6",
          "approved_answer": "Detail 5 choice a",
          "evidence_identifiers": [
            "e1",
            "g1"
          ],
          "authored_evidence": [
            {
              "id": "span-bc180656c74b16364874233afd5bec18",
              "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
              "paragraph_id": "para-cb9d49b4a9d1b55bd2348323864d78dc",
              "paragraph_ref": "e",
              "sentence_ids": [
                "e1"
              ],
              "start": 19,
              "end": 35,
              "offset_unit": "paragraph_character",
              "text": "site-43621652-04"
            },
            {
              "id": "span-af05815520e74c8f612e4239ad29eade",
              "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
              "paragraph_id": "para-60352e7eb4291cd681ce9b3a362b3d8e",
              "paragraph_ref": "g",
              "sentence_ids": [
                "g1"
              ],
              "start": 0,
              "end": 35,
              "offset_unit": "paragraph_character",
              "text": "The register lists site-43621652-06"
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
          "prompt": "What site-43621652 detail appears at number 5?",
          "options": [
            {
              "id": "option-405e86d5b6a806f7d83436ed865620de",
              "text": "Detail 5 choice b"
            },
            {
              "id": "option-856062ec5961955f9deae0e23e5898b8",
              "text": "Detail 5 choice c"
            },
            {
              "id": "option-9a358d749daef388b8b278496d7311a6",
              "text": "Detail 5 choice a with different wording"
            },
            {
              "id": "option-f415ffb5055cc51dcb5f59917c99b7b9",
              "text": "Detail 5 choice d"
            }
          ],
          "keyed_option": {
            "id": "option-9a358d749daef388b8b278496d7311a6",
            "text": "Detail 5 choice a with different wording"
          },
          "keyed_answer": "option-9a358d749daef388b8b278496d7311a6",
          "approved_answer": "Detail 5 choice a",
          "evidence_identifiers": [
            "e1",
            "g1"
          ],
          "authored_evidence": [
            {
              "id": "span-bc180656c74b16364874233afd5bec18",
              "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
              "paragraph_id": "para-cb9d49b4a9d1b55bd2348323864d78dc",
              "paragraph_ref": "e",
              "sentence_ids": [
                "e1"
              ],
              "start": 19,
              "end": 35,
              "offset_unit": "paragraph_character",
              "text": "site-43621652-04"
            },
            {
              "id": "span-af05815520e74c8f612e4239ad29eade",
              "passage_id": "passage-921eafb39bc20a99d25738b95480b996",
              "paragraph_id": "para-60352e7eb4291cd681ce9b3a362b3d8e",
              "paragraph_ref": "g",
              "sentence_ids": [
                "g1"
              ],
              "start": 0,
              "end": 35,
              "offset_unit": "paragraph_character",
              "text": "The register lists site-43621652-06"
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
          "f6",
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
          "i6",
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
          "question_prompt": "What site-43621652 detail appears at number 5?",
          "paragraphs": [
            {
              "ref": "e",
              "text": "The register lists site-43621652-04. 262589: The group met without a formal chair, since nobody had offered to lead the discussion. 6897798: The manager cancelled the appointment and put the newspapers back on their original shelf. 4778842: Once the shelves were empty, people brought the books down to the tram stop together. 8529822 5718955 5348263 9754866 5402016 527039 8465189 7083525 8117523 7377438 1542661 1132916 2725131 3435374 7416207 3353075 6545166"
            },
            {
              "ref": "g",
              "text": "The register lists site-43621652-06. 2896046: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 1404678: People agreed to keep detailed records and come back before the end of the month. 7244063: After lunch, visitors could examine the notes next to the window near the staircase. 3605082 6641775 6184442 6313039 8033945 9814802 8054229 2806309 7500876 2822660 3653492 2816735 7008331 2731598 4905375 2201527 25325"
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
        "question_id": "unit-195ea8f83132ebaa0a331bb8b34139fd",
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
                "text": "site-43621652-04",
                "sentence_id": null,
                "context": null
              },
              {
                "paragraph": "g",
                "text": "The register lists site-43621652-06",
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
          "prompt": "What site-43621652 detail appears at number 5?",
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
                "text": "site-43621652-04",
                "sentence_id": null,
                "context": null
              },
              {
                "paragraph": "g",
                "text": "The register lists site-43621652-06",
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
          "title": "site-43621652",
          "paragraphs": [
            {
              "ref": "a",
              "text": "The register lists site-43621652-00, site-43621652-01, site-43621652-alternate. 4803913: During the second visit, each child received a card with a picture of the garden. 8085403: During the second visit, each child received a card with a picture of the garden. 7599001: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3889440 2305182 2277365 5795350 6308866 6896123 7374461 1104857 7569122 1823521 4053573 9206593 905771 6476707 6445012"
            },
            {
              "ref": "b",
              "text": "The register lists site-43621652-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 368647: One director worried that changing the entrance would make the building harder to find. 3513442: During the second visit, each child received a card with a picture of the garden. 3392234: The new assistant was patient with callers and always let them explain what had happened. 4319940 972179"
            },
            {
              "ref": "c",
              "text": "The register lists site-43621652-02. 9882115: Once the shelves were empty, people brought the books down to the tram stop together. 4701623: The manager cancelled the appointment and put the newspapers back on their original shelf. 1523198: Once the shelves were empty, people brought the books down to the tram stop together. 8229945 7384713 3553319 3893514 2004999 6422451 5398330 8494838 9335364 5432079 5081946 8924865 4102280 7445168 8788763 7472564 8987991"
            },
            {
              "ref": "d",
              "text": "The register lists site-43621652-03. 6208099: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 5886867: The manager cancelled the appointment and put the newspapers back on their original shelf. 9294331: At first, the application arrived in a sealed envelope that someone left by the main door. 4877082 4647487 88584 6323236 8911519 6801013 6450030 681257 9589447 9239736 1133042 3538994 9056768 7101413 5053808 2904622"
            },
            {
              "ref": "e",
              "text": "The register lists site-43621652-04. 262589: The group met without a formal chair, since nobody had offered to lead the discussion. 6897798: The manager cancelled the appointment and put the newspapers back on their original shelf. 4778842: Once the shelves were empty, people brought the books down to the tram stop together. 8529822 5718955 5348263 9754866 5402016 527039 8465189 7083525 8117523 7377438 1542661 1132916 2725131 3435374 7416207 3353075 6545166"
            },
            {
              "ref": "f",
              "text": "The register lists site-43621652-05. 5492283: One director worried that changing the entrance would make the building harder to find. 947071: Before the holidays, the committee asked residents to write one observation on a postcard. 6600223: Once the shelves were empty, people brought the books down to the tram stop together. 5414126: The new assistant was patient with callers and always let them explain what had happened. 9948846 7822222"
            },
            {
              "ref": "g",
              "text": "The register lists site-43621652-06. 2896046: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 1404678: People agreed to keep detailed records and come back before the end of the month. 7244063: After lunch, visitors could examine the notes next to the window near the staircase. 3605082 6641775 6184442 6313039 8033945 9814802 8054229 2806309 7500876 2822660 3653492 2816735 7008331 2731598 4905375 2201527 25325"
            },
            {
              "ref": "h",
              "text": "The register lists site-43621652-07. 679651: People agreed to keep detailed records and come back before the end of the month. 4191577: One director worried that changing the entrance would make the building harder to find. 4467054: After lunch, visitors could examine the notes next to the window near the staircase. 8098000: Before the holidays, the committee asked residents to write one observation on a postcard. 1121057 8781055 1893387"
            },
            {
              "ref": "i",
              "text": "The register lists site-43621652-08. 7375539: At first, the application arrived in a sealed envelope that someone left by the main door. 1683488: A month earlier, these changes would have seemed impossible to everyone in the room. 3442769: When the rain stopped, the younger volunteers carried every box back inside. 8648412: At first, the application arrived in a sealed envelope that someone left by the main door. 2272999 7308863"
            },
            {
              "ref": "j",
              "text": "The register lists site-43621652-09. 1807213: The night staff disagreed with the decision and asked the director to leave the gate open. 5886001: Before the holidays, the committee asked residents to write one observation on a postcard. 158862: At first, the application arrived in a sealed envelope that someone left by the main door. 3087100 835436 4237938 3267337 6874708 4647913 3619177 3391338 7505863 7517484 8413286 5453656 8497357 6132620 8879142"
            },
            {
              "ref": "k",
              "text": "The register lists site-43621652-10. 4520379: The group met without a formal chair, since nobody had offered to lead the discussion. 5462805: The night staff disagreed with the decision and asked the director to leave the gate open. 153126: People agreed to keep detailed records and come back before the end of the month. 3593648 5958690 3856731 2913101 8706247 7691070 6732918 4957919 465067 6469352 3719414 3576974 9657989 4965942 307321"
            }
          ],
          "groups": []
        }
      ],
      "questions": [
        {
          "slot": "q-a-5",
          "prompt": "What site-43621652 detail appears at number 5?",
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
                "text": "site-43621652-04",
                "sentence_id": null,
                "context": null
              },
              {
                "paragraph": "g",
                "text": "The register lists site-43621652-06",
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
        "text": "[a1] The register lists site-43621652-00, site-43621652-01, site-43621652-alternate. [a2] 4803913: During the second visit, each child received a card with a picture of the garden. [a3] 8085403: During the second visit, each child received a card with a picture of the garden. [a4] 7599001: Several neighbours hoped to share the equipment, although the old timetable made that hard. [a5] 3889440 2305182 2277365 5795350 6308866 6896123 7374461 1104857 7569122 1823521 4053573 9206593 905771 6476707 6445012"
      },
      {
        "ref": "b",
        "text": "[b1] The register lists site-43621652-03. [b2] It is open. [b3] The cabinet and the ledger are locked, and the noticeboard is covered. [b4] 368647: One director worried that changing the entrance would make the building harder to find. [b5] 3513442: During the second visit, each child received a card with a picture of the garden. [b6] 3392234: The new assistant was patient with callers and always let them explain what had happened. [b7] 4319940 972179"
      },
      {
        "ref": "c",
        "text": "[c1] The register lists site-43621652-02. [c2] 9882115: Once the shelves were empty, people brought the books down to the tram stop together. [c3] 4701623: The manager cancelled the appointment and put the newspapers back on their original shelf. [c4] 1523198: Once the shelves were empty, people brought the books down to the tram stop together. [c5] 8229945 7384713 3553319 3893514 2004999 6422451 5398330 8494838 9335364 5432079 5081946 8924865 4102280 7445168 8788763 7472564 8987991"
      },
      {
        "ref": "d",
        "text": "[d1] The register lists site-43621652-03. [d2] 6208099: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. [d3] 5886867: The manager cancelled the appointment and put the newspapers back on their original shelf. [d4] 9294331: At first, the application arrived in a sealed envelope that someone left by the main door. [d5] 4877082 4647487 88584 6323236 8911519 6801013 6450030 681257 9589447 9239736 1133042 3538994 9056768 7101413 5053808 2904622"
      },
      {
        "ref": "e",
        "text": "[e1] The register lists site-43621652-04. [e2] 262589: The group met without a formal chair, since nobody had offered to lead the discussion. [e3] 6897798: The manager cancelled the appointment and put the newspapers back on their original shelf. [e4] 4778842: Once the shelves were empty, people brought the books down to the tram stop together. [e5] 8529822 5718955 5348263 9754866 5402016 527039 8465189 7083525 8117523 7377438 1542661 1132916 2725131 3435374 7416207 3353075 6545166"
      },
      {
        "ref": "f",
        "text": "[f1] The register lists site-43621652-05. [f2] 5492283: One director worried that changing the entrance would make the building harder to find. [f3] 947071: Before the holidays, the committee asked residents to write one observation on a postcard. [f4] 6600223: Once the shelves were empty, people brought the books down to the tram stop together. [f5] 5414126: The new assistant was patient with callers and always let them explain what had happened. [f6] 9948846 7822222"
      },
      {
        "ref": "g",
        "text": "[g1] The register lists site-43621652-06. [g2] 2896046: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. [g3] 1404678: People agreed to keep detailed records and come back before the end of the month. [g4] 7244063: After lunch, visitors could examine the notes next to the window near the staircase. [g5] 3605082 6641775 6184442 6313039 8033945 9814802 8054229 2806309 7500876 2822660 3653492 2816735 7008331 2731598 4905375 2201527 25325"
      },
      {
        "ref": "h",
        "text": "[h1] The register lists site-43621652-07. [h2] 679651: People agreed to keep detailed records and come back before the end of the month. [h3] 4191577: One director worried that changing the entrance would make the building harder to find. [h4] 4467054: After lunch, visitors could examine the notes next to the window near the staircase. [h5] 8098000: Before the holidays, the committee asked residents to write one observation on a postcard. [h6] 1121057 8781055 1893387"
      },
      {
        "ref": "i",
        "text": "[i1] The register lists site-43621652-08. [i2] 7375539: At first, the application arrived in a sealed envelope that someone left by the main door. [i3] 1683488: A month earlier, these changes would have seemed impossible to everyone in the room. [i4] 3442769: When the rain stopped, the younger volunteers carried every box back inside. [i5] 8648412: At first, the application arrived in a sealed envelope that someone left by the main door. [i6] 2272999 7308863"
      },
      {
        "ref": "j",
        "text": "[j1] The register lists site-43621652-09. [j2] 1807213: The night staff disagreed with the decision and asked the director to leave the gate open. [j3] 5886001: Before the holidays, the committee asked residents to write one observation on a postcard. [j4] 158862: At first, the application arrived in a sealed envelope that someone left by the main door. [j5] 3087100 835436 4237938 3267337 6874708 4647913 3619177 3391338 7505863 7517484 8413286 5453656 8497357 6132620 8879142"
      },
      {
        "ref": "k",
        "text": "[k1] The register lists site-43621652-10. [k2] 4520379: The group met without a formal chair, since nobody had offered to lead the discussion. [k3] 5462805: The night staff disagreed with the decision and asked the director to leave the gate open. [k4] 153126: People agreed to keep detailed records and come back before the end of the month. [k5] 3593648 5958690 3856731 2913101 8706247 7691070 6732918 4957919 465067 6469352 3719414 3576974 9657989 4965942 307321"
      }
    ],
    "passage_version": "ab38c43130fdd3c589ef6ce6578d6e5b8082a1169de568350766e4ec79ee3ec5",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 79,
        "text": "The register lists site-43621652-00, site-43621652-01, site-43621652-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 80,
        "end": 170,
        "text": "4803913: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 171,
        "end": 261,
        "text": "8085403: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 262,
        "end": 362,
        "text": "7599001: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 363,
        "end": 481,
        "text": "3889440 2305182 2277365 5795350 6308866 6896123 7374461 1104857 7569122 1823521 4053573 9206593 905771 6476707 6445012"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 36,
        "text": "The register lists site-43621652-03."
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
        "end": 215,
        "text": "368647: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 216,
        "end": 306,
        "text": "3513442: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 307,
        "end": 405,
        "text": "3392234: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 406,
        "end": 420,
        "text": "4319940 972179"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 36,
        "text": "The register lists site-43621652-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 37,
        "end": 131,
        "text": "9882115: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 132,
        "end": 231,
        "text": "4701623: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 232,
        "end": 326,
        "text": "1523198: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 327,
        "end": 462,
        "text": "8229945 7384713 3553319 3893514 2004999 6422451 5398330 8494838 9335364 5432079 5081946 8924865 4102280 7445168 8788763 7472564 8987991"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 36,
        "text": "The register lists site-43621652-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 37,
        "end": 135,
        "text": "6208099: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 136,
        "end": 235,
        "text": "5886867: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 236,
        "end": 335,
        "text": "9294331: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 336,
        "end": 460,
        "text": "4877082 4647487 88584 6323236 8911519 6801013 6450030 681257 9589447 9239736 1133042 3538994 9056768 7101413 5053808 2904622"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 36,
        "text": "The register lists site-43621652-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 37,
        "end": 131,
        "text": "262589: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 132,
        "end": 231,
        "text": "6897798: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 232,
        "end": 326,
        "text": "4778842: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 327,
        "end": 461,
        "text": "8529822 5718955 5348263 9754866 5402016 527039 8465189 7083525 8117523 7377438 1542661 1132916 2725131 3435374 7416207 3353075 6545166"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 36,
        "text": "The register lists site-43621652-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 37,
        "end": 133,
        "text": "5492283: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 134,
        "end": 232,
        "text": "947071: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 233,
        "end": 327,
        "text": "6600223: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 328,
        "end": 426,
        "text": "5414126: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "f6",
        "paragraph": "f",
        "start": 427,
        "end": 442,
        "text": "9948846 7822222"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 36,
        "text": "The register lists site-43621652-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 37,
        "end": 135,
        "text": "2896046: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 136,
        "end": 226,
        "text": "1404678: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 227,
        "end": 320,
        "text": "7244063: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 321,
        "end": 454,
        "text": "3605082 6641775 6184442 6313039 8033945 9814802 8054229 2806309 7500876 2822660 3653492 2816735 7008331 2731598 4905375 2201527 25325"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 36,
        "text": "The register lists site-43621652-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 37,
        "end": 126,
        "text": "679651: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 127,
        "end": 223,
        "text": "4191577: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 224,
        "end": 317,
        "text": "4467054: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 318,
        "end": 417,
        "text": "8098000: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "start": 418,
        "end": 441,
        "text": "1121057 8781055 1893387"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 36,
        "text": "The register lists site-43621652-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 37,
        "end": 136,
        "text": "7375539: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 137,
        "end": 230,
        "text": "1683488: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 231,
        "end": 316,
        "text": "3442769: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 317,
        "end": 416,
        "text": "8648412: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "start": 417,
        "end": 432,
        "text": "2272999 7308863"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "start": 0,
        "end": 36,
        "text": "The register lists site-43621652-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "start": 37,
        "end": 136,
        "text": "1807213: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "start": 137,
        "end": 236,
        "text": "5886001: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "start": 237,
        "end": 335,
        "text": "158862: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "start": 336,
        "end": 454,
        "text": "3087100 835436 4237938 3267337 6874708 4647913 3619177 3391338 7505863 7517484 8413286 5453656 8497357 6132620 8879142"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "start": 0,
        "end": 36,
        "text": "The register lists site-43621652-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "start": 37,
        "end": 132,
        "text": "4520379: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "start": 133,
        "end": 232,
        "text": "5462805: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "start": 233,
        "end": 322,
        "text": "153126: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "start": 323,
        "end": 440,
        "text": "3593648 5958690 3856731 2913101 8706247 7691070 6732918 4957919 465067 6469352 3719414 3576974 9657989 4965942 307321"
      }
    ]
  }
}
```

### 2026-12-31 04:29:16 +0330 · refine · decoded-response

[Event 65](events/000065-20261231-042916+0330-refine-decoded-response.json)

```
{
  "questions": {
    "q-a-5": {
      "slot": "q-a-5",
      "prompt": "What site-43621652 detail appears at number 5?",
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
            "text": "site-43621652-04",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "g",
            "text": "The register lists site-43621652-06",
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

### 2026-12-31 04:29:16 +0330 · refine · validated-response

[Event 66](events/000066-20261231-042916+0330-refine-validated-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "site-43621652",
      "paragraphs": [
        {
          "ref": "a",
          "text": "The register lists site-43621652-00, site-43621652-01, site-43621652-alternate. 4803913: During the second visit, each child received a card with a picture of the garden. 8085403: During the second visit, each child received a card with a picture of the garden. 7599001: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3889440 2305182 2277365 5795350 6308866 6896123 7374461 1104857 7569122 1823521 4053573 9206593 905771 6476707 6445012"
        },
        {
          "ref": "b",
          "text": "The register lists site-43621652-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 368647: One director worried that changing the entrance would make the building harder to find. 3513442: During the second visit, each child received a card with a picture of the garden. 3392234: The new assistant was patient with callers and always let them explain what had happened. 4319940 972179"
        },
        {
          "ref": "c",
          "text": "The register lists site-43621652-02. 9882115: Once the shelves were empty, people brought the books down to the tram stop together. 4701623: The manager cancelled the appointment and put the newspapers back on their original shelf. 1523198: Once the shelves were empty, people brought the books down to the tram stop together. 8229945 7384713 3553319 3893514 2004999 6422451 5398330 8494838 9335364 5432079 5081946 8924865 4102280 7445168 8788763 7472564 8987991"
        },
        {
          "ref": "d",
          "text": "The register lists site-43621652-03. 6208099: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 5886867: The manager cancelled the appointment and put the newspapers back on their original shelf. 9294331: At first, the application arrived in a sealed envelope that someone left by the main door. 4877082 4647487 88584 6323236 8911519 6801013 6450030 681257 9589447 9239736 1133042 3538994 9056768 7101413 5053808 2904622"
        },
        {
          "ref": "e",
          "text": "The register lists site-43621652-04. 262589: The group met without a formal chair, since nobody had offered to lead the discussion. 6897798: The manager cancelled the appointment and put the newspapers back on their original shelf. 4778842: Once the shelves were empty, people brought the books down to the tram stop together. 8529822 5718955 5348263 9754866 5402016 527039 8465189 7083525 8117523 7377438 1542661 1132916 2725131 3435374 7416207 3353075 6545166"
        },
        {
          "ref": "f",
          "text": "The register lists site-43621652-05. 5492283: One director worried that changing the entrance would make the building harder to find. 947071: Before the holidays, the committee asked residents to write one observation on a postcard. 6600223: Once the shelves were empty, people brought the books down to the tram stop together. 5414126: The new assistant was patient with callers and always let them explain what had happened. 9948846 7822222"
        },
        {
          "ref": "g",
          "text": "The register lists site-43621652-06. 2896046: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 1404678: People agreed to keep detailed records and come back before the end of the month. 7244063: After lunch, visitors could examine the notes next to the window near the staircase. 3605082 6641775 6184442 6313039 8033945 9814802 8054229 2806309 7500876 2822660 3653492 2816735 7008331 2731598 4905375 2201527 25325"
        },
        {
          "ref": "h",
          "text": "The register lists site-43621652-07. 679651: People agreed to keep detailed records and come back before the end of the month. 4191577: One director worried that changing the entrance would make the building harder to find. 4467054: After lunch, visitors could examine the notes next to the window near the staircase. 8098000: Before the holidays, the committee asked residents to write one observation on a postcard. 1121057 8781055 1893387"
        },
        {
          "ref": "i",
          "text": "The register lists site-43621652-08. 7375539: At first, the application arrived in a sealed envelope that someone left by the main door. 1683488: A month earlier, these changes would have seemed impossible to everyone in the room. 3442769: When the rain stopped, the younger volunteers carried every box back inside. 8648412: At first, the application arrived in a sealed envelope that someone left by the main door. 2272999 7308863"
        },
        {
          "ref": "j",
          "text": "The register lists site-43621652-09. 1807213: The night staff disagreed with the decision and asked the director to leave the gate open. 5886001: Before the holidays, the committee asked residents to write one observation on a postcard. 158862: At first, the application arrived in a sealed envelope that someone left by the main door. 3087100 835436 4237938 3267337 6874708 4647913 3619177 3391338 7505863 7517484 8413286 5453656 8497357 6132620 8879142"
        },
        {
          "ref": "k",
          "text": "The register lists site-43621652-10. 4520379: The group met without a formal chair, since nobody had offered to lead the discussion. 5462805: The night staff disagreed with the decision and asked the director to leave the gate open. 153126: People agreed to keep detailed records and come back before the end of the month. 3593648 5958690 3856731 2913101 8706247 7691070 6732918 4957919 465067 6469352 3719414 3576974 9657989 4965942 307321"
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
      "prompt": "What site-43621652 detail appears at number 1?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-43621652-00"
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
            "text": "site-43621652-00",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-2",
      "prompt": "What site-43621652 detail appears at number 2?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-43621652-01"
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
            "text": "site-43621652-01",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-3",
      "prompt": "What site-43621652 detail appears at number 3?",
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
            "text": "site-43621652-02",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-4",
      "prompt": "What site-43621652 detail appears at number 4?",
      "justification": "Fixture",
      "family": "REFERENCE_IDENTIFICATION",
      "candidate_id": "s-16cea1fe0378207f684da729af1058",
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
      "prompt": "What site-43621652 detail appears at number 5?",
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
            "text": "site-43621652-04",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "g",
            "text": "The register lists site-43621652-06",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-6",
      "prompt": "What site-43621652 detail appears at number 6?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "site-43621652-05",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-7",
      "prompt": "What site-43621652 detail appears at number 7?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-43621652-06",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-8",
      "prompt": "What site-43621652 detail appears at number 8?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-43621652-07",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-9",
      "prompt": "What site-43621652 detail appears at number 9?",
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
            "text": "site-43621652-08",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-10",
      "prompt": "What site-43621652 detail appears at number 10?",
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
            "text": "site-43621652-09",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "a",
            "text": "The register lists site-43621652-00, site-43621652-01, site-43621652-alternate",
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

### 2026-12-31 04:29:16 +0330 · refine · refinement-validated

[Event 70](events/000070-20261231-042916+0330-refine-refinement-validated.json)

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
        "prompt": "What site-43621652 detail appears at number 5?",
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
              "text": "site-43621652-04",
              "sentence_id": null,
              "context": null
            },
            {
              "paragraph": "g",
              "text": "The register lists site-43621652-06",
              "sentence_id": null,
              "context": null
            }
          ],
          "sentence_ids": []
        }
      },
      "after": {
        "slot": "q-a-5",
        "prompt": "What site-43621652 detail appears at number 5?",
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
              "text": "site-43621652-04",
              "sentence_id": null,
              "context": null
            },
            {
              "paragraph": "g",
              "text": "The register lists site-43621652-06",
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
  "frozen_passage_fingerprint": "805004c447317bd5dc7138e4e91b0e070e6503f88433882b0ea50f4ec41428b2",
  "requires_fresh_review": true
}
```

## Final result

```
{
  "status": "rejected",
  "blueprint_version": "2.6.0",
  "blueprint_hash": "7355364d3fe282d93ba874f03faed3a4609faf53d79d7d90201bf5fbf2890aa7",
  "completed": "2026-12-31 04:29:17 +0330",
  "last_completed_stage": "rejection_adjudication",
  "final_rejection_reason": "opportunity_answer_changed",
  "retry_number": 0,
  "recovery_count": 0,
  "inference_operations_started": 10,
  "generation_started_at": "2026-12-31T00:59:13.994745Z",
  "generation_completed_at": "2026-12-31T00:59:17.784959Z",
  "generation_duration_ms": 3779,
  "generation_duration_seconds": 3.779,
  "reason": "opportunity_answer_changed",
  "chain_operations": 10,
  "elapsed_ms": 3953,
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
    "45ed58fdd9a13bcc8476c25575c3d02b0c47ff8b6bd755414779c8ea94aa3c64": "rejected",
    "40b6ad0537db26eb21376e3176457e274455f420b1601cb3c7e54c27df57eea6": "rejected"
  },
  "reported_cost": "Not available"
}
```
