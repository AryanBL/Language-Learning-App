# Reading attempt

## Attempt overview

Created 2026-12-31 04:13:31 +0330 (Asia/Tehran). Noted status: approved.

```
{
  "logging_schema_version": 1,
  "attempt_id": "9bb42ff8-a4b3-4385-892f-383a8c125c70",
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
  "session_id": "7754cd24-c181-46d7-a23f-614b7a169d7b",
  "provider_and_model": {
    "provider": "injected"
  }
}
```

[Timeline](timeline.md) · [Attempt metadata](attempt.json)

## Generation configuration

### 2026-12-31 04:13:31 +0330 · configuration · assessment-contract

[Event 2](events/000002-20261231-041331+0330-configuration-assessment-contract.json)

```
{
  "module_id": "7b0674cd-0ad0-4b4e-bf9e-d29123ebf50a",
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
      "topic": "technology in daily life",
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
    "operations": 16,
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
    "deadline_at": "2026-12-31T00:58:31.621824+00:00"
  }
}
```

## Passage generation

### 2026-12-31 04:13:31 +0330 · passage · operation-started

[Event 5](events/000005-20261231-041331+0330-passage-operation-started.json)

```
{
  "module_id": "7b0674cd-0ad0-4b4e-bf9e-d29123ebf50a",
  "operation": "generate",
  "request": {
    "_candidate_id": "7b0674cd-0ad0-4b4e-bf9e-d29123ebf50a",
    "slots": [
      {
        "slot": "passage-a",
        "band": "B2",
        "genre": "formal_correspondence",
        "topic": "technology in daily life",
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

### 2026-12-31 04:13:31 +0330 · passage · decoded-response

[Event 6](events/000006-20261231-041331+0330-passage-decoded-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "site-86734551",
      "paragraphs": [
        {
          "ref": "a",
          "text": "The register lists site-86734551-00, site-86734551-01, site-86734551-alternate. 5192386: One director worried that changing the entrance would make the building harder to find. 484953: Once the shelves were empty, people brought the books down to the tram stop together. 4136735: One director worried that changing the entrance would make the building harder to find. 9335217 3305511 8326236 2453228 7634203 3648784 9745867 418010 7931912 3745076 8636530 2566321 1544685 1613996 6005311 9287166"
        },
        {
          "ref": "b",
          "text": "The register lists site-86734551-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 6756082: The group met without a formal chair, since nobody had offered to lead the discussion. 6384678: The night staff disagreed with the decision and asked the director to leave the gate open. 4831223 3442336 2583428 1185879 6723354 7304080 3408995 9240139 499192 8183078 3419064 9470933 8364012 1587190 4015807 5174488"
        },
        {
          "ref": "c",
          "text": "The register lists site-86734551-02. 5859842: Older visitors wanted a bench beside the water so they could rest during the walk. 2696611: A month earlier, these changes would have seemed impossible to everyone in the room. 4355318: At first, the application arrived in a sealed envelope that someone left by the main door. 1701507 3333337 8309980 1244265 6143178 8103690 1585872 5052526 9633517 5233396 3708562 4497158 9824151 2110680 7156672 6841522"
        },
        {
          "ref": "d",
          "text": "The register lists site-86734551-03. 9005625: Once the shelves were empty, people brought the books down to the tram stop together. 7624816: During the second visit, each child received a card with a picture of the garden. 4289043: Older visitors wanted a bench beside the water so they could rest during the walk. 3291892 4506018 2721633 3493738 8774486 7825440 2129780 4288766 7797794 7978279 4538069 7559142 7268297 3969367 6461777 9037081"
        },
        {
          "ref": "e",
          "text": "The register lists site-86734551-04. 4712762: The group met without a formal chair, since nobody had offered to lead the discussion. 5849399: During the second visit, each child received a card with a picture of the garden. 2349902: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 873772 9297101 5472090 3762345 8820287 2296188 5398106 5489692 4741905 1279316 6175040 3970503 8513756 8710446 3334475 8123869"
        },
        {
          "ref": "f",
          "text": "The register lists site-86734551-05. 9465399: The manager cancelled the appointment and put the newspapers back on their original shelf. 375800: Several neighbours hoped to share the equipment, although the old timetable made that hard. 1793030: The night staff disagreed with the decision and asked the director to leave the gate open. 4846428 1433098 9639058 9520747 5456619 4314746 8233952 8801657 1194225 4014324 2910829 2369573 7439992 1786682 6199290 7981098 1401568"
        },
        {
          "ref": "g",
          "text": "The register lists site-86734551-06. 1429034: One director worried that changing the entrance would make the building harder to find. 3408558: After lunch, visitors could examine the notes next to the window near the staircase. 1377430: One director worried that changing the entrance would make the building harder to find. 7042413: After lunch, visitors could examine the notes next to the window near the staircase. 3702354 260453 8826630 5250422"
        },
        {
          "ref": "h",
          "text": "The register lists site-86734551-07. 6497246: After lunch, visitors could examine the notes next to the window near the staircase. 4684936: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 2651275: Older visitors wanted a bench beside the water so they could rest during the walk. 5640245 9727321 1273236 2348565 6834515 558397 3726013 6992056 1831230 2473855 9086122 9498763 7862854 9524526 9340509 2192820 5800617"
        },
        {
          "ref": "i",
          "text": "The register lists site-86734551-08. 9565270: Once the shelves were empty, people brought the books down to the tram stop together. 3865082: Several neighbours hoped to share the equipment, although the old timetable made that hard. 5089495: During the second visit, each child received a card with a picture of the garden. 8210241 7283208 2603583 9387569 3056500 3669378 4157542 8081926 9593875 5602441 6019417 5972573 9461170 4382143 5476985 9432919 8668379"
        },
        {
          "ref": "j",
          "text": "The register lists site-86734551-09. 3129555: During the second visit, each child received a card with a picture of the garden. 1045971: A month earlier, these changes would have seemed impossible to everyone in the room. 9334678: The new assistant was patient with callers and always let them explain what had happened. 2553061 9623283 5684933 8440258 3898070 9223290 3066477 310740 386169 7504031 5529027 7622639 3454551 7083586 1069389 8903623 9202277"
        },
        {
          "ref": "k",
          "text": "The register lists site-86734551-10. 4225933: People agreed to keep detailed records and come back before the end of the month. 7013325: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 846542: The night staff disagreed with the decision and asked the director to leave the gate open. 774152 7360686 1710886 2402751 7405184 7158157 1270554 108293 5084544 6402651 3754199 6991842 3426266 7889426 6575255"
        }
      ]
    }
  ]
}
```

### 2026-12-31 04:13:31 +0330 · passage · validated-response

[Event 7](events/000007-20261231-041331+0330-passage-validated-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "site-86734551",
      "paragraphs": [
        {
          "ref": "a",
          "text": "The register lists site-86734551-00, site-86734551-01, site-86734551-alternate. 5192386: One director worried that changing the entrance would make the building harder to find. 484953: Once the shelves were empty, people brought the books down to the tram stop together. 4136735: One director worried that changing the entrance would make the building harder to find. 9335217 3305511 8326236 2453228 7634203 3648784 9745867 418010 7931912 3745076 8636530 2566321 1544685 1613996 6005311 9287166"
        },
        {
          "ref": "b",
          "text": "The register lists site-86734551-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 6756082: The group met without a formal chair, since nobody had offered to lead the discussion. 6384678: The night staff disagreed with the decision and asked the director to leave the gate open. 4831223 3442336 2583428 1185879 6723354 7304080 3408995 9240139 499192 8183078 3419064 9470933 8364012 1587190 4015807 5174488"
        },
        {
          "ref": "c",
          "text": "The register lists site-86734551-02. 5859842: Older visitors wanted a bench beside the water so they could rest during the walk. 2696611: A month earlier, these changes would have seemed impossible to everyone in the room. 4355318: At first, the application arrived in a sealed envelope that someone left by the main door. 1701507 3333337 8309980 1244265 6143178 8103690 1585872 5052526 9633517 5233396 3708562 4497158 9824151 2110680 7156672 6841522"
        },
        {
          "ref": "d",
          "text": "The register lists site-86734551-03. 9005625: Once the shelves were empty, people brought the books down to the tram stop together. 7624816: During the second visit, each child received a card with a picture of the garden. 4289043: Older visitors wanted a bench beside the water so they could rest during the walk. 3291892 4506018 2721633 3493738 8774486 7825440 2129780 4288766 7797794 7978279 4538069 7559142 7268297 3969367 6461777 9037081"
        },
        {
          "ref": "e",
          "text": "The register lists site-86734551-04. 4712762: The group met without a formal chair, since nobody had offered to lead the discussion. 5849399: During the second visit, each child received a card with a picture of the garden. 2349902: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 873772 9297101 5472090 3762345 8820287 2296188 5398106 5489692 4741905 1279316 6175040 3970503 8513756 8710446 3334475 8123869"
        },
        {
          "ref": "f",
          "text": "The register lists site-86734551-05. 9465399: The manager cancelled the appointment and put the newspapers back on their original shelf. 375800: Several neighbours hoped to share the equipment, although the old timetable made that hard. 1793030: The night staff disagreed with the decision and asked the director to leave the gate open. 4846428 1433098 9639058 9520747 5456619 4314746 8233952 8801657 1194225 4014324 2910829 2369573 7439992 1786682 6199290 7981098 1401568"
        },
        {
          "ref": "g",
          "text": "The register lists site-86734551-06. 1429034: One director worried that changing the entrance would make the building harder to find. 3408558: After lunch, visitors could examine the notes next to the window near the staircase. 1377430: One director worried that changing the entrance would make the building harder to find. 7042413: After lunch, visitors could examine the notes next to the window near the staircase. 3702354 260453 8826630 5250422"
        },
        {
          "ref": "h",
          "text": "The register lists site-86734551-07. 6497246: After lunch, visitors could examine the notes next to the window near the staircase. 4684936: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 2651275: Older visitors wanted a bench beside the water so they could rest during the walk. 5640245 9727321 1273236 2348565 6834515 558397 3726013 6992056 1831230 2473855 9086122 9498763 7862854 9524526 9340509 2192820 5800617"
        },
        {
          "ref": "i",
          "text": "The register lists site-86734551-08. 9565270: Once the shelves were empty, people brought the books down to the tram stop together. 3865082: Several neighbours hoped to share the equipment, although the old timetable made that hard. 5089495: During the second visit, each child received a card with a picture of the garden. 8210241 7283208 2603583 9387569 3056500 3669378 4157542 8081926 9593875 5602441 6019417 5972573 9461170 4382143 5476985 9432919 8668379"
        },
        {
          "ref": "j",
          "text": "The register lists site-86734551-09. 3129555: During the second visit, each child received a card with a picture of the garden. 1045971: A month earlier, these changes would have seemed impossible to everyone in the room. 9334678: The new assistant was patient with callers and always let them explain what had happened. 2553061 9623283 5684933 8440258 3898070 9223290 3066477 310740 386169 7504031 5529027 7622639 3454551 7083586 1069389 8903623 9202277"
        },
        {
          "ref": "k",
          "text": "The register lists site-86734551-10. 4225933: People agreed to keep detailed records and come back before the end of the month. 7013325: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 846542: The night staff disagreed with the decision and asked the director to leave the gate open. 774152 7360686 1710886 2402751 7405184 7158157 1270554 108293 5084544 6402651 3754199 6991842 3426266 7889426 6575255"
        }
      ]
    }
  ]
}
```

### 2026-12-31 04:13:31 +0330 · passage · passage-validation

[Event 9](events/000009-20261231-041331+0330-passage-passage-validation.json)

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

### 2026-12-31 04:13:32 +0330 · passage_suitability · operation-started

[Event 11](events/000011-20261231-041332+0330-passage_suitability-operation-started.json)

```
{
  "module_id": "7b0674cd-0ad0-4b4e-bf9e-d29123ebf50a",
  "operation": "generate",
  "request": {
    "passage_version": "75c55da24072d878647c7e90a7769dfda53585bdcce7cf6f17ab15386dff3e55",
    "title": "site-86734551",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "text": "The register lists site-86734551-00, site-86734551-01, site-86734551-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "text": "5192386: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "text": "484953: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "text": "4136735: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "text": "9335217 3305511 8326236 2453228 7634203 3648784 9745867 418010 7931912 3745076 8636530 2566321 1544685 1613996 6005311 9287166"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "text": "The register lists site-86734551-03."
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
        "text": "6756082: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "text": "6384678: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "text": "4831223 3442336 2583428 1185879 6723354 7304080 3408995 9240139 499192 8183078 3419064 9470933 8364012 1587190 4015807 5174488"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "text": "The register lists site-86734551-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "text": "5859842: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "text": "2696611: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "text": "4355318: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "text": "1701507 3333337 8309980 1244265 6143178 8103690 1585872 5052526 9633517 5233396 3708562 4497158 9824151 2110680 7156672 6841522"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "text": "The register lists site-86734551-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "text": "9005625: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "text": "7624816: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "text": "4289043: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "text": "3291892 4506018 2721633 3493738 8774486 7825440 2129780 4288766 7797794 7978279 4538069 7559142 7268297 3969367 6461777 9037081"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "text": "The register lists site-86734551-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "text": "4712762: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "text": "5849399: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "text": "2349902: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "text": "873772 9297101 5472090 3762345 8820287 2296188 5398106 5489692 4741905 1279316 6175040 3970503 8513756 8710446 3334475 8123869"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "text": "The register lists site-86734551-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "text": "9465399: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "text": "375800: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "text": "1793030: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "text": "4846428 1433098 9639058 9520747 5456619 4314746 8233952 8801657 1194225 4014324 2910829 2369573 7439992 1786682 6199290 7981098 1401568"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "text": "The register lists site-86734551-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "text": "1429034: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "text": "3408558: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "text": "1377430: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "text": "7042413: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "text": "3702354 260453 8826630 5250422"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "text": "The register lists site-86734551-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "text": "6497246: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "text": "4684936: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "text": "2651275: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "text": "5640245 9727321 1273236 2348565 6834515 558397 3726013 6992056 1831230 2473855 9086122 9498763 7862854 9524526 9340509 2192820 5800617"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "text": "The register lists site-86734551-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "text": "9565270: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "text": "3865082: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "text": "5089495: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "text": "8210241 7283208 2603583 9387569 3056500 3669378 4157542 8081926 9593875 5602441 6019417 5972573 9461170 4382143 5476985 9432919 8668379"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "text": "The register lists site-86734551-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "text": "3129555: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "text": "1045971: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "text": "9334678: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "text": "2553061 9623283 5684933 8440258 3898070 9223290 3066477 310740 386169 7504031 5529027 7622639 3454551 7083586 1069389 8903623 9202277"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "text": "The register lists site-86734551-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "text": "4225933: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "text": "7013325: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "text": "846542: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "text": "774152 7360686 1710886 2402751 7405184 7158157 1270554 108293 5084544 6402651 3754199 6991842 3426266 7889426 6575255"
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
        "title": "site-86734551",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-86734551-00, site-86734551-01, site-86734551-alternate. 5192386: One director worried that changing the entrance would make the building harder to find. 484953: Once the shelves were empty, people brought the books down to the tram stop together. 4136735: One director worried that changing the entrance would make the building harder to find. 9335217 3305511 8326236 2453228 7634203 3648784 9745867 418010 7931912 3745076 8636530 2566321 1544685 1613996 6005311 9287166"
          },
          {
            "ref": "b",
            "text": "The register lists site-86734551-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 6756082: The group met without a formal chair, since nobody had offered to lead the discussion. 6384678: The night staff disagreed with the decision and asked the director to leave the gate open. 4831223 3442336 2583428 1185879 6723354 7304080 3408995 9240139 499192 8183078 3419064 9470933 8364012 1587190 4015807 5174488"
          },
          {
            "ref": "c",
            "text": "The register lists site-86734551-02. 5859842: Older visitors wanted a bench beside the water so they could rest during the walk. 2696611: A month earlier, these changes would have seemed impossible to everyone in the room. 4355318: At first, the application arrived in a sealed envelope that someone left by the main door. 1701507 3333337 8309980 1244265 6143178 8103690 1585872 5052526 9633517 5233396 3708562 4497158 9824151 2110680 7156672 6841522"
          },
          {
            "ref": "d",
            "text": "The register lists site-86734551-03. 9005625: Once the shelves were empty, people brought the books down to the tram stop together. 7624816: During the second visit, each child received a card with a picture of the garden. 4289043: Older visitors wanted a bench beside the water so they could rest during the walk. 3291892 4506018 2721633 3493738 8774486 7825440 2129780 4288766 7797794 7978279 4538069 7559142 7268297 3969367 6461777 9037081"
          },
          {
            "ref": "e",
            "text": "The register lists site-86734551-04. 4712762: The group met without a formal chair, since nobody had offered to lead the discussion. 5849399: During the second visit, each child received a card with a picture of the garden. 2349902: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 873772 9297101 5472090 3762345 8820287 2296188 5398106 5489692 4741905 1279316 6175040 3970503 8513756 8710446 3334475 8123869"
          },
          {
            "ref": "f",
            "text": "The register lists site-86734551-05. 9465399: The manager cancelled the appointment and put the newspapers back on their original shelf. 375800: Several neighbours hoped to share the equipment, although the old timetable made that hard. 1793030: The night staff disagreed with the decision and asked the director to leave the gate open. 4846428 1433098 9639058 9520747 5456619 4314746 8233952 8801657 1194225 4014324 2910829 2369573 7439992 1786682 6199290 7981098 1401568"
          },
          {
            "ref": "g",
            "text": "The register lists site-86734551-06. 1429034: One director worried that changing the entrance would make the building harder to find. 3408558: After lunch, visitors could examine the notes next to the window near the staircase. 1377430: One director worried that changing the entrance would make the building harder to find. 7042413: After lunch, visitors could examine the notes next to the window near the staircase. 3702354 260453 8826630 5250422"
          },
          {
            "ref": "h",
            "text": "The register lists site-86734551-07. 6497246: After lunch, visitors could examine the notes next to the window near the staircase. 4684936: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 2651275: Older visitors wanted a bench beside the water so they could rest during the walk. 5640245 9727321 1273236 2348565 6834515 558397 3726013 6992056 1831230 2473855 9086122 9498763 7862854 9524526 9340509 2192820 5800617"
          },
          {
            "ref": "i",
            "text": "The register lists site-86734551-08. 9565270: Once the shelves were empty, people brought the books down to the tram stop together. 3865082: Several neighbours hoped to share the equipment, although the old timetable made that hard. 5089495: During the second visit, each child received a card with a picture of the garden. 8210241 7283208 2603583 9387569 3056500 3669378 4157542 8081926 9593875 5602441 6019417 5972573 9461170 4382143 5476985 9432919 8668379"
          },
          {
            "ref": "j",
            "text": "The register lists site-86734551-09. 3129555: During the second visit, each child received a card with a picture of the garden. 1045971: A month earlier, these changes would have seemed impossible to everyone in the room. 9334678: The new assistant was patient with callers and always let them explain what had happened. 2553061 9623283 5684933 8440258 3898070 9223290 3066477 310740 386169 7504031 5529027 7622639 3454551 7083586 1069389 8903623 9202277"
          },
          {
            "ref": "k",
            "text": "The register lists site-86734551-10. 4225933: People agreed to keep detailed records and come back before the end of the month. 7013325: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 846542: The night staff disagreed with the decision and asked the director to leave the gate open. 774152 7360686 1710886 2402751 7405184 7158157 1270554 108293 5084544 6402651 3754199 6991842 3426266 7889426 6575255"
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

### 2026-12-31 04:13:32 +0330 · passage_suitability · decoded-response

[Event 12](events/000012-20261231-041332+0330-passage_suitability-decoded-response.json)

```
{
  "passage_version": "75c55da24072d878647c7e90a7769dfda53585bdcce7cf6f17ab15386dff3e55",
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

### 2026-12-31 04:13:32 +0330 · passage_suitability · validated-response

[Event 13](events/000013-20261231-041332+0330-passage_suitability-validated-response.json)

```
{
  "passage_version": "75c55da24072d878647c7e90a7769dfda53585bdcce7cf6f17ab15386dff3e55",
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

### 2026-12-31 04:13:32 +0330 · passage_suitability · suitability-record-validation

[Event 15](events/000015-20261231-041332+0330-passage_suitability-suitability-record-validation.json)

```
{
  "attempt": 1,
  "passage_version": "75c55da24072d878647c7e90a7769dfda53585bdcce7cf6f17ab15386dff3e55",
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

### 2026-12-31 04:13:32 +0330 · passage_suitability · suitability-disposition

[Event 16](events/000016-20261231-041332+0330-passage_suitability-suitability-disposition.json)

```
{
  "passage_version": "75c55da24072d878647c7e90a7769dfda53585bdcce7cf6f17ab15386dff3e55",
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
  "global_operations_remaining": 14,
  "global_http_requests_remaining": 14
}
```

### 2026-12-31 04:13:33 +0330 · passage · passage-retained

[Event 49](events/000049-20261231-041333+0330-passage-passage-retained.json)

```
{
  "passage_version": "75c55da24072d878647c7e90a7769dfda53585bdcce7cf6f17ab15386dff3e55",
  "reason": "approved_opportunities_satisfy_blueprint"
}
```

### 2026-12-31 04:13:33 +0330 · passage · passage-frozen

[Event 51](events/000051-20261231-041333+0330-passage-passage-frozen.json)

```
[
  {
    "slot": "passage-a",
    "title": "site-86734551",
    "paragraphs": [
      {
        "ref": "a",
        "text": "The register lists site-86734551-00, site-86734551-01, site-86734551-alternate. 5192386: One director worried that changing the entrance would make the building harder to find. 484953: Once the shelves were empty, people brought the books down to the tram stop together. 4136735: One director worried that changing the entrance would make the building harder to find. 9335217 3305511 8326236 2453228 7634203 3648784 9745867 418010 7931912 3745076 8636530 2566321 1544685 1613996 6005311 9287166"
      },
      {
        "ref": "b",
        "text": "The register lists site-86734551-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 6756082: The group met without a formal chair, since nobody had offered to lead the discussion. 6384678: The night staff disagreed with the decision and asked the director to leave the gate open. 4831223 3442336 2583428 1185879 6723354 7304080 3408995 9240139 499192 8183078 3419064 9470933 8364012 1587190 4015807 5174488"
      },
      {
        "ref": "c",
        "text": "The register lists site-86734551-02. 5859842: Older visitors wanted a bench beside the water so they could rest during the walk. 2696611: A month earlier, these changes would have seemed impossible to everyone in the room. 4355318: At first, the application arrived in a sealed envelope that someone left by the main door. 1701507 3333337 8309980 1244265 6143178 8103690 1585872 5052526 9633517 5233396 3708562 4497158 9824151 2110680 7156672 6841522"
      },
      {
        "ref": "d",
        "text": "The register lists site-86734551-03. 9005625: Once the shelves were empty, people brought the books down to the tram stop together. 7624816: During the second visit, each child received a card with a picture of the garden. 4289043: Older visitors wanted a bench beside the water so they could rest during the walk. 3291892 4506018 2721633 3493738 8774486 7825440 2129780 4288766 7797794 7978279 4538069 7559142 7268297 3969367 6461777 9037081"
      },
      {
        "ref": "e",
        "text": "The register lists site-86734551-04. 4712762: The group met without a formal chair, since nobody had offered to lead the discussion. 5849399: During the second visit, each child received a card with a picture of the garden. 2349902: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 873772 9297101 5472090 3762345 8820287 2296188 5398106 5489692 4741905 1279316 6175040 3970503 8513756 8710446 3334475 8123869"
      },
      {
        "ref": "f",
        "text": "The register lists site-86734551-05. 9465399: The manager cancelled the appointment and put the newspapers back on their original shelf. 375800: Several neighbours hoped to share the equipment, although the old timetable made that hard. 1793030: The night staff disagreed with the decision and asked the director to leave the gate open. 4846428 1433098 9639058 9520747 5456619 4314746 8233952 8801657 1194225 4014324 2910829 2369573 7439992 1786682 6199290 7981098 1401568"
      },
      {
        "ref": "g",
        "text": "The register lists site-86734551-06. 1429034: One director worried that changing the entrance would make the building harder to find. 3408558: After lunch, visitors could examine the notes next to the window near the staircase. 1377430: One director worried that changing the entrance would make the building harder to find. 7042413: After lunch, visitors could examine the notes next to the window near the staircase. 3702354 260453 8826630 5250422"
      },
      {
        "ref": "h",
        "text": "The register lists site-86734551-07. 6497246: After lunch, visitors could examine the notes next to the window near the staircase. 4684936: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 2651275: Older visitors wanted a bench beside the water so they could rest during the walk. 5640245 9727321 1273236 2348565 6834515 558397 3726013 6992056 1831230 2473855 9086122 9498763 7862854 9524526 9340509 2192820 5800617"
      },
      {
        "ref": "i",
        "text": "The register lists site-86734551-08. 9565270: Once the shelves were empty, people brought the books down to the tram stop together. 3865082: Several neighbours hoped to share the equipment, although the old timetable made that hard. 5089495: During the second visit, each child received a card with a picture of the garden. 8210241 7283208 2603583 9387569 3056500 3669378 4157542 8081926 9593875 5602441 6019417 5972573 9461170 4382143 5476985 9432919 8668379"
      },
      {
        "ref": "j",
        "text": "The register lists site-86734551-09. 3129555: During the second visit, each child received a card with a picture of the garden. 1045971: A month earlier, these changes would have seemed impossible to everyone in the room. 9334678: The new assistant was patient with callers and always let them explain what had happened. 2553061 9623283 5684933 8440258 3898070 9223290 3066477 310740 386169 7504031 5529027 7622639 3454551 7083586 1069389 8903623 9202277"
      },
      {
        "ref": "k",
        "text": "The register lists site-86734551-10. 4225933: People agreed to keep detailed records and come back before the end of the month. 7013325: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 846542: The night staff disagreed with the decision and asked the director to leave the gate open. 774152 7360686 1710886 2402751 7405184 7158157 1270554 108293 5084544 6402651 3754199 6991842 3426266 7889426 6575255"
      }
    ]
  }
]
```

## Question generation

### 2026-12-31 04:13:32 +0330 · question_feasibility · operation-started

[Event 18](events/000018-20261231-041332+0330-question_feasibility-operation-started.json)

```
{
  "module_id": "7b0674cd-0ad0-4b4e-bf9e-d29123ebf50a",
  "operation": "generate",
  "request": {
    "passage_version": "75c55da24072d878647c7e90a7769dfda53585bdcce7cf6f17ab15386dff3e55",
    "title": "site-86734551",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "text": "The register lists site-86734551-00, site-86734551-01, site-86734551-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "text": "5192386: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "text": "484953: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "text": "4136735: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "text": "9335217 3305511 8326236 2453228 7634203 3648784 9745867 418010 7931912 3745076 8636530 2566321 1544685 1613996 6005311 9287166"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "text": "The register lists site-86734551-03."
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
        "text": "6756082: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "text": "6384678: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "text": "4831223 3442336 2583428 1185879 6723354 7304080 3408995 9240139 499192 8183078 3419064 9470933 8364012 1587190 4015807 5174488"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "text": "The register lists site-86734551-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "text": "5859842: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "text": "2696611: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "text": "4355318: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "text": "1701507 3333337 8309980 1244265 6143178 8103690 1585872 5052526 9633517 5233396 3708562 4497158 9824151 2110680 7156672 6841522"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "text": "The register lists site-86734551-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "text": "9005625: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "text": "7624816: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "text": "4289043: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "text": "3291892 4506018 2721633 3493738 8774486 7825440 2129780 4288766 7797794 7978279 4538069 7559142 7268297 3969367 6461777 9037081"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "text": "The register lists site-86734551-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "text": "4712762: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "text": "5849399: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "text": "2349902: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "text": "873772 9297101 5472090 3762345 8820287 2296188 5398106 5489692 4741905 1279316 6175040 3970503 8513756 8710446 3334475 8123869"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "text": "The register lists site-86734551-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "text": "9465399: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "text": "375800: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "text": "1793030: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "text": "4846428 1433098 9639058 9520747 5456619 4314746 8233952 8801657 1194225 4014324 2910829 2369573 7439992 1786682 6199290 7981098 1401568"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "text": "The register lists site-86734551-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "text": "1429034: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "text": "3408558: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "text": "1377430: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "text": "7042413: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "text": "3702354 260453 8826630 5250422"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "text": "The register lists site-86734551-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "text": "6497246: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "text": "4684936: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "text": "2651275: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "text": "5640245 9727321 1273236 2348565 6834515 558397 3726013 6992056 1831230 2473855 9086122 9498763 7862854 9524526 9340509 2192820 5800617"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "text": "The register lists site-86734551-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "text": "9565270: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "text": "3865082: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "text": "5089495: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "text": "8210241 7283208 2603583 9387569 3056500 3669378 4157542 8081926 9593875 5602441 6019417 5972573 9461170 4382143 5476985 9432919 8668379"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "text": "The register lists site-86734551-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "text": "3129555: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "text": "1045971: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "text": "9334678: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "text": "2553061 9623283 5684933 8440258 3898070 9223290 3066477 310740 386169 7504031 5529027 7622639 3454551 7083586 1069389 8903623 9202277"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "text": "The register lists site-86734551-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "text": "4225933: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "text": "7013325: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "text": "846542: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "text": "774152 7360686 1710886 2402751 7405184 7158157 1270554 108293 5084544 6402651 3754199 6991842 3426266 7889426 6575255"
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
        "title": "site-86734551",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-86734551-00, site-86734551-01, site-86734551-alternate. 5192386: One director worried that changing the entrance would make the building harder to find. 484953: Once the shelves were empty, people brought the books down to the tram stop together. 4136735: One director worried that changing the entrance would make the building harder to find. 9335217 3305511 8326236 2453228 7634203 3648784 9745867 418010 7931912 3745076 8636530 2566321 1544685 1613996 6005311 9287166"
          },
          {
            "ref": "b",
            "text": "The register lists site-86734551-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 6756082: The group met without a formal chair, since nobody had offered to lead the discussion. 6384678: The night staff disagreed with the decision and asked the director to leave the gate open. 4831223 3442336 2583428 1185879 6723354 7304080 3408995 9240139 499192 8183078 3419064 9470933 8364012 1587190 4015807 5174488"
          },
          {
            "ref": "c",
            "text": "The register lists site-86734551-02. 5859842: Older visitors wanted a bench beside the water so they could rest during the walk. 2696611: A month earlier, these changes would have seemed impossible to everyone in the room. 4355318: At first, the application arrived in a sealed envelope that someone left by the main door. 1701507 3333337 8309980 1244265 6143178 8103690 1585872 5052526 9633517 5233396 3708562 4497158 9824151 2110680 7156672 6841522"
          },
          {
            "ref": "d",
            "text": "The register lists site-86734551-03. 9005625: Once the shelves were empty, people brought the books down to the tram stop together. 7624816: During the second visit, each child received a card with a picture of the garden. 4289043: Older visitors wanted a bench beside the water so they could rest during the walk. 3291892 4506018 2721633 3493738 8774486 7825440 2129780 4288766 7797794 7978279 4538069 7559142 7268297 3969367 6461777 9037081"
          },
          {
            "ref": "e",
            "text": "The register lists site-86734551-04. 4712762: The group met without a formal chair, since nobody had offered to lead the discussion. 5849399: During the second visit, each child received a card with a picture of the garden. 2349902: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 873772 9297101 5472090 3762345 8820287 2296188 5398106 5489692 4741905 1279316 6175040 3970503 8513756 8710446 3334475 8123869"
          },
          {
            "ref": "f",
            "text": "The register lists site-86734551-05. 9465399: The manager cancelled the appointment and put the newspapers back on their original shelf. 375800: Several neighbours hoped to share the equipment, although the old timetable made that hard. 1793030: The night staff disagreed with the decision and asked the director to leave the gate open. 4846428 1433098 9639058 9520747 5456619 4314746 8233952 8801657 1194225 4014324 2910829 2369573 7439992 1786682 6199290 7981098 1401568"
          },
          {
            "ref": "g",
            "text": "The register lists site-86734551-06. 1429034: One director worried that changing the entrance would make the building harder to find. 3408558: After lunch, visitors could examine the notes next to the window near the staircase. 1377430: One director worried that changing the entrance would make the building harder to find. 7042413: After lunch, visitors could examine the notes next to the window near the staircase. 3702354 260453 8826630 5250422"
          },
          {
            "ref": "h",
            "text": "The register lists site-86734551-07. 6497246: After lunch, visitors could examine the notes next to the window near the staircase. 4684936: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 2651275: Older visitors wanted a bench beside the water so they could rest during the walk. 5640245 9727321 1273236 2348565 6834515 558397 3726013 6992056 1831230 2473855 9086122 9498763 7862854 9524526 9340509 2192820 5800617"
          },
          {
            "ref": "i",
            "text": "The register lists site-86734551-08. 9565270: Once the shelves were empty, people brought the books down to the tram stop together. 3865082: Several neighbours hoped to share the equipment, although the old timetable made that hard. 5089495: During the second visit, each child received a card with a picture of the garden. 8210241 7283208 2603583 9387569 3056500 3669378 4157542 8081926 9593875 5602441 6019417 5972573 9461170 4382143 5476985 9432919 8668379"
          },
          {
            "ref": "j",
            "text": "The register lists site-86734551-09. 3129555: During the second visit, each child received a card with a picture of the garden. 1045971: A month earlier, these changes would have seemed impossible to everyone in the room. 9334678: The new assistant was patient with callers and always let them explain what had happened. 2553061 9623283 5684933 8440258 3898070 9223290 3066477 310740 386169 7504031 5529027 7622639 3454551 7083586 1069389 8903623 9202277"
          },
          {
            "ref": "k",
            "text": "The register lists site-86734551-10. 4225933: People agreed to keep detailed records and come back before the end of the month. 7013325: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 846542: The night staff disagreed with the decision and asked the director to leave the gate open. 774152 7360686 1710886 2402751 7405184 7158157 1270554 108293 5084544 6402651 3754199 6991842 3426266 7889426 6575255"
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

### 2026-12-31 04:13:32 +0330 · question_feasibility · decoded-response

[Event 19](events/000019-20261231-041332+0330-question_feasibility-decoded-response.json)

```
{
  "passage_version": "75c55da24072d878647c7e90a7769dfda53585bdcce7cf6f17ab15386dff3e55",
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
    }
  ]
}
```

### 2026-12-31 04:13:32 +0330 · question_feasibility · validated-response

[Event 20](events/000020-20261231-041332+0330-question_feasibility-validated-response.json)

```
{
  "passage_version": "75c55da24072d878647c7e90a7769dfda53585bdcce7cf6f17ab15386dff3e55",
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

### 2026-12-31 04:13:32 +0330 · questions · opportunities-discovered

[Event 22](events/000022-20261231-041332+0330-questions-opportunities-discovered.json)

```
{
  "passage_version": "75c55da24072d878647c7e90a7769dfda53585bdcce7cf6f17ab15386dff3e55",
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
    }
  ],
  "rejected": [],
  "retained_proposals": []
}
```

### 2026-12-31 04:13:32 +0330 · opportunity_review · operation-started

[Event 24](events/000024-20261231-041332+0330-opportunity_review-operation-started.json)

```
{
  "module_id": "7b0674cd-0ad0-4b4e-bf9e-d29123ebf50a",
  "operation": "generate",
  "request": {
    "passage_version": "75c55da24072d878647c7e90a7769dfda53585bdcce7cf6f17ab15386dff3e55",
    "title": "site-86734551",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "text": "The register lists site-86734551-00, site-86734551-01, site-86734551-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "text": "5192386: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "text": "484953: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "text": "4136735: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "text": "9335217 3305511 8326236 2453228 7634203 3648784 9745867 418010 7931912 3745076 8636530 2566321 1544685 1613996 6005311 9287166"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "text": "The register lists site-86734551-03."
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
        "text": "6756082: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "text": "6384678: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "text": "4831223 3442336 2583428 1185879 6723354 7304080 3408995 9240139 499192 8183078 3419064 9470933 8364012 1587190 4015807 5174488"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "text": "The register lists site-86734551-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "text": "5859842: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "text": "2696611: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "text": "4355318: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "text": "1701507 3333337 8309980 1244265 6143178 8103690 1585872 5052526 9633517 5233396 3708562 4497158 9824151 2110680 7156672 6841522"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "text": "The register lists site-86734551-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "text": "9005625: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "text": "7624816: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "text": "4289043: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "text": "3291892 4506018 2721633 3493738 8774486 7825440 2129780 4288766 7797794 7978279 4538069 7559142 7268297 3969367 6461777 9037081"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "text": "The register lists site-86734551-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "text": "4712762: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "text": "5849399: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "text": "2349902: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "text": "873772 9297101 5472090 3762345 8820287 2296188 5398106 5489692 4741905 1279316 6175040 3970503 8513756 8710446 3334475 8123869"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "text": "The register lists site-86734551-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "text": "9465399: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "text": "375800: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "text": "1793030: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "text": "4846428 1433098 9639058 9520747 5456619 4314746 8233952 8801657 1194225 4014324 2910829 2369573 7439992 1786682 6199290 7981098 1401568"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "text": "The register lists site-86734551-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "text": "1429034: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "text": "3408558: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "text": "1377430: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "text": "7042413: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "text": "3702354 260453 8826630 5250422"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "text": "The register lists site-86734551-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "text": "6497246: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "text": "4684936: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "text": "2651275: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "text": "5640245 9727321 1273236 2348565 6834515 558397 3726013 6992056 1831230 2473855 9086122 9498763 7862854 9524526 9340509 2192820 5800617"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "text": "The register lists site-86734551-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "text": "9565270: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "text": "3865082: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "text": "5089495: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "text": "8210241 7283208 2603583 9387569 3056500 3669378 4157542 8081926 9593875 5602441 6019417 5972573 9461170 4382143 5476985 9432919 8668379"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "text": "The register lists site-86734551-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "text": "3129555: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "text": "1045971: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "text": "9334678: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "text": "2553061 9623283 5684933 8440258 3898070 9223290 3066477 310740 386169 7504031 5529027 7622639 3454551 7083586 1069389 8903623 9202277"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "text": "The register lists site-86734551-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "text": "4225933: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "text": "7013325: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "text": "846542: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "text": "774152 7360686 1710886 2402751 7405184 7158157 1270554 108293 5084544 6402651 3754199 6991842 3426266 7889426 6575255"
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
      }
    ],
    "compare_to": [],
    "segment": "opportunity_review",
    "_http_reserve": 2
  }
}
```

### 2026-12-31 04:13:32 +0330 · opportunity_review · decoded-response

[Event 25](events/000025-20261231-041332+0330-opportunity_review-decoded-response.json)

```
{
  "passage_version": "75c55da24072d878647c7e90a7769dfda53585bdcce7cf6f17ab15386dff3e55",
  "verdicts": [
    {
      "id": "o-01",
      "answer": "site-86734551-00",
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
    }
  ],
  "conflicts": [],
  "passage_repairs": [],
  "passage_issue": null
}
```

### 2026-12-31 04:13:32 +0330 · opportunity_review · validated-response

[Event 26](events/000026-20261231-041332+0330-opportunity_review-validated-response.json)

```
{
  "passage_version": "75c55da24072d878647c7e90a7769dfda53585bdcce7cf6f17ab15386dff3e55",
  "opportunities": [],
  "verdicts": [
    {
      "id": "o-01",
      "answer": "site-86734551-00",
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
    }
  ],
  "conflicts": [],
  "passage_repairs": [],
  "passage_issue": null,
  "metadata_errors": [],
  "competencies": []
}
```

### 2026-12-31 04:13:32 +0330 · questions · opportunity-review

[Event 28](events/000028-20261231-041332+0330-questions-opportunity-review.json)

```
{
  "passage_version": "75c55da24072d878647c7e90a7769dfda53585bdcce7cf6f17ab15386dff3e55",
  "verdicts": [
    {
      "id": "o-01",
      "answer": "site-86734551-00",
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
    "global_operations_remaining": 12,
    "global_http_requests_remaining": 12
  }
}
```

### 2026-12-31 04:13:32 +0330 · questions · opportunities-qualified

[Event 29](events/000029-20261231-041332+0330-questions-opportunities-qualified.json)

```
{
  "passage_version": "75c55da24072d878647c7e90a7769dfda53585bdcce7cf6f17ab15386dff3e55",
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
        "answer": "site-86734551-00",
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
    }
  ],
  "discarded": [],
  "newly_approved": [
    "o-01",
    "o-03",
    "o-04",
    "o-05",
    "o-06",
    "o-07",
    "o-08",
    "o-09",
    "o-10"
  ],
  "repaired": {},
  "retained": []
}
```

### 2026-12-31 04:13:33 +0330 · questions · allocation-deficits

[Event 30](events/000030-20261231-041333+0330-questions-allocation-deficits.json)

```
{
  "passage_version": "75c55da24072d878647c7e90a7769dfda53585bdcce7cf6f17ab15386dff3e55",
  "selectable_opportunities": [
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
      "id": "o-05",
      "family": "MULTIPLE_CHOICE"
    },
    {
      "id": "o-09",
      "family": "MULTIPLE_CHOICE"
    },
    {
      "id": "o-10",
      "family": "MULTIPLE_CHOICE"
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
    }
  ],
  "question_shortfall": 1,
  "difficulty_counts": {
    "A2": 3,
    "B1": 2,
    "C1": 1,
    "C2": 2,
    "B2": 1
  },
  "difficulty_shortfall": {},
  "bands_with_capacity": [
    "A2",
    "B1",
    "B2",
    "C1",
    "C2"
  ],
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
  "competencies_available": [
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
  "competencies_covered": [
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
  "uncovered_competencies": [],
  "distinct_competency_shortfall": 0,
  "family_counts": {
    "SHORT_ANSWER": 1,
    "VOCABULARY_IN_CONTEXT": 1,
    "REFERENCE_IDENTIFICATION": 1,
    "MULTIPLE_CHOICE": 3,
    "MATCHING_SENTENCE_ENDINGS": 3
  },
  "minimum_family_shortfall": 0,
  "unrepresented_families": [
    "SENTENCE_COMPLETION",
    "TRUE_FALSE_NOT_GIVEN",
    "YES_NO_NOT_GIVEN"
  ],
  "families_at_cap": [],
  "extractive_shortfall": 0,
  "extractive_limits": {
    "min": 0,
    "max": 4
  },
  "approved_outside_selection": [],
  "blocked_packages": [],
  "unselectable_task_members": [],
  "conflicts": [],
  "partial_search_exhausted": false,
  "allocation_search_exhausted": false,
  "reason": "no_feasible_allocation"
}
```

### 2026-12-31 04:13:33 +0330 · questions · supplemental-discovery

[Event 31](events/000031-20261231-041333+0330-questions-supplemental-discovery.json)

```
{
  "passage_version": "75c55da24072d878647c7e90a7769dfda53585bdcce7cf6f17ab15386dff3e55",
  "operation": "combined-opportunity-revision",
  "instructions": {
    "passage_version": "75c55da24072d878647c7e90a7769dfda53585bdcce7cf6f17ab15386dff3e55",
    "title": "site-86734551",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "text": "The register lists site-86734551-00, site-86734551-01, site-86734551-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "text": "5192386: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "text": "484953: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "text": "4136735: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "text": "9335217 3305511 8326236 2453228 7634203 3648784 9745867 418010 7931912 3745076 8636530 2566321 1544685 1613996 6005311 9287166"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "text": "The register lists site-86734551-03."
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
        "text": "6756082: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "text": "6384678: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "text": "4831223 3442336 2583428 1185879 6723354 7304080 3408995 9240139 499192 8183078 3419064 9470933 8364012 1587190 4015807 5174488"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "text": "The register lists site-86734551-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "text": "5859842: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "text": "2696611: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "text": "4355318: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "text": "1701507 3333337 8309980 1244265 6143178 8103690 1585872 5052526 9633517 5233396 3708562 4497158 9824151 2110680 7156672 6841522"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "text": "The register lists site-86734551-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "text": "9005625: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "text": "7624816: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "text": "4289043: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "text": "3291892 4506018 2721633 3493738 8774486 7825440 2129780 4288766 7797794 7978279 4538069 7559142 7268297 3969367 6461777 9037081"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "text": "The register lists site-86734551-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "text": "4712762: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "text": "5849399: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "text": "2349902: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "text": "873772 9297101 5472090 3762345 8820287 2296188 5398106 5489692 4741905 1279316 6175040 3970503 8513756 8710446 3334475 8123869"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "text": "The register lists site-86734551-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "text": "9465399: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "text": "375800: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "text": "1793030: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "text": "4846428 1433098 9639058 9520747 5456619 4314746 8233952 8801657 1194225 4014324 2910829 2369573 7439992 1786682 6199290 7981098 1401568"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "text": "The register lists site-86734551-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "text": "1429034: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "text": "3408558: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "text": "1377430: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "text": "7042413: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "text": "3702354 260453 8826630 5250422"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "text": "The register lists site-86734551-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "text": "6497246: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "text": "4684936: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "text": "2651275: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "text": "5640245 9727321 1273236 2348565 6834515 558397 3726013 6992056 1831230 2473855 9086122 9498763 7862854 9524526 9340509 2192820 5800617"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "text": "The register lists site-86734551-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "text": "9565270: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "text": "3865082: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "text": "5089495: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "text": "8210241 7283208 2603583 9387569 3056500 3669378 4157542 8081926 9593875 5602441 6019417 5972573 9461170 4382143 5476985 9432919 8668379"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "text": "The register lists site-86734551-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "text": "3129555: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "text": "1045971: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "text": "9334678: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "text": "2553061 9623283 5684933 8440258 3898070 9223290 3066477 310740 386169 7504031 5529027 7622639 3454551 7083586 1069389 8903623 9202277"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "text": "The register lists site-86734551-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "text": "4225933: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "text": "7013325: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "text": "846542: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "text": "774152 7360686 1710886 2402751 7405184 7158157 1270554 108293 5084544 6402651 3754199 6991842 3426266 7889426 6575255"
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
        "title": "site-86734551",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-86734551-00, site-86734551-01, site-86734551-alternate. 5192386: One director worried that changing the entrance would make the building harder to find. 484953: Once the shelves were empty, people brought the books down to the tram stop together. 4136735: One director worried that changing the entrance would make the building harder to find. 9335217 3305511 8326236 2453228 7634203 3648784 9745867 418010 7931912 3745076 8636530 2566321 1544685 1613996 6005311 9287166"
          },
          {
            "ref": "b",
            "text": "The register lists site-86734551-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 6756082: The group met without a formal chair, since nobody had offered to lead the discussion. 6384678: The night staff disagreed with the decision and asked the director to leave the gate open. 4831223 3442336 2583428 1185879 6723354 7304080 3408995 9240139 499192 8183078 3419064 9470933 8364012 1587190 4015807 5174488"
          },
          {
            "ref": "c",
            "text": "The register lists site-86734551-02. 5859842: Older visitors wanted a bench beside the water so they could rest during the walk. 2696611: A month earlier, these changes would have seemed impossible to everyone in the room. 4355318: At first, the application arrived in a sealed envelope that someone left by the main door. 1701507 3333337 8309980 1244265 6143178 8103690 1585872 5052526 9633517 5233396 3708562 4497158 9824151 2110680 7156672 6841522"
          },
          {
            "ref": "d",
            "text": "The register lists site-86734551-03. 9005625: Once the shelves were empty, people brought the books down to the tram stop together. 7624816: During the second visit, each child received a card with a picture of the garden. 4289043: Older visitors wanted a bench beside the water so they could rest during the walk. 3291892 4506018 2721633 3493738 8774486 7825440 2129780 4288766 7797794 7978279 4538069 7559142 7268297 3969367 6461777 9037081"
          },
          {
            "ref": "e",
            "text": "The register lists site-86734551-04. 4712762: The group met without a formal chair, since nobody had offered to lead the discussion. 5849399: During the second visit, each child received a card with a picture of the garden. 2349902: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 873772 9297101 5472090 3762345 8820287 2296188 5398106 5489692 4741905 1279316 6175040 3970503 8513756 8710446 3334475 8123869"
          },
          {
            "ref": "f",
            "text": "The register lists site-86734551-05. 9465399: The manager cancelled the appointment and put the newspapers back on their original shelf. 375800: Several neighbours hoped to share the equipment, although the old timetable made that hard. 1793030: The night staff disagreed with the decision and asked the director to leave the gate open. 4846428 1433098 9639058 9520747 5456619 4314746 8233952 8801657 1194225 4014324 2910829 2369573 7439992 1786682 6199290 7981098 1401568"
          },
          {
            "ref": "g",
            "text": "The register lists site-86734551-06. 1429034: One director worried that changing the entrance would make the building harder to find. 3408558: After lunch, visitors could examine the notes next to the window near the staircase. 1377430: One director worried that changing the entrance would make the building harder to find. 7042413: After lunch, visitors could examine the notes next to the window near the staircase. 3702354 260453 8826630 5250422"
          },
          {
            "ref": "h",
            "text": "The register lists site-86734551-07. 6497246: After lunch, visitors could examine the notes next to the window near the staircase. 4684936: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 2651275: Older visitors wanted a bench beside the water so they could rest during the walk. 5640245 9727321 1273236 2348565 6834515 558397 3726013 6992056 1831230 2473855 9086122 9498763 7862854 9524526 9340509 2192820 5800617"
          },
          {
            "ref": "i",
            "text": "The register lists site-86734551-08. 9565270: Once the shelves were empty, people brought the books down to the tram stop together. 3865082: Several neighbours hoped to share the equipment, although the old timetable made that hard. 5089495: During the second visit, each child received a card with a picture of the garden. 8210241 7283208 2603583 9387569 3056500 3669378 4157542 8081926 9593875 5602441 6019417 5972573 9461170 4382143 5476985 9432919 8668379"
          },
          {
            "ref": "j",
            "text": "The register lists site-86734551-09. 3129555: During the second visit, each child received a card with a picture of the garden. 1045971: A month earlier, these changes would have seemed impossible to everyone in the room. 9334678: The new assistant was patient with callers and always let them explain what had happened. 2553061 9623283 5684933 8440258 3898070 9223290 3066477 310740 386169 7504031 5529027 7622639 3454551 7083586 1069389 8903623 9202277"
          },
          {
            "ref": "k",
            "text": "The register lists site-86734551-10. 4225933: People agreed to keep detailed records and come back before the end of the month. 7013325: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 846542: The night staff disagreed with the decision and asked the director to leave the gate open. 774152 7360686 1710886 2402751 7405184 7158157 1270554 108293 5084544 6402651 3754199 6991842 3426266 7889426 6575255"
          }
        ]
      }
    ],
    "candidate_limit": 10,
    "allocation_feedback": {
      "selectable_opportunities": [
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
          "id": "o-05",
          "family": "MULTIPLE_CHOICE"
        },
        {
          "id": "o-09",
          "family": "MULTIPLE_CHOICE"
        },
        {
          "id": "o-10",
          "family": "MULTIPLE_CHOICE"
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
        }
      ],
      "question_shortfall": 1,
      "difficulty_counts": {
        "A2": 3,
        "B1": 2,
        "C1": 1,
        "C2": 2,
        "B2": 1
      },
      "difficulty_shortfall": {},
      "bands_with_capacity": [
        "A2",
        "B1",
        "B2",
        "C1",
        "C2"
      ],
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
      "competencies_available": [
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
      "competencies_covered": [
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
      "uncovered_competencies": [],
      "distinct_competency_shortfall": 0,
      "family_counts": {
        "SHORT_ANSWER": 1,
        "VOCABULARY_IN_CONTEXT": 1,
        "REFERENCE_IDENTIFICATION": 1,
        "MULTIPLE_CHOICE": 3,
        "MATCHING_SENTENCE_ENDINGS": 3
      },
      "minimum_family_shortfall": 0,
      "unrepresented_families": [
        "SENTENCE_COMPLETION",
        "TRUE_FALSE_NOT_GIVEN",
        "YES_NO_NOT_GIVEN"
      ],
      "families_at_cap": [],
      "extractive_shortfall": 0,
      "extractive_limits": {
        "min": 0,
        "max": 4
      },
      "approved_outside_selection": [],
      "blocked_packages": [],
      "unselectable_task_members": [],
      "conflicts": [],
      "partial_search_exhausted": false,
      "allocation_search_exhausted": false,
      "reason": "no_feasible_allocation",
      "candidate_competencies_for_added_coverage": [],
      "targets": {
        "scoring_units": 1,
        "difficulty": {},
        "distinct_competencies": 0,
        "competency_options": [],
        "distinct_families": 0,
        "family_options": [],
        "extractive_units": 0,
        "bands_with_capacity": [
          "A2",
          "B1",
          "B2",
          "C1",
          "C2"
        ],
        "eligible_family_options": {
          "R02": [
            "SHORT_ANSWER",
            "SENTENCE_COMPLETION",
            "MULTIPLE_CHOICE",
            "TRUE_FALSE_NOT_GIVEN"
          ],
          "R03": [
            "SHORT_ANSWER",
            "SENTENCE_COMPLETION",
            "VOCABULARY_IN_CONTEXT",
            "MULTIPLE_CHOICE"
          ],
          "R06": [
            "REFERENCE_IDENTIFICATION",
            "MATCHING_SENTENCE_ENDINGS"
          ],
          "R01": [
            "MULTIPLE_CHOICE"
          ],
          "R04": [
            "MULTIPLE_CHOICE",
            "MATCHING_SENTENCE_ENDINGS"
          ],
          "R08": [
            "SHORT_ANSWER",
            "SENTENCE_COMPLETION",
            "MULTIPLE_CHOICE",
            "TRUE_FALSE_NOT_GIVEN",
            "YES_NO_NOT_GIVEN",
            "MATCHING_SENTENCE_ENDINGS"
          ],
          "R07": [
            "MULTIPLE_CHOICE",
            "TRUE_FALSE_NOT_GIVEN",
            "YES_NO_NOT_GIVEN"
          ],
          "R09": [
            "MULTIPLE_CHOICE"
          ],
          "R05": [
            "MULTIPLE_CHOICE",
            "MATCHING_SENTENCE_ENDINGS"
          ]
        },
        "broken_tasks": {}
      },
      "approved": [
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
          "judgment_proposition": null,
          "conflicts": []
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
          "judgment_proposition": null,
          "conflicts": []
        },
        {
          "id": "o-04",
          "family": "REFERENCE_IDENTIFICATION",
          "competency": "R06",
          "difficulty": "A2",
          "concept": "Fixture concept for o-04",
          "reasoning": "Fixture reading operation for o-04",
          "evidence_sentence_ids": [
            "b2",
            "b1"
          ],
          "explanation": "Fixture evidence is available.",
          "feasibility": "promising",
          "task_id": null,
          "judgment_proposition": null,
          "conflicts": []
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
          "judgment_proposition": null,
          "conflicts": []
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
          "judgment_proposition": null,
          "conflicts": []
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
          "judgment_proposition": null,
          "conflicts": []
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
          "judgment_proposition": null,
          "conflicts": []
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
          "judgment_proposition": null,
          "conflicts": []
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
          "judgment_proposition": null,
          "conflicts": []
        }
      ],
      "rejected": [],
      "instruction": "Cover targets.difficulty and only the positive coverage shortages listed in targets. Fill remaining scoring units within the available capacity. Where the partial selection is already full, propose alternatives that can replace units while meeting the missing quotas. Keep unaffected approvals and return any repaired task as a package."
    },
    "_retry_kind": "opportunity_semantic_revisions",
    "reserved_opportunities": [
      "o-01",
      "o-03",
      "o-04",
      "o-05",
      "o-06",
      "o-07",
      "o-08",
      "o-09",
      "o-10"
    ]
  },
  "budget": {
    "remaining_stage_attempts": {
      "passage_suitability": 2,
      "question_feasibility": 2,
      "opportunity_review": 2
    },
    "reserved_downstream_calls": 4,
    "global_operations_remaining": 12,
    "global_http_requests_remaining": 12
  }
}
```

### 2026-12-31 04:13:33 +0330 · question_feasibility · operation-started

[Event 33](events/000033-20261231-041333+0330-question_feasibility-operation-started.json)

```
{
  "module_id": "7b0674cd-0ad0-4b4e-bf9e-d29123ebf50a",
  "operation": "generate",
  "request": {
    "passage_version": "75c55da24072d878647c7e90a7769dfda53585bdcce7cf6f17ab15386dff3e55",
    "title": "site-86734551",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "text": "The register lists site-86734551-00, site-86734551-01, site-86734551-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "text": "5192386: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "text": "484953: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "text": "4136735: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "text": "9335217 3305511 8326236 2453228 7634203 3648784 9745867 418010 7931912 3745076 8636530 2566321 1544685 1613996 6005311 9287166"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "text": "The register lists site-86734551-03."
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
        "text": "6756082: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "text": "6384678: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "text": "4831223 3442336 2583428 1185879 6723354 7304080 3408995 9240139 499192 8183078 3419064 9470933 8364012 1587190 4015807 5174488"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "text": "The register lists site-86734551-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "text": "5859842: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "text": "2696611: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "text": "4355318: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "text": "1701507 3333337 8309980 1244265 6143178 8103690 1585872 5052526 9633517 5233396 3708562 4497158 9824151 2110680 7156672 6841522"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "text": "The register lists site-86734551-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "text": "9005625: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "text": "7624816: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "text": "4289043: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "text": "3291892 4506018 2721633 3493738 8774486 7825440 2129780 4288766 7797794 7978279 4538069 7559142 7268297 3969367 6461777 9037081"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "text": "The register lists site-86734551-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "text": "4712762: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "text": "5849399: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "text": "2349902: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "text": "873772 9297101 5472090 3762345 8820287 2296188 5398106 5489692 4741905 1279316 6175040 3970503 8513756 8710446 3334475 8123869"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "text": "The register lists site-86734551-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "text": "9465399: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "text": "375800: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "text": "1793030: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "text": "4846428 1433098 9639058 9520747 5456619 4314746 8233952 8801657 1194225 4014324 2910829 2369573 7439992 1786682 6199290 7981098 1401568"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "text": "The register lists site-86734551-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "text": "1429034: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "text": "3408558: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "text": "1377430: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "text": "7042413: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "text": "3702354 260453 8826630 5250422"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "text": "The register lists site-86734551-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "text": "6497246: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "text": "4684936: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "text": "2651275: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "text": "5640245 9727321 1273236 2348565 6834515 558397 3726013 6992056 1831230 2473855 9086122 9498763 7862854 9524526 9340509 2192820 5800617"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "text": "The register lists site-86734551-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "text": "9565270: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "text": "3865082: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "text": "5089495: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "text": "8210241 7283208 2603583 9387569 3056500 3669378 4157542 8081926 9593875 5602441 6019417 5972573 9461170 4382143 5476985 9432919 8668379"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "text": "The register lists site-86734551-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "text": "3129555: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "text": "1045971: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "text": "9334678: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "text": "2553061 9623283 5684933 8440258 3898070 9223290 3066477 310740 386169 7504031 5529027 7622639 3454551 7083586 1069389 8903623 9202277"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "text": "The register lists site-86734551-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "text": "4225933: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "text": "7013325: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "text": "846542: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "text": "774152 7360686 1710886 2402751 7405184 7158157 1270554 108293 5084544 6402651 3754199 6991842 3426266 7889426 6575255"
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
        "title": "site-86734551",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-86734551-00, site-86734551-01, site-86734551-alternate. 5192386: One director worried that changing the entrance would make the building harder to find. 484953: Once the shelves were empty, people brought the books down to the tram stop together. 4136735: One director worried that changing the entrance would make the building harder to find. 9335217 3305511 8326236 2453228 7634203 3648784 9745867 418010 7931912 3745076 8636530 2566321 1544685 1613996 6005311 9287166"
          },
          {
            "ref": "b",
            "text": "The register lists site-86734551-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 6756082: The group met without a formal chair, since nobody had offered to lead the discussion. 6384678: The night staff disagreed with the decision and asked the director to leave the gate open. 4831223 3442336 2583428 1185879 6723354 7304080 3408995 9240139 499192 8183078 3419064 9470933 8364012 1587190 4015807 5174488"
          },
          {
            "ref": "c",
            "text": "The register lists site-86734551-02. 5859842: Older visitors wanted a bench beside the water so they could rest during the walk. 2696611: A month earlier, these changes would have seemed impossible to everyone in the room. 4355318: At first, the application arrived in a sealed envelope that someone left by the main door. 1701507 3333337 8309980 1244265 6143178 8103690 1585872 5052526 9633517 5233396 3708562 4497158 9824151 2110680 7156672 6841522"
          },
          {
            "ref": "d",
            "text": "The register lists site-86734551-03. 9005625: Once the shelves were empty, people brought the books down to the tram stop together. 7624816: During the second visit, each child received a card with a picture of the garden. 4289043: Older visitors wanted a bench beside the water so they could rest during the walk. 3291892 4506018 2721633 3493738 8774486 7825440 2129780 4288766 7797794 7978279 4538069 7559142 7268297 3969367 6461777 9037081"
          },
          {
            "ref": "e",
            "text": "The register lists site-86734551-04. 4712762: The group met without a formal chair, since nobody had offered to lead the discussion. 5849399: During the second visit, each child received a card with a picture of the garden. 2349902: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 873772 9297101 5472090 3762345 8820287 2296188 5398106 5489692 4741905 1279316 6175040 3970503 8513756 8710446 3334475 8123869"
          },
          {
            "ref": "f",
            "text": "The register lists site-86734551-05. 9465399: The manager cancelled the appointment and put the newspapers back on their original shelf. 375800: Several neighbours hoped to share the equipment, although the old timetable made that hard. 1793030: The night staff disagreed with the decision and asked the director to leave the gate open. 4846428 1433098 9639058 9520747 5456619 4314746 8233952 8801657 1194225 4014324 2910829 2369573 7439992 1786682 6199290 7981098 1401568"
          },
          {
            "ref": "g",
            "text": "The register lists site-86734551-06. 1429034: One director worried that changing the entrance would make the building harder to find. 3408558: After lunch, visitors could examine the notes next to the window near the staircase. 1377430: One director worried that changing the entrance would make the building harder to find. 7042413: After lunch, visitors could examine the notes next to the window near the staircase. 3702354 260453 8826630 5250422"
          },
          {
            "ref": "h",
            "text": "The register lists site-86734551-07. 6497246: After lunch, visitors could examine the notes next to the window near the staircase. 4684936: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 2651275: Older visitors wanted a bench beside the water so they could rest during the walk. 5640245 9727321 1273236 2348565 6834515 558397 3726013 6992056 1831230 2473855 9086122 9498763 7862854 9524526 9340509 2192820 5800617"
          },
          {
            "ref": "i",
            "text": "The register lists site-86734551-08. 9565270: Once the shelves were empty, people brought the books down to the tram stop together. 3865082: Several neighbours hoped to share the equipment, although the old timetable made that hard. 5089495: During the second visit, each child received a card with a picture of the garden. 8210241 7283208 2603583 9387569 3056500 3669378 4157542 8081926 9593875 5602441 6019417 5972573 9461170 4382143 5476985 9432919 8668379"
          },
          {
            "ref": "j",
            "text": "The register lists site-86734551-09. 3129555: During the second visit, each child received a card with a picture of the garden. 1045971: A month earlier, these changes would have seemed impossible to everyone in the room. 9334678: The new assistant was patient with callers and always let them explain what had happened. 2553061 9623283 5684933 8440258 3898070 9223290 3066477 310740 386169 7504031 5529027 7622639 3454551 7083586 1069389 8903623 9202277"
          },
          {
            "ref": "k",
            "text": "The register lists site-86734551-10. 4225933: People agreed to keep detailed records and come back before the end of the month. 7013325: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 846542: The night staff disagreed with the decision and asked the director to leave the gate open. 774152 7360686 1710886 2402751 7405184 7158157 1270554 108293 5084544 6402651 3754199 6991842 3426266 7889426 6575255"
          }
        ]
      }
    ],
    "candidate_limit": 10,
    "allocation_feedback": {
      "selectable_opportunities": [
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
          "id": "o-05",
          "family": "MULTIPLE_CHOICE"
        },
        {
          "id": "o-09",
          "family": "MULTIPLE_CHOICE"
        },
        {
          "id": "o-10",
          "family": "MULTIPLE_CHOICE"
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
        }
      ],
      "question_shortfall": 1,
      "difficulty_counts": {
        "A2": 3,
        "B1": 2,
        "C1": 1,
        "C2": 2,
        "B2": 1
      },
      "difficulty_shortfall": {},
      "bands_with_capacity": [
        "A2",
        "B1",
        "B2",
        "C1",
        "C2"
      ],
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
      "competencies_available": [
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
      "competencies_covered": [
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
      "uncovered_competencies": [],
      "distinct_competency_shortfall": 0,
      "family_counts": {
        "SHORT_ANSWER": 1,
        "VOCABULARY_IN_CONTEXT": 1,
        "REFERENCE_IDENTIFICATION": 1,
        "MULTIPLE_CHOICE": 3,
        "MATCHING_SENTENCE_ENDINGS": 3
      },
      "minimum_family_shortfall": 0,
      "unrepresented_families": [
        "SENTENCE_COMPLETION",
        "TRUE_FALSE_NOT_GIVEN",
        "YES_NO_NOT_GIVEN"
      ],
      "families_at_cap": [],
      "extractive_shortfall": 0,
      "extractive_limits": {
        "min": 0,
        "max": 4
      },
      "approved_outside_selection": [],
      "blocked_packages": [],
      "unselectable_task_members": [],
      "conflicts": [],
      "partial_search_exhausted": false,
      "allocation_search_exhausted": false,
      "reason": "no_feasible_allocation",
      "candidate_competencies_for_added_coverage": [],
      "targets": {
        "scoring_units": 1,
        "difficulty": {},
        "distinct_competencies": 0,
        "competency_options": [],
        "distinct_families": 0,
        "family_options": [],
        "extractive_units": 0,
        "bands_with_capacity": [
          "A2",
          "B1",
          "B2",
          "C1",
          "C2"
        ],
        "eligible_family_options": {
          "R02": [
            "SHORT_ANSWER",
            "SENTENCE_COMPLETION",
            "MULTIPLE_CHOICE",
            "TRUE_FALSE_NOT_GIVEN"
          ],
          "R03": [
            "SHORT_ANSWER",
            "SENTENCE_COMPLETION",
            "VOCABULARY_IN_CONTEXT",
            "MULTIPLE_CHOICE"
          ],
          "R06": [
            "REFERENCE_IDENTIFICATION",
            "MATCHING_SENTENCE_ENDINGS"
          ],
          "R01": [
            "MULTIPLE_CHOICE"
          ],
          "R04": [
            "MULTIPLE_CHOICE",
            "MATCHING_SENTENCE_ENDINGS"
          ],
          "R08": [
            "SHORT_ANSWER",
            "SENTENCE_COMPLETION",
            "MULTIPLE_CHOICE",
            "TRUE_FALSE_NOT_GIVEN",
            "YES_NO_NOT_GIVEN",
            "MATCHING_SENTENCE_ENDINGS"
          ],
          "R07": [
            "MULTIPLE_CHOICE",
            "TRUE_FALSE_NOT_GIVEN",
            "YES_NO_NOT_GIVEN"
          ],
          "R09": [
            "MULTIPLE_CHOICE"
          ],
          "R05": [
            "MULTIPLE_CHOICE",
            "MATCHING_SENTENCE_ENDINGS"
          ]
        },
        "broken_tasks": {}
      },
      "approved": [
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
          "judgment_proposition": null,
          "conflicts": []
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
          "judgment_proposition": null,
          "conflicts": []
        },
        {
          "id": "o-04",
          "family": "REFERENCE_IDENTIFICATION",
          "competency": "R06",
          "difficulty": "A2",
          "concept": "Fixture concept for o-04",
          "reasoning": "Fixture reading operation for o-04",
          "evidence_sentence_ids": [
            "b2",
            "b1"
          ],
          "explanation": "Fixture evidence is available.",
          "feasibility": "promising",
          "task_id": null,
          "judgment_proposition": null,
          "conflicts": []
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
          "judgment_proposition": null,
          "conflicts": []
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
          "judgment_proposition": null,
          "conflicts": []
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
          "judgment_proposition": null,
          "conflicts": []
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
          "judgment_proposition": null,
          "conflicts": []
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
          "judgment_proposition": null,
          "conflicts": []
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
          "judgment_proposition": null,
          "conflicts": []
        }
      ],
      "rejected": [],
      "instruction": "Cover targets.difficulty and only the positive coverage shortages listed in targets. Fill remaining scoring units within the available capacity. Where the partial selection is already full, propose alternatives that can replace units while meeting the missing quotas. Keep unaffected approvals and return any repaired task as a package."
    },
    "_retry_kind": "opportunity_semantic_revisions",
    "reserved_opportunities": [
      "o-01",
      "o-03",
      "o-04",
      "o-05",
      "o-06",
      "o-07",
      "o-08",
      "o-09",
      "o-10"
    ],
    "segment": "question_feasibility",
    "_http_reserve": 4
  }
}
```

### 2026-12-31 04:13:33 +0330 · question_feasibility · decoded-response

[Event 34](events/000034-20261231-041333+0330-question_feasibility-decoded-response.json)

```
{
  "passage_version": "75c55da24072d878647c7e90a7769dfda53585bdcce7cf6f17ab15386dff3e55",
  "opportunities": []
}
```

### 2026-12-31 04:13:33 +0330 · question_feasibility · validated-response

[Event 35](events/000035-20261231-041333+0330-question_feasibility-validated-response.json)

```
{
  "passage_version": "75c55da24072d878647c7e90a7769dfda53585bdcce7cf6f17ab15386dff3e55",
  "opportunities": [],
  "verdicts": [],
  "conflicts": [],
  "passage_repairs": [],
  "passage_issue": null,
  "metadata_errors": [],
  "competencies": []
}
```

### 2026-12-31 04:13:33 +0330 · questions · opportunities-discovered

[Event 37](events/000037-20261231-041333+0330-questions-opportunities-discovered.json)

```
{
  "passage_version": "75c55da24072d878647c7e90a7769dfda53585bdcce7cf6f17ab15386dff3e55",
  "operation": "combined-opportunity-revision",
  "opportunities": [],
  "valid": [],
  "rejected": [],
  "retained_proposals": []
}
```

### 2026-12-31 04:13:33 +0330 · questions · allocation-deficits

[Event 38](events/000038-20261231-041333+0330-questions-allocation-deficits.json)

```
{
  "passage_version": "75c55da24072d878647c7e90a7769dfda53585bdcce7cf6f17ab15386dff3e55",
  "selectable_opportunities": [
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
      "id": "o-05",
      "family": "MULTIPLE_CHOICE"
    },
    {
      "id": "o-09",
      "family": "MULTIPLE_CHOICE"
    },
    {
      "id": "o-10",
      "family": "MULTIPLE_CHOICE"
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
    }
  ],
  "question_shortfall": 1,
  "difficulty_counts": {
    "A2": 3,
    "B1": 2,
    "C1": 1,
    "C2": 2,
    "B2": 1
  },
  "difficulty_shortfall": {},
  "bands_with_capacity": [
    "A2",
    "B1",
    "B2",
    "C1",
    "C2"
  ],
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
  "competencies_available": [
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
  "competencies_covered": [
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
  "uncovered_competencies": [],
  "distinct_competency_shortfall": 0,
  "family_counts": {
    "SHORT_ANSWER": 1,
    "VOCABULARY_IN_CONTEXT": 1,
    "REFERENCE_IDENTIFICATION": 1,
    "MULTIPLE_CHOICE": 3,
    "MATCHING_SENTENCE_ENDINGS": 3
  },
  "minimum_family_shortfall": 0,
  "unrepresented_families": [
    "SENTENCE_COMPLETION",
    "TRUE_FALSE_NOT_GIVEN",
    "YES_NO_NOT_GIVEN"
  ],
  "families_at_cap": [],
  "extractive_shortfall": 0,
  "extractive_limits": {
    "min": 0,
    "max": 4
  },
  "approved_outside_selection": [],
  "blocked_packages": [],
  "unselectable_task_members": [],
  "conflicts": [],
  "partial_search_exhausted": false,
  "allocation_search_exhausted": false,
  "reason": "no_feasible_allocation"
}
```

### 2026-12-31 04:13:33 +0330 · questions · supplemental-discovery

[Event 39](events/000039-20261231-041333+0330-questions-supplemental-discovery.json)

```
{
  "passage_version": "75c55da24072d878647c7e90a7769dfda53585bdcce7cf6f17ab15386dff3e55",
  "operation": "combined-opportunity-revision",
  "instructions": {
    "passage_version": "75c55da24072d878647c7e90a7769dfda53585bdcce7cf6f17ab15386dff3e55",
    "title": "site-86734551",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "text": "The register lists site-86734551-00, site-86734551-01, site-86734551-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "text": "5192386: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "text": "484953: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "text": "4136735: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "text": "9335217 3305511 8326236 2453228 7634203 3648784 9745867 418010 7931912 3745076 8636530 2566321 1544685 1613996 6005311 9287166"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "text": "The register lists site-86734551-03."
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
        "text": "6756082: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "text": "6384678: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "text": "4831223 3442336 2583428 1185879 6723354 7304080 3408995 9240139 499192 8183078 3419064 9470933 8364012 1587190 4015807 5174488"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "text": "The register lists site-86734551-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "text": "5859842: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "text": "2696611: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "text": "4355318: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "text": "1701507 3333337 8309980 1244265 6143178 8103690 1585872 5052526 9633517 5233396 3708562 4497158 9824151 2110680 7156672 6841522"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "text": "The register lists site-86734551-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "text": "9005625: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "text": "7624816: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "text": "4289043: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "text": "3291892 4506018 2721633 3493738 8774486 7825440 2129780 4288766 7797794 7978279 4538069 7559142 7268297 3969367 6461777 9037081"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "text": "The register lists site-86734551-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "text": "4712762: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "text": "5849399: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "text": "2349902: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "text": "873772 9297101 5472090 3762345 8820287 2296188 5398106 5489692 4741905 1279316 6175040 3970503 8513756 8710446 3334475 8123869"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "text": "The register lists site-86734551-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "text": "9465399: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "text": "375800: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "text": "1793030: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "text": "4846428 1433098 9639058 9520747 5456619 4314746 8233952 8801657 1194225 4014324 2910829 2369573 7439992 1786682 6199290 7981098 1401568"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "text": "The register lists site-86734551-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "text": "1429034: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "text": "3408558: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "text": "1377430: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "text": "7042413: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "text": "3702354 260453 8826630 5250422"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "text": "The register lists site-86734551-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "text": "6497246: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "text": "4684936: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "text": "2651275: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "text": "5640245 9727321 1273236 2348565 6834515 558397 3726013 6992056 1831230 2473855 9086122 9498763 7862854 9524526 9340509 2192820 5800617"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "text": "The register lists site-86734551-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "text": "9565270: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "text": "3865082: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "text": "5089495: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "text": "8210241 7283208 2603583 9387569 3056500 3669378 4157542 8081926 9593875 5602441 6019417 5972573 9461170 4382143 5476985 9432919 8668379"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "text": "The register lists site-86734551-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "text": "3129555: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "text": "1045971: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "text": "9334678: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "text": "2553061 9623283 5684933 8440258 3898070 9223290 3066477 310740 386169 7504031 5529027 7622639 3454551 7083586 1069389 8903623 9202277"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "text": "The register lists site-86734551-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "text": "4225933: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "text": "7013325: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "text": "846542: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "text": "774152 7360686 1710886 2402751 7405184 7158157 1270554 108293 5084544 6402651 3754199 6991842 3426266 7889426 6575255"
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
        "title": "site-86734551",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-86734551-00, site-86734551-01, site-86734551-alternate. 5192386: One director worried that changing the entrance would make the building harder to find. 484953: Once the shelves were empty, people brought the books down to the tram stop together. 4136735: One director worried that changing the entrance would make the building harder to find. 9335217 3305511 8326236 2453228 7634203 3648784 9745867 418010 7931912 3745076 8636530 2566321 1544685 1613996 6005311 9287166"
          },
          {
            "ref": "b",
            "text": "The register lists site-86734551-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 6756082: The group met without a formal chair, since nobody had offered to lead the discussion. 6384678: The night staff disagreed with the decision and asked the director to leave the gate open. 4831223 3442336 2583428 1185879 6723354 7304080 3408995 9240139 499192 8183078 3419064 9470933 8364012 1587190 4015807 5174488"
          },
          {
            "ref": "c",
            "text": "The register lists site-86734551-02. 5859842: Older visitors wanted a bench beside the water so they could rest during the walk. 2696611: A month earlier, these changes would have seemed impossible to everyone in the room. 4355318: At first, the application arrived in a sealed envelope that someone left by the main door. 1701507 3333337 8309980 1244265 6143178 8103690 1585872 5052526 9633517 5233396 3708562 4497158 9824151 2110680 7156672 6841522"
          },
          {
            "ref": "d",
            "text": "The register lists site-86734551-03. 9005625: Once the shelves were empty, people brought the books down to the tram stop together. 7624816: During the second visit, each child received a card with a picture of the garden. 4289043: Older visitors wanted a bench beside the water so they could rest during the walk. 3291892 4506018 2721633 3493738 8774486 7825440 2129780 4288766 7797794 7978279 4538069 7559142 7268297 3969367 6461777 9037081"
          },
          {
            "ref": "e",
            "text": "The register lists site-86734551-04. 4712762: The group met without a formal chair, since nobody had offered to lead the discussion. 5849399: During the second visit, each child received a card with a picture of the garden. 2349902: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 873772 9297101 5472090 3762345 8820287 2296188 5398106 5489692 4741905 1279316 6175040 3970503 8513756 8710446 3334475 8123869"
          },
          {
            "ref": "f",
            "text": "The register lists site-86734551-05. 9465399: The manager cancelled the appointment and put the newspapers back on their original shelf. 375800: Several neighbours hoped to share the equipment, although the old timetable made that hard. 1793030: The night staff disagreed with the decision and asked the director to leave the gate open. 4846428 1433098 9639058 9520747 5456619 4314746 8233952 8801657 1194225 4014324 2910829 2369573 7439992 1786682 6199290 7981098 1401568"
          },
          {
            "ref": "g",
            "text": "The register lists site-86734551-06. 1429034: One director worried that changing the entrance would make the building harder to find. 3408558: After lunch, visitors could examine the notes next to the window near the staircase. 1377430: One director worried that changing the entrance would make the building harder to find. 7042413: After lunch, visitors could examine the notes next to the window near the staircase. 3702354 260453 8826630 5250422"
          },
          {
            "ref": "h",
            "text": "The register lists site-86734551-07. 6497246: After lunch, visitors could examine the notes next to the window near the staircase. 4684936: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 2651275: Older visitors wanted a bench beside the water so they could rest during the walk. 5640245 9727321 1273236 2348565 6834515 558397 3726013 6992056 1831230 2473855 9086122 9498763 7862854 9524526 9340509 2192820 5800617"
          },
          {
            "ref": "i",
            "text": "The register lists site-86734551-08. 9565270: Once the shelves were empty, people brought the books down to the tram stop together. 3865082: Several neighbours hoped to share the equipment, although the old timetable made that hard. 5089495: During the second visit, each child received a card with a picture of the garden. 8210241 7283208 2603583 9387569 3056500 3669378 4157542 8081926 9593875 5602441 6019417 5972573 9461170 4382143 5476985 9432919 8668379"
          },
          {
            "ref": "j",
            "text": "The register lists site-86734551-09. 3129555: During the second visit, each child received a card with a picture of the garden. 1045971: A month earlier, these changes would have seemed impossible to everyone in the room. 9334678: The new assistant was patient with callers and always let them explain what had happened. 2553061 9623283 5684933 8440258 3898070 9223290 3066477 310740 386169 7504031 5529027 7622639 3454551 7083586 1069389 8903623 9202277"
          },
          {
            "ref": "k",
            "text": "The register lists site-86734551-10. 4225933: People agreed to keep detailed records and come back before the end of the month. 7013325: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 846542: The night staff disagreed with the decision and asked the director to leave the gate open. 774152 7360686 1710886 2402751 7405184 7158157 1270554 108293 5084544 6402651 3754199 6991842 3426266 7889426 6575255"
          }
        ]
      }
    ],
    "candidate_limit": 10,
    "allocation_feedback": {
      "selectable_opportunities": [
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
          "id": "o-05",
          "family": "MULTIPLE_CHOICE"
        },
        {
          "id": "o-09",
          "family": "MULTIPLE_CHOICE"
        },
        {
          "id": "o-10",
          "family": "MULTIPLE_CHOICE"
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
        }
      ],
      "question_shortfall": 1,
      "difficulty_counts": {
        "A2": 3,
        "B1": 2,
        "C1": 1,
        "C2": 2,
        "B2": 1
      },
      "difficulty_shortfall": {},
      "bands_with_capacity": [
        "A2",
        "B1",
        "B2",
        "C1",
        "C2"
      ],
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
      "competencies_available": [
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
      "competencies_covered": [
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
      "uncovered_competencies": [],
      "distinct_competency_shortfall": 0,
      "family_counts": {
        "SHORT_ANSWER": 1,
        "VOCABULARY_IN_CONTEXT": 1,
        "REFERENCE_IDENTIFICATION": 1,
        "MULTIPLE_CHOICE": 3,
        "MATCHING_SENTENCE_ENDINGS": 3
      },
      "minimum_family_shortfall": 0,
      "unrepresented_families": [
        "SENTENCE_COMPLETION",
        "TRUE_FALSE_NOT_GIVEN",
        "YES_NO_NOT_GIVEN"
      ],
      "families_at_cap": [],
      "extractive_shortfall": 0,
      "extractive_limits": {
        "min": 0,
        "max": 4
      },
      "approved_outside_selection": [],
      "blocked_packages": [],
      "unselectable_task_members": [],
      "conflicts": [],
      "partial_search_exhausted": false,
      "allocation_search_exhausted": false,
      "reason": "no_feasible_allocation",
      "candidate_competencies_for_added_coverage": [],
      "targets": {
        "scoring_units": 1,
        "difficulty": {},
        "distinct_competencies": 0,
        "competency_options": [],
        "distinct_families": 0,
        "family_options": [],
        "extractive_units": 0,
        "bands_with_capacity": [
          "A2",
          "B1",
          "B2",
          "C1",
          "C2"
        ],
        "eligible_family_options": {
          "R02": [
            "SHORT_ANSWER",
            "SENTENCE_COMPLETION",
            "MULTIPLE_CHOICE",
            "TRUE_FALSE_NOT_GIVEN"
          ],
          "R03": [
            "SHORT_ANSWER",
            "SENTENCE_COMPLETION",
            "VOCABULARY_IN_CONTEXT",
            "MULTIPLE_CHOICE"
          ],
          "R06": [
            "REFERENCE_IDENTIFICATION",
            "MATCHING_SENTENCE_ENDINGS"
          ],
          "R01": [
            "MULTIPLE_CHOICE"
          ],
          "R04": [
            "MULTIPLE_CHOICE",
            "MATCHING_SENTENCE_ENDINGS"
          ],
          "R08": [
            "SHORT_ANSWER",
            "SENTENCE_COMPLETION",
            "MULTIPLE_CHOICE",
            "TRUE_FALSE_NOT_GIVEN",
            "YES_NO_NOT_GIVEN",
            "MATCHING_SENTENCE_ENDINGS"
          ],
          "R07": [
            "MULTIPLE_CHOICE",
            "TRUE_FALSE_NOT_GIVEN",
            "YES_NO_NOT_GIVEN"
          ],
          "R09": [
            "MULTIPLE_CHOICE"
          ],
          "R05": [
            "MULTIPLE_CHOICE",
            "MATCHING_SENTENCE_ENDINGS"
          ]
        },
        "broken_tasks": {}
      },
      "approved": [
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
          "judgment_proposition": null,
          "conflicts": []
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
          "judgment_proposition": null,
          "conflicts": []
        },
        {
          "id": "o-04",
          "family": "REFERENCE_IDENTIFICATION",
          "competency": "R06",
          "difficulty": "A2",
          "concept": "Fixture concept for o-04",
          "reasoning": "Fixture reading operation for o-04",
          "evidence_sentence_ids": [
            "b2",
            "b1"
          ],
          "explanation": "Fixture evidence is available.",
          "feasibility": "promising",
          "task_id": null,
          "judgment_proposition": null,
          "conflicts": []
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
          "judgment_proposition": null,
          "conflicts": []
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
          "judgment_proposition": null,
          "conflicts": []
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
          "judgment_proposition": null,
          "conflicts": []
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
          "judgment_proposition": null,
          "conflicts": []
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
          "judgment_proposition": null,
          "conflicts": []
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
          "judgment_proposition": null,
          "conflicts": []
        }
      ],
      "rejected": [],
      "instruction": "Cover targets.difficulty and only the positive coverage shortages listed in targets. Fill remaining scoring units within the available capacity. Where the partial selection is already full, propose alternatives that can replace units while meeting the missing quotas. Keep unaffected approvals and return any repaired task as a package."
    },
    "_retry_kind": "opportunity_semantic_revisions",
    "reserved_opportunities": [
      "o-01",
      "o-03",
      "o-04",
      "o-05",
      "o-06",
      "o-07",
      "o-08",
      "o-09",
      "o-10"
    ]
  },
  "budget": {
    "remaining_stage_attempts": {
      "passage_suitability": 2,
      "question_feasibility": 1,
      "opportunity_review": 2
    },
    "reserved_downstream_calls": 4,
    "global_operations_remaining": 11,
    "global_http_requests_remaining": 11
  }
}
```

### 2026-12-31 04:13:33 +0330 · question_feasibility · operation-started

[Event 41](events/000041-20261231-041333+0330-question_feasibility-operation-started.json)

```
{
  "module_id": "7b0674cd-0ad0-4b4e-bf9e-d29123ebf50a",
  "operation": "generate",
  "request": {
    "passage_version": "75c55da24072d878647c7e90a7769dfda53585bdcce7cf6f17ab15386dff3e55",
    "title": "site-86734551",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "text": "The register lists site-86734551-00, site-86734551-01, site-86734551-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "text": "5192386: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "text": "484953: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "text": "4136735: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "text": "9335217 3305511 8326236 2453228 7634203 3648784 9745867 418010 7931912 3745076 8636530 2566321 1544685 1613996 6005311 9287166"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "text": "The register lists site-86734551-03."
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
        "text": "6756082: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "text": "6384678: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "text": "4831223 3442336 2583428 1185879 6723354 7304080 3408995 9240139 499192 8183078 3419064 9470933 8364012 1587190 4015807 5174488"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "text": "The register lists site-86734551-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "text": "5859842: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "text": "2696611: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "text": "4355318: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "text": "1701507 3333337 8309980 1244265 6143178 8103690 1585872 5052526 9633517 5233396 3708562 4497158 9824151 2110680 7156672 6841522"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "text": "The register lists site-86734551-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "text": "9005625: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "text": "7624816: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "text": "4289043: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "text": "3291892 4506018 2721633 3493738 8774486 7825440 2129780 4288766 7797794 7978279 4538069 7559142 7268297 3969367 6461777 9037081"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "text": "The register lists site-86734551-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "text": "4712762: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "text": "5849399: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "text": "2349902: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "text": "873772 9297101 5472090 3762345 8820287 2296188 5398106 5489692 4741905 1279316 6175040 3970503 8513756 8710446 3334475 8123869"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "text": "The register lists site-86734551-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "text": "9465399: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "text": "375800: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "text": "1793030: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "text": "4846428 1433098 9639058 9520747 5456619 4314746 8233952 8801657 1194225 4014324 2910829 2369573 7439992 1786682 6199290 7981098 1401568"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "text": "The register lists site-86734551-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "text": "1429034: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "text": "3408558: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "text": "1377430: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "text": "7042413: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "text": "3702354 260453 8826630 5250422"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "text": "The register lists site-86734551-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "text": "6497246: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "text": "4684936: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "text": "2651275: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "text": "5640245 9727321 1273236 2348565 6834515 558397 3726013 6992056 1831230 2473855 9086122 9498763 7862854 9524526 9340509 2192820 5800617"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "text": "The register lists site-86734551-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "text": "9565270: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "text": "3865082: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "text": "5089495: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "text": "8210241 7283208 2603583 9387569 3056500 3669378 4157542 8081926 9593875 5602441 6019417 5972573 9461170 4382143 5476985 9432919 8668379"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "text": "The register lists site-86734551-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "text": "3129555: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "text": "1045971: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "text": "9334678: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "text": "2553061 9623283 5684933 8440258 3898070 9223290 3066477 310740 386169 7504031 5529027 7622639 3454551 7083586 1069389 8903623 9202277"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "text": "The register lists site-86734551-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "text": "4225933: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "text": "7013325: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "text": "846542: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "text": "774152 7360686 1710886 2402751 7405184 7158157 1270554 108293 5084544 6402651 3754199 6991842 3426266 7889426 6575255"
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
        "title": "site-86734551",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-86734551-00, site-86734551-01, site-86734551-alternate. 5192386: One director worried that changing the entrance would make the building harder to find. 484953: Once the shelves were empty, people brought the books down to the tram stop together. 4136735: One director worried that changing the entrance would make the building harder to find. 9335217 3305511 8326236 2453228 7634203 3648784 9745867 418010 7931912 3745076 8636530 2566321 1544685 1613996 6005311 9287166"
          },
          {
            "ref": "b",
            "text": "The register lists site-86734551-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 6756082: The group met without a formal chair, since nobody had offered to lead the discussion. 6384678: The night staff disagreed with the decision and asked the director to leave the gate open. 4831223 3442336 2583428 1185879 6723354 7304080 3408995 9240139 499192 8183078 3419064 9470933 8364012 1587190 4015807 5174488"
          },
          {
            "ref": "c",
            "text": "The register lists site-86734551-02. 5859842: Older visitors wanted a bench beside the water so they could rest during the walk. 2696611: A month earlier, these changes would have seemed impossible to everyone in the room. 4355318: At first, the application arrived in a sealed envelope that someone left by the main door. 1701507 3333337 8309980 1244265 6143178 8103690 1585872 5052526 9633517 5233396 3708562 4497158 9824151 2110680 7156672 6841522"
          },
          {
            "ref": "d",
            "text": "The register lists site-86734551-03. 9005625: Once the shelves were empty, people brought the books down to the tram stop together. 7624816: During the second visit, each child received a card with a picture of the garden. 4289043: Older visitors wanted a bench beside the water so they could rest during the walk. 3291892 4506018 2721633 3493738 8774486 7825440 2129780 4288766 7797794 7978279 4538069 7559142 7268297 3969367 6461777 9037081"
          },
          {
            "ref": "e",
            "text": "The register lists site-86734551-04. 4712762: The group met without a formal chair, since nobody had offered to lead the discussion. 5849399: During the second visit, each child received a card with a picture of the garden. 2349902: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 873772 9297101 5472090 3762345 8820287 2296188 5398106 5489692 4741905 1279316 6175040 3970503 8513756 8710446 3334475 8123869"
          },
          {
            "ref": "f",
            "text": "The register lists site-86734551-05. 9465399: The manager cancelled the appointment and put the newspapers back on their original shelf. 375800: Several neighbours hoped to share the equipment, although the old timetable made that hard. 1793030: The night staff disagreed with the decision and asked the director to leave the gate open. 4846428 1433098 9639058 9520747 5456619 4314746 8233952 8801657 1194225 4014324 2910829 2369573 7439992 1786682 6199290 7981098 1401568"
          },
          {
            "ref": "g",
            "text": "The register lists site-86734551-06. 1429034: One director worried that changing the entrance would make the building harder to find. 3408558: After lunch, visitors could examine the notes next to the window near the staircase. 1377430: One director worried that changing the entrance would make the building harder to find. 7042413: After lunch, visitors could examine the notes next to the window near the staircase. 3702354 260453 8826630 5250422"
          },
          {
            "ref": "h",
            "text": "The register lists site-86734551-07. 6497246: After lunch, visitors could examine the notes next to the window near the staircase. 4684936: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 2651275: Older visitors wanted a bench beside the water so they could rest during the walk. 5640245 9727321 1273236 2348565 6834515 558397 3726013 6992056 1831230 2473855 9086122 9498763 7862854 9524526 9340509 2192820 5800617"
          },
          {
            "ref": "i",
            "text": "The register lists site-86734551-08. 9565270: Once the shelves were empty, people brought the books down to the tram stop together. 3865082: Several neighbours hoped to share the equipment, although the old timetable made that hard. 5089495: During the second visit, each child received a card with a picture of the garden. 8210241 7283208 2603583 9387569 3056500 3669378 4157542 8081926 9593875 5602441 6019417 5972573 9461170 4382143 5476985 9432919 8668379"
          },
          {
            "ref": "j",
            "text": "The register lists site-86734551-09. 3129555: During the second visit, each child received a card with a picture of the garden. 1045971: A month earlier, these changes would have seemed impossible to everyone in the room. 9334678: The new assistant was patient with callers and always let them explain what had happened. 2553061 9623283 5684933 8440258 3898070 9223290 3066477 310740 386169 7504031 5529027 7622639 3454551 7083586 1069389 8903623 9202277"
          },
          {
            "ref": "k",
            "text": "The register lists site-86734551-10. 4225933: People agreed to keep detailed records and come back before the end of the month. 7013325: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 846542: The night staff disagreed with the decision and asked the director to leave the gate open. 774152 7360686 1710886 2402751 7405184 7158157 1270554 108293 5084544 6402651 3754199 6991842 3426266 7889426 6575255"
          }
        ]
      }
    ],
    "candidate_limit": 10,
    "allocation_feedback": {
      "selectable_opportunities": [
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
          "id": "o-05",
          "family": "MULTIPLE_CHOICE"
        },
        {
          "id": "o-09",
          "family": "MULTIPLE_CHOICE"
        },
        {
          "id": "o-10",
          "family": "MULTIPLE_CHOICE"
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
        }
      ],
      "question_shortfall": 1,
      "difficulty_counts": {
        "A2": 3,
        "B1": 2,
        "C1": 1,
        "C2": 2,
        "B2": 1
      },
      "difficulty_shortfall": {},
      "bands_with_capacity": [
        "A2",
        "B1",
        "B2",
        "C1",
        "C2"
      ],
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
      "competencies_available": [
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
      "competencies_covered": [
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
      "uncovered_competencies": [],
      "distinct_competency_shortfall": 0,
      "family_counts": {
        "SHORT_ANSWER": 1,
        "VOCABULARY_IN_CONTEXT": 1,
        "REFERENCE_IDENTIFICATION": 1,
        "MULTIPLE_CHOICE": 3,
        "MATCHING_SENTENCE_ENDINGS": 3
      },
      "minimum_family_shortfall": 0,
      "unrepresented_families": [
        "SENTENCE_COMPLETION",
        "TRUE_FALSE_NOT_GIVEN",
        "YES_NO_NOT_GIVEN"
      ],
      "families_at_cap": [],
      "extractive_shortfall": 0,
      "extractive_limits": {
        "min": 0,
        "max": 4
      },
      "approved_outside_selection": [],
      "blocked_packages": [],
      "unselectable_task_members": [],
      "conflicts": [],
      "partial_search_exhausted": false,
      "allocation_search_exhausted": false,
      "reason": "no_feasible_allocation",
      "candidate_competencies_for_added_coverage": [],
      "targets": {
        "scoring_units": 1,
        "difficulty": {},
        "distinct_competencies": 0,
        "competency_options": [],
        "distinct_families": 0,
        "family_options": [],
        "extractive_units": 0,
        "bands_with_capacity": [
          "A2",
          "B1",
          "B2",
          "C1",
          "C2"
        ],
        "eligible_family_options": {
          "R02": [
            "SHORT_ANSWER",
            "SENTENCE_COMPLETION",
            "MULTIPLE_CHOICE",
            "TRUE_FALSE_NOT_GIVEN"
          ],
          "R03": [
            "SHORT_ANSWER",
            "SENTENCE_COMPLETION",
            "VOCABULARY_IN_CONTEXT",
            "MULTIPLE_CHOICE"
          ],
          "R06": [
            "REFERENCE_IDENTIFICATION",
            "MATCHING_SENTENCE_ENDINGS"
          ],
          "R01": [
            "MULTIPLE_CHOICE"
          ],
          "R04": [
            "MULTIPLE_CHOICE",
            "MATCHING_SENTENCE_ENDINGS"
          ],
          "R08": [
            "SHORT_ANSWER",
            "SENTENCE_COMPLETION",
            "MULTIPLE_CHOICE",
            "TRUE_FALSE_NOT_GIVEN",
            "YES_NO_NOT_GIVEN",
            "MATCHING_SENTENCE_ENDINGS"
          ],
          "R07": [
            "MULTIPLE_CHOICE",
            "TRUE_FALSE_NOT_GIVEN",
            "YES_NO_NOT_GIVEN"
          ],
          "R09": [
            "MULTIPLE_CHOICE"
          ],
          "R05": [
            "MULTIPLE_CHOICE",
            "MATCHING_SENTENCE_ENDINGS"
          ]
        },
        "broken_tasks": {}
      },
      "approved": [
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
          "judgment_proposition": null,
          "conflicts": []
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
          "judgment_proposition": null,
          "conflicts": []
        },
        {
          "id": "o-04",
          "family": "REFERENCE_IDENTIFICATION",
          "competency": "R06",
          "difficulty": "A2",
          "concept": "Fixture concept for o-04",
          "reasoning": "Fixture reading operation for o-04",
          "evidence_sentence_ids": [
            "b2",
            "b1"
          ],
          "explanation": "Fixture evidence is available.",
          "feasibility": "promising",
          "task_id": null,
          "judgment_proposition": null,
          "conflicts": []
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
          "judgment_proposition": null,
          "conflicts": []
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
          "judgment_proposition": null,
          "conflicts": []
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
          "judgment_proposition": null,
          "conflicts": []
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
          "judgment_proposition": null,
          "conflicts": []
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
          "judgment_proposition": null,
          "conflicts": []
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
          "judgment_proposition": null,
          "conflicts": []
        }
      ],
      "rejected": [],
      "instruction": "Cover targets.difficulty and only the positive coverage shortages listed in targets. Fill remaining scoring units within the available capacity. Where the partial selection is already full, propose alternatives that can replace units while meeting the missing quotas. Keep unaffected approvals and return any repaired task as a package."
    },
    "_retry_kind": "opportunity_semantic_revisions",
    "reserved_opportunities": [
      "o-01",
      "o-03",
      "o-04",
      "o-05",
      "o-06",
      "o-07",
      "o-08",
      "o-09",
      "o-10"
    ],
    "segment": "question_feasibility",
    "_http_reserve": 4
  }
}
```

### 2026-12-31 04:13:33 +0330 · question_feasibility · decoded-response

[Event 42](events/000042-20261231-041333+0330-question_feasibility-decoded-response.json)

```
{
  "passage_version": "75c55da24072d878647c7e90a7769dfda53585bdcce7cf6f17ab15386dff3e55",
  "opportunities": []
}
```

### 2026-12-31 04:13:33 +0330 · question_feasibility · validated-response

[Event 43](events/000043-20261231-041333+0330-question_feasibility-validated-response.json)

```
{
  "passage_version": "75c55da24072d878647c7e90a7769dfda53585bdcce7cf6f17ab15386dff3e55",
  "opportunities": [],
  "verdicts": [],
  "conflicts": [],
  "passage_repairs": [],
  "passage_issue": null,
  "metadata_errors": [],
  "competencies": []
}
```

### 2026-12-31 04:13:33 +0330 · questions · opportunities-discovered

[Event 45](events/000045-20261231-041333+0330-questions-opportunities-discovered.json)

```
{
  "passage_version": "75c55da24072d878647c7e90a7769dfda53585bdcce7cf6f17ab15386dff3e55",
  "operation": "combined-opportunity-revision",
  "opportunities": [],
  "valid": [],
  "rejected": [],
  "retained_proposals": []
}
```

### 2026-12-31 04:13:33 +0330 · questions · allocation-deficits

[Event 46](events/000046-20261231-041333+0330-questions-allocation-deficits.json)

```
{
  "passage_version": "75c55da24072d878647c7e90a7769dfda53585bdcce7cf6f17ab15386dff3e55",
  "selectable_opportunities": [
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
      "id": "o-05",
      "family": "MULTIPLE_CHOICE"
    },
    {
      "id": "o-09",
      "family": "MULTIPLE_CHOICE"
    },
    {
      "id": "o-10",
      "family": "MULTIPLE_CHOICE"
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
    }
  ],
  "question_shortfall": 1,
  "difficulty_counts": {
    "A2": 3,
    "B1": 2,
    "C1": 1,
    "C2": 2,
    "B2": 1
  },
  "difficulty_shortfall": {},
  "bands_with_capacity": [
    "A2",
    "B1",
    "B2",
    "C1",
    "C2"
  ],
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
  "competencies_available": [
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
  "competencies_covered": [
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
  "uncovered_competencies": [],
  "distinct_competency_shortfall": 0,
  "family_counts": {
    "SHORT_ANSWER": 1,
    "VOCABULARY_IN_CONTEXT": 1,
    "REFERENCE_IDENTIFICATION": 1,
    "MULTIPLE_CHOICE": 3,
    "MATCHING_SENTENCE_ENDINGS": 3
  },
  "minimum_family_shortfall": 0,
  "unrepresented_families": [
    "SENTENCE_COMPLETION",
    "TRUE_FALSE_NOT_GIVEN",
    "YES_NO_NOT_GIVEN"
  ],
  "families_at_cap": [],
  "extractive_shortfall": 0,
  "extractive_limits": {
    "min": 0,
    "max": 4
  },
  "approved_outside_selection": [],
  "blocked_packages": [],
  "unselectable_task_members": [],
  "conflicts": [],
  "partial_search_exhausted": false,
  "allocation_search_exhausted": false,
  "reason": "no_feasible_allocation"
}
```

### 2026-12-31 04:13:33 +0330 · questions · recovery-skipped

[Event 47](events/000047-20261231-041333+0330-questions-recovery-skipped.json)

```
{
  "passage_version": "75c55da24072d878647c7e90a7769dfda53585bdcce7cf6f17ab15386dff3e55",
  "operation": "combined-opportunity-revision",
  "reason": "discovery_attempts_exhausted",
  "deficits": {
    "selectable_opportunities": [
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
        "id": "o-05",
        "family": "MULTIPLE_CHOICE"
      },
      {
        "id": "o-09",
        "family": "MULTIPLE_CHOICE"
      },
      {
        "id": "o-10",
        "family": "MULTIPLE_CHOICE"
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
      }
    ],
    "question_shortfall": 1,
    "difficulty_counts": {
      "A2": 3,
      "B1": 2,
      "C1": 1,
      "C2": 2,
      "B2": 1
    },
    "difficulty_shortfall": {},
    "bands_with_capacity": [
      "A2",
      "B1",
      "B2",
      "C1",
      "C2"
    ],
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
    "competencies_available": [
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
    "competencies_covered": [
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
    "uncovered_competencies": [],
    "distinct_competency_shortfall": 0,
    "family_counts": {
      "SHORT_ANSWER": 1,
      "VOCABULARY_IN_CONTEXT": 1,
      "REFERENCE_IDENTIFICATION": 1,
      "MULTIPLE_CHOICE": 3,
      "MATCHING_SENTENCE_ENDINGS": 3
    },
    "minimum_family_shortfall": 0,
    "unrepresented_families": [
      "SENTENCE_COMPLETION",
      "TRUE_FALSE_NOT_GIVEN",
      "YES_NO_NOT_GIVEN"
    ],
    "families_at_cap": [],
    "extractive_shortfall": 0,
    "extractive_limits": {
      "min": 0,
      "max": 4
    },
    "approved_outside_selection": [],
    "blocked_packages": [],
    "unselectable_task_members": [],
    "conflicts": [],
    "partial_search_exhausted": false,
    "allocation_search_exhausted": false,
    "reason": "no_feasible_allocation"
  },
  "defects": [],
  "targets": {
    "scoring_units": 1,
    "difficulty": {},
    "distinct_competencies": 0,
    "competency_options": [],
    "distinct_families": 0,
    "family_options": [],
    "extractive_units": 0,
    "bands_with_capacity": [
      "A2",
      "B1",
      "B2",
      "C1",
      "C2"
    ],
    "eligible_family_options": {
      "R02": [
        "SHORT_ANSWER",
        "SENTENCE_COMPLETION",
        "MULTIPLE_CHOICE",
        "TRUE_FALSE_NOT_GIVEN"
      ],
      "R03": [
        "SHORT_ANSWER",
        "SENTENCE_COMPLETION",
        "VOCABULARY_IN_CONTEXT",
        "MULTIPLE_CHOICE"
      ],
      "R06": [
        "REFERENCE_IDENTIFICATION",
        "MATCHING_SENTENCE_ENDINGS"
      ],
      "R01": [
        "MULTIPLE_CHOICE"
      ],
      "R04": [
        "MULTIPLE_CHOICE",
        "MATCHING_SENTENCE_ENDINGS"
      ],
      "R08": [
        "SHORT_ANSWER",
        "SENTENCE_COMPLETION",
        "MULTIPLE_CHOICE",
        "TRUE_FALSE_NOT_GIVEN",
        "YES_NO_NOT_GIVEN",
        "MATCHING_SENTENCE_ENDINGS"
      ],
      "R07": [
        "MULTIPLE_CHOICE",
        "TRUE_FALSE_NOT_GIVEN",
        "YES_NO_NOT_GIVEN"
      ],
      "R09": [
        "MULTIPLE_CHOICE"
      ],
      "R05": [
        "MULTIPLE_CHOICE",
        "MATCHING_SENTENCE_ENDINGS"
      ]
    },
    "broken_tasks": {}
  },
  "required_calls": 5,
  "budget": {
    "remaining_stage_attempts": {
      "passage_suitability": 2,
      "question_feasibility": 0,
      "opportunity_review": 2
    },
    "reserved_downstream_calls": 4,
    "global_operations_remaining": 10,
    "global_http_requests_remaining": 10
  }
}
```

### 2026-12-31 04:13:33 +0330 · questions · allocation-succeeded

[Event 48](events/000048-20261231-041333+0330-questions-allocation-succeeded.json)

```
{
  "passage_version": "75c55da24072d878647c7e90a7769dfda53585bdcce7cf6f17ab15386dff3e55",
  "selected_count": 9,
  "preferred_count": 10,
  "minimum_count": 8,
  "fallback_reason": "discovery_attempts_exhausted",
  "opportunities": [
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
      "id": "o-09",
      "family": "MULTIPLE_CHOICE"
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
      "id": "o-05",
      "family": "MULTIPLE_CHOICE"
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
    "B1": 2,
    "B2": 1,
    "C2": 2,
    "C1": 1,
    "A2": 3
  }
}
```

### 2026-12-31 04:13:33 +0330 · questions · operation-started

[Event 53](events/000053-20261231-041333+0330-questions-operation-started.json)

```
{
  "module_id": "7b0674cd-0ad0-4b4e-bf9e-d29123ebf50a",
  "operation": "generate",
  "request": {
    "_candidate_id": "7b0674cd-0ad0-4b4e-bf9e-d29123ebf50a",
    "slots": [
      {
        "slot": "passage-a",
        "band": "B2",
        "genre": "formal_correspondence",
        "topic": "technology in daily life",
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
            "family": "VOCABULARY_IN_CONTEXT",
            "competency": "R03",
            "difficulty": "A2",
            "opportunity_id": "o-03"
          },
          {
            "slot": "q-a-3",
            "family": "REFERENCE_IDENTIFICATION",
            "competency": "R06",
            "difficulty": "A2",
            "opportunity_id": "o-04"
          },
          {
            "slot": "q-a-4",
            "family": "MULTIPLE_CHOICE",
            "competency": "R01",
            "difficulty": "B1",
            "opportunity_id": "o-05"
          },
          {
            "slot": "q-a-5",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "competency": "R04",
            "difficulty": "B1",
            "opportunity_id": "o-06",
            "group": "g-a"
          },
          {
            "slot": "q-a-6",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "competency": "R08",
            "difficulty": "B2",
            "opportunity_id": "o-07",
            "group": "g-a"
          },
          {
            "slot": "q-a-7",
            "family": "MATCHING_SENTENCE_ENDINGS",
            "competency": "R05",
            "difficulty": "C2",
            "opportunity_id": "o-08",
            "group": "g-a"
          },
          {
            "slot": "q-a-8",
            "family": "MULTIPLE_CHOICE",
            "competency": "R07",
            "difficulty": "C1",
            "opportunity_id": "o-09"
          },
          {
            "slot": "q-a-9",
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
              "q-a-5",
              "q-a-6",
              "q-a-7"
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
        "title": "site-86734551",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-86734551-00, site-86734551-01, site-86734551-alternate. 5192386: One director worried that changing the entrance would make the building harder to find. 484953: Once the shelves were empty, people brought the books down to the tram stop together. 4136735: One director worried that changing the entrance would make the building harder to find. 9335217 3305511 8326236 2453228 7634203 3648784 9745867 418010 7931912 3745076 8636530 2566321 1544685 1613996 6005311 9287166"
          },
          {
            "ref": "b",
            "text": "The register lists site-86734551-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 6756082: The group met without a formal chair, since nobody had offered to lead the discussion. 6384678: The night staff disagreed with the decision and asked the director to leave the gate open. 4831223 3442336 2583428 1185879 6723354 7304080 3408995 9240139 499192 8183078 3419064 9470933 8364012 1587190 4015807 5174488"
          },
          {
            "ref": "c",
            "text": "The register lists site-86734551-02. 5859842: Older visitors wanted a bench beside the water so they could rest during the walk. 2696611: A month earlier, these changes would have seemed impossible to everyone in the room. 4355318: At first, the application arrived in a sealed envelope that someone left by the main door. 1701507 3333337 8309980 1244265 6143178 8103690 1585872 5052526 9633517 5233396 3708562 4497158 9824151 2110680 7156672 6841522"
          },
          {
            "ref": "d",
            "text": "The register lists site-86734551-03. 9005625: Once the shelves were empty, people brought the books down to the tram stop together. 7624816: During the second visit, each child received a card with a picture of the garden. 4289043: Older visitors wanted a bench beside the water so they could rest during the walk. 3291892 4506018 2721633 3493738 8774486 7825440 2129780 4288766 7797794 7978279 4538069 7559142 7268297 3969367 6461777 9037081"
          },
          {
            "ref": "e",
            "text": "The register lists site-86734551-04. 4712762: The group met without a formal chair, since nobody had offered to lead the discussion. 5849399: During the second visit, each child received a card with a picture of the garden. 2349902: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 873772 9297101 5472090 3762345 8820287 2296188 5398106 5489692 4741905 1279316 6175040 3970503 8513756 8710446 3334475 8123869"
          },
          {
            "ref": "f",
            "text": "The register lists site-86734551-05. 9465399: The manager cancelled the appointment and put the newspapers back on their original shelf. 375800: Several neighbours hoped to share the equipment, although the old timetable made that hard. 1793030: The night staff disagreed with the decision and asked the director to leave the gate open. 4846428 1433098 9639058 9520747 5456619 4314746 8233952 8801657 1194225 4014324 2910829 2369573 7439992 1786682 6199290 7981098 1401568"
          },
          {
            "ref": "g",
            "text": "The register lists site-86734551-06. 1429034: One director worried that changing the entrance would make the building harder to find. 3408558: After lunch, visitors could examine the notes next to the window near the staircase. 1377430: One director worried that changing the entrance would make the building harder to find. 7042413: After lunch, visitors could examine the notes next to the window near the staircase. 3702354 260453 8826630 5250422"
          },
          {
            "ref": "h",
            "text": "The register lists site-86734551-07. 6497246: After lunch, visitors could examine the notes next to the window near the staircase. 4684936: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 2651275: Older visitors wanted a bench beside the water so they could rest during the walk. 5640245 9727321 1273236 2348565 6834515 558397 3726013 6992056 1831230 2473855 9086122 9498763 7862854 9524526 9340509 2192820 5800617"
          },
          {
            "ref": "i",
            "text": "The register lists site-86734551-08. 9565270: Once the shelves were empty, people brought the books down to the tram stop together. 3865082: Several neighbours hoped to share the equipment, although the old timetable made that hard. 5089495: During the second visit, each child received a card with a picture of the garden. 8210241 7283208 2603583 9387569 3056500 3669378 4157542 8081926 9593875 5602441 6019417 5972573 9461170 4382143 5476985 9432919 8668379"
          },
          {
            "ref": "j",
            "text": "The register lists site-86734551-09. 3129555: During the second visit, each child received a card with a picture of the garden. 1045971: A month earlier, these changes would have seemed impossible to everyone in the room. 9334678: The new assistant was patient with callers and always let them explain what had happened. 2553061 9623283 5684933 8440258 3898070 9223290 3066477 310740 386169 7504031 5529027 7622639 3454551 7083586 1069389 8903623 9202277"
          },
          {
            "ref": "k",
            "text": "The register lists site-86734551-10. 4225933: People agreed to keep detailed records and come back before the end of the month. 7013325: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 846542: The night staff disagreed with the decision and asked the director to leave the gate open. 774152 7360686 1710886 2402751 7405184 7158157 1270554 108293 5084544 6402651 3754199 6991842 3426266 7889426 6575255"
          }
        ]
      }
    ],
    "passage_version": "75c55da24072d878647c7e90a7769dfda53585bdcce7cf6f17ab15386dff3e55",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 79,
        "text": "The register lists site-86734551-00, site-86734551-01, site-86734551-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 80,
        "end": 176,
        "text": "5192386: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 177,
        "end": 270,
        "text": "484953: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 271,
        "end": 367,
        "text": "4136735: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 368,
        "end": 494,
        "text": "9335217 3305511 8326236 2453228 7634203 3648784 9745867 418010 7931912 3745076 8636530 2566321 1544685 1613996 6005311 9287166"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 36,
        "text": "The register lists site-86734551-03."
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
        "text": "6756082: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 216,
        "end": 315,
        "text": "6384678: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 316,
        "end": 442,
        "text": "4831223 3442336 2583428 1185879 6723354 7304080 3408995 9240139 499192 8183078 3419064 9470933 8364012 1587190 4015807 5174488"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 36,
        "text": "The register lists site-86734551-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 37,
        "end": 128,
        "text": "5859842: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 129,
        "end": 222,
        "text": "2696611: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 223,
        "end": 322,
        "text": "4355318: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 323,
        "end": 450,
        "text": "1701507 3333337 8309980 1244265 6143178 8103690 1585872 5052526 9633517 5233396 3708562 4497158 9824151 2110680 7156672 6841522"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 36,
        "text": "The register lists site-86734551-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 37,
        "end": 131,
        "text": "9005625: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 132,
        "end": 222,
        "text": "7624816: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 223,
        "end": 314,
        "text": "4289043: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 315,
        "end": 442,
        "text": "3291892 4506018 2721633 3493738 8774486 7825440 2129780 4288766 7797794 7978279 4538069 7559142 7268297 3969367 6461777 9037081"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 36,
        "text": "The register lists site-86734551-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 37,
        "end": 132,
        "text": "4712762: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 133,
        "end": 223,
        "text": "5849399: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 224,
        "end": 322,
        "text": "2349902: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 323,
        "end": 449,
        "text": "873772 9297101 5472090 3762345 8820287 2296188 5398106 5489692 4741905 1279316 6175040 3970503 8513756 8710446 3334475 8123869"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 36,
        "text": "The register lists site-86734551-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 37,
        "end": 136,
        "text": "9465399: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 137,
        "end": 236,
        "text": "375800: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 237,
        "end": 336,
        "text": "1793030: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 337,
        "end": 472,
        "text": "4846428 1433098 9639058 9520747 5456619 4314746 8233952 8801657 1194225 4014324 2910829 2369573 7439992 1786682 6199290 7981098 1401568"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 36,
        "text": "The register lists site-86734551-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 37,
        "end": 133,
        "text": "1429034: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 134,
        "end": 227,
        "text": "3408558: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 228,
        "end": 324,
        "text": "1377430: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 325,
        "end": 418,
        "text": "7042413: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "start": 419,
        "end": 449,
        "text": "3702354 260453 8826630 5250422"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 36,
        "text": "The register lists site-86734551-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 37,
        "end": 130,
        "text": "6497246: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 131,
        "end": 229,
        "text": "4684936: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 230,
        "end": 321,
        "text": "2651275: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 322,
        "end": 456,
        "text": "5640245 9727321 1273236 2348565 6834515 558397 3726013 6992056 1831230 2473855 9086122 9498763 7862854 9524526 9340509 2192820 5800617"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 36,
        "text": "The register lists site-86734551-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 37,
        "end": 131,
        "text": "9565270: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 132,
        "end": 232,
        "text": "3865082: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 233,
        "end": 323,
        "text": "5089495: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 324,
        "end": 459,
        "text": "8210241 7283208 2603583 9387569 3056500 3669378 4157542 8081926 9593875 5602441 6019417 5972573 9461170 4382143 5476985 9432919 8668379"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "start": 0,
        "end": 36,
        "text": "The register lists site-86734551-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "start": 37,
        "end": 127,
        "text": "3129555: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "start": 128,
        "end": 221,
        "text": "1045971: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "start": 222,
        "end": 320,
        "text": "9334678: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "start": 321,
        "end": 454,
        "text": "2553061 9623283 5684933 8440258 3898070 9223290 3066477 310740 386169 7504031 5529027 7622639 3454551 7083586 1069389 8903623 9202277"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "start": 0,
        "end": 36,
        "text": "The register lists site-86734551-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "start": 37,
        "end": 127,
        "text": "4225933: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "start": 128,
        "end": 226,
        "text": "7013325: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "start": 227,
        "end": 325,
        "text": "846542: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "start": 326,
        "end": 443,
        "text": "774152 7360686 1710886 2402751 7405184 7158157 1270554 108293 5084544 6402651 3754199 6991842 3426266 7889426 6575255"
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
        "correct_answer": "site-86734551-00",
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
        "slot": "q-a-3",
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
        "slot": "q-a-4",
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
        "slot": "q-a-5",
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
        "slot": "q-a-6",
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
        "slot": "q-a-7",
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
        "slot": "q-a-8",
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
        "slot": "q-a-9",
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
        "id": "s-e10111f773335575d045e0233e8698",
        "slot": "q-a-3",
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
    "_http_reserve": 2
  }
}
```

### 2026-12-31 04:13:33 +0330 · questions · decoded-response

[Event 54](events/000054-20261231-041333+0330-questions-decoded-response.json)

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
      "prompt": "What site-86734551 detail appears at number 1?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-86734551-00"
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
            "text": "site-86734551-00",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-2",
      "prompt": "What site-86734551 detail appears at number 3?",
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
            "text": "site-86734551-02",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-3",
      "prompt": "What site-86734551 detail appears at number 4?",
      "justification": "Fixture",
      "family": "REFERENCE_IDENTIFICATION",
      "candidate_id": "s-e10111f773335575d045e0233e8698",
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
      "slot": "q-a-4",
      "prompt": "What site-86734551 detail appears at number 5?",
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
            "text": "site-86734551-04",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "g",
            "text": "The register lists site-86734551-06",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-5",
      "prompt": "What site-86734551 detail appears at number 6?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "site-86734551-05",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-6",
      "prompt": "What site-86734551 detail appears at number 7?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-86734551-06",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-7",
      "prompt": "What site-86734551 detail appears at number 8?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-86734551-07",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-8",
      "prompt": "What site-86734551 detail appears at number 9?",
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
            "text": "site-86734551-08",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-9",
      "prompt": "What site-86734551 detail appears at number 10?",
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
            "text": "site-86734551-09",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "a",
            "text": "The register lists site-86734551-00, site-86734551-01, site-86734551-alternate",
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

### 2026-12-31 04:13:33 +0330 · questions · validated-response

[Event 55](events/000055-20261231-041333+0330-questions-validated-response.json)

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
      "prompt": "What site-86734551 detail appears at number 1?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-86734551-00"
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
            "text": "site-86734551-00",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-2",
      "prompt": "What site-86734551 detail appears at number 3?",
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
            "text": "site-86734551-02",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-3",
      "prompt": "What site-86734551 detail appears at number 4?",
      "justification": "Fixture",
      "family": "REFERENCE_IDENTIFICATION",
      "candidate_id": "s-e10111f773335575d045e0233e8698",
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
      "slot": "q-a-4",
      "prompt": "What site-86734551 detail appears at number 5?",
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
            "text": "site-86734551-04",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "g",
            "text": "The register lists site-86734551-06",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-5",
      "prompt": "What site-86734551 detail appears at number 6?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "site-86734551-05",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-6",
      "prompt": "What site-86734551 detail appears at number 7?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-86734551-06",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-7",
      "prompt": "What site-86734551 detail appears at number 8?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-86734551-07",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-8",
      "prompt": "What site-86734551 detail appears at number 9?",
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
            "text": "site-86734551-08",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-9",
      "prompt": "What site-86734551 detail appears at number 10?",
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
            "text": "site-86734551-09",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "a",
            "text": "The register lists site-86734551-00, site-86734551-01, site-86734551-alternate",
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

### 2026-12-31 04:13:34 +0330 · reference_resolution · reference-spans

[Event 57](events/000057-20261231-041334+0330-reference_resolution-reference-spans.json)

```
{
  "slot": "q-a-3",
  "opportunity_id": "o-04",
  "target_span_id": "s-e10111f773335575d045e0233e8698",
  "options": {
    "a": {
      "span_id": "s-337e93b8935add6868f40435a6e264",
      "paragraph": "b",
      "text": "The register",
      "sentence_id": "b1",
      "context": null,
      "start": 0,
      "end": 12
    },
    "b": {
      "span_id": "s-6b22e7aaae4fe795e11c7ea6e7bccf",
      "paragraph": "b",
      "text": "The cabinet",
      "sentence_id": "b3",
      "context": null,
      "start": 49,
      "end": 60
    },
    "c": {
      "span_id": "s-57a04c947139dae188f332aa24a958",
      "paragraph": "b",
      "text": "the ledger",
      "sentence_id": "b3",
      "context": null,
      "start": 65,
      "end": 75
    },
    "d": {
      "span_id": "s-b48d7a47303368b07040c60d485947",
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

### 2026-12-31 04:13:34 +0330 · questions · candidate-validated

[Event 58](events/000058-20261231-041334+0330-questions-candidate-validated.json)

```
{
  "questions": [
    {
      "difficulty": "A2",
      "id": "unit-2c38f26b45bde7116859216c43d55d2e",
      "passage_id": "passage-80504ed9b54f8f61ad7a3d985f6832da",
      "target_band": "B2",
      "competency": "R02",
      "prompt": "What site-86734551 detail appears at number 1?",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 12
      }
    },
    {
      "difficulty": "A2",
      "id": "unit-8176b8d96d7e8862ec12da81a3338537",
      "passage_id": "passage-80504ed9b54f8f61ad7a3d985f6832da",
      "target_band": "B2",
      "competency": "R03",
      "prompt": "What site-86734551 detail appears at number 3?",
      "family": "VOCABULARY_IN_CONTEXT",
      "response": {
        "options": [
          {
            "id": "option-a97773459a6e348380afb25e00ac5746",
            "text": "Detail 3 choice c"
          },
          {
            "id": "option-cb22ea3cc047c83fc5a13dd92701c71a",
            "text": "Detail 3 choice d"
          },
          {
            "id": "option-da87fb57e9441491a4d89c2260afe082",
            "text": "Detail 3 choice b"
          },
          {
            "id": "option-e9adfc522fd3702d6e94e13ff4b80f59",
            "text": "Detail 3 choice a"
          }
        ]
      }
    },
    {
      "difficulty": "A2",
      "id": "unit-ecdef9cc49df447364fcf8b4facbcea4",
      "passage_id": "passage-80504ed9b54f8f61ad7a3d985f6832da",
      "target_band": "B2",
      "competency": "R06",
      "prompt": "In paragraph B, what does “It” refer to?",
      "family": "REFERENCE_IDENTIFICATION",
      "response": {
        "options": [
          {
            "id": "option-15aa3b12cff518dd03d0153ce4715d8b",
            "text": "the ledger"
          },
          {
            "id": "option-577d509132cab5a4258df4e1d7a15f82",
            "text": "the noticeboard"
          },
          {
            "id": "option-b219e9edf77fbe0407ab1bda60016e91",
            "text": "The register"
          },
          {
            "id": "option-d1e3a72757aa440ba37119aed5b36271",
            "text": "The cabinet"
          }
        ],
        "expression": {
          "id": "expression-ed12c5ccee3228463703346a4934e85c",
          "passage_id": "passage-80504ed9b54f8f61ad7a3d985f6832da",
          "paragraph_id": "para-910aa0386752e04b6b146397b3a137b4",
          "start": 37,
          "end": 39,
          "text": "It"
        }
      }
    },
    {
      "difficulty": "B1",
      "id": "unit-62250c75281f96a4c4a844dabdc01120",
      "passage_id": "passage-80504ed9b54f8f61ad7a3d985f6832da",
      "target_band": "B2",
      "competency": "R01",
      "prompt": "What site-86734551 detail appears at number 5?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-4aee9012b1136eb3e91bb3c73d31837c",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-505c139df36635cf6fc861f23b69cb44",
            "text": "Detail 5 choice d"
          },
          {
            "id": "option-93bd65ab3c2c933586a35eaaf6d97464",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-da60c06cdf15eb3421bc93c04cfa8922",
            "text": "Detail 5 choice a"
          }
        ]
      }
    },
    {
      "difficulty": "B1",
      "task_id": "group-e1c47442fd07b86c99638f0ae0f73660",
      "id": "unit-d03c7e5f9c9601e75bbb3c013f4368aa",
      "passage_id": "passage-80504ed9b54f8f61ad7a3d985f6832da",
      "target_band": "B2",
      "competency": "R04",
      "prompt": "What site-86734551 detail appears at number 6?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-e1c47442fd07b86c99638f0ae0f73660"
      }
    },
    {
      "difficulty": "B2",
      "task_id": "group-e1c47442fd07b86c99638f0ae0f73660",
      "id": "unit-75e0af0cafb0180595665dda0057761f",
      "passage_id": "passage-80504ed9b54f8f61ad7a3d985f6832da",
      "target_band": "B2",
      "competency": "R08",
      "prompt": "What site-86734551 detail appears at number 7?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-e1c47442fd07b86c99638f0ae0f73660"
      }
    },
    {
      "difficulty": "C2",
      "task_id": "group-e1c47442fd07b86c99638f0ae0f73660",
      "id": "unit-7a92ce98413be51204eb4c559c97c821",
      "passage_id": "passage-80504ed9b54f8f61ad7a3d985f6832da",
      "target_band": "B2",
      "competency": "R05",
      "prompt": "What site-86734551 detail appears at number 8?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-e1c47442fd07b86c99638f0ae0f73660"
      }
    },
    {
      "difficulty": "C1",
      "id": "unit-d1a9ea6b1e978bc8d405595dc3e6ab85",
      "passage_id": "passage-80504ed9b54f8f61ad7a3d985f6832da",
      "target_band": "B2",
      "competency": "R07",
      "prompt": "What site-86734551 detail appears at number 9?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-2b5480902d0c278366cb51fb8a0a6635",
            "text": "Detail 9 choice b"
          },
          {
            "id": "option-822bf841759127fa24692593401747c3",
            "text": "Detail 9 choice a"
          },
          {
            "id": "option-eaebf810e1059a0e0ae239aaffeb106b",
            "text": "Detail 9 choice d"
          },
          {
            "id": "option-f2f0c60a370cdb1966a7248365c7ec57",
            "text": "Detail 9 choice c"
          }
        ]
      }
    },
    {
      "difficulty": "C2",
      "id": "unit-f6d08a6b5c3edc4e39578c3c8f52562c",
      "passage_id": "passage-80504ed9b54f8f61ad7a3d985f6832da",
      "target_band": "B2",
      "competency": "R09",
      "prompt": "What site-86734551 detail appears at number 10?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-2d780b1c93360a72200c931a86cfd64f",
            "text": "Detail 10 choice c"
          },
          {
            "id": "option-2db0fe1bd2fce0ec9ce61f16f8b4c7b6",
            "text": "Detail 10 choice a"
          },
          {
            "id": "option-36c8a92fb0e6b98af8e494f8f19154ae",
            "text": "Detail 10 choice b"
          },
          {
            "id": "option-b89e9c6679adfc9c66e35b0c6a7c6f37",
            "text": "Detail 10 choice d"
          }
        ]
      }
    }
  ],
  "author_answers": [
    {
      "unit_id": "unit-2c38f26b45bde7116859216c43d55d2e",
      "answer": [
        "site-86734551-00"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-e2f9498c1fcc50c331f428240046226e",
            "passage_id": "passage-80504ed9b54f8f61ad7a3d985f6832da",
            "paragraph_id": "para-98cc511cbe8259917ee42f0054812659",
            "start": 19,
            "end": 35,
            "text": "site-86734551-00"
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
      "unit_id": "unit-8176b8d96d7e8862ec12da81a3338537",
      "answer": "option-e9adfc522fd3702d6e94e13ff4b80f59",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-35c4204e1c2321ff50d848a10da62430",
            "passage_id": "passage-80504ed9b54f8f61ad7a3d985f6832da",
            "paragraph_id": "para-c2cc8e2402e363a1b6ec7817054c4da6",
            "start": 19,
            "end": 35,
            "text": "site-86734551-02"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-ecdef9cc49df447364fcf8b4facbcea4",
      "answer": "option-b219e9edf77fbe0407ab1bda60016e91",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "expression-ed12c5ccee3228463703346a4934e85c",
            "passage_id": "passage-80504ed9b54f8f61ad7a3d985f6832da",
            "paragraph_id": "para-910aa0386752e04b6b146397b3a137b4",
            "start": 37,
            "end": 39,
            "text": "It"
          },
          {
            "id": "option-b219e9edf77fbe0407ab1bda60016e91",
            "passage_id": "passage-80504ed9b54f8f61ad7a3d985f6832da",
            "paragraph_id": "para-910aa0386752e04b6b146397b3a137b4",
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
      "unit_id": "unit-62250c75281f96a4c4a844dabdc01120",
      "answer": "option-da60c06cdf15eb3421bc93c04cfa8922",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-de15d9cd2cf2d27d54e8939a0e1c59ba",
            "passage_id": "passage-80504ed9b54f8f61ad7a3d985f6832da",
            "paragraph_id": "para-002685e83e4514176da3f8ae5325c3b2",
            "start": 19,
            "end": 35,
            "text": "site-86734551-04"
          },
          {
            "id": "span-005c283179ffe21990cd2e3e0b03f19f",
            "passage_id": "passage-80504ed9b54f8f61ad7a3d985f6832da",
            "paragraph_id": "para-05c286c78bd380dfece0f78574f60207",
            "start": 0,
            "end": 35,
            "text": "The register lists site-86734551-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-d03c7e5f9c9601e75bbb3c013f4368aa",
      "answer": "option-02d8b84a8aa040e45ac8f1c9018db735",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-20dfafb11a9553bebb068a20c49e0191",
            "passage_id": "passage-80504ed9b54f8f61ad7a3d985f6832da",
            "paragraph_id": "para-04628633acd0ede60d28a96983b01356",
            "start": 19,
            "end": 35,
            "text": "site-86734551-05"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-75e0af0cafb0180595665dda0057761f",
      "answer": "option-92014e216517ebf5ae595fb8a4600619",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-792eabe8b2e07822341b3615a1afdb32",
            "passage_id": "passage-80504ed9b54f8f61ad7a3d985f6832da",
            "paragraph_id": "para-05c286c78bd380dfece0f78574f60207",
            "start": 19,
            "end": 35,
            "text": "site-86734551-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-7a92ce98413be51204eb4c559c97c821",
      "answer": "option-70b8068a87bccc4cc0b9dd0429b3f507",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-6e3423c7ae2b904bf87907957b860708",
            "passage_id": "passage-80504ed9b54f8f61ad7a3d985f6832da",
            "paragraph_id": "para-f89b4a2a41f23859f4bb1868b46d6b48",
            "start": 19,
            "end": 35,
            "text": "site-86734551-07"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-d1a9ea6b1e978bc8d405595dc3e6ab85",
      "answer": "option-822bf841759127fa24692593401747c3",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-359374b7d12586a6433fd61b74710e05",
            "passage_id": "passage-80504ed9b54f8f61ad7a3d985f6832da",
            "paragraph_id": "para-6bf10be5632eca3f4830cec9906af1a2",
            "start": 19,
            "end": 35,
            "text": "site-86734551-08"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-f6d08a6b5c3edc4e39578c3c8f52562c",
      "answer": "option-2db0fe1bd2fce0ec9ce61f16f8b4c7b6",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-1a63d3fc97b16870742911996c952afc",
            "passage_id": "passage-80504ed9b54f8f61ad7a3d985f6832da",
            "paragraph_id": "para-487596e92535dae14ab1bc5db13367e9",
            "start": 19,
            "end": 35,
            "text": "site-86734551-09"
          },
          {
            "id": "span-a29b0bb18379a7364df4e379480a9686",
            "passage_id": "passage-80504ed9b54f8f61ad7a3d985f6832da",
            "paragraph_id": "para-98cc511cbe8259917ee42f0054812659",
            "start": 0,
            "end": 78,
            "text": "The register lists site-86734551-00, site-86734551-01, site-86734551-alternate"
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
      "id": "passage-80504ed9b54f8f61ad7a3d985f6832da",
      "ordinal": 1,
      "target_band": "B2",
      "genre": "formal_correspondence",
      "topic": "technology in daily life",
      "reading_purpose": "correspondence",
      "title": "site-86734551",
      "word_count": 748,
      "paragraphs": [
        {
          "id": "para-98cc511cbe8259917ee42f0054812659",
          "text": "The register lists site-86734551-00, site-86734551-01, site-86734551-alternate. 5192386: One director worried that changing the entrance would make the building harder to find. 484953: Once the shelves were empty, people brought the books down to the tram stop together. 4136735: One director worried that changing the entrance would make the building harder to find. 9335217 3305511 8326236 2453228 7634203 3648784 9745867 418010 7931912 3745076 8636530 2566321 1544685 1613996 6005311 9287166"
        },
        {
          "id": "para-910aa0386752e04b6b146397b3a137b4",
          "text": "The register lists site-86734551-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 6756082: The group met without a formal chair, since nobody had offered to lead the discussion. 6384678: The night staff disagreed with the decision and asked the director to leave the gate open. 4831223 3442336 2583428 1185879 6723354 7304080 3408995 9240139 499192 8183078 3419064 9470933 8364012 1587190 4015807 5174488"
        },
        {
          "id": "para-c2cc8e2402e363a1b6ec7817054c4da6",
          "text": "The register lists site-86734551-02. 5859842: Older visitors wanted a bench beside the water so they could rest during the walk. 2696611: A month earlier, these changes would have seemed impossible to everyone in the room. 4355318: At first, the application arrived in a sealed envelope that someone left by the main door. 1701507 3333337 8309980 1244265 6143178 8103690 1585872 5052526 9633517 5233396 3708562 4497158 9824151 2110680 7156672 6841522"
        },
        {
          "id": "para-d9e2bcb1b0c1f28f8961271d3914b925",
          "text": "The register lists site-86734551-03. 9005625: Once the shelves were empty, people brought the books down to the tram stop together. 7624816: During the second visit, each child received a card with a picture of the garden. 4289043: Older visitors wanted a bench beside the water so they could rest during the walk. 3291892 4506018 2721633 3493738 8774486 7825440 2129780 4288766 7797794 7978279 4538069 7559142 7268297 3969367 6461777 9037081"
        },
        {
          "id": "para-002685e83e4514176da3f8ae5325c3b2",
          "text": "The register lists site-86734551-04. 4712762: The group met without a formal chair, since nobody had offered to lead the discussion. 5849399: During the second visit, each child received a card with a picture of the garden. 2349902: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 873772 9297101 5472090 3762345 8820287 2296188 5398106 5489692 4741905 1279316 6175040 3970503 8513756 8710446 3334475 8123869"
        },
        {
          "id": "para-04628633acd0ede60d28a96983b01356",
          "text": "The register lists site-86734551-05. 9465399: The manager cancelled the appointment and put the newspapers back on their original shelf. 375800: Several neighbours hoped to share the equipment, although the old timetable made that hard. 1793030: The night staff disagreed with the decision and asked the director to leave the gate open. 4846428 1433098 9639058 9520747 5456619 4314746 8233952 8801657 1194225 4014324 2910829 2369573 7439992 1786682 6199290 7981098 1401568"
        },
        {
          "id": "para-05c286c78bd380dfece0f78574f60207",
          "text": "The register lists site-86734551-06. 1429034: One director worried that changing the entrance would make the building harder to find. 3408558: After lunch, visitors could examine the notes next to the window near the staircase. 1377430: One director worried that changing the entrance would make the building harder to find. 7042413: After lunch, visitors could examine the notes next to the window near the staircase. 3702354 260453 8826630 5250422"
        },
        {
          "id": "para-f89b4a2a41f23859f4bb1868b46d6b48",
          "text": "The register lists site-86734551-07. 6497246: After lunch, visitors could examine the notes next to the window near the staircase. 4684936: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 2651275: Older visitors wanted a bench beside the water so they could rest during the walk. 5640245 9727321 1273236 2348565 6834515 558397 3726013 6992056 1831230 2473855 9086122 9498763 7862854 9524526 9340509 2192820 5800617"
        },
        {
          "id": "para-6bf10be5632eca3f4830cec9906af1a2",
          "text": "The register lists site-86734551-08. 9565270: Once the shelves were empty, people brought the books down to the tram stop together. 3865082: Several neighbours hoped to share the equipment, although the old timetable made that hard. 5089495: During the second visit, each child received a card with a picture of the garden. 8210241 7283208 2603583 9387569 3056500 3669378 4157542 8081926 9593875 5602441 6019417 5972573 9461170 4382143 5476985 9432919 8668379"
        },
        {
          "id": "para-487596e92535dae14ab1bc5db13367e9",
          "text": "The register lists site-86734551-09. 3129555: During the second visit, each child received a card with a picture of the garden. 1045971: A month earlier, these changes would have seemed impossible to everyone in the room. 9334678: The new assistant was patient with callers and always let them explain what had happened. 2553061 9623283 5684933 8440258 3898070 9223290 3066477 310740 386169 7504031 5529027 7622639 3454551 7083586 1069389 8903623 9202277"
        },
        {
          "id": "para-51a56d9e8862a898d9c9064c96dc2117",
          "text": "The register lists site-86734551-10. 4225933: People agreed to keep detailed records and come back before the end of the month. 7013325: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 846542: The night staff disagreed with the decision and asked the director to leave the gate open. 774152 7360686 1710886 2402751 7405184 7158157 1270554 108293 5084544 6402651 3754199 6991842 3426266 7889426 6575255"
        }
      ]
    }
  ],
  "allocation_slots": {
    "q-a-1": {
      "question_id": "unit-2c38f26b45bde7116859216c43d55d2e",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-2": {
      "question_id": "unit-8176b8d96d7e8862ec12da81a3338537",
      "reading_operation": "Use surrounding language to determine the intended sense of a word or phrase."
    },
    "q-a-3": {
      "question_id": "unit-ecdef9cc49df447364fcf8b4facbcea4",
      "reading_operation": "Resolve a referring expression or interpret a cohesive link."
    },
    "q-a-4": {
      "question_id": "unit-62250c75281f96a4c4a844dabdc01120",
      "reading_operation": "Identify the main message or summarize the text as a whole."
    },
    "q-a-5": {
      "question_id": "unit-d03c7e5f9c9601e75bbb3c013f4368aa",
      "reading_operation": "Derive a warranted implication from textual clues."
    },
    "q-a-6": {
      "question_id": "unit-75e0af0cafb0180595665dda0057761f",
      "reading_operation": "Explain the relationship between a claim, reason, and evidence using the text."
    },
    "q-a-7": {
      "question_id": "unit-7a92ce98413be51204eb4c559c97c821",
      "reading_operation": "Identify the function, order, or relationship of parts of the discourse."
    },
    "q-a-8": {
      "question_id": "unit-d1a9ea6b1e978bc8d405595dc3e6ab85",
      "reading_operation": "Identify the author's position or communicative intent from textual evidence."
    },
    "q-a-9": {
      "question_id": "unit-f6d08a6b5c3edc4e39578c3c8f52562c",
      "reading_operation": "Integrate information from separated parts of the same passage into a single supported interpretation."
    }
  }
}
```

## Independent answers

### 2026-12-31 04:13:34 +0330 · review · independent-answers

[Event 71](events/000071-20261231-041334+0330-review-independent-answers.json)

```
[
  {
    "unit_id": "unit-2c38f26b45bde7116859216c43d55d2e",
    "answer": "site-86734551-00",
    "evidence": {
      "anchors": [
        {
          "id": "span-a9e6db860ff8ef38ea535a794af812f4",
          "passage_id": "passage-80504ed9b54f8f61ad7a3d985f6832da",
          "paragraph_id": "para-98cc511cbe8259917ee42f0054812659",
          "start": 19,
          "end": 35,
          "text": "site-86734551-00"
        }
      ],
      "searched_paragraph_ids": [],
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
      "site-86734551-00"
    ],
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-8176b8d96d7e8862ec12da81a3338537",
    "answer": "option-e9adfc522fd3702d6e94e13ff4b80f59",
    "evidence": {
      "anchors": [
        {
          "id": "span-91d8c7db90ff3c30ea126b64a849b6f5",
          "passage_id": "passage-80504ed9b54f8f61ad7a3d985f6832da",
          "paragraph_id": "para-c2cc8e2402e363a1b6ec7817054c4da6",
          "start": 19,
          "end": 35,
          "text": "site-86734551-02"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-e9adfc522fd3702d6e94e13ff4b80f59",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a.",
        "distractor_check": null
      },
      {
        "option": "option-da87fb57e9441491a4d89c2260afe082",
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
        "option": "option-a97773459a6e348380afb25e00ac5746",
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
        "option": "option-cb22ea3cc047c83fc5a13dd92701c71a",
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
    "author_answer": "option-e9adfc522fd3702d6e94e13ff4b80f59",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-ecdef9cc49df447364fcf8b4facbcea4",
    "answer": "option-b219e9edf77fbe0407ab1bda60016e91",
    "evidence": {
      "anchors": [
        {
          "id": "expression-ed12c5ccee3228463703346a4934e85c",
          "passage_id": "passage-80504ed9b54f8f61ad7a3d985f6832da",
          "paragraph_id": "para-910aa0386752e04b6b146397b3a137b4",
          "start": 37,
          "end": 39,
          "text": "It"
        },
        {
          "id": "option-b219e9edf77fbe0407ab1bda60016e91",
          "passage_id": "passage-80504ed9b54f8f61ad7a3d985f6832da",
          "paragraph_id": "para-910aa0386752e04b6b146397b3a137b4",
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
        "option": "option-b219e9edf77fbe0407ab1bda60016e91",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a.",
        "distractor_check": null
      },
      {
        "option": "option-d1e3a72757aa440ba37119aed5b36271",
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
        "option": "option-15aa3b12cff518dd03d0153ce4715d8b",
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
        "option": "option-577d509132cab5a4258df4e1d7a15f82",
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
    "author_answer": "option-b219e9edf77fbe0407ab1bda60016e91",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-62250c75281f96a4c4a844dabdc01120",
    "answer": "option-da60c06cdf15eb3421bc93c04cfa8922",
    "evidence": {
      "anchors": [
        {
          "id": "span-c8006780a2484ffc24690b4752a402cb",
          "passage_id": "passage-80504ed9b54f8f61ad7a3d985f6832da",
          "paragraph_id": "para-002685e83e4514176da3f8ae5325c3b2",
          "start": 19,
          "end": 35,
          "text": "site-86734551-04"
        },
        {
          "id": "span-b2b66083d2ac1db2a5575485b6be3a70",
          "passage_id": "passage-80504ed9b54f8f61ad7a3d985f6832da",
          "paragraph_id": "para-05c286c78bd380dfece0f78574f60207",
          "start": 0,
          "end": 35,
          "text": "The register lists site-86734551-06"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-da60c06cdf15eb3421bc93c04cfa8922",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a.",
        "distractor_check": null
      },
      {
        "option": "option-4aee9012b1136eb3e91bb3c73d31837c",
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
        "option": "option-93bd65ab3c2c933586a35eaaf6d97464",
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
        "option": "option-505c139df36635cf6fc861f23b69cb44",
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
    "author_answer": "option-da60c06cdf15eb3421bc93c04cfa8922",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-d03c7e5f9c9601e75bbb3c013f4368aa",
    "answer": "option-02d8b84a8aa040e45ac8f1c9018db735",
    "evidence": {
      "anchors": [
        {
          "id": "span-c51e6a408147b0976698d6844e6e9af4",
          "passage_id": "passage-80504ed9b54f8f61ad7a3d985f6832da",
          "paragraph_id": "para-04628633acd0ede60d28a96983b01356",
          "start": 19,
          "end": 35,
          "text": "site-86734551-05"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-e9d0c52bac6fb4fec6299aeec290a34d",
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
        "option": "option-02d8b84a8aa040e45ac8f1c9018db735",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b.",
        "distractor_check": null
      },
      {
        "option": "option-92014e216517ebf5ae595fb8a4600619",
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
        "option": "option-70b8068a87bccc4cc0b9dd0429b3f507",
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
    "author_answer": "option-02d8b84a8aa040e45ac8f1c9018db735",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-75e0af0cafb0180595665dda0057761f",
    "answer": "option-92014e216517ebf5ae595fb8a4600619",
    "evidence": {
      "anchors": [
        {
          "id": "span-fbdcb8e555b1f780e1dc26a51da013c0",
          "passage_id": "passage-80504ed9b54f8f61ad7a3d985f6832da",
          "paragraph_id": "para-05c286c78bd380dfece0f78574f60207",
          "start": 19,
          "end": 35,
          "text": "site-86734551-06"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-e9d0c52bac6fb4fec6299aeec290a34d",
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
        "option": "option-02d8b84a8aa040e45ac8f1c9018db735",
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
        "option": "option-92014e216517ebf5ae595fb8a4600619",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c.",
        "distractor_check": null
      },
      {
        "option": "option-70b8068a87bccc4cc0b9dd0429b3f507",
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
    "author_answer": "option-92014e216517ebf5ae595fb8a4600619",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-7a92ce98413be51204eb4c559c97c821",
    "answer": "option-70b8068a87bccc4cc0b9dd0429b3f507",
    "evidence": {
      "anchors": [
        {
          "id": "span-7ce1f1d6f958c661b031da9e0c97e446",
          "passage_id": "passage-80504ed9b54f8f61ad7a3d985f6832da",
          "paragraph_id": "para-f89b4a2a41f23859f4bb1868b46d6b48",
          "start": 19,
          "end": 35,
          "text": "site-86734551-07"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-e9d0c52bac6fb4fec6299aeec290a34d",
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
        "option": "option-02d8b84a8aa040e45ac8f1c9018db735",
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
        "option": "option-92014e216517ebf5ae595fb8a4600619",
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
        "option": "option-70b8068a87bccc4cc0b9dd0429b3f507",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d.",
        "distractor_check": null
      }
    ],
    "synthesis": null,
    "author_answer": "option-70b8068a87bccc4cc0b9dd0429b3f507",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-d1a9ea6b1e978bc8d405595dc3e6ab85",
    "answer": "option-822bf841759127fa24692593401747c3",
    "evidence": {
      "anchors": [
        {
          "id": "span-e1f2d8a9b2ccf60aa67ca16b8ae346d0",
          "passage_id": "passage-80504ed9b54f8f61ad7a3d985f6832da",
          "paragraph_id": "para-6bf10be5632eca3f4830cec9906af1a2",
          "start": 19,
          "end": 35,
          "text": "site-86734551-08"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-822bf841759127fa24692593401747c3",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a.",
        "distractor_check": null
      },
      {
        "option": "option-2b5480902d0c278366cb51fb8a0a6635",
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
        "option": "option-f2f0c60a370cdb1966a7248365c7ec57",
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
        "option": "option-eaebf810e1059a0e0ae239aaffeb106b",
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
    "author_answer": "option-822bf841759127fa24692593401747c3",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-f6d08a6b5c3edc4e39578c3c8f52562c",
    "answer": "option-2db0fe1bd2fce0ec9ce61f16f8b4c7b6",
    "evidence": {
      "anchors": [
        {
          "id": "span-6cfcff87fa944fa313f8dfaa05653453",
          "passage_id": "passage-80504ed9b54f8f61ad7a3d985f6832da",
          "paragraph_id": "para-487596e92535dae14ab1bc5db13367e9",
          "start": 19,
          "end": 35,
          "text": "site-86734551-09"
        },
        {
          "id": "span-6c707c80d0740dfdf9b2c7dab00f36f3",
          "passage_id": "passage-80504ed9b54f8f61ad7a3d985f6832da",
          "paragraph_id": "para-98cc511cbe8259917ee42f0054812659",
          "start": 0,
          "end": 78,
          "text": "The register lists site-86734551-00, site-86734551-01, site-86734551-alternate"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-2db0fe1bd2fce0ec9ce61f16f8b4c7b6",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a.",
        "distractor_check": null
      },
      {
        "option": "option-36c8a92fb0e6b98af8e494f8f19154ae",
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
        "option": "option-2d780b1c93360a72200c931a86cfd64f",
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
        "option": "option-b89e9c6679adfc9c66e35b0c6a7c6f37",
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
          "paragraph": "para-487596e92535dae14ab1bc5db13367e9",
          "contribution": "Synthetic contribution from j."
        },
        {
          "paragraph": "para-98cc511cbe8259917ee42f0054812659",
          "contribution": "Synthetic contribution from a."
        }
      ],
      "explanation": "Synthetic fixture combines the specified contributions."
    },
    "author_answer": "option-2db0fe1bd2fce0ec9ce61f16f8b4c7b6",
    "key_agreement": true,
    "evidence_validation": "passed"
  }
]
```

## Reviews

### 2026-12-31 04:13:34 +0330 · review · operation-started

[Event 66](events/000066-20261231-041334+0330-review-operation-started.json)

```
{
  "module_id": "7b0674cd-0ad0-4b4e-bf9e-d29123ebf50a",
  "operation": "review",
  "request": {
    "public": {
      "passages": [
        {
          "id": "passage-80504ed9b54f8f61ad7a3d985f6832da",
          "slot": "passage-a",
          "band": "B2",
          "genre": "formal_correspondence",
          "topic": "technology in daily life",
          "purpose": "correspondence",
          "title": "site-86734551",
          "paragraphs": [
            {
              "id": "para-98cc511cbe8259917ee42f0054812659",
              "ref": "a",
              "text": "The register lists site-86734551-00, site-86734551-01, site-86734551-alternate. 5192386: One director worried that changing the entrance would make the building harder to find. 484953: Once the shelves were empty, people brought the books down to the tram stop together. 4136735: One director worried that changing the entrance would make the building harder to find. 9335217 3305511 8326236 2453228 7634203 3648784 9745867 418010 7931912 3745076 8636530 2566321 1544685 1613996 6005311 9287166"
            },
            {
              "id": "para-910aa0386752e04b6b146397b3a137b4",
              "ref": "b",
              "text": "The register lists site-86734551-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 6756082: The group met without a formal chair, since nobody had offered to lead the discussion. 6384678: The night staff disagreed with the decision and asked the director to leave the gate open. 4831223 3442336 2583428 1185879 6723354 7304080 3408995 9240139 499192 8183078 3419064 9470933 8364012 1587190 4015807 5174488"
            },
            {
              "id": "para-c2cc8e2402e363a1b6ec7817054c4da6",
              "ref": "c",
              "text": "The register lists site-86734551-02. 5859842: Older visitors wanted a bench beside the water so they could rest during the walk. 2696611: A month earlier, these changes would have seemed impossible to everyone in the room. 4355318: At first, the application arrived in a sealed envelope that someone left by the main door. 1701507 3333337 8309980 1244265 6143178 8103690 1585872 5052526 9633517 5233396 3708562 4497158 9824151 2110680 7156672 6841522"
            },
            {
              "id": "para-d9e2bcb1b0c1f28f8961271d3914b925",
              "ref": "d",
              "text": "The register lists site-86734551-03. 9005625: Once the shelves were empty, people brought the books down to the tram stop together. 7624816: During the second visit, each child received a card with a picture of the garden. 4289043: Older visitors wanted a bench beside the water so they could rest during the walk. 3291892 4506018 2721633 3493738 8774486 7825440 2129780 4288766 7797794 7978279 4538069 7559142 7268297 3969367 6461777 9037081"
            },
            {
              "id": "para-002685e83e4514176da3f8ae5325c3b2",
              "ref": "e",
              "text": "The register lists site-86734551-04. 4712762: The group met without a formal chair, since nobody had offered to lead the discussion. 5849399: During the second visit, each child received a card with a picture of the garden. 2349902: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 873772 9297101 5472090 3762345 8820287 2296188 5398106 5489692 4741905 1279316 6175040 3970503 8513756 8710446 3334475 8123869"
            },
            {
              "id": "para-04628633acd0ede60d28a96983b01356",
              "ref": "f",
              "text": "The register lists site-86734551-05. 9465399: The manager cancelled the appointment and put the newspapers back on their original shelf. 375800: Several neighbours hoped to share the equipment, although the old timetable made that hard. 1793030: The night staff disagreed with the decision and asked the director to leave the gate open. 4846428 1433098 9639058 9520747 5456619 4314746 8233952 8801657 1194225 4014324 2910829 2369573 7439992 1786682 6199290 7981098 1401568"
            },
            {
              "id": "para-05c286c78bd380dfece0f78574f60207",
              "ref": "g",
              "text": "The register lists site-86734551-06. 1429034: One director worried that changing the entrance would make the building harder to find. 3408558: After lunch, visitors could examine the notes next to the window near the staircase. 1377430: One director worried that changing the entrance would make the building harder to find. 7042413: After lunch, visitors could examine the notes next to the window near the staircase. 3702354 260453 8826630 5250422"
            },
            {
              "id": "para-f89b4a2a41f23859f4bb1868b46d6b48",
              "ref": "h",
              "text": "The register lists site-86734551-07. 6497246: After lunch, visitors could examine the notes next to the window near the staircase. 4684936: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 2651275: Older visitors wanted a bench beside the water so they could rest during the walk. 5640245 9727321 1273236 2348565 6834515 558397 3726013 6992056 1831230 2473855 9086122 9498763 7862854 9524526 9340509 2192820 5800617"
            },
            {
              "id": "para-6bf10be5632eca3f4830cec9906af1a2",
              "ref": "i",
              "text": "The register lists site-86734551-08. 9565270: Once the shelves were empty, people brought the books down to the tram stop together. 3865082: Several neighbours hoped to share the equipment, although the old timetable made that hard. 5089495: During the second visit, each child received a card with a picture of the garden. 8210241 7283208 2603583 9387569 3056500 3669378 4157542 8081926 9593875 5602441 6019417 5972573 9461170 4382143 5476985 9432919 8668379"
            },
            {
              "id": "para-487596e92535dae14ab1bc5db13367e9",
              "ref": "j",
              "text": "The register lists site-86734551-09. 3129555: During the second visit, each child received a card with a picture of the garden. 1045971: A month earlier, these changes would have seemed impossible to everyone in the room. 9334678: The new assistant was patient with callers and always let them explain what had happened. 2553061 9623283 5684933 8440258 3898070 9223290 3066477 310740 386169 7504031 5529027 7622639 3454551 7083586 1069389 8903623 9202277"
            },
            {
              "id": "para-51a56d9e8862a898d9c9064c96dc2117",
              "ref": "k",
              "text": "The register lists site-86734551-10. 4225933: People agreed to keep detailed records and come back before the end of the month. 7013325: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 846542: The night staff disagreed with the decision and asked the director to leave the gate open. 774152 7360686 1710886 2402751 7405184 7158157 1270554 108293 5084544 6402651 3754199 6991842 3426266 7889426 6575255"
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
                  "ref": "c",
                  "text": "Endings option c"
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
              "text": "[a1] The register lists site-86734551-00, site-86734551-01, site-86734551-alternate. [a2] 5192386: One director worried that changing the entrance would make the building harder to find. [a3] 484953: Once the shelves were empty, people brought the books down to the tram stop together. [a4] 4136735: One director worried that changing the entrance would make the building harder to find. [a5] 9335217 3305511 8326236 2453228 7634203 3648784 9745867 418010 7931912 3745076 8636530 2566321 1544685 1613996 6005311 9287166"
            },
            {
              "ref": "b",
              "text": "[b1] The register lists site-86734551-03. [b2] It is open. [b3] The cabinet and the ledger are locked, and the noticeboard is covered. [b4] 6756082: The group met without a formal chair, since nobody had offered to lead the discussion. [b5] 6384678: The night staff disagreed with the decision and asked the director to leave the gate open. [b6] 4831223 3442336 2583428 1185879 6723354 7304080 3408995 9240139 499192 8183078 3419064 9470933 8364012 1587190 4015807 5174488"
            },
            {
              "ref": "c",
              "text": "[c1] The register lists site-86734551-02. [c2] 5859842: Older visitors wanted a bench beside the water so they could rest during the walk. [c3] 2696611: A month earlier, these changes would have seemed impossible to everyone in the room. [c4] 4355318: At first, the application arrived in a sealed envelope that someone left by the main door. [c5] 1701507 3333337 8309980 1244265 6143178 8103690 1585872 5052526 9633517 5233396 3708562 4497158 9824151 2110680 7156672 6841522"
            },
            {
              "ref": "d",
              "text": "[d1] The register lists site-86734551-03. [d2] 9005625: Once the shelves were empty, people brought the books down to the tram stop together. [d3] 7624816: During the second visit, each child received a card with a picture of the garden. [d4] 4289043: Older visitors wanted a bench beside the water so they could rest during the walk. [d5] 3291892 4506018 2721633 3493738 8774486 7825440 2129780 4288766 7797794 7978279 4538069 7559142 7268297 3969367 6461777 9037081"
            },
            {
              "ref": "e",
              "text": "[e1] The register lists site-86734551-04. [e2] 4712762: The group met without a formal chair, since nobody had offered to lead the discussion. [e3] 5849399: During the second visit, each child received a card with a picture of the garden. [e4] 2349902: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. [e5] 873772 9297101 5472090 3762345 8820287 2296188 5398106 5489692 4741905 1279316 6175040 3970503 8513756 8710446 3334475 8123869"
            },
            {
              "ref": "f",
              "text": "[f1] The register lists site-86734551-05. [f2] 9465399: The manager cancelled the appointment and put the newspapers back on their original shelf. [f3] 375800: Several neighbours hoped to share the equipment, although the old timetable made that hard. [f4] 1793030: The night staff disagreed with the decision and asked the director to leave the gate open. [f5] 4846428 1433098 9639058 9520747 5456619 4314746 8233952 8801657 1194225 4014324 2910829 2369573 7439992 1786682 6199290 7981098 1401568"
            },
            {
              "ref": "g",
              "text": "[g1] The register lists site-86734551-06. [g2] 1429034: One director worried that changing the entrance would make the building harder to find. [g3] 3408558: After lunch, visitors could examine the notes next to the window near the staircase. [g4] 1377430: One director worried that changing the entrance would make the building harder to find. [g5] 7042413: After lunch, visitors could examine the notes next to the window near the staircase. [g6] 3702354 260453 8826630 5250422"
            },
            {
              "ref": "h",
              "text": "[h1] The register lists site-86734551-07. [h2] 6497246: After lunch, visitors could examine the notes next to the window near the staircase. [h3] 4684936: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. [h4] 2651275: Older visitors wanted a bench beside the water so they could rest during the walk. [h5] 5640245 9727321 1273236 2348565 6834515 558397 3726013 6992056 1831230 2473855 9086122 9498763 7862854 9524526 9340509 2192820 5800617"
            },
            {
              "ref": "i",
              "text": "[i1] The register lists site-86734551-08. [i2] 9565270: Once the shelves were empty, people brought the books down to the tram stop together. [i3] 3865082: Several neighbours hoped to share the equipment, although the old timetable made that hard. [i4] 5089495: During the second visit, each child received a card with a picture of the garden. [i5] 8210241 7283208 2603583 9387569 3056500 3669378 4157542 8081926 9593875 5602441 6019417 5972573 9461170 4382143 5476985 9432919 8668379"
            },
            {
              "ref": "j",
              "text": "[j1] The register lists site-86734551-09. [j2] 3129555: During the second visit, each child received a card with a picture of the garden. [j3] 1045971: A month earlier, these changes would have seemed impossible to everyone in the room. [j4] 9334678: The new assistant was patient with callers and always let them explain what had happened. [j5] 2553061 9623283 5684933 8440258 3898070 9223290 3066477 310740 386169 7504031 5529027 7622639 3454551 7083586 1069389 8903623 9202277"
            },
            {
              "ref": "k",
              "text": "[k1] The register lists site-86734551-10. [k2] 4225933: People agreed to keep detailed records and come back before the end of the month. [k3] 7013325: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. [k4] 846542: The night staff disagreed with the decision and asked the director to leave the gate open. [k5] 774152 7360686 1710886 2402751 7405184 7158157 1270554 108293 5084544 6402651 3754199 6991842 3426266 7889426 6575255"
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
            "k5"
          ],
          "passage_version": "75c55da24072d878647c7e90a7769dfda53585bdcce7cf6f17ab15386dff3e55"
        }
      ],
      "questions": [
        {
          "id": "unit-2c38f26b45bde7116859216c43d55d2e",
          "slot": "q-a-1",
          "family": "SHORT_ANSWER",
          "prompt": "What site-86734551 detail appears at number 1?",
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
          "id": "unit-8176b8d96d7e8862ec12da81a3338537",
          "slot": "q-a-2",
          "family": "VOCABULARY_IN_CONTEXT",
          "prompt": "What site-86734551 detail appears at number 3?",
          "competency": "R03",
          "passage": "passage-a",
          "difficulty": "A2",
          "options": [
            {
              "ref": "c",
              "text": "Detail 3 choice c"
            },
            {
              "ref": "d",
              "text": "Detail 3 choice d"
            },
            {
              "ref": "b",
              "text": "Detail 3 choice b"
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
          "id": "unit-ecdef9cc49df447364fcf8b4facbcea4",
          "slot": "q-a-3",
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
              "ref": "d",
              "text": "the noticeboard"
            },
            {
              "ref": "a",
              "text": "The register"
            },
            {
              "ref": "b",
              "text": "The cabinet"
            }
          ],
          "expression": {
            "paragraph": "b",
            "text": "It",
            "highlighted_paragraph": "The register lists site-86734551-03. <u>It</u> is open. The cabinet and the ledger are locked, and the noticeboard is covered. 6756082: The group met without a formal chair, since nobody had offered to lead the discussion. 6384678: The night staff disagreed with the decision and asked the director to leave the gate open. 4831223 3442336 2583428 1185879 6723354 7304080 3408995 9240139 499192 8183078 3419064 9470933 8364012 1587190 4015807 5174488"
          },
          "reading_scope": {
            "mode": "target_and_antecedent",
            "paragraph_refs": []
          }
        },
        {
          "id": "unit-62250c75281f96a4c4a844dabdc01120",
          "slot": "q-a-4",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-86734551 detail appears at number 5?",
          "competency": "R01",
          "passage": "passage-a",
          "difficulty": "B1",
          "options": [
            {
              "ref": "b",
              "text": "Detail 5 choice b"
            },
            {
              "ref": "d",
              "text": "Detail 5 choice d"
            },
            {
              "ref": "c",
              "text": "Detail 5 choice c"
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
          "id": "unit-d03c7e5f9c9601e75bbb3c013f4368aa",
          "slot": "q-a-5",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-86734551 detail appears at number 6?",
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
          "id": "unit-75e0af0cafb0180595665dda0057761f",
          "slot": "q-a-6",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-86734551 detail appears at number 7?",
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
          "id": "unit-7a92ce98413be51204eb4c559c97c821",
          "slot": "q-a-7",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-86734551 detail appears at number 8?",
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
          "id": "unit-d1a9ea6b1e978bc8d405595dc3e6ab85",
          "slot": "q-a-8",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-86734551 detail appears at number 9?",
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
              "ref": "d",
              "text": "Detail 9 choice d"
            },
            {
              "ref": "c",
              "text": "Detail 9 choice c"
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
          "id": "unit-f6d08a6b5c3edc4e39578c3c8f52562c",
          "slot": "q-a-9",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-86734551 detail appears at number 10?",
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

### 2026-12-31 04:13:34 +0330 · review · decoded-response

[Event 67](events/000067-20261231-041334+0330-review-decoded-response.json)

```
{
  "units": [
    {
      "family": "SHORT_ANSWER",
      "question": "q-a-1",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "site-86734551-00",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-86734551-00",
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
      "question": "q-a-2",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "c",
            "text": "site-86734551-02",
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
      "question": "q-a-3",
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
      "question": "q-a-4",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "e",
            "text": "site-86734551-04",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "g",
            "text": "The register lists site-86734551-06",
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
      "question": "q-a-5",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "site-86734551-05",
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
      "question": "q-a-6",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-86734551-06",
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
      "question": "q-a-7",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-86734551-07",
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
      "question": "q-a-8",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "i",
            "text": "site-86734551-08",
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
      "question": "q-a-9",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "j",
            "text": "site-86734551-09",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "a",
            "text": "The register lists site-86734551-00, site-86734551-01, site-86734551-alternate",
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

### 2026-12-31 04:13:34 +0330 · review · normalized-response

[Event 68](events/000068-20261231-041334+0330-review-normalized-response.json)

```
{
  "units": [
    {
      "family": "SHORT_ANSWER",
      "question": "q-a-1",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "site-86734551-00",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-86734551-00",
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
      "question": "q-a-2",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "c",
            "text": "site-86734551-02",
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
      "question": "q-a-3",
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
      "question": "q-a-4",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "e",
            "text": "site-86734551-04",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "g",
            "text": "The register lists site-86734551-06",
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
      "question": "q-a-5",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "site-86734551-05",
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
      "question": "q-a-6",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-86734551-06",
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
      "question": "q-a-7",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-86734551-07",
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
      "question": "q-a-8",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "i",
            "text": "site-86734551-08",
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
      "question": "q-a-9",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "j",
            "text": "site-86734551-09",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "a",
            "text": "The register lists site-86734551-00, site-86734551-01, site-86734551-alternate",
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

### 2026-12-31 04:13:34 +0330 · review · validated-response

[Event 69](events/000069-20261231-041334+0330-review-validated-response.json)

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
      "answer": "site-86734551-00",
      "equivalent_answers": [],
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-86734551-00",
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
      "question": "q-a-2",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "c",
            "text": "site-86734551-02",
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
      "question": "q-a-3",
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
      "question": "q-a-4",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "e",
            "text": "site-86734551-04",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "g",
            "text": "The register lists site-86734551-06",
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
      "question": "q-a-5",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "site-86734551-05",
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
      "question": "q-a-6",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-86734551-06",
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
      "question": "q-a-7",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-86734551-07",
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
      "question": "q-a-8",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "i",
            "text": "site-86734551-08",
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
      "question": "q-a-9",
      "answer": "a",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "j",
            "text": "site-86734551-09",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "a",
            "text": "The register lists site-86734551-00, site-86734551-01, site-86734551-alternate",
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

### 2026-12-31 04:13:34 +0330 · review · canonical-review

[Event 72](events/000072-20261231-041334+0330-review-canonical-review.json)

```
{
  "contract_id": "reading-module-review",
  "contract_version": "2.6.0",
  "units": [
    {
      "unit_id": "unit-2c38f26b45bde7116859216c43d55d2e",
      "answer": "site-86734551-00",
      "evidence": {
        "anchors": [
          {
            "id": "span-a9e6db860ff8ef38ea535a794af812f4",
            "passage_id": "passage-80504ed9b54f8f61ad7a3d985f6832da",
            "paragraph_id": "para-98cc511cbe8259917ee42f0054812659",
            "start": 19,
            "end": 35,
            "text": "site-86734551-00"
          }
        ],
        "searched_paragraph_ids": [],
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
      "unit_id": "unit-8176b8d96d7e8862ec12da81a3338537",
      "answer": "option-e9adfc522fd3702d6e94e13ff4b80f59",
      "evidence": {
        "anchors": [
          {
            "id": "span-91d8c7db90ff3c30ea126b64a849b6f5",
            "passage_id": "passage-80504ed9b54f8f61ad7a3d985f6832da",
            "paragraph_id": "para-c2cc8e2402e363a1b6ec7817054c4da6",
            "start": 19,
            "end": 35,
            "text": "site-86734551-02"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-e9adfc522fd3702d6e94e13ff4b80f59",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a.",
          "distractor_check": null
        },
        {
          "option": "option-da87fb57e9441491a4d89c2260afe082",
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
          "option": "option-a97773459a6e348380afb25e00ac5746",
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
          "option": "option-cb22ea3cc047c83fc5a13dd92701c71a",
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
      "unit_id": "unit-ecdef9cc49df447364fcf8b4facbcea4",
      "answer": "option-b219e9edf77fbe0407ab1bda60016e91",
      "evidence": {
        "anchors": [
          {
            "id": "expression-ed12c5ccee3228463703346a4934e85c",
            "passage_id": "passage-80504ed9b54f8f61ad7a3d985f6832da",
            "paragraph_id": "para-910aa0386752e04b6b146397b3a137b4",
            "start": 37,
            "end": 39,
            "text": "It"
          },
          {
            "id": "option-b219e9edf77fbe0407ab1bda60016e91",
            "passage_id": "passage-80504ed9b54f8f61ad7a3d985f6832da",
            "paragraph_id": "para-910aa0386752e04b6b146397b3a137b4",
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
          "option": "option-b219e9edf77fbe0407ab1bda60016e91",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a.",
          "distractor_check": null
        },
        {
          "option": "option-d1e3a72757aa440ba37119aed5b36271",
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
          "option": "option-15aa3b12cff518dd03d0153ce4715d8b",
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
          "option": "option-577d509132cab5a4258df4e1d7a15f82",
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
      "unit_id": "unit-62250c75281f96a4c4a844dabdc01120",
      "answer": "option-da60c06cdf15eb3421bc93c04cfa8922",
      "evidence": {
        "anchors": [
          {
            "id": "span-c8006780a2484ffc24690b4752a402cb",
            "passage_id": "passage-80504ed9b54f8f61ad7a3d985f6832da",
            "paragraph_id": "para-002685e83e4514176da3f8ae5325c3b2",
            "start": 19,
            "end": 35,
            "text": "site-86734551-04"
          },
          {
            "id": "span-b2b66083d2ac1db2a5575485b6be3a70",
            "passage_id": "passage-80504ed9b54f8f61ad7a3d985f6832da",
            "paragraph_id": "para-05c286c78bd380dfece0f78574f60207",
            "start": 0,
            "end": 35,
            "text": "The register lists site-86734551-06"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-da60c06cdf15eb3421bc93c04cfa8922",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a.",
          "distractor_check": null
        },
        {
          "option": "option-4aee9012b1136eb3e91bb3c73d31837c",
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
          "option": "option-93bd65ab3c2c933586a35eaaf6d97464",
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
          "option": "option-505c139df36635cf6fc861f23b69cb44",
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
      "unit_id": "unit-d03c7e5f9c9601e75bbb3c013f4368aa",
      "answer": "option-02d8b84a8aa040e45ac8f1c9018db735",
      "evidence": {
        "anchors": [
          {
            "id": "span-c51e6a408147b0976698d6844e6e9af4",
            "passage_id": "passage-80504ed9b54f8f61ad7a3d985f6832da",
            "paragraph_id": "para-04628633acd0ede60d28a96983b01356",
            "start": 19,
            "end": 35,
            "text": "site-86734551-05"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-e9d0c52bac6fb4fec6299aeec290a34d",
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
          "option": "option-02d8b84a8aa040e45ac8f1c9018db735",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b.",
          "distractor_check": null
        },
        {
          "option": "option-92014e216517ebf5ae595fb8a4600619",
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
          "option": "option-70b8068a87bccc4cc0b9dd0429b3f507",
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
      "unit_id": "unit-75e0af0cafb0180595665dda0057761f",
      "answer": "option-92014e216517ebf5ae595fb8a4600619",
      "evidence": {
        "anchors": [
          {
            "id": "span-fbdcb8e555b1f780e1dc26a51da013c0",
            "passage_id": "passage-80504ed9b54f8f61ad7a3d985f6832da",
            "paragraph_id": "para-05c286c78bd380dfece0f78574f60207",
            "start": 19,
            "end": 35,
            "text": "site-86734551-06"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-e9d0c52bac6fb4fec6299aeec290a34d",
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
          "option": "option-02d8b84a8aa040e45ac8f1c9018db735",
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
          "option": "option-92014e216517ebf5ae595fb8a4600619",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c.",
          "distractor_check": null
        },
        {
          "option": "option-70b8068a87bccc4cc0b9dd0429b3f507",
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
      "unit_id": "unit-7a92ce98413be51204eb4c559c97c821",
      "answer": "option-70b8068a87bccc4cc0b9dd0429b3f507",
      "evidence": {
        "anchors": [
          {
            "id": "span-7ce1f1d6f958c661b031da9e0c97e446",
            "passage_id": "passage-80504ed9b54f8f61ad7a3d985f6832da",
            "paragraph_id": "para-f89b4a2a41f23859f4bb1868b46d6b48",
            "start": 19,
            "end": 35,
            "text": "site-86734551-07"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-e9d0c52bac6fb4fec6299aeec290a34d",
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
          "option": "option-02d8b84a8aa040e45ac8f1c9018db735",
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
          "option": "option-92014e216517ebf5ae595fb8a4600619",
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
          "option": "option-70b8068a87bccc4cc0b9dd0429b3f507",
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
      "unit_id": "unit-d1a9ea6b1e978bc8d405595dc3e6ab85",
      "answer": "option-822bf841759127fa24692593401747c3",
      "evidence": {
        "anchors": [
          {
            "id": "span-e1f2d8a9b2ccf60aa67ca16b8ae346d0",
            "passage_id": "passage-80504ed9b54f8f61ad7a3d985f6832da",
            "paragraph_id": "para-6bf10be5632eca3f4830cec9906af1a2",
            "start": 19,
            "end": 35,
            "text": "site-86734551-08"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-822bf841759127fa24692593401747c3",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a.",
          "distractor_check": null
        },
        {
          "option": "option-2b5480902d0c278366cb51fb8a0a6635",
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
          "option": "option-f2f0c60a370cdb1966a7248365c7ec57",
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
          "option": "option-eaebf810e1059a0e0ae239aaffeb106b",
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
      "unit_id": "unit-f6d08a6b5c3edc4e39578c3c8f52562c",
      "answer": "option-2db0fe1bd2fce0ec9ce61f16f8b4c7b6",
      "evidence": {
        "anchors": [
          {
            "id": "span-6cfcff87fa944fa313f8dfaa05653453",
            "passage_id": "passage-80504ed9b54f8f61ad7a3d985f6832da",
            "paragraph_id": "para-487596e92535dae14ab1bc5db13367e9",
            "start": 19,
            "end": 35,
            "text": "site-86734551-09"
          },
          {
            "id": "span-6c707c80d0740dfdf9b2c7dab00f36f3",
            "passage_id": "passage-80504ed9b54f8f61ad7a3d985f6832da",
            "paragraph_id": "para-98cc511cbe8259917ee42f0054812659",
            "start": 0,
            "end": 78,
            "text": "The register lists site-86734551-00, site-86734551-01, site-86734551-alternate"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-2db0fe1bd2fce0ec9ce61f16f8b4c7b6",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a.",
          "distractor_check": null
        },
        {
          "option": "option-36c8a92fb0e6b98af8e494f8f19154ae",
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
          "option": "option-2d780b1c93360a72200c931a86cfd64f",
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
          "option": "option-b89e9c6679adfc9c66e35b0c6a7c6f37",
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
            "paragraph": "para-487596e92535dae14ab1bc5db13367e9",
            "contribution": "Synthetic contribution from j."
          },
          {
            "paragraph": "para-98cc511cbe8259917ee42f0054812659",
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
      "unit_id": "unit-2c38f26b45bde7116859216c43d55d2e",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-8176b8d96d7e8862ec12da81a3338537",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-ecdef9cc49df447364fcf8b4facbcea4",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-62250c75281f96a4c4a844dabdc01120",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-d03c7e5f9c9601e75bbb3c013f4368aa",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-75e0af0cafb0180595665dda0057761f",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-7a92ce98413be51204eb4c559c97c821",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-d1a9ea6b1e978bc8d405595dc3e6ab85",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-f6d08a6b5c3edc4e39578c3c8f52562c",
      "source": "reviewer_selected"
    }
  ]
}
```

### 2026-12-31 04:13:34 +0330 · review · question-dependencies

[Event 73](events/000073-20261231-041334+0330-review-question-dependencies.json)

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
    "q-a-9"
  ],
  "relationships": [
    {
      "relationship": "shared_evidence",
      "slots": [
        "q-a-1",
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

## Final result

```
{
  "status": "approved",
  "blueprint_version": "2.6.0",
  "blueprint_hash": "7355364d3fe282d93ba874f03faed3a4609faf53d79d7d90201bf5fbf2890aa7",
  "completed": "2026-12-31 04:13:34 +0330",
  "last_completed_stage": "approval",
  "final_rejection_reason": "Not available",
  "retry_number": 0,
  "recovery_count": 0,
  "inference_operations_started": 8,
  "generation_started_at": "2026-12-31T00:43:31.716740Z",
  "generation_completed_at": "2026-12-31T00:43:34.857966Z",
  "generation_duration_ms": 3131,
  "generation_duration_seconds": 3.131,
  "reason": null,
  "chain_operations": 8,
  "elapsed_ms": 3297,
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
    "opportunity_retries": 2,
    "suitability_schema_corrections": 0,
    "opportunity_schema_corrections": 0,
    "opportunity_review_schema_corrections": 0,
    "opportunity_semantic_revisions": 2,
    "transport_retries": 0,
    "provider_response_retries": 0,
    "wire_compatibility_retries": 0,
    "question_generation_repairs": 0,
    "question_refinements": 0,
    "independent_review_repairs": 0
  },
  "stages": {
    "passage_draft": "passed",
    "passage_length_check": "passed",
    "passage_suitability_draft": "passed",
    "question_feasibility_draft": "passed",
    "opportunity_review_draft": "passed",
    "question_preflight": "passed",
    "questions_draft": "passed",
    "generate_draft": "passed",
    "reference_resolution": "passed",
    "assembly": "passed",
    "canonical_schema": "passed",
    "educational_validation": "passed",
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
