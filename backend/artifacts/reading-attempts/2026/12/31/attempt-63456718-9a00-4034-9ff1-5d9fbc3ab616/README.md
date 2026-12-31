# Reading attempt

## Attempt overview

Created 2026-12-31 04:16:19 +0330 (Asia/Tehran). Noted status: approved.

```
{
  "logging_schema_version": 1,
  "attempt_id": "63456718-9a00-4034-9ff1-5d9fbc3ab616",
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
  "session_id": "b9897e24-1aa9-4134-adc9-db97a3541604",
  "provider_and_model": {
    "provider": "injected"
  }
}
```

[Timeline](timeline.md) · [Attempt metadata](attempt.json)

## Generation configuration

### 2026-12-31 04:16:19 +0330 · configuration · assessment-contract

[Event 2](events/000002-20261231-041619+0330-configuration-assessment-contract.json)

```
{
  "module_id": "fb5b5590-3b65-4da4-a1a4-4f68d98744e2",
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
    "deadline_at": "2026-12-31T01:01:19.815429+00:00"
  }
}
```

## Passage generation

### 2026-12-31 04:16:19 +0330 · passage · operation-started

[Event 5](events/000005-20261231-041619+0330-passage-operation-started.json)

```
{
  "module_id": "fb5b5590-3b65-4da4-a1a4-4f68d98744e2",
  "operation": "generate",
  "request": {
    "_candidate_id": "fb5b5590-3b65-4da4-a1a4-4f68d98744e2",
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

### 2026-12-31 04:16:20 +0330 · passage · decoded-response

[Event 6](events/000006-20261231-041620+0330-passage-decoded-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "site-51383361",
      "paragraphs": [
        {
          "ref": "a",
          "text": "The register lists site-51383361-00, site-51383361-01, site-51383361-alternate. 784351: People agreed to keep detailed records and come back before the end of the month. 48589: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 1425180: Several neighbours hoped to share the equipment, although the old timetable made that hard. 1015625 9379819 404557 8804673 9619077 177209 3886268 9872314 9913004 223986 2237763 6594086 707396 353454 7442749"
        },
        {
          "ref": "b",
          "text": "The register lists site-51383361-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 9781643: The new assistant was patient with callers and always let them explain what had happened. 6067062: After lunch, visitors could examine the notes next to the window near the staircase. 8283220: At first, the application arrived in a sealed envelope that someone left by the main door. 2379122"
        },
        {
          "ref": "c",
          "text": "The register lists site-51383361-02. 1179232: One director worried that changing the entrance would make the building harder to find. 8434263: People agreed to keep detailed records and come back before the end of the month. 6091996: One director worried that changing the entrance would make the building harder to find. 6767155: When the rain stopped, the younger volunteers carried every box back inside. 5649411 9209424 4455763 9484133 751717"
        },
        {
          "ref": "d",
          "text": "The register lists site-51383361-03. 8473401: When the rain stopped, the younger volunteers carried every box back inside. 291090: Once the shelves were empty, people brought the books down to the tram stop together. 6886867: The manager cancelled the appointment and put the newspapers back on their original shelf. 4561115: Once the shelves were empty, people brought the books down to the tram stop together. 408186 8088229 1040660 3201498"
        },
        {
          "ref": "e",
          "text": "The register lists site-51383361-04. 8922683: The group met without a formal chair, since nobody had offered to lead the discussion. 2400308: After lunch, visitors could examine the notes next to the window near the staircase. 3300667: Several neighbours hoped to share the equipment, although the old timetable made that hard. 4099087: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 3119584 202411"
        },
        {
          "ref": "f",
          "text": "The register lists site-51383361-05. 225224: Older visitors wanted a bench beside the water so they could rest during the walk. 6378262: One director worried that changing the entrance would make the building harder to find. 2766441: One director worried that changing the entrance would make the building harder to find. 9552723: At first, the application arrived in a sealed envelope that someone left by the main door. 3231725"
        },
        {
          "ref": "g",
          "text": "The register lists site-51383361-06. 8977614: Older visitors wanted a bench beside the water so they could rest during the walk. 5167775: The night staff disagreed with the decision and asked the director to leave the gate open. 9436226: The manager cancelled the appointment and put the newspapers back on their original shelf. 3523876 8608047 3324577 9368884 3396377 3457938 9717100 3125293 3088892 2322078 3213579 6910206 7878340 3249558 8303234 905839"
        },
        {
          "ref": "h",
          "text": "The register lists site-51383361-07. 3783742: Once the shelves were empty, people brought the books down to the tram stop together. 6837458: The manager cancelled the appointment and put the newspapers back on their original shelf. 729913: The group met without a formal chair, since nobody had offered to lead the discussion. 2522483 1529068 1653905 3834062 8430408 979795 8962907 4515227 9315372 5148929 1366674 2538046 9222208 5604400 5428963 7474659 4143691"
        },
        {
          "ref": "i",
          "text": "The register lists site-51383361-08. 2184147: When the rain stopped, the younger volunteers carried every box back inside. 3647802: At first, the application arrived in a sealed envelope that someone left by the main door. 3997040: The manager cancelled the appointment and put the newspapers back on their original shelf. 5660876: Several neighbours hoped to share the equipment, although the old timetable made that hard. 8466887 6078694 8858559 1549981"
        },
        {
          "ref": "j",
          "text": "The register lists site-51383361-09. 1496972: The manager cancelled the appointment and put the newspapers back on their original shelf. 7136774: The manager cancelled the appointment and put the newspapers back on their original shelf. 5110747: Several neighbours hoped to share the equipment, although the old timetable made that hard. 4650284: The group met without a formal chair, since nobody had offered to lead the discussion. 4378645 1079501 2625646"
        },
        {
          "ref": "k",
          "text": "The register lists site-51383361-10. 8535843: Older visitors wanted a bench beside the water so they could rest during the walk. 6589794: People agreed to keep detailed records and come back before the end of the month. 6953783: When the rain stopped, the younger volunteers carried every box back inside. 2477523: Before the holidays, the committee asked residents to write one observation on a postcard. 7560116 3698470 9179519 6589685"
        }
      ]
    }
  ]
}
```

### 2026-12-31 04:16:20 +0330 · passage · validated-response

[Event 7](events/000007-20261231-041620+0330-passage-validated-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "site-51383361",
      "paragraphs": [
        {
          "ref": "a",
          "text": "The register lists site-51383361-00, site-51383361-01, site-51383361-alternate. 784351: People agreed to keep detailed records and come back before the end of the month. 48589: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 1425180: Several neighbours hoped to share the equipment, although the old timetable made that hard. 1015625 9379819 404557 8804673 9619077 177209 3886268 9872314 9913004 223986 2237763 6594086 707396 353454 7442749"
        },
        {
          "ref": "b",
          "text": "The register lists site-51383361-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 9781643: The new assistant was patient with callers and always let them explain what had happened. 6067062: After lunch, visitors could examine the notes next to the window near the staircase. 8283220: At first, the application arrived in a sealed envelope that someone left by the main door. 2379122"
        },
        {
          "ref": "c",
          "text": "The register lists site-51383361-02. 1179232: One director worried that changing the entrance would make the building harder to find. 8434263: People agreed to keep detailed records and come back before the end of the month. 6091996: One director worried that changing the entrance would make the building harder to find. 6767155: When the rain stopped, the younger volunteers carried every box back inside. 5649411 9209424 4455763 9484133 751717"
        },
        {
          "ref": "d",
          "text": "The register lists site-51383361-03. 8473401: When the rain stopped, the younger volunteers carried every box back inside. 291090: Once the shelves were empty, people brought the books down to the tram stop together. 6886867: The manager cancelled the appointment and put the newspapers back on their original shelf. 4561115: Once the shelves were empty, people brought the books down to the tram stop together. 408186 8088229 1040660 3201498"
        },
        {
          "ref": "e",
          "text": "The register lists site-51383361-04. 8922683: The group met without a formal chair, since nobody had offered to lead the discussion. 2400308: After lunch, visitors could examine the notes next to the window near the staircase. 3300667: Several neighbours hoped to share the equipment, although the old timetable made that hard. 4099087: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 3119584 202411"
        },
        {
          "ref": "f",
          "text": "The register lists site-51383361-05. 225224: Older visitors wanted a bench beside the water so they could rest during the walk. 6378262: One director worried that changing the entrance would make the building harder to find. 2766441: One director worried that changing the entrance would make the building harder to find. 9552723: At first, the application arrived in a sealed envelope that someone left by the main door. 3231725"
        },
        {
          "ref": "g",
          "text": "The register lists site-51383361-06. 8977614: Older visitors wanted a bench beside the water so they could rest during the walk. 5167775: The night staff disagreed with the decision and asked the director to leave the gate open. 9436226: The manager cancelled the appointment and put the newspapers back on their original shelf. 3523876 8608047 3324577 9368884 3396377 3457938 9717100 3125293 3088892 2322078 3213579 6910206 7878340 3249558 8303234 905839"
        },
        {
          "ref": "h",
          "text": "The register lists site-51383361-07. 3783742: Once the shelves were empty, people brought the books down to the tram stop together. 6837458: The manager cancelled the appointment and put the newspapers back on their original shelf. 729913: The group met without a formal chair, since nobody had offered to lead the discussion. 2522483 1529068 1653905 3834062 8430408 979795 8962907 4515227 9315372 5148929 1366674 2538046 9222208 5604400 5428963 7474659 4143691"
        },
        {
          "ref": "i",
          "text": "The register lists site-51383361-08. 2184147: When the rain stopped, the younger volunteers carried every box back inside. 3647802: At first, the application arrived in a sealed envelope that someone left by the main door. 3997040: The manager cancelled the appointment and put the newspapers back on their original shelf. 5660876: Several neighbours hoped to share the equipment, although the old timetable made that hard. 8466887 6078694 8858559 1549981"
        },
        {
          "ref": "j",
          "text": "The register lists site-51383361-09. 1496972: The manager cancelled the appointment and put the newspapers back on their original shelf. 7136774: The manager cancelled the appointment and put the newspapers back on their original shelf. 5110747: Several neighbours hoped to share the equipment, although the old timetable made that hard. 4650284: The group met without a formal chair, since nobody had offered to lead the discussion. 4378645 1079501 2625646"
        },
        {
          "ref": "k",
          "text": "The register lists site-51383361-10. 8535843: Older visitors wanted a bench beside the water so they could rest during the walk. 6589794: People agreed to keep detailed records and come back before the end of the month. 6953783: When the rain stopped, the younger volunteers carried every box back inside. 2477523: Before the holidays, the committee asked residents to write one observation on a postcard. 7560116 3698470 9179519 6589685"
        }
      ]
    }
  ]
}
```

### 2026-12-31 04:16:20 +0330 · passage · passage-validation

[Event 9](events/000009-20261231-041620+0330-passage-passage-validation.json)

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

### 2026-12-31 04:16:20 +0330 · passage_suitability · operation-started

[Event 11](events/000011-20261231-041620+0330-passage_suitability-operation-started.json)

```
{
  "module_id": "fb5b5590-3b65-4da4-a1a4-4f68d98744e2",
  "operation": "generate",
  "request": {
    "passage_version": "99a04adec823d88f639c30e153bb411819ccc806d40debf0e76c2603ac4ec6e7",
    "title": "site-51383361",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "text": "The register lists site-51383361-00, site-51383361-01, site-51383361-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "text": "784351: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "text": "48589: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "text": "1425180: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "text": "1015625 9379819 404557 8804673 9619077 177209 3886268 9872314 9913004 223986 2237763 6594086 707396 353454 7442749"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "text": "The register lists site-51383361-03."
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
        "text": "9781643: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "text": "6067062: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "text": "8283220: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "text": "2379122"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "text": "The register lists site-51383361-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "text": "1179232: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "text": "8434263: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "text": "6091996: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "text": "6767155: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "text": "5649411 9209424 4455763 9484133 751717"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "text": "The register lists site-51383361-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "text": "8473401: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "text": "291090: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "text": "6886867: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "text": "4561115: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "d6",
        "paragraph": "d",
        "text": "408186 8088229 1040660 3201498"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "text": "The register lists site-51383361-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "text": "8922683: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "text": "2400308: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "text": "3300667: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "text": "4099087: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "e6",
        "paragraph": "e",
        "text": "3119584 202411"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "text": "The register lists site-51383361-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "text": "225224: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "text": "6378262: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "text": "2766441: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "text": "9552723: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "f6",
        "paragraph": "f",
        "text": "3231725"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "text": "The register lists site-51383361-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "text": "8977614: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "text": "5167775: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "text": "9436226: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "text": "3523876 8608047 3324577 9368884 3396377 3457938 9717100 3125293 3088892 2322078 3213579 6910206 7878340 3249558 8303234 905839"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "text": "The register lists site-51383361-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "text": "3783742: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "text": "6837458: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "text": "729913: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "text": "2522483 1529068 1653905 3834062 8430408 979795 8962907 4515227 9315372 5148929 1366674 2538046 9222208 5604400 5428963 7474659 4143691"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "text": "The register lists site-51383361-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "text": "2184147: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "text": "3647802: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "text": "3997040: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "text": "5660876: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "text": "8466887 6078694 8858559 1549981"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "text": "The register lists site-51383361-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "text": "1496972: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "text": "7136774: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "text": "5110747: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "text": "4650284: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "j6",
        "paragraph": "j",
        "text": "4378645 1079501 2625646"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "text": "The register lists site-51383361-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "text": "8535843: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "text": "6589794: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "text": "6953783: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "text": "2477523: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "k6",
        "paragraph": "k",
        "text": "7560116 3698470 9179519 6589685"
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
        "title": "site-51383361",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-51383361-00, site-51383361-01, site-51383361-alternate. 784351: People agreed to keep detailed records and come back before the end of the month. 48589: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 1425180: Several neighbours hoped to share the equipment, although the old timetable made that hard. 1015625 9379819 404557 8804673 9619077 177209 3886268 9872314 9913004 223986 2237763 6594086 707396 353454 7442749"
          },
          {
            "ref": "b",
            "text": "The register lists site-51383361-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 9781643: The new assistant was patient with callers and always let them explain what had happened. 6067062: After lunch, visitors could examine the notes next to the window near the staircase. 8283220: At first, the application arrived in a sealed envelope that someone left by the main door. 2379122"
          },
          {
            "ref": "c",
            "text": "The register lists site-51383361-02. 1179232: One director worried that changing the entrance would make the building harder to find. 8434263: People agreed to keep detailed records and come back before the end of the month. 6091996: One director worried that changing the entrance would make the building harder to find. 6767155: When the rain stopped, the younger volunteers carried every box back inside. 5649411 9209424 4455763 9484133 751717"
          },
          {
            "ref": "d",
            "text": "The register lists site-51383361-03. 8473401: When the rain stopped, the younger volunteers carried every box back inside. 291090: Once the shelves were empty, people brought the books down to the tram stop together. 6886867: The manager cancelled the appointment and put the newspapers back on their original shelf. 4561115: Once the shelves were empty, people brought the books down to the tram stop together. 408186 8088229 1040660 3201498"
          },
          {
            "ref": "e",
            "text": "The register lists site-51383361-04. 8922683: The group met without a formal chair, since nobody had offered to lead the discussion. 2400308: After lunch, visitors could examine the notes next to the window near the staircase. 3300667: Several neighbours hoped to share the equipment, although the old timetable made that hard. 4099087: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 3119584 202411"
          },
          {
            "ref": "f",
            "text": "The register lists site-51383361-05. 225224: Older visitors wanted a bench beside the water so they could rest during the walk. 6378262: One director worried that changing the entrance would make the building harder to find. 2766441: One director worried that changing the entrance would make the building harder to find. 9552723: At first, the application arrived in a sealed envelope that someone left by the main door. 3231725"
          },
          {
            "ref": "g",
            "text": "The register lists site-51383361-06. 8977614: Older visitors wanted a bench beside the water so they could rest during the walk. 5167775: The night staff disagreed with the decision and asked the director to leave the gate open. 9436226: The manager cancelled the appointment and put the newspapers back on their original shelf. 3523876 8608047 3324577 9368884 3396377 3457938 9717100 3125293 3088892 2322078 3213579 6910206 7878340 3249558 8303234 905839"
          },
          {
            "ref": "h",
            "text": "The register lists site-51383361-07. 3783742: Once the shelves were empty, people brought the books down to the tram stop together. 6837458: The manager cancelled the appointment and put the newspapers back on their original shelf. 729913: The group met without a formal chair, since nobody had offered to lead the discussion. 2522483 1529068 1653905 3834062 8430408 979795 8962907 4515227 9315372 5148929 1366674 2538046 9222208 5604400 5428963 7474659 4143691"
          },
          {
            "ref": "i",
            "text": "The register lists site-51383361-08. 2184147: When the rain stopped, the younger volunteers carried every box back inside. 3647802: At first, the application arrived in a sealed envelope that someone left by the main door. 3997040: The manager cancelled the appointment and put the newspapers back on their original shelf. 5660876: Several neighbours hoped to share the equipment, although the old timetable made that hard. 8466887 6078694 8858559 1549981"
          },
          {
            "ref": "j",
            "text": "The register lists site-51383361-09. 1496972: The manager cancelled the appointment and put the newspapers back on their original shelf. 7136774: The manager cancelled the appointment and put the newspapers back on their original shelf. 5110747: Several neighbours hoped to share the equipment, although the old timetable made that hard. 4650284: The group met without a formal chair, since nobody had offered to lead the discussion. 4378645 1079501 2625646"
          },
          {
            "ref": "k",
            "text": "The register lists site-51383361-10. 8535843: Older visitors wanted a bench beside the water so they could rest during the walk. 6589794: People agreed to keep detailed records and come back before the end of the month. 6953783: When the rain stopped, the younger volunteers carried every box back inside. 2477523: Before the holidays, the committee asked residents to write one observation on a postcard. 7560116 3698470 9179519 6589685"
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

### 2026-12-31 04:16:20 +0330 · passage_suitability · decoded-response

[Event 12](events/000012-20261231-041620+0330-passage_suitability-decoded-response.json)

```
{
  "passage_version": "99a04adec823d88f639c30e153bb411819ccc806d40debf0e76c2603ac4ec6e7",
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

### 2026-12-31 04:16:20 +0330 · passage_suitability · validated-response

[Event 13](events/000013-20261231-041620+0330-passage_suitability-validated-response.json)

```
{
  "passage_version": "99a04adec823d88f639c30e153bb411819ccc806d40debf0e76c2603ac4ec6e7",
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

### 2026-12-31 04:16:20 +0330 · passage_suitability · suitability-record-validation

[Event 15](events/000015-20261231-041620+0330-passage_suitability-suitability-record-validation.json)

```
{
  "attempt": 1,
  "passage_version": "99a04adec823d88f639c30e153bb411819ccc806d40debf0e76c2603ac4ec6e7",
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

### 2026-12-31 04:16:20 +0330 · passage_suitability · suitability-disposition

[Event 16](events/000016-20261231-041620+0330-passage_suitability-suitability-disposition.json)

```
{
  "passage_version": "99a04adec823d88f639c30e153bb411819ccc806d40debf0e76c2603ac4ec6e7",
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
  "global_operations_remaining": 14,
  "global_http_requests_remaining": 14
}
```

### 2026-12-31 04:16:21 +0330 · passage · passage-retained

[Event 49](events/000049-20261231-041621+0330-passage-passage-retained.json)

```
{
  "passage_version": "99a04adec823d88f639c30e153bb411819ccc806d40debf0e76c2603ac4ec6e7",
  "reason": "approved_opportunities_satisfy_blueprint"
}
```

### 2026-12-31 04:16:21 +0330 · passage · passage-frozen

[Event 51](events/000051-20261231-041621+0330-passage-passage-frozen.json)

```
[
  {
    "slot": "passage-a",
    "title": "site-51383361",
    "paragraphs": [
      {
        "ref": "a",
        "text": "The register lists site-51383361-00, site-51383361-01, site-51383361-alternate. 784351: People agreed to keep detailed records and come back before the end of the month. 48589: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 1425180: Several neighbours hoped to share the equipment, although the old timetable made that hard. 1015625 9379819 404557 8804673 9619077 177209 3886268 9872314 9913004 223986 2237763 6594086 707396 353454 7442749"
      },
      {
        "ref": "b",
        "text": "The register lists site-51383361-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 9781643: The new assistant was patient with callers and always let them explain what had happened. 6067062: After lunch, visitors could examine the notes next to the window near the staircase. 8283220: At first, the application arrived in a sealed envelope that someone left by the main door. 2379122"
      },
      {
        "ref": "c",
        "text": "The register lists site-51383361-02. 1179232: One director worried that changing the entrance would make the building harder to find. 8434263: People agreed to keep detailed records and come back before the end of the month. 6091996: One director worried that changing the entrance would make the building harder to find. 6767155: When the rain stopped, the younger volunteers carried every box back inside. 5649411 9209424 4455763 9484133 751717"
      },
      {
        "ref": "d",
        "text": "The register lists site-51383361-03. 8473401: When the rain stopped, the younger volunteers carried every box back inside. 291090: Once the shelves were empty, people brought the books down to the tram stop together. 6886867: The manager cancelled the appointment and put the newspapers back on their original shelf. 4561115: Once the shelves were empty, people brought the books down to the tram stop together. 408186 8088229 1040660 3201498"
      },
      {
        "ref": "e",
        "text": "The register lists site-51383361-04. 8922683: The group met without a formal chair, since nobody had offered to lead the discussion. 2400308: After lunch, visitors could examine the notes next to the window near the staircase. 3300667: Several neighbours hoped to share the equipment, although the old timetable made that hard. 4099087: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 3119584 202411"
      },
      {
        "ref": "f",
        "text": "The register lists site-51383361-05. 225224: Older visitors wanted a bench beside the water so they could rest during the walk. 6378262: One director worried that changing the entrance would make the building harder to find. 2766441: One director worried that changing the entrance would make the building harder to find. 9552723: At first, the application arrived in a sealed envelope that someone left by the main door. 3231725"
      },
      {
        "ref": "g",
        "text": "The register lists site-51383361-06. 8977614: Older visitors wanted a bench beside the water so they could rest during the walk. 5167775: The night staff disagreed with the decision and asked the director to leave the gate open. 9436226: The manager cancelled the appointment and put the newspapers back on their original shelf. 3523876 8608047 3324577 9368884 3396377 3457938 9717100 3125293 3088892 2322078 3213579 6910206 7878340 3249558 8303234 905839"
      },
      {
        "ref": "h",
        "text": "The register lists site-51383361-07. 3783742: Once the shelves were empty, people brought the books down to the tram stop together. 6837458: The manager cancelled the appointment and put the newspapers back on their original shelf. 729913: The group met without a formal chair, since nobody had offered to lead the discussion. 2522483 1529068 1653905 3834062 8430408 979795 8962907 4515227 9315372 5148929 1366674 2538046 9222208 5604400 5428963 7474659 4143691"
      },
      {
        "ref": "i",
        "text": "The register lists site-51383361-08. 2184147: When the rain stopped, the younger volunteers carried every box back inside. 3647802: At first, the application arrived in a sealed envelope that someone left by the main door. 3997040: The manager cancelled the appointment and put the newspapers back on their original shelf. 5660876: Several neighbours hoped to share the equipment, although the old timetable made that hard. 8466887 6078694 8858559 1549981"
      },
      {
        "ref": "j",
        "text": "The register lists site-51383361-09. 1496972: The manager cancelled the appointment and put the newspapers back on their original shelf. 7136774: The manager cancelled the appointment and put the newspapers back on their original shelf. 5110747: Several neighbours hoped to share the equipment, although the old timetable made that hard. 4650284: The group met without a formal chair, since nobody had offered to lead the discussion. 4378645 1079501 2625646"
      },
      {
        "ref": "k",
        "text": "The register lists site-51383361-10. 8535843: Older visitors wanted a bench beside the water so they could rest during the walk. 6589794: People agreed to keep detailed records and come back before the end of the month. 6953783: When the rain stopped, the younger volunteers carried every box back inside. 2477523: Before the holidays, the committee asked residents to write one observation on a postcard. 7560116 3698470 9179519 6589685"
      }
    ]
  }
]
```

## Question generation

### 2026-12-31 04:16:20 +0330 · question_feasibility · operation-started

[Event 18](events/000018-20261231-041620+0330-question_feasibility-operation-started.json)

```
{
  "module_id": "fb5b5590-3b65-4da4-a1a4-4f68d98744e2",
  "operation": "generate",
  "request": {
    "passage_version": "99a04adec823d88f639c30e153bb411819ccc806d40debf0e76c2603ac4ec6e7",
    "title": "site-51383361",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "text": "The register lists site-51383361-00, site-51383361-01, site-51383361-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "text": "784351: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "text": "48589: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "text": "1425180: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "text": "1015625 9379819 404557 8804673 9619077 177209 3886268 9872314 9913004 223986 2237763 6594086 707396 353454 7442749"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "text": "The register lists site-51383361-03."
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
        "text": "9781643: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "text": "6067062: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "text": "8283220: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "text": "2379122"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "text": "The register lists site-51383361-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "text": "1179232: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "text": "8434263: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "text": "6091996: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "text": "6767155: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "text": "5649411 9209424 4455763 9484133 751717"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "text": "The register lists site-51383361-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "text": "8473401: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "text": "291090: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "text": "6886867: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "text": "4561115: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "d6",
        "paragraph": "d",
        "text": "408186 8088229 1040660 3201498"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "text": "The register lists site-51383361-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "text": "8922683: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "text": "2400308: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "text": "3300667: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "text": "4099087: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "e6",
        "paragraph": "e",
        "text": "3119584 202411"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "text": "The register lists site-51383361-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "text": "225224: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "text": "6378262: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "text": "2766441: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "text": "9552723: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "f6",
        "paragraph": "f",
        "text": "3231725"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "text": "The register lists site-51383361-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "text": "8977614: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "text": "5167775: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "text": "9436226: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "text": "3523876 8608047 3324577 9368884 3396377 3457938 9717100 3125293 3088892 2322078 3213579 6910206 7878340 3249558 8303234 905839"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "text": "The register lists site-51383361-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "text": "3783742: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "text": "6837458: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "text": "729913: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "text": "2522483 1529068 1653905 3834062 8430408 979795 8962907 4515227 9315372 5148929 1366674 2538046 9222208 5604400 5428963 7474659 4143691"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "text": "The register lists site-51383361-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "text": "2184147: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "text": "3647802: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "text": "3997040: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "text": "5660876: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "text": "8466887 6078694 8858559 1549981"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "text": "The register lists site-51383361-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "text": "1496972: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "text": "7136774: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "text": "5110747: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "text": "4650284: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "j6",
        "paragraph": "j",
        "text": "4378645 1079501 2625646"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "text": "The register lists site-51383361-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "text": "8535843: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "text": "6589794: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "text": "6953783: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "text": "2477523: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "k6",
        "paragraph": "k",
        "text": "7560116 3698470 9179519 6589685"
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
        "title": "site-51383361",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-51383361-00, site-51383361-01, site-51383361-alternate. 784351: People agreed to keep detailed records and come back before the end of the month. 48589: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 1425180: Several neighbours hoped to share the equipment, although the old timetable made that hard. 1015625 9379819 404557 8804673 9619077 177209 3886268 9872314 9913004 223986 2237763 6594086 707396 353454 7442749"
          },
          {
            "ref": "b",
            "text": "The register lists site-51383361-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 9781643: The new assistant was patient with callers and always let them explain what had happened. 6067062: After lunch, visitors could examine the notes next to the window near the staircase. 8283220: At first, the application arrived in a sealed envelope that someone left by the main door. 2379122"
          },
          {
            "ref": "c",
            "text": "The register lists site-51383361-02. 1179232: One director worried that changing the entrance would make the building harder to find. 8434263: People agreed to keep detailed records and come back before the end of the month. 6091996: One director worried that changing the entrance would make the building harder to find. 6767155: When the rain stopped, the younger volunteers carried every box back inside. 5649411 9209424 4455763 9484133 751717"
          },
          {
            "ref": "d",
            "text": "The register lists site-51383361-03. 8473401: When the rain stopped, the younger volunteers carried every box back inside. 291090: Once the shelves were empty, people brought the books down to the tram stop together. 6886867: The manager cancelled the appointment and put the newspapers back on their original shelf. 4561115: Once the shelves were empty, people brought the books down to the tram stop together. 408186 8088229 1040660 3201498"
          },
          {
            "ref": "e",
            "text": "The register lists site-51383361-04. 8922683: The group met without a formal chair, since nobody had offered to lead the discussion. 2400308: After lunch, visitors could examine the notes next to the window near the staircase. 3300667: Several neighbours hoped to share the equipment, although the old timetable made that hard. 4099087: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 3119584 202411"
          },
          {
            "ref": "f",
            "text": "The register lists site-51383361-05. 225224: Older visitors wanted a bench beside the water so they could rest during the walk. 6378262: One director worried that changing the entrance would make the building harder to find. 2766441: One director worried that changing the entrance would make the building harder to find. 9552723: At first, the application arrived in a sealed envelope that someone left by the main door. 3231725"
          },
          {
            "ref": "g",
            "text": "The register lists site-51383361-06. 8977614: Older visitors wanted a bench beside the water so they could rest during the walk. 5167775: The night staff disagreed with the decision and asked the director to leave the gate open. 9436226: The manager cancelled the appointment and put the newspapers back on their original shelf. 3523876 8608047 3324577 9368884 3396377 3457938 9717100 3125293 3088892 2322078 3213579 6910206 7878340 3249558 8303234 905839"
          },
          {
            "ref": "h",
            "text": "The register lists site-51383361-07. 3783742: Once the shelves were empty, people brought the books down to the tram stop together. 6837458: The manager cancelled the appointment and put the newspapers back on their original shelf. 729913: The group met without a formal chair, since nobody had offered to lead the discussion. 2522483 1529068 1653905 3834062 8430408 979795 8962907 4515227 9315372 5148929 1366674 2538046 9222208 5604400 5428963 7474659 4143691"
          },
          {
            "ref": "i",
            "text": "The register lists site-51383361-08. 2184147: When the rain stopped, the younger volunteers carried every box back inside. 3647802: At first, the application arrived in a sealed envelope that someone left by the main door. 3997040: The manager cancelled the appointment and put the newspapers back on their original shelf. 5660876: Several neighbours hoped to share the equipment, although the old timetable made that hard. 8466887 6078694 8858559 1549981"
          },
          {
            "ref": "j",
            "text": "The register lists site-51383361-09. 1496972: The manager cancelled the appointment and put the newspapers back on their original shelf. 7136774: The manager cancelled the appointment and put the newspapers back on their original shelf. 5110747: Several neighbours hoped to share the equipment, although the old timetable made that hard. 4650284: The group met without a formal chair, since nobody had offered to lead the discussion. 4378645 1079501 2625646"
          },
          {
            "ref": "k",
            "text": "The register lists site-51383361-10. 8535843: Older visitors wanted a bench beside the water so they could rest during the walk. 6589794: People agreed to keep detailed records and come back before the end of the month. 6953783: When the rain stopped, the younger volunteers carried every box back inside. 2477523: Before the holidays, the committee asked residents to write one observation on a postcard. 7560116 3698470 9179519 6589685"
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

### 2026-12-31 04:16:20 +0330 · question_feasibility · decoded-response

[Event 19](events/000019-20261231-041620+0330-question_feasibility-decoded-response.json)

```
{
  "passage_version": "99a04adec823d88f639c30e153bb411819ccc806d40debf0e76c2603ac4ec6e7",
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

### 2026-12-31 04:16:20 +0330 · question_feasibility · validated-response

[Event 20](events/000020-20261231-041620+0330-question_feasibility-validated-response.json)

```
{
  "passage_version": "99a04adec823d88f639c30e153bb411819ccc806d40debf0e76c2603ac4ec6e7",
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

### 2026-12-31 04:16:20 +0330 · questions · opportunities-discovered

[Event 22](events/000022-20261231-041620+0330-questions-opportunities-discovered.json)

```
{
  "passage_version": "99a04adec823d88f639c30e153bb411819ccc806d40debf0e76c2603ac4ec6e7",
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

### 2026-12-31 04:16:21 +0330 · opportunity_review · operation-started

[Event 24](events/000024-20261231-041621+0330-opportunity_review-operation-started.json)

```
{
  "module_id": "fb5b5590-3b65-4da4-a1a4-4f68d98744e2",
  "operation": "generate",
  "request": {
    "passage_version": "99a04adec823d88f639c30e153bb411819ccc806d40debf0e76c2603ac4ec6e7",
    "title": "site-51383361",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "text": "The register lists site-51383361-00, site-51383361-01, site-51383361-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "text": "784351: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "text": "48589: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "text": "1425180: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "text": "1015625 9379819 404557 8804673 9619077 177209 3886268 9872314 9913004 223986 2237763 6594086 707396 353454 7442749"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "text": "The register lists site-51383361-03."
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
        "text": "9781643: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "text": "6067062: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "text": "8283220: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "text": "2379122"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "text": "The register lists site-51383361-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "text": "1179232: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "text": "8434263: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "text": "6091996: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "text": "6767155: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "text": "5649411 9209424 4455763 9484133 751717"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "text": "The register lists site-51383361-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "text": "8473401: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "text": "291090: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "text": "6886867: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "text": "4561115: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "d6",
        "paragraph": "d",
        "text": "408186 8088229 1040660 3201498"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "text": "The register lists site-51383361-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "text": "8922683: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "text": "2400308: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "text": "3300667: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "text": "4099087: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "e6",
        "paragraph": "e",
        "text": "3119584 202411"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "text": "The register lists site-51383361-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "text": "225224: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "text": "6378262: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "text": "2766441: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "text": "9552723: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "f6",
        "paragraph": "f",
        "text": "3231725"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "text": "The register lists site-51383361-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "text": "8977614: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "text": "5167775: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "text": "9436226: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "text": "3523876 8608047 3324577 9368884 3396377 3457938 9717100 3125293 3088892 2322078 3213579 6910206 7878340 3249558 8303234 905839"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "text": "The register lists site-51383361-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "text": "3783742: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "text": "6837458: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "text": "729913: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "text": "2522483 1529068 1653905 3834062 8430408 979795 8962907 4515227 9315372 5148929 1366674 2538046 9222208 5604400 5428963 7474659 4143691"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "text": "The register lists site-51383361-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "text": "2184147: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "text": "3647802: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "text": "3997040: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "text": "5660876: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "text": "8466887 6078694 8858559 1549981"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "text": "The register lists site-51383361-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "text": "1496972: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "text": "7136774: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "text": "5110747: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "text": "4650284: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "j6",
        "paragraph": "j",
        "text": "4378645 1079501 2625646"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "text": "The register lists site-51383361-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "text": "8535843: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "text": "6589794: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "text": "6953783: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "text": "2477523: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "k6",
        "paragraph": "k",
        "text": "7560116 3698470 9179519 6589685"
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

### 2026-12-31 04:16:21 +0330 · opportunity_review · decoded-response

[Event 25](events/000025-20261231-041621+0330-opportunity_review-decoded-response.json)

```
{
  "passage_version": "99a04adec823d88f639c30e153bb411819ccc806d40debf0e76c2603ac4ec6e7",
  "verdicts": [
    {
      "id": "o-01",
      "answer": "site-51383361-00",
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

### 2026-12-31 04:16:21 +0330 · opportunity_review · validated-response

[Event 26](events/000026-20261231-041621+0330-opportunity_review-validated-response.json)

```
{
  "passage_version": "99a04adec823d88f639c30e153bb411819ccc806d40debf0e76c2603ac4ec6e7",
  "opportunities": [],
  "verdicts": [
    {
      "id": "o-01",
      "answer": "site-51383361-00",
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

### 2026-12-31 04:16:21 +0330 · questions · opportunity-review

[Event 28](events/000028-20261231-041621+0330-questions-opportunity-review.json)

```
{
  "passage_version": "99a04adec823d88f639c30e153bb411819ccc806d40debf0e76c2603ac4ec6e7",
  "verdicts": [
    {
      "id": "o-01",
      "answer": "site-51383361-00",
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

### 2026-12-31 04:16:21 +0330 · questions · opportunities-qualified

[Event 29](events/000029-20261231-041621+0330-questions-opportunities-qualified.json)

```
{
  "passage_version": "99a04adec823d88f639c30e153bb411819ccc806d40debf0e76c2603ac4ec6e7",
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
        "answer": "site-51383361-00",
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

### 2026-12-31 04:16:21 +0330 · questions · allocation-deficits

[Event 30](events/000030-20261231-041621+0330-questions-allocation-deficits.json)

```
{
  "passage_version": "99a04adec823d88f639c30e153bb411819ccc806d40debf0e76c2603ac4ec6e7",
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

### 2026-12-31 04:16:21 +0330 · questions · supplemental-discovery

[Event 31](events/000031-20261231-041621+0330-questions-supplemental-discovery.json)

```
{
  "passage_version": "99a04adec823d88f639c30e153bb411819ccc806d40debf0e76c2603ac4ec6e7",
  "operation": "combined-opportunity-revision",
  "instructions": {
    "passage_version": "99a04adec823d88f639c30e153bb411819ccc806d40debf0e76c2603ac4ec6e7",
    "title": "site-51383361",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "text": "The register lists site-51383361-00, site-51383361-01, site-51383361-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "text": "784351: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "text": "48589: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "text": "1425180: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "text": "1015625 9379819 404557 8804673 9619077 177209 3886268 9872314 9913004 223986 2237763 6594086 707396 353454 7442749"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "text": "The register lists site-51383361-03."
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
        "text": "9781643: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "text": "6067062: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "text": "8283220: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "text": "2379122"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "text": "The register lists site-51383361-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "text": "1179232: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "text": "8434263: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "text": "6091996: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "text": "6767155: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "text": "5649411 9209424 4455763 9484133 751717"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "text": "The register lists site-51383361-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "text": "8473401: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "text": "291090: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "text": "6886867: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "text": "4561115: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "d6",
        "paragraph": "d",
        "text": "408186 8088229 1040660 3201498"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "text": "The register lists site-51383361-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "text": "8922683: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "text": "2400308: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "text": "3300667: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "text": "4099087: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "e6",
        "paragraph": "e",
        "text": "3119584 202411"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "text": "The register lists site-51383361-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "text": "225224: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "text": "6378262: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "text": "2766441: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "text": "9552723: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "f6",
        "paragraph": "f",
        "text": "3231725"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "text": "The register lists site-51383361-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "text": "8977614: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "text": "5167775: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "text": "9436226: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "text": "3523876 8608047 3324577 9368884 3396377 3457938 9717100 3125293 3088892 2322078 3213579 6910206 7878340 3249558 8303234 905839"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "text": "The register lists site-51383361-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "text": "3783742: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "text": "6837458: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "text": "729913: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "text": "2522483 1529068 1653905 3834062 8430408 979795 8962907 4515227 9315372 5148929 1366674 2538046 9222208 5604400 5428963 7474659 4143691"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "text": "The register lists site-51383361-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "text": "2184147: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "text": "3647802: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "text": "3997040: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "text": "5660876: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "text": "8466887 6078694 8858559 1549981"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "text": "The register lists site-51383361-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "text": "1496972: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "text": "7136774: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "text": "5110747: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "text": "4650284: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "j6",
        "paragraph": "j",
        "text": "4378645 1079501 2625646"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "text": "The register lists site-51383361-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "text": "8535843: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "text": "6589794: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "text": "6953783: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "text": "2477523: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "k6",
        "paragraph": "k",
        "text": "7560116 3698470 9179519 6589685"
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
        "title": "site-51383361",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-51383361-00, site-51383361-01, site-51383361-alternate. 784351: People agreed to keep detailed records and come back before the end of the month. 48589: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 1425180: Several neighbours hoped to share the equipment, although the old timetable made that hard. 1015625 9379819 404557 8804673 9619077 177209 3886268 9872314 9913004 223986 2237763 6594086 707396 353454 7442749"
          },
          {
            "ref": "b",
            "text": "The register lists site-51383361-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 9781643: The new assistant was patient with callers and always let them explain what had happened. 6067062: After lunch, visitors could examine the notes next to the window near the staircase. 8283220: At first, the application arrived in a sealed envelope that someone left by the main door. 2379122"
          },
          {
            "ref": "c",
            "text": "The register lists site-51383361-02. 1179232: One director worried that changing the entrance would make the building harder to find. 8434263: People agreed to keep detailed records and come back before the end of the month. 6091996: One director worried that changing the entrance would make the building harder to find. 6767155: When the rain stopped, the younger volunteers carried every box back inside. 5649411 9209424 4455763 9484133 751717"
          },
          {
            "ref": "d",
            "text": "The register lists site-51383361-03. 8473401: When the rain stopped, the younger volunteers carried every box back inside. 291090: Once the shelves were empty, people brought the books down to the tram stop together. 6886867: The manager cancelled the appointment and put the newspapers back on their original shelf. 4561115: Once the shelves were empty, people brought the books down to the tram stop together. 408186 8088229 1040660 3201498"
          },
          {
            "ref": "e",
            "text": "The register lists site-51383361-04. 8922683: The group met without a formal chair, since nobody had offered to lead the discussion. 2400308: After lunch, visitors could examine the notes next to the window near the staircase. 3300667: Several neighbours hoped to share the equipment, although the old timetable made that hard. 4099087: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 3119584 202411"
          },
          {
            "ref": "f",
            "text": "The register lists site-51383361-05. 225224: Older visitors wanted a bench beside the water so they could rest during the walk. 6378262: One director worried that changing the entrance would make the building harder to find. 2766441: One director worried that changing the entrance would make the building harder to find. 9552723: At first, the application arrived in a sealed envelope that someone left by the main door. 3231725"
          },
          {
            "ref": "g",
            "text": "The register lists site-51383361-06. 8977614: Older visitors wanted a bench beside the water so they could rest during the walk. 5167775: The night staff disagreed with the decision and asked the director to leave the gate open. 9436226: The manager cancelled the appointment and put the newspapers back on their original shelf. 3523876 8608047 3324577 9368884 3396377 3457938 9717100 3125293 3088892 2322078 3213579 6910206 7878340 3249558 8303234 905839"
          },
          {
            "ref": "h",
            "text": "The register lists site-51383361-07. 3783742: Once the shelves were empty, people brought the books down to the tram stop together. 6837458: The manager cancelled the appointment and put the newspapers back on their original shelf. 729913: The group met without a formal chair, since nobody had offered to lead the discussion. 2522483 1529068 1653905 3834062 8430408 979795 8962907 4515227 9315372 5148929 1366674 2538046 9222208 5604400 5428963 7474659 4143691"
          },
          {
            "ref": "i",
            "text": "The register lists site-51383361-08. 2184147: When the rain stopped, the younger volunteers carried every box back inside. 3647802: At first, the application arrived in a sealed envelope that someone left by the main door. 3997040: The manager cancelled the appointment and put the newspapers back on their original shelf. 5660876: Several neighbours hoped to share the equipment, although the old timetable made that hard. 8466887 6078694 8858559 1549981"
          },
          {
            "ref": "j",
            "text": "The register lists site-51383361-09. 1496972: The manager cancelled the appointment and put the newspapers back on their original shelf. 7136774: The manager cancelled the appointment and put the newspapers back on their original shelf. 5110747: Several neighbours hoped to share the equipment, although the old timetable made that hard. 4650284: The group met without a formal chair, since nobody had offered to lead the discussion. 4378645 1079501 2625646"
          },
          {
            "ref": "k",
            "text": "The register lists site-51383361-10. 8535843: Older visitors wanted a bench beside the water so they could rest during the walk. 6589794: People agreed to keep detailed records and come back before the end of the month. 6953783: When the rain stopped, the younger volunteers carried every box back inside. 2477523: Before the holidays, the committee asked residents to write one observation on a postcard. 7560116 3698470 9179519 6589685"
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

### 2026-12-31 04:16:21 +0330 · question_feasibility · operation-started

[Event 33](events/000033-20261231-041621+0330-question_feasibility-operation-started.json)

```
{
  "module_id": "fb5b5590-3b65-4da4-a1a4-4f68d98744e2",
  "operation": "generate",
  "request": {
    "passage_version": "99a04adec823d88f639c30e153bb411819ccc806d40debf0e76c2603ac4ec6e7",
    "title": "site-51383361",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "text": "The register lists site-51383361-00, site-51383361-01, site-51383361-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "text": "784351: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "text": "48589: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "text": "1425180: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "text": "1015625 9379819 404557 8804673 9619077 177209 3886268 9872314 9913004 223986 2237763 6594086 707396 353454 7442749"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "text": "The register lists site-51383361-03."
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
        "text": "9781643: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "text": "6067062: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "text": "8283220: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "text": "2379122"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "text": "The register lists site-51383361-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "text": "1179232: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "text": "8434263: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "text": "6091996: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "text": "6767155: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "text": "5649411 9209424 4455763 9484133 751717"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "text": "The register lists site-51383361-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "text": "8473401: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "text": "291090: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "text": "6886867: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "text": "4561115: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "d6",
        "paragraph": "d",
        "text": "408186 8088229 1040660 3201498"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "text": "The register lists site-51383361-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "text": "8922683: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "text": "2400308: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "text": "3300667: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "text": "4099087: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "e6",
        "paragraph": "e",
        "text": "3119584 202411"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "text": "The register lists site-51383361-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "text": "225224: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "text": "6378262: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "text": "2766441: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "text": "9552723: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "f6",
        "paragraph": "f",
        "text": "3231725"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "text": "The register lists site-51383361-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "text": "8977614: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "text": "5167775: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "text": "9436226: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "text": "3523876 8608047 3324577 9368884 3396377 3457938 9717100 3125293 3088892 2322078 3213579 6910206 7878340 3249558 8303234 905839"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "text": "The register lists site-51383361-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "text": "3783742: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "text": "6837458: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "text": "729913: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "text": "2522483 1529068 1653905 3834062 8430408 979795 8962907 4515227 9315372 5148929 1366674 2538046 9222208 5604400 5428963 7474659 4143691"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "text": "The register lists site-51383361-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "text": "2184147: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "text": "3647802: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "text": "3997040: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "text": "5660876: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "text": "8466887 6078694 8858559 1549981"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "text": "The register lists site-51383361-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "text": "1496972: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "text": "7136774: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "text": "5110747: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "text": "4650284: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "j6",
        "paragraph": "j",
        "text": "4378645 1079501 2625646"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "text": "The register lists site-51383361-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "text": "8535843: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "text": "6589794: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "text": "6953783: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "text": "2477523: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "k6",
        "paragraph": "k",
        "text": "7560116 3698470 9179519 6589685"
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
        "title": "site-51383361",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-51383361-00, site-51383361-01, site-51383361-alternate. 784351: People agreed to keep detailed records and come back before the end of the month. 48589: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 1425180: Several neighbours hoped to share the equipment, although the old timetable made that hard. 1015625 9379819 404557 8804673 9619077 177209 3886268 9872314 9913004 223986 2237763 6594086 707396 353454 7442749"
          },
          {
            "ref": "b",
            "text": "The register lists site-51383361-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 9781643: The new assistant was patient with callers and always let them explain what had happened. 6067062: After lunch, visitors could examine the notes next to the window near the staircase. 8283220: At first, the application arrived in a sealed envelope that someone left by the main door. 2379122"
          },
          {
            "ref": "c",
            "text": "The register lists site-51383361-02. 1179232: One director worried that changing the entrance would make the building harder to find. 8434263: People agreed to keep detailed records and come back before the end of the month. 6091996: One director worried that changing the entrance would make the building harder to find. 6767155: When the rain stopped, the younger volunteers carried every box back inside. 5649411 9209424 4455763 9484133 751717"
          },
          {
            "ref": "d",
            "text": "The register lists site-51383361-03. 8473401: When the rain stopped, the younger volunteers carried every box back inside. 291090: Once the shelves were empty, people brought the books down to the tram stop together. 6886867: The manager cancelled the appointment and put the newspapers back on their original shelf. 4561115: Once the shelves were empty, people brought the books down to the tram stop together. 408186 8088229 1040660 3201498"
          },
          {
            "ref": "e",
            "text": "The register lists site-51383361-04. 8922683: The group met without a formal chair, since nobody had offered to lead the discussion. 2400308: After lunch, visitors could examine the notes next to the window near the staircase. 3300667: Several neighbours hoped to share the equipment, although the old timetable made that hard. 4099087: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 3119584 202411"
          },
          {
            "ref": "f",
            "text": "The register lists site-51383361-05. 225224: Older visitors wanted a bench beside the water so they could rest during the walk. 6378262: One director worried that changing the entrance would make the building harder to find. 2766441: One director worried that changing the entrance would make the building harder to find. 9552723: At first, the application arrived in a sealed envelope that someone left by the main door. 3231725"
          },
          {
            "ref": "g",
            "text": "The register lists site-51383361-06. 8977614: Older visitors wanted a bench beside the water so they could rest during the walk. 5167775: The night staff disagreed with the decision and asked the director to leave the gate open. 9436226: The manager cancelled the appointment and put the newspapers back on their original shelf. 3523876 8608047 3324577 9368884 3396377 3457938 9717100 3125293 3088892 2322078 3213579 6910206 7878340 3249558 8303234 905839"
          },
          {
            "ref": "h",
            "text": "The register lists site-51383361-07. 3783742: Once the shelves were empty, people brought the books down to the tram stop together. 6837458: The manager cancelled the appointment and put the newspapers back on their original shelf. 729913: The group met without a formal chair, since nobody had offered to lead the discussion. 2522483 1529068 1653905 3834062 8430408 979795 8962907 4515227 9315372 5148929 1366674 2538046 9222208 5604400 5428963 7474659 4143691"
          },
          {
            "ref": "i",
            "text": "The register lists site-51383361-08. 2184147: When the rain stopped, the younger volunteers carried every box back inside. 3647802: At first, the application arrived in a sealed envelope that someone left by the main door. 3997040: The manager cancelled the appointment and put the newspapers back on their original shelf. 5660876: Several neighbours hoped to share the equipment, although the old timetable made that hard. 8466887 6078694 8858559 1549981"
          },
          {
            "ref": "j",
            "text": "The register lists site-51383361-09. 1496972: The manager cancelled the appointment and put the newspapers back on their original shelf. 7136774: The manager cancelled the appointment and put the newspapers back on their original shelf. 5110747: Several neighbours hoped to share the equipment, although the old timetable made that hard. 4650284: The group met without a formal chair, since nobody had offered to lead the discussion. 4378645 1079501 2625646"
          },
          {
            "ref": "k",
            "text": "The register lists site-51383361-10. 8535843: Older visitors wanted a bench beside the water so they could rest during the walk. 6589794: People agreed to keep detailed records and come back before the end of the month. 6953783: When the rain stopped, the younger volunteers carried every box back inside. 2477523: Before the holidays, the committee asked residents to write one observation on a postcard. 7560116 3698470 9179519 6589685"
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

### 2026-12-31 04:16:21 +0330 · question_feasibility · decoded-response

[Event 34](events/000034-20261231-041621+0330-question_feasibility-decoded-response.json)

```
{
  "passage_version": "99a04adec823d88f639c30e153bb411819ccc806d40debf0e76c2603ac4ec6e7",
  "opportunities": []
}
```

### 2026-12-31 04:16:21 +0330 · question_feasibility · validated-response

[Event 35](events/000035-20261231-041621+0330-question_feasibility-validated-response.json)

```
{
  "passage_version": "99a04adec823d88f639c30e153bb411819ccc806d40debf0e76c2603ac4ec6e7",
  "opportunities": [],
  "verdicts": [],
  "conflicts": [],
  "passage_repairs": [],
  "passage_issue": null,
  "metadata_errors": [],
  "competencies": []
}
```

### 2026-12-31 04:16:21 +0330 · questions · opportunities-discovered

[Event 37](events/000037-20261231-041621+0330-questions-opportunities-discovered.json)

```
{
  "passage_version": "99a04adec823d88f639c30e153bb411819ccc806d40debf0e76c2603ac4ec6e7",
  "operation": "combined-opportunity-revision",
  "opportunities": [],
  "valid": [],
  "rejected": [],
  "retained_proposals": []
}
```

### 2026-12-31 04:16:21 +0330 · questions · allocation-deficits

[Event 38](events/000038-20261231-041621+0330-questions-allocation-deficits.json)

```
{
  "passage_version": "99a04adec823d88f639c30e153bb411819ccc806d40debf0e76c2603ac4ec6e7",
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

### 2026-12-31 04:16:21 +0330 · questions · supplemental-discovery

[Event 39](events/000039-20261231-041621+0330-questions-supplemental-discovery.json)

```
{
  "passage_version": "99a04adec823d88f639c30e153bb411819ccc806d40debf0e76c2603ac4ec6e7",
  "operation": "combined-opportunity-revision",
  "instructions": {
    "passage_version": "99a04adec823d88f639c30e153bb411819ccc806d40debf0e76c2603ac4ec6e7",
    "title": "site-51383361",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "text": "The register lists site-51383361-00, site-51383361-01, site-51383361-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "text": "784351: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "text": "48589: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "text": "1425180: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "text": "1015625 9379819 404557 8804673 9619077 177209 3886268 9872314 9913004 223986 2237763 6594086 707396 353454 7442749"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "text": "The register lists site-51383361-03."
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
        "text": "9781643: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "text": "6067062: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "text": "8283220: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "text": "2379122"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "text": "The register lists site-51383361-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "text": "1179232: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "text": "8434263: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "text": "6091996: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "text": "6767155: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "text": "5649411 9209424 4455763 9484133 751717"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "text": "The register lists site-51383361-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "text": "8473401: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "text": "291090: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "text": "6886867: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "text": "4561115: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "d6",
        "paragraph": "d",
        "text": "408186 8088229 1040660 3201498"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "text": "The register lists site-51383361-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "text": "8922683: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "text": "2400308: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "text": "3300667: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "text": "4099087: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "e6",
        "paragraph": "e",
        "text": "3119584 202411"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "text": "The register lists site-51383361-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "text": "225224: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "text": "6378262: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "text": "2766441: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "text": "9552723: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "f6",
        "paragraph": "f",
        "text": "3231725"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "text": "The register lists site-51383361-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "text": "8977614: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "text": "5167775: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "text": "9436226: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "text": "3523876 8608047 3324577 9368884 3396377 3457938 9717100 3125293 3088892 2322078 3213579 6910206 7878340 3249558 8303234 905839"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "text": "The register lists site-51383361-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "text": "3783742: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "text": "6837458: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "text": "729913: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "text": "2522483 1529068 1653905 3834062 8430408 979795 8962907 4515227 9315372 5148929 1366674 2538046 9222208 5604400 5428963 7474659 4143691"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "text": "The register lists site-51383361-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "text": "2184147: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "text": "3647802: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "text": "3997040: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "text": "5660876: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "text": "8466887 6078694 8858559 1549981"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "text": "The register lists site-51383361-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "text": "1496972: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "text": "7136774: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "text": "5110747: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "text": "4650284: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "j6",
        "paragraph": "j",
        "text": "4378645 1079501 2625646"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "text": "The register lists site-51383361-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "text": "8535843: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "text": "6589794: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "text": "6953783: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "text": "2477523: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "k6",
        "paragraph": "k",
        "text": "7560116 3698470 9179519 6589685"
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
        "title": "site-51383361",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-51383361-00, site-51383361-01, site-51383361-alternate. 784351: People agreed to keep detailed records and come back before the end of the month. 48589: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 1425180: Several neighbours hoped to share the equipment, although the old timetable made that hard. 1015625 9379819 404557 8804673 9619077 177209 3886268 9872314 9913004 223986 2237763 6594086 707396 353454 7442749"
          },
          {
            "ref": "b",
            "text": "The register lists site-51383361-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 9781643: The new assistant was patient with callers and always let them explain what had happened. 6067062: After lunch, visitors could examine the notes next to the window near the staircase. 8283220: At first, the application arrived in a sealed envelope that someone left by the main door. 2379122"
          },
          {
            "ref": "c",
            "text": "The register lists site-51383361-02. 1179232: One director worried that changing the entrance would make the building harder to find. 8434263: People agreed to keep detailed records and come back before the end of the month. 6091996: One director worried that changing the entrance would make the building harder to find. 6767155: When the rain stopped, the younger volunteers carried every box back inside. 5649411 9209424 4455763 9484133 751717"
          },
          {
            "ref": "d",
            "text": "The register lists site-51383361-03. 8473401: When the rain stopped, the younger volunteers carried every box back inside. 291090: Once the shelves were empty, people brought the books down to the tram stop together. 6886867: The manager cancelled the appointment and put the newspapers back on their original shelf. 4561115: Once the shelves were empty, people brought the books down to the tram stop together. 408186 8088229 1040660 3201498"
          },
          {
            "ref": "e",
            "text": "The register lists site-51383361-04. 8922683: The group met without a formal chair, since nobody had offered to lead the discussion. 2400308: After lunch, visitors could examine the notes next to the window near the staircase. 3300667: Several neighbours hoped to share the equipment, although the old timetable made that hard. 4099087: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 3119584 202411"
          },
          {
            "ref": "f",
            "text": "The register lists site-51383361-05. 225224: Older visitors wanted a bench beside the water so they could rest during the walk. 6378262: One director worried that changing the entrance would make the building harder to find. 2766441: One director worried that changing the entrance would make the building harder to find. 9552723: At first, the application arrived in a sealed envelope that someone left by the main door. 3231725"
          },
          {
            "ref": "g",
            "text": "The register lists site-51383361-06. 8977614: Older visitors wanted a bench beside the water so they could rest during the walk. 5167775: The night staff disagreed with the decision and asked the director to leave the gate open. 9436226: The manager cancelled the appointment and put the newspapers back on their original shelf. 3523876 8608047 3324577 9368884 3396377 3457938 9717100 3125293 3088892 2322078 3213579 6910206 7878340 3249558 8303234 905839"
          },
          {
            "ref": "h",
            "text": "The register lists site-51383361-07. 3783742: Once the shelves were empty, people brought the books down to the tram stop together. 6837458: The manager cancelled the appointment and put the newspapers back on their original shelf. 729913: The group met without a formal chair, since nobody had offered to lead the discussion. 2522483 1529068 1653905 3834062 8430408 979795 8962907 4515227 9315372 5148929 1366674 2538046 9222208 5604400 5428963 7474659 4143691"
          },
          {
            "ref": "i",
            "text": "The register lists site-51383361-08. 2184147: When the rain stopped, the younger volunteers carried every box back inside. 3647802: At first, the application arrived in a sealed envelope that someone left by the main door. 3997040: The manager cancelled the appointment and put the newspapers back on their original shelf. 5660876: Several neighbours hoped to share the equipment, although the old timetable made that hard. 8466887 6078694 8858559 1549981"
          },
          {
            "ref": "j",
            "text": "The register lists site-51383361-09. 1496972: The manager cancelled the appointment and put the newspapers back on their original shelf. 7136774: The manager cancelled the appointment and put the newspapers back on their original shelf. 5110747: Several neighbours hoped to share the equipment, although the old timetable made that hard. 4650284: The group met without a formal chair, since nobody had offered to lead the discussion. 4378645 1079501 2625646"
          },
          {
            "ref": "k",
            "text": "The register lists site-51383361-10. 8535843: Older visitors wanted a bench beside the water so they could rest during the walk. 6589794: People agreed to keep detailed records and come back before the end of the month. 6953783: When the rain stopped, the younger volunteers carried every box back inside. 2477523: Before the holidays, the committee asked residents to write one observation on a postcard. 7560116 3698470 9179519 6589685"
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

### 2026-12-31 04:16:21 +0330 · question_feasibility · operation-started

[Event 41](events/000041-20261231-041621+0330-question_feasibility-operation-started.json)

```
{
  "module_id": "fb5b5590-3b65-4da4-a1a4-4f68d98744e2",
  "operation": "generate",
  "request": {
    "passage_version": "99a04adec823d88f639c30e153bb411819ccc806d40debf0e76c2603ac4ec6e7",
    "title": "site-51383361",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "text": "The register lists site-51383361-00, site-51383361-01, site-51383361-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "text": "784351: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "text": "48589: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "text": "1425180: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "text": "1015625 9379819 404557 8804673 9619077 177209 3886268 9872314 9913004 223986 2237763 6594086 707396 353454 7442749"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "text": "The register lists site-51383361-03."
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
        "text": "9781643: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "text": "6067062: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "text": "8283220: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "text": "2379122"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "text": "The register lists site-51383361-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "text": "1179232: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "text": "8434263: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "text": "6091996: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "text": "6767155: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "text": "5649411 9209424 4455763 9484133 751717"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "text": "The register lists site-51383361-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "text": "8473401: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "text": "291090: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "text": "6886867: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "text": "4561115: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "d6",
        "paragraph": "d",
        "text": "408186 8088229 1040660 3201498"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "text": "The register lists site-51383361-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "text": "8922683: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "text": "2400308: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "text": "3300667: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "text": "4099087: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "e6",
        "paragraph": "e",
        "text": "3119584 202411"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "text": "The register lists site-51383361-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "text": "225224: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "text": "6378262: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "text": "2766441: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "text": "9552723: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "f6",
        "paragraph": "f",
        "text": "3231725"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "text": "The register lists site-51383361-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "text": "8977614: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "text": "5167775: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "text": "9436226: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "text": "3523876 8608047 3324577 9368884 3396377 3457938 9717100 3125293 3088892 2322078 3213579 6910206 7878340 3249558 8303234 905839"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "text": "The register lists site-51383361-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "text": "3783742: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "text": "6837458: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "text": "729913: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "text": "2522483 1529068 1653905 3834062 8430408 979795 8962907 4515227 9315372 5148929 1366674 2538046 9222208 5604400 5428963 7474659 4143691"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "text": "The register lists site-51383361-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "text": "2184147: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "text": "3647802: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "text": "3997040: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "text": "5660876: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "text": "8466887 6078694 8858559 1549981"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "text": "The register lists site-51383361-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "text": "1496972: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "text": "7136774: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "text": "5110747: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "text": "4650284: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "j6",
        "paragraph": "j",
        "text": "4378645 1079501 2625646"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "text": "The register lists site-51383361-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "text": "8535843: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "text": "6589794: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "text": "6953783: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "text": "2477523: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "k6",
        "paragraph": "k",
        "text": "7560116 3698470 9179519 6589685"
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
        "title": "site-51383361",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-51383361-00, site-51383361-01, site-51383361-alternate. 784351: People agreed to keep detailed records and come back before the end of the month. 48589: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 1425180: Several neighbours hoped to share the equipment, although the old timetable made that hard. 1015625 9379819 404557 8804673 9619077 177209 3886268 9872314 9913004 223986 2237763 6594086 707396 353454 7442749"
          },
          {
            "ref": "b",
            "text": "The register lists site-51383361-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 9781643: The new assistant was patient with callers and always let them explain what had happened. 6067062: After lunch, visitors could examine the notes next to the window near the staircase. 8283220: At first, the application arrived in a sealed envelope that someone left by the main door. 2379122"
          },
          {
            "ref": "c",
            "text": "The register lists site-51383361-02. 1179232: One director worried that changing the entrance would make the building harder to find. 8434263: People agreed to keep detailed records and come back before the end of the month. 6091996: One director worried that changing the entrance would make the building harder to find. 6767155: When the rain stopped, the younger volunteers carried every box back inside. 5649411 9209424 4455763 9484133 751717"
          },
          {
            "ref": "d",
            "text": "The register lists site-51383361-03. 8473401: When the rain stopped, the younger volunteers carried every box back inside. 291090: Once the shelves were empty, people brought the books down to the tram stop together. 6886867: The manager cancelled the appointment and put the newspapers back on their original shelf. 4561115: Once the shelves were empty, people brought the books down to the tram stop together. 408186 8088229 1040660 3201498"
          },
          {
            "ref": "e",
            "text": "The register lists site-51383361-04. 8922683: The group met without a formal chair, since nobody had offered to lead the discussion. 2400308: After lunch, visitors could examine the notes next to the window near the staircase. 3300667: Several neighbours hoped to share the equipment, although the old timetable made that hard. 4099087: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 3119584 202411"
          },
          {
            "ref": "f",
            "text": "The register lists site-51383361-05. 225224: Older visitors wanted a bench beside the water so they could rest during the walk. 6378262: One director worried that changing the entrance would make the building harder to find. 2766441: One director worried that changing the entrance would make the building harder to find. 9552723: At first, the application arrived in a sealed envelope that someone left by the main door. 3231725"
          },
          {
            "ref": "g",
            "text": "The register lists site-51383361-06. 8977614: Older visitors wanted a bench beside the water so they could rest during the walk. 5167775: The night staff disagreed with the decision and asked the director to leave the gate open. 9436226: The manager cancelled the appointment and put the newspapers back on their original shelf. 3523876 8608047 3324577 9368884 3396377 3457938 9717100 3125293 3088892 2322078 3213579 6910206 7878340 3249558 8303234 905839"
          },
          {
            "ref": "h",
            "text": "The register lists site-51383361-07. 3783742: Once the shelves were empty, people brought the books down to the tram stop together. 6837458: The manager cancelled the appointment and put the newspapers back on their original shelf. 729913: The group met without a formal chair, since nobody had offered to lead the discussion. 2522483 1529068 1653905 3834062 8430408 979795 8962907 4515227 9315372 5148929 1366674 2538046 9222208 5604400 5428963 7474659 4143691"
          },
          {
            "ref": "i",
            "text": "The register lists site-51383361-08. 2184147: When the rain stopped, the younger volunteers carried every box back inside. 3647802: At first, the application arrived in a sealed envelope that someone left by the main door. 3997040: The manager cancelled the appointment and put the newspapers back on their original shelf. 5660876: Several neighbours hoped to share the equipment, although the old timetable made that hard. 8466887 6078694 8858559 1549981"
          },
          {
            "ref": "j",
            "text": "The register lists site-51383361-09. 1496972: The manager cancelled the appointment and put the newspapers back on their original shelf. 7136774: The manager cancelled the appointment and put the newspapers back on their original shelf. 5110747: Several neighbours hoped to share the equipment, although the old timetable made that hard. 4650284: The group met without a formal chair, since nobody had offered to lead the discussion. 4378645 1079501 2625646"
          },
          {
            "ref": "k",
            "text": "The register lists site-51383361-10. 8535843: Older visitors wanted a bench beside the water so they could rest during the walk. 6589794: People agreed to keep detailed records and come back before the end of the month. 6953783: When the rain stopped, the younger volunteers carried every box back inside. 2477523: Before the holidays, the committee asked residents to write one observation on a postcard. 7560116 3698470 9179519 6589685"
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

### 2026-12-31 04:16:21 +0330 · question_feasibility · decoded-response

[Event 42](events/000042-20261231-041621+0330-question_feasibility-decoded-response.json)

```
{
  "passage_version": "99a04adec823d88f639c30e153bb411819ccc806d40debf0e76c2603ac4ec6e7",
  "opportunities": []
}
```

### 2026-12-31 04:16:21 +0330 · question_feasibility · validated-response

[Event 43](events/000043-20261231-041621+0330-question_feasibility-validated-response.json)

```
{
  "passage_version": "99a04adec823d88f639c30e153bb411819ccc806d40debf0e76c2603ac4ec6e7",
  "opportunities": [],
  "verdicts": [],
  "conflicts": [],
  "passage_repairs": [],
  "passage_issue": null,
  "metadata_errors": [],
  "competencies": []
}
```

### 2026-12-31 04:16:21 +0330 · questions · opportunities-discovered

[Event 45](events/000045-20261231-041621+0330-questions-opportunities-discovered.json)

```
{
  "passage_version": "99a04adec823d88f639c30e153bb411819ccc806d40debf0e76c2603ac4ec6e7",
  "operation": "combined-opportunity-revision",
  "opportunities": [],
  "valid": [],
  "rejected": [],
  "retained_proposals": []
}
```

### 2026-12-31 04:16:21 +0330 · questions · allocation-deficits

[Event 46](events/000046-20261231-041621+0330-questions-allocation-deficits.json)

```
{
  "passage_version": "99a04adec823d88f639c30e153bb411819ccc806d40debf0e76c2603ac4ec6e7",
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

### 2026-12-31 04:16:21 +0330 · questions · recovery-skipped

[Event 47](events/000047-20261231-041621+0330-questions-recovery-skipped.json)

```
{
  "passage_version": "99a04adec823d88f639c30e153bb411819ccc806d40debf0e76c2603ac4ec6e7",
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

### 2026-12-31 04:16:21 +0330 · questions · allocation-succeeded

[Event 48](events/000048-20261231-041621+0330-questions-allocation-succeeded.json)

```
{
  "passage_version": "99a04adec823d88f639c30e153bb411819ccc806d40debf0e76c2603ac4ec6e7",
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

### 2026-12-31 04:16:22 +0330 · questions · operation-started

[Event 53](events/000053-20261231-041622+0330-questions-operation-started.json)

```
{
  "module_id": "fb5b5590-3b65-4da4-a1a4-4f68d98744e2",
  "operation": "generate",
  "request": {
    "_candidate_id": "fb5b5590-3b65-4da4-a1a4-4f68d98744e2",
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
        "title": "site-51383361",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-51383361-00, site-51383361-01, site-51383361-alternate. 784351: People agreed to keep detailed records and come back before the end of the month. 48589: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 1425180: Several neighbours hoped to share the equipment, although the old timetable made that hard. 1015625 9379819 404557 8804673 9619077 177209 3886268 9872314 9913004 223986 2237763 6594086 707396 353454 7442749"
          },
          {
            "ref": "b",
            "text": "The register lists site-51383361-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 9781643: The new assistant was patient with callers and always let them explain what had happened. 6067062: After lunch, visitors could examine the notes next to the window near the staircase. 8283220: At first, the application arrived in a sealed envelope that someone left by the main door. 2379122"
          },
          {
            "ref": "c",
            "text": "The register lists site-51383361-02. 1179232: One director worried that changing the entrance would make the building harder to find. 8434263: People agreed to keep detailed records and come back before the end of the month. 6091996: One director worried that changing the entrance would make the building harder to find. 6767155: When the rain stopped, the younger volunteers carried every box back inside. 5649411 9209424 4455763 9484133 751717"
          },
          {
            "ref": "d",
            "text": "The register lists site-51383361-03. 8473401: When the rain stopped, the younger volunteers carried every box back inside. 291090: Once the shelves were empty, people brought the books down to the tram stop together. 6886867: The manager cancelled the appointment and put the newspapers back on their original shelf. 4561115: Once the shelves were empty, people brought the books down to the tram stop together. 408186 8088229 1040660 3201498"
          },
          {
            "ref": "e",
            "text": "The register lists site-51383361-04. 8922683: The group met without a formal chair, since nobody had offered to lead the discussion. 2400308: After lunch, visitors could examine the notes next to the window near the staircase. 3300667: Several neighbours hoped to share the equipment, although the old timetable made that hard. 4099087: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 3119584 202411"
          },
          {
            "ref": "f",
            "text": "The register lists site-51383361-05. 225224: Older visitors wanted a bench beside the water so they could rest during the walk. 6378262: One director worried that changing the entrance would make the building harder to find. 2766441: One director worried that changing the entrance would make the building harder to find. 9552723: At first, the application arrived in a sealed envelope that someone left by the main door. 3231725"
          },
          {
            "ref": "g",
            "text": "The register lists site-51383361-06. 8977614: Older visitors wanted a bench beside the water so they could rest during the walk. 5167775: The night staff disagreed with the decision and asked the director to leave the gate open. 9436226: The manager cancelled the appointment and put the newspapers back on their original shelf. 3523876 8608047 3324577 9368884 3396377 3457938 9717100 3125293 3088892 2322078 3213579 6910206 7878340 3249558 8303234 905839"
          },
          {
            "ref": "h",
            "text": "The register lists site-51383361-07. 3783742: Once the shelves were empty, people brought the books down to the tram stop together. 6837458: The manager cancelled the appointment and put the newspapers back on their original shelf. 729913: The group met without a formal chair, since nobody had offered to lead the discussion. 2522483 1529068 1653905 3834062 8430408 979795 8962907 4515227 9315372 5148929 1366674 2538046 9222208 5604400 5428963 7474659 4143691"
          },
          {
            "ref": "i",
            "text": "The register lists site-51383361-08. 2184147: When the rain stopped, the younger volunteers carried every box back inside. 3647802: At first, the application arrived in a sealed envelope that someone left by the main door. 3997040: The manager cancelled the appointment and put the newspapers back on their original shelf. 5660876: Several neighbours hoped to share the equipment, although the old timetable made that hard. 8466887 6078694 8858559 1549981"
          },
          {
            "ref": "j",
            "text": "The register lists site-51383361-09. 1496972: The manager cancelled the appointment and put the newspapers back on their original shelf. 7136774: The manager cancelled the appointment and put the newspapers back on their original shelf. 5110747: Several neighbours hoped to share the equipment, although the old timetable made that hard. 4650284: The group met without a formal chair, since nobody had offered to lead the discussion. 4378645 1079501 2625646"
          },
          {
            "ref": "k",
            "text": "The register lists site-51383361-10. 8535843: Older visitors wanted a bench beside the water so they could rest during the walk. 6589794: People agreed to keep detailed records and come back before the end of the month. 6953783: When the rain stopped, the younger volunteers carried every box back inside. 2477523: Before the holidays, the committee asked residents to write one observation on a postcard. 7560116 3698470 9179519 6589685"
          }
        ]
      }
    ],
    "passage_version": "99a04adec823d88f639c30e153bb411819ccc806d40debf0e76c2603ac4ec6e7",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 79,
        "text": "The register lists site-51383361-00, site-51383361-01, site-51383361-alternate."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 80,
        "end": 169,
        "text": "784351: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 170,
        "end": 266,
        "text": "48589: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 267,
        "end": 367,
        "text": "1425180: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 368,
        "end": 482,
        "text": "1015625 9379819 404557 8804673 9619077 177209 3886268 9872314 9913004 223986 2237763 6594086 707396 353454 7442749"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 36,
        "text": "The register lists site-51383361-03."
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
        "end": 218,
        "text": "9781643: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 219,
        "end": 312,
        "text": "6067062: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 313,
        "end": 412,
        "text": "8283220: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 413,
        "end": 420,
        "text": "2379122"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 36,
        "text": "The register lists site-51383361-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 37,
        "end": 133,
        "text": "1179232: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 134,
        "end": 224,
        "text": "8434263: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 225,
        "end": 321,
        "text": "6091996: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 322,
        "end": 407,
        "text": "6767155: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 408,
        "end": 446,
        "text": "5649411 9209424 4455763 9484133 751717"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 36,
        "text": "The register lists site-51383361-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 37,
        "end": 122,
        "text": "8473401: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 123,
        "end": 216,
        "text": "291090: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 217,
        "end": 316,
        "text": "6886867: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 317,
        "end": 411,
        "text": "4561115: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "d6",
        "paragraph": "d",
        "start": 412,
        "end": 442,
        "text": "408186 8088229 1040660 3201498"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 36,
        "text": "The register lists site-51383361-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 37,
        "end": 132,
        "text": "8922683: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 133,
        "end": 226,
        "text": "2400308: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 227,
        "end": 327,
        "text": "3300667: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 328,
        "end": 426,
        "text": "4099087: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "e6",
        "paragraph": "e",
        "start": 427,
        "end": 441,
        "text": "3119584 202411"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 36,
        "text": "The register lists site-51383361-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 37,
        "end": 127,
        "text": "225224: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 128,
        "end": 224,
        "text": "6378262: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 225,
        "end": 321,
        "text": "2766441: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 322,
        "end": 421,
        "text": "9552723: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "f6",
        "paragraph": "f",
        "start": 422,
        "end": 429,
        "text": "3231725"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 36,
        "text": "The register lists site-51383361-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 37,
        "end": 128,
        "text": "8977614: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 129,
        "end": 228,
        "text": "5167775: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 229,
        "end": 328,
        "text": "9436226: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 329,
        "end": 455,
        "text": "3523876 8608047 3324577 9368884 3396377 3457938 9717100 3125293 3088892 2322078 3213579 6910206 7878340 3249558 8303234 905839"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 36,
        "text": "The register lists site-51383361-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 37,
        "end": 131,
        "text": "3783742: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 132,
        "end": 231,
        "text": "6837458: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 232,
        "end": 326,
        "text": "729913: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 327,
        "end": 461,
        "text": "2522483 1529068 1653905 3834062 8430408 979795 8962907 4515227 9315372 5148929 1366674 2538046 9222208 5604400 5428963 7474659 4143691"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 36,
        "text": "The register lists site-51383361-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 37,
        "end": 122,
        "text": "2184147: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 123,
        "end": 222,
        "text": "3647802: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 223,
        "end": 322,
        "text": "3997040: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 323,
        "end": 423,
        "text": "5660876: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "start": 424,
        "end": 455,
        "text": "8466887 6078694 8858559 1549981"
      },
      {
        "id": "j1",
        "paragraph": "j",
        "start": 0,
        "end": 36,
        "text": "The register lists site-51383361-09."
      },
      {
        "id": "j2",
        "paragraph": "j",
        "start": 37,
        "end": 136,
        "text": "1496972: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "j3",
        "paragraph": "j",
        "start": 137,
        "end": 236,
        "text": "7136774: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "j4",
        "paragraph": "j",
        "start": 237,
        "end": 337,
        "text": "5110747: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "j5",
        "paragraph": "j",
        "start": 338,
        "end": 433,
        "text": "4650284: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "j6",
        "paragraph": "j",
        "start": 434,
        "end": 457,
        "text": "4378645 1079501 2625646"
      },
      {
        "id": "k1",
        "paragraph": "k",
        "start": 0,
        "end": 36,
        "text": "The register lists site-51383361-10."
      },
      {
        "id": "k2",
        "paragraph": "k",
        "start": 37,
        "end": 128,
        "text": "8535843: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "k3",
        "paragraph": "k",
        "start": 129,
        "end": 219,
        "text": "6589794: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "k4",
        "paragraph": "k",
        "start": 220,
        "end": 305,
        "text": "6953783: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "k5",
        "paragraph": "k",
        "start": 306,
        "end": 405,
        "text": "2477523: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "k6",
        "paragraph": "k",
        "start": 406,
        "end": 437,
        "text": "7560116 3698470 9179519 6589685"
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
        "correct_answer": "site-51383361-00",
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
        "id": "s-558f301be33a4caff084618d307e9b",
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

### 2026-12-31 04:16:22 +0330 · questions · decoded-response

[Event 54](events/000054-20261231-041622+0330-questions-decoded-response.json)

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
      "prompt": "What site-51383361 detail appears at number 1?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-51383361-00"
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
            "text": "site-51383361-00",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-2",
      "prompt": "What site-51383361 detail appears at number 3?",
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
            "text": "site-51383361-02",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-3",
      "prompt": "What site-51383361 detail appears at number 4?",
      "justification": "Fixture",
      "family": "REFERENCE_IDENTIFICATION",
      "candidate_id": "s-558f301be33a4caff084618d307e9b",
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
      "prompt": "What site-51383361 detail appears at number 5?",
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
            "text": "site-51383361-04",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "g",
            "text": "The register lists site-51383361-06",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-5",
      "prompt": "What site-51383361 detail appears at number 6?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "site-51383361-05",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-6",
      "prompt": "What site-51383361 detail appears at number 7?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-51383361-06",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-7",
      "prompt": "What site-51383361 detail appears at number 8?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-51383361-07",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-8",
      "prompt": "What site-51383361 detail appears at number 9?",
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
            "text": "site-51383361-08",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-9",
      "prompt": "What site-51383361 detail appears at number 10?",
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
            "text": "site-51383361-09",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "a",
            "text": "The register lists site-51383361-00, site-51383361-01, site-51383361-alternate",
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

### 2026-12-31 04:16:22 +0330 · questions · validated-response

[Event 55](events/000055-20261231-041622+0330-questions-validated-response.json)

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
      "prompt": "What site-51383361 detail appears at number 1?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-51383361-00"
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
            "text": "site-51383361-00",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-2",
      "prompt": "What site-51383361 detail appears at number 3?",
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
            "text": "site-51383361-02",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-3",
      "prompt": "What site-51383361 detail appears at number 4?",
      "justification": "Fixture",
      "family": "REFERENCE_IDENTIFICATION",
      "candidate_id": "s-558f301be33a4caff084618d307e9b",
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
      "prompt": "What site-51383361 detail appears at number 5?",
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
            "text": "site-51383361-04",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "g",
            "text": "The register lists site-51383361-06",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-5",
      "prompt": "What site-51383361 detail appears at number 6?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "site-51383361-05",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-6",
      "prompt": "What site-51383361 detail appears at number 7?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-51383361-06",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-7",
      "prompt": "What site-51383361 detail appears at number 8?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-a",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-51383361-07",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-8",
      "prompt": "What site-51383361 detail appears at number 9?",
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
            "text": "site-51383361-08",
            "sentence_id": null,
            "context": null
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-9",
      "prompt": "What site-51383361 detail appears at number 10?",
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
            "text": "site-51383361-09",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "a",
            "text": "The register lists site-51383361-00, site-51383361-01, site-51383361-alternate",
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

### 2026-12-31 04:16:22 +0330 · reference_resolution · reference-spans

[Event 57](events/000057-20261231-041622+0330-reference_resolution-reference-spans.json)

```
{
  "slot": "q-a-3",
  "opportunity_id": "o-04",
  "target_span_id": "s-558f301be33a4caff084618d307e9b",
  "options": {
    "a": {
      "span_id": "s-5b5df127d59ee4d9650eb65bdb8aca",
      "paragraph": "b",
      "text": "The register",
      "sentence_id": "b1",
      "context": null,
      "start": 0,
      "end": 12
    },
    "b": {
      "span_id": "s-12c3ef14edecd6dac3d0c6cd74c0d1",
      "paragraph": "b",
      "text": "The cabinet",
      "sentence_id": "b3",
      "context": null,
      "start": 49,
      "end": 60
    },
    "c": {
      "span_id": "s-289eecd0465a6792597a24f81b5b28",
      "paragraph": "b",
      "text": "the ledger",
      "sentence_id": "b3",
      "context": null,
      "start": 65,
      "end": 75
    },
    "d": {
      "span_id": "s-41f509f50f6ddf44ce25daa2068050",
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

### 2026-12-31 04:16:22 +0330 · questions · candidate-validated

[Event 58](events/000058-20261231-041622+0330-questions-candidate-validated.json)

```
{
  "questions": [
    {
      "difficulty": "A2",
      "id": "unit-07e8a478abffc88ffb57a543a2baa58b",
      "passage_id": "passage-3d812456a434529e16691697dc18b199",
      "target_band": "B2",
      "competency": "R02",
      "prompt": "What site-51383361 detail appears at number 1?",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 12
      }
    },
    {
      "difficulty": "A2",
      "id": "unit-8bd115fc91fae8c8c27b3211d05db1cd",
      "passage_id": "passage-3d812456a434529e16691697dc18b199",
      "target_band": "B2",
      "competency": "R03",
      "prompt": "What site-51383361 detail appears at number 3?",
      "family": "VOCABULARY_IN_CONTEXT",
      "response": {
        "options": [
          {
            "id": "option-3b5ffd8595c10bbd4ccb0a383b9551b0",
            "text": "Detail 3 choice b"
          },
          {
            "id": "option-7453f24ab382320601f79e9e48788143",
            "text": "Detail 3 choice a"
          },
          {
            "id": "option-a5115cffc0ed942e028581b1c5c1c894",
            "text": "Detail 3 choice c"
          },
          {
            "id": "option-be75e7ae3ad659de57d15e2fb652988d",
            "text": "Detail 3 choice d"
          }
        ]
      }
    },
    {
      "difficulty": "A2",
      "id": "unit-537b088e6061f063ab4a72552cef15c3",
      "passage_id": "passage-3d812456a434529e16691697dc18b199",
      "target_band": "B2",
      "competency": "R06",
      "prompt": "In paragraph B, what does “It” refer to?",
      "family": "REFERENCE_IDENTIFICATION",
      "response": {
        "options": [
          {
            "id": "option-15c73f5ccf4e611075b1c128e8d5dba0",
            "text": "the noticeboard"
          },
          {
            "id": "option-a0355deb223488e6dce4da3f78f0ec03",
            "text": "The register"
          },
          {
            "id": "option-b81851669d4950b77702b7f0e13139b4",
            "text": "the ledger"
          },
          {
            "id": "option-ebeebc746dc4b6bf13176ff3f24f183b",
            "text": "The cabinet"
          }
        ],
        "expression": {
          "id": "expression-71f462ea0856ddb0645e93ad7ce6f4ee",
          "passage_id": "passage-3d812456a434529e16691697dc18b199",
          "paragraph_id": "para-7afccee333f52127857901fad5a947cd",
          "start": 37,
          "end": 39,
          "text": "It"
        }
      }
    },
    {
      "difficulty": "B1",
      "id": "unit-c282bf7ff9a0259fe188da57e80bdd09",
      "passage_id": "passage-3d812456a434529e16691697dc18b199",
      "target_band": "B2",
      "competency": "R01",
      "prompt": "What site-51383361 detail appears at number 5?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-0dabac8aceac3508c05d9512656d8510",
            "text": "Detail 5 choice b"
          },
          {
            "id": "option-a58611214761572f33506ee3df6250b3",
            "text": "Detail 5 choice d"
          },
          {
            "id": "option-d22cce4f2e5c0c3792490ad961a04c19",
            "text": "Detail 5 choice c"
          },
          {
            "id": "option-e5214b5a7d430bfeba38d36490272dd9",
            "text": "Detail 5 choice a"
          }
        ]
      }
    },
    {
      "difficulty": "B1",
      "task_id": "group-4ee7792381e820a12268a933803fa11d",
      "id": "unit-318a2d17b1df5c8b57393a02cd21b225",
      "passage_id": "passage-3d812456a434529e16691697dc18b199",
      "target_band": "B2",
      "competency": "R04",
      "prompt": "What site-51383361 detail appears at number 6?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-4ee7792381e820a12268a933803fa11d"
      }
    },
    {
      "difficulty": "B2",
      "task_id": "group-4ee7792381e820a12268a933803fa11d",
      "id": "unit-8faab66ff134187f7ec93ce5b103602d",
      "passage_id": "passage-3d812456a434529e16691697dc18b199",
      "target_band": "B2",
      "competency": "R08",
      "prompt": "What site-51383361 detail appears at number 7?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-4ee7792381e820a12268a933803fa11d"
      }
    },
    {
      "difficulty": "C2",
      "task_id": "group-4ee7792381e820a12268a933803fa11d",
      "id": "unit-5f45034223400a6112d28a16029ed33d",
      "passage_id": "passage-3d812456a434529e16691697dc18b199",
      "target_band": "B2",
      "competency": "R05",
      "prompt": "What site-51383361 detail appears at number 8?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-4ee7792381e820a12268a933803fa11d"
      }
    },
    {
      "difficulty": "C1",
      "id": "unit-7c790eaf3fe1045c21a4ca07c243aa20",
      "passage_id": "passage-3d812456a434529e16691697dc18b199",
      "target_band": "B2",
      "competency": "R07",
      "prompt": "What site-51383361 detail appears at number 9?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-1a4764e2343caf8730cd5f4fb3b4df64",
            "text": "Detail 9 choice d"
          },
          {
            "id": "option-4b0418626f23736191d003dcb2a95eaa",
            "text": "Detail 9 choice b"
          },
          {
            "id": "option-a41a8187de6b9b057455dabf6f0d1698",
            "text": "Detail 9 choice c"
          },
          {
            "id": "option-ac2b5d862abac9dc6b8ec30764b85c47",
            "text": "Detail 9 choice a"
          }
        ]
      }
    },
    {
      "difficulty": "C2",
      "id": "unit-65971c437a9dfacec0fd09d3fc87eb2c",
      "passage_id": "passage-3d812456a434529e16691697dc18b199",
      "target_band": "B2",
      "competency": "R09",
      "prompt": "What site-51383361 detail appears at number 10?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-1969db5fe48004d70ffd80b6465d255f",
            "text": "Detail 10 choice d"
          },
          {
            "id": "option-6dda62c39c49516d97c016fcb71179e3",
            "text": "Detail 10 choice a"
          },
          {
            "id": "option-a6c783ac16a1dd02ecf2c0c48999caf7",
            "text": "Detail 10 choice b"
          },
          {
            "id": "option-d19a25fcaf4a86bbb0258b2d12035851",
            "text": "Detail 10 choice c"
          }
        ]
      }
    }
  ],
  "author_answers": [
    {
      "unit_id": "unit-07e8a478abffc88ffb57a543a2baa58b",
      "answer": [
        "site-51383361-00"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-9b0323726983f78d953873db7890d80c",
            "passage_id": "passage-3d812456a434529e16691697dc18b199",
            "paragraph_id": "para-229a10b7d8ddd490ba9a6d96453bc7d5",
            "start": 19,
            "end": 35,
            "text": "site-51383361-00"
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
      "unit_id": "unit-8bd115fc91fae8c8c27b3211d05db1cd",
      "answer": "option-7453f24ab382320601f79e9e48788143",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-a270a69df2d795573a9c6d7c585b50ff",
            "passage_id": "passage-3d812456a434529e16691697dc18b199",
            "paragraph_id": "para-27a318d9a44e13838729d00ea0e704f9",
            "start": 19,
            "end": 35,
            "text": "site-51383361-02"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-537b088e6061f063ab4a72552cef15c3",
      "answer": "option-a0355deb223488e6dce4da3f78f0ec03",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "expression-71f462ea0856ddb0645e93ad7ce6f4ee",
            "passage_id": "passage-3d812456a434529e16691697dc18b199",
            "paragraph_id": "para-7afccee333f52127857901fad5a947cd",
            "start": 37,
            "end": 39,
            "text": "It"
          },
          {
            "id": "option-a0355deb223488e6dce4da3f78f0ec03",
            "passage_id": "passage-3d812456a434529e16691697dc18b199",
            "paragraph_id": "para-7afccee333f52127857901fad5a947cd",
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
      "unit_id": "unit-c282bf7ff9a0259fe188da57e80bdd09",
      "answer": "option-e5214b5a7d430bfeba38d36490272dd9",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-3f6dd74f09b70e493ed443b9f4fdf397",
            "passage_id": "passage-3d812456a434529e16691697dc18b199",
            "paragraph_id": "para-f059ce04dfc8e49c9b94e09a2e9b830a",
            "start": 19,
            "end": 35,
            "text": "site-51383361-04"
          },
          {
            "id": "span-74936941253c336d8920a4a0f710f54f",
            "passage_id": "passage-3d812456a434529e16691697dc18b199",
            "paragraph_id": "para-89c9c0fa3441cc9a5d64193f51252edf",
            "start": 0,
            "end": 35,
            "text": "The register lists site-51383361-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-318a2d17b1df5c8b57393a02cd21b225",
      "answer": "option-f2cbfbfc6a30c4f15281d422ea52fd71",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-08e0e0d20b5aefa1ebcf96c466276b3e",
            "passage_id": "passage-3d812456a434529e16691697dc18b199",
            "paragraph_id": "para-9a0ba1ac701d71cff8eb67f75b8c6063",
            "start": 19,
            "end": 35,
            "text": "site-51383361-05"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-8faab66ff134187f7ec93ce5b103602d",
      "answer": "option-c4e951773486e3c964f5b3018b40e7aa",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-5c38641c99b6e2097d834a76f5600a70",
            "passage_id": "passage-3d812456a434529e16691697dc18b199",
            "paragraph_id": "para-89c9c0fa3441cc9a5d64193f51252edf",
            "start": 19,
            "end": 35,
            "text": "site-51383361-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-5f45034223400a6112d28a16029ed33d",
      "answer": "option-a2bf81aff9704011eaba9c48e360f4ef",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-037254715280d22ddc10ff5657a2a343",
            "passage_id": "passage-3d812456a434529e16691697dc18b199",
            "paragraph_id": "para-d641ae9972b6d71af8a18df038121e26",
            "start": 19,
            "end": 35,
            "text": "site-51383361-07"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-7c790eaf3fe1045c21a4ca07c243aa20",
      "answer": "option-ac2b5d862abac9dc6b8ec30764b85c47",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-c909b39e49564fe5ff0e58af572a0c31",
            "passage_id": "passage-3d812456a434529e16691697dc18b199",
            "paragraph_id": "para-bce60fa0a0916e4c83e59b325b6dcbee",
            "start": 19,
            "end": 35,
            "text": "site-51383361-08"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-65971c437a9dfacec0fd09d3fc87eb2c",
      "answer": "option-6dda62c39c49516d97c016fcb71179e3",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-383afe56346791d4488a4f902134821d",
            "passage_id": "passage-3d812456a434529e16691697dc18b199",
            "paragraph_id": "para-f2b182cc413f50426c46fea544f617fa",
            "start": 19,
            "end": 35,
            "text": "site-51383361-09"
          },
          {
            "id": "span-2ee47f1d21d012b754d12d33ac2bd097",
            "passage_id": "passage-3d812456a434529e16691697dc18b199",
            "paragraph_id": "para-229a10b7d8ddd490ba9a6d96453bc7d5",
            "start": 0,
            "end": 78,
            "text": "The register lists site-51383361-00, site-51383361-01, site-51383361-alternate"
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
      "id": "passage-3d812456a434529e16691697dc18b199",
      "ordinal": 1,
      "target_band": "B2",
      "genre": "opinion_article",
      "topic": "public services",
      "reading_purpose": "information_and_argument",
      "title": "site-51383361",
      "word_count": 748,
      "paragraphs": [
        {
          "id": "para-229a10b7d8ddd490ba9a6d96453bc7d5",
          "text": "The register lists site-51383361-00, site-51383361-01, site-51383361-alternate. 784351: People agreed to keep detailed records and come back before the end of the month. 48589: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 1425180: Several neighbours hoped to share the equipment, although the old timetable made that hard. 1015625 9379819 404557 8804673 9619077 177209 3886268 9872314 9913004 223986 2237763 6594086 707396 353454 7442749"
        },
        {
          "id": "para-7afccee333f52127857901fad5a947cd",
          "text": "The register lists site-51383361-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 9781643: The new assistant was patient with callers and always let them explain what had happened. 6067062: After lunch, visitors could examine the notes next to the window near the staircase. 8283220: At first, the application arrived in a sealed envelope that someone left by the main door. 2379122"
        },
        {
          "id": "para-27a318d9a44e13838729d00ea0e704f9",
          "text": "The register lists site-51383361-02. 1179232: One director worried that changing the entrance would make the building harder to find. 8434263: People agreed to keep detailed records and come back before the end of the month. 6091996: One director worried that changing the entrance would make the building harder to find. 6767155: When the rain stopped, the younger volunteers carried every box back inside. 5649411 9209424 4455763 9484133 751717"
        },
        {
          "id": "para-0ec9abb525e7247b1bf382758d61d7e0",
          "text": "The register lists site-51383361-03. 8473401: When the rain stopped, the younger volunteers carried every box back inside. 291090: Once the shelves were empty, people brought the books down to the tram stop together. 6886867: The manager cancelled the appointment and put the newspapers back on their original shelf. 4561115: Once the shelves were empty, people brought the books down to the tram stop together. 408186 8088229 1040660 3201498"
        },
        {
          "id": "para-f059ce04dfc8e49c9b94e09a2e9b830a",
          "text": "The register lists site-51383361-04. 8922683: The group met without a formal chair, since nobody had offered to lead the discussion. 2400308: After lunch, visitors could examine the notes next to the window near the staircase. 3300667: Several neighbours hoped to share the equipment, although the old timetable made that hard. 4099087: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 3119584 202411"
        },
        {
          "id": "para-9a0ba1ac701d71cff8eb67f75b8c6063",
          "text": "The register lists site-51383361-05. 225224: Older visitors wanted a bench beside the water so they could rest during the walk. 6378262: One director worried that changing the entrance would make the building harder to find. 2766441: One director worried that changing the entrance would make the building harder to find. 9552723: At first, the application arrived in a sealed envelope that someone left by the main door. 3231725"
        },
        {
          "id": "para-89c9c0fa3441cc9a5d64193f51252edf",
          "text": "The register lists site-51383361-06. 8977614: Older visitors wanted a bench beside the water so they could rest during the walk. 5167775: The night staff disagreed with the decision and asked the director to leave the gate open. 9436226: The manager cancelled the appointment and put the newspapers back on their original shelf. 3523876 8608047 3324577 9368884 3396377 3457938 9717100 3125293 3088892 2322078 3213579 6910206 7878340 3249558 8303234 905839"
        },
        {
          "id": "para-d641ae9972b6d71af8a18df038121e26",
          "text": "The register lists site-51383361-07. 3783742: Once the shelves were empty, people brought the books down to the tram stop together. 6837458: The manager cancelled the appointment and put the newspapers back on their original shelf. 729913: The group met without a formal chair, since nobody had offered to lead the discussion. 2522483 1529068 1653905 3834062 8430408 979795 8962907 4515227 9315372 5148929 1366674 2538046 9222208 5604400 5428963 7474659 4143691"
        },
        {
          "id": "para-bce60fa0a0916e4c83e59b325b6dcbee",
          "text": "The register lists site-51383361-08. 2184147: When the rain stopped, the younger volunteers carried every box back inside. 3647802: At first, the application arrived in a sealed envelope that someone left by the main door. 3997040: The manager cancelled the appointment and put the newspapers back on their original shelf. 5660876: Several neighbours hoped to share the equipment, although the old timetable made that hard. 8466887 6078694 8858559 1549981"
        },
        {
          "id": "para-f2b182cc413f50426c46fea544f617fa",
          "text": "The register lists site-51383361-09. 1496972: The manager cancelled the appointment and put the newspapers back on their original shelf. 7136774: The manager cancelled the appointment and put the newspapers back on their original shelf. 5110747: Several neighbours hoped to share the equipment, although the old timetable made that hard. 4650284: The group met without a formal chair, since nobody had offered to lead the discussion. 4378645 1079501 2625646"
        },
        {
          "id": "para-30b935fcd19e7f0746aaf5b364ab8ea8",
          "text": "The register lists site-51383361-10. 8535843: Older visitors wanted a bench beside the water so they could rest during the walk. 6589794: People agreed to keep detailed records and come back before the end of the month. 6953783: When the rain stopped, the younger volunteers carried every box back inside. 2477523: Before the holidays, the committee asked residents to write one observation on a postcard. 7560116 3698470 9179519 6589685"
        }
      ]
    }
  ],
  "allocation_slots": {
    "q-a-1": {
      "question_id": "unit-07e8a478abffc88ffb57a543a2baa58b",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-2": {
      "question_id": "unit-8bd115fc91fae8c8c27b3211d05db1cd",
      "reading_operation": "Use surrounding language to determine the intended sense of a word or phrase."
    },
    "q-a-3": {
      "question_id": "unit-537b088e6061f063ab4a72552cef15c3",
      "reading_operation": "Resolve a referring expression or interpret a cohesive link."
    },
    "q-a-4": {
      "question_id": "unit-c282bf7ff9a0259fe188da57e80bdd09",
      "reading_operation": "Identify the main message or summarize the text as a whole."
    },
    "q-a-5": {
      "question_id": "unit-318a2d17b1df5c8b57393a02cd21b225",
      "reading_operation": "Derive a warranted implication from textual clues."
    },
    "q-a-6": {
      "question_id": "unit-8faab66ff134187f7ec93ce5b103602d",
      "reading_operation": "Explain the relationship between a claim, reason, and evidence using the text."
    },
    "q-a-7": {
      "question_id": "unit-5f45034223400a6112d28a16029ed33d",
      "reading_operation": "Identify the function, order, or relationship of parts of the discourse."
    },
    "q-a-8": {
      "question_id": "unit-7c790eaf3fe1045c21a4ca07c243aa20",
      "reading_operation": "Identify the author's position or communicative intent from textual evidence."
    },
    "q-a-9": {
      "question_id": "unit-65971c437a9dfacec0fd09d3fc87eb2c",
      "reading_operation": "Integrate information from separated parts of the same passage into a single supported interpretation."
    }
  }
}
```

## Independent answers

### 2026-12-31 04:16:22 +0330 · review · independent-answers

[Event 71](events/000071-20261231-041622+0330-review-independent-answers.json)

```
[
  {
    "unit_id": "unit-07e8a478abffc88ffb57a543a2baa58b",
    "answer": "site-51383361-00",
    "evidence": {
      "anchors": [
        {
          "id": "span-3044a36e2d5da3ecf643029c320c2a2e",
          "passage_id": "passage-3d812456a434529e16691697dc18b199",
          "paragraph_id": "para-229a10b7d8ddd490ba9a6d96453bc7d5",
          "start": 19,
          "end": 35,
          "text": "site-51383361-00"
        }
      ],
      "searched_paragraph_ids": [],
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
      "site-51383361-00"
    ],
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-8bd115fc91fae8c8c27b3211d05db1cd",
    "answer": "option-7453f24ab382320601f79e9e48788143",
    "evidence": {
      "anchors": [
        {
          "id": "span-1a73a55ec34b6431e42cd1f711b09af8",
          "passage_id": "passage-3d812456a434529e16691697dc18b199",
          "paragraph_id": "para-27a318d9a44e13838729d00ea0e704f9",
          "start": 19,
          "end": 35,
          "text": "site-51383361-02"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-7453f24ab382320601f79e9e48788143",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a.",
        "distractor_check": null
      },
      {
        "option": "option-3b5ffd8595c10bbd4ccb0a383b9551b0",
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
        "option": "option-a5115cffc0ed942e028581b1c5c1c894",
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
        "option": "option-be75e7ae3ad659de57d15e2fb652988d",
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
    "author_answer": "option-7453f24ab382320601f79e9e48788143",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-537b088e6061f063ab4a72552cef15c3",
    "answer": "option-a0355deb223488e6dce4da3f78f0ec03",
    "evidence": {
      "anchors": [
        {
          "id": "expression-71f462ea0856ddb0645e93ad7ce6f4ee",
          "passage_id": "passage-3d812456a434529e16691697dc18b199",
          "paragraph_id": "para-7afccee333f52127857901fad5a947cd",
          "start": 37,
          "end": 39,
          "text": "It"
        },
        {
          "id": "option-a0355deb223488e6dce4da3f78f0ec03",
          "passage_id": "passage-3d812456a434529e16691697dc18b199",
          "paragraph_id": "para-7afccee333f52127857901fad5a947cd",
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
        "option": "option-a0355deb223488e6dce4da3f78f0ec03",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a.",
        "distractor_check": null
      },
      {
        "option": "option-ebeebc746dc4b6bf13176ff3f24f183b",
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
        "option": "option-b81851669d4950b77702b7f0e13139b4",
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
        "option": "option-15c73f5ccf4e611075b1c128e8d5dba0",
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
    "author_answer": "option-a0355deb223488e6dce4da3f78f0ec03",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-c282bf7ff9a0259fe188da57e80bdd09",
    "answer": "option-e5214b5a7d430bfeba38d36490272dd9",
    "evidence": {
      "anchors": [
        {
          "id": "span-7aa36cbfc95b0b2b3206c1ad32aea267",
          "passage_id": "passage-3d812456a434529e16691697dc18b199",
          "paragraph_id": "para-f059ce04dfc8e49c9b94e09a2e9b830a",
          "start": 19,
          "end": 35,
          "text": "site-51383361-04"
        },
        {
          "id": "span-8a7c2979c1e8f6ad696a624b32f8482a",
          "passage_id": "passage-3d812456a434529e16691697dc18b199",
          "paragraph_id": "para-89c9c0fa3441cc9a5d64193f51252edf",
          "start": 0,
          "end": 35,
          "text": "The register lists site-51383361-06"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-e5214b5a7d430bfeba38d36490272dd9",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a.",
        "distractor_check": null
      },
      {
        "option": "option-0dabac8aceac3508c05d9512656d8510",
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
        "option": "option-d22cce4f2e5c0c3792490ad961a04c19",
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
        "option": "option-a58611214761572f33506ee3df6250b3",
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
    "author_answer": "option-e5214b5a7d430bfeba38d36490272dd9",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-318a2d17b1df5c8b57393a02cd21b225",
    "answer": "option-f2cbfbfc6a30c4f15281d422ea52fd71",
    "evidence": {
      "anchors": [
        {
          "id": "span-d3290d87cc7e00e346a7b743214cd2d8",
          "passage_id": "passage-3d812456a434529e16691697dc18b199",
          "paragraph_id": "para-9a0ba1ac701d71cff8eb67f75b8c6063",
          "start": 19,
          "end": 35,
          "text": "site-51383361-05"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-1d3d255692e96d8dccb0656d1098c38f",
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
        "option": "option-f2cbfbfc6a30c4f15281d422ea52fd71",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b.",
        "distractor_check": null
      },
      {
        "option": "option-c4e951773486e3c964f5b3018b40e7aa",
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
        "option": "option-a2bf81aff9704011eaba9c48e360f4ef",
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
    "author_answer": "option-f2cbfbfc6a30c4f15281d422ea52fd71",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-8faab66ff134187f7ec93ce5b103602d",
    "answer": "option-c4e951773486e3c964f5b3018b40e7aa",
    "evidence": {
      "anchors": [
        {
          "id": "span-cab1ff73804507d829aa35993ee8baaf",
          "passage_id": "passage-3d812456a434529e16691697dc18b199",
          "paragraph_id": "para-89c9c0fa3441cc9a5d64193f51252edf",
          "start": 19,
          "end": 35,
          "text": "site-51383361-06"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-1d3d255692e96d8dccb0656d1098c38f",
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
        "option": "option-f2cbfbfc6a30c4f15281d422ea52fd71",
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
        "option": "option-c4e951773486e3c964f5b3018b40e7aa",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c.",
        "distractor_check": null
      },
      {
        "option": "option-a2bf81aff9704011eaba9c48e360f4ef",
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
    "author_answer": "option-c4e951773486e3c964f5b3018b40e7aa",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-5f45034223400a6112d28a16029ed33d",
    "answer": "option-a2bf81aff9704011eaba9c48e360f4ef",
    "evidence": {
      "anchors": [
        {
          "id": "span-8a91cb38e616044f9f7a883097e1ec17",
          "passage_id": "passage-3d812456a434529e16691697dc18b199",
          "paragraph_id": "para-d641ae9972b6d71af8a18df038121e26",
          "start": 19,
          "end": 35,
          "text": "site-51383361-07"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-1d3d255692e96d8dccb0656d1098c38f",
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
        "option": "option-f2cbfbfc6a30c4f15281d422ea52fd71",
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
        "option": "option-c4e951773486e3c964f5b3018b40e7aa",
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
        "option": "option-a2bf81aff9704011eaba9c48e360f4ef",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d.",
        "distractor_check": null
      }
    ],
    "synthesis": null,
    "author_answer": "option-a2bf81aff9704011eaba9c48e360f4ef",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-7c790eaf3fe1045c21a4ca07c243aa20",
    "answer": "option-ac2b5d862abac9dc6b8ec30764b85c47",
    "evidence": {
      "anchors": [
        {
          "id": "span-fa19566764dfcea3cd679566d7c59bc9",
          "passage_id": "passage-3d812456a434529e16691697dc18b199",
          "paragraph_id": "para-bce60fa0a0916e4c83e59b325b6dcbee",
          "start": 19,
          "end": 35,
          "text": "site-51383361-08"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-ac2b5d862abac9dc6b8ec30764b85c47",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a.",
        "distractor_check": null
      },
      {
        "option": "option-4b0418626f23736191d003dcb2a95eaa",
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
        "option": "option-a41a8187de6b9b057455dabf6f0d1698",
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
        "option": "option-1a4764e2343caf8730cd5f4fb3b4df64",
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
    "author_answer": "option-ac2b5d862abac9dc6b8ec30764b85c47",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-65971c437a9dfacec0fd09d3fc87eb2c",
    "answer": "option-6dda62c39c49516d97c016fcb71179e3",
    "evidence": {
      "anchors": [
        {
          "id": "span-61e3c5b8efd48e55c1637ca3f9397b49",
          "passage_id": "passage-3d812456a434529e16691697dc18b199",
          "paragraph_id": "para-f2b182cc413f50426c46fea544f617fa",
          "start": 19,
          "end": 35,
          "text": "site-51383361-09"
        },
        {
          "id": "span-8fda0adf8ac33ab9f2acbaed6e76d8b9",
          "passage_id": "passage-3d812456a434529e16691697dc18b199",
          "paragraph_id": "para-229a10b7d8ddd490ba9a6d96453bc7d5",
          "start": 0,
          "end": 78,
          "text": "The register lists site-51383361-00, site-51383361-01, site-51383361-alternate"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-6dda62c39c49516d97c016fcb71179e3",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a.",
        "distractor_check": null
      },
      {
        "option": "option-a6c783ac16a1dd02ecf2c0c48999caf7",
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
        "option": "option-d19a25fcaf4a86bbb0258b2d12035851",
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
        "option": "option-1969db5fe48004d70ffd80b6465d255f",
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
          "paragraph": "para-f2b182cc413f50426c46fea544f617fa",
          "contribution": "Synthetic contribution from j."
        },
        {
          "paragraph": "para-229a10b7d8ddd490ba9a6d96453bc7d5",
          "contribution": "Synthetic contribution from a."
        }
      ],
      "explanation": "Synthetic fixture combines the specified contributions."
    },
    "author_answer": "option-6dda62c39c49516d97c016fcb71179e3",
    "key_agreement": true,
    "evidence_validation": "passed"
  }
]
```

## Reviews

### 2026-12-31 04:16:22 +0330 · review · operation-started

[Event 66](events/000066-20261231-041622+0330-review-operation-started.json)

```
{
  "module_id": "fb5b5590-3b65-4da4-a1a4-4f68d98744e2",
  "operation": "review",
  "request": {
    "public": {
      "passages": [
        {
          "id": "passage-3d812456a434529e16691697dc18b199",
          "slot": "passage-a",
          "band": "B2",
          "genre": "opinion_article",
          "topic": "public services",
          "purpose": "information_and_argument",
          "title": "site-51383361",
          "paragraphs": [
            {
              "id": "para-229a10b7d8ddd490ba9a6d96453bc7d5",
              "ref": "a",
              "text": "The register lists site-51383361-00, site-51383361-01, site-51383361-alternate. 784351: People agreed to keep detailed records and come back before the end of the month. 48589: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 1425180: Several neighbours hoped to share the equipment, although the old timetable made that hard. 1015625 9379819 404557 8804673 9619077 177209 3886268 9872314 9913004 223986 2237763 6594086 707396 353454 7442749"
            },
            {
              "id": "para-7afccee333f52127857901fad5a947cd",
              "ref": "b",
              "text": "The register lists site-51383361-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 9781643: The new assistant was patient with callers and always let them explain what had happened. 6067062: After lunch, visitors could examine the notes next to the window near the staircase. 8283220: At first, the application arrived in a sealed envelope that someone left by the main door. 2379122"
            },
            {
              "id": "para-27a318d9a44e13838729d00ea0e704f9",
              "ref": "c",
              "text": "The register lists site-51383361-02. 1179232: One director worried that changing the entrance would make the building harder to find. 8434263: People agreed to keep detailed records and come back before the end of the month. 6091996: One director worried that changing the entrance would make the building harder to find. 6767155: When the rain stopped, the younger volunteers carried every box back inside. 5649411 9209424 4455763 9484133 751717"
            },
            {
              "id": "para-0ec9abb525e7247b1bf382758d61d7e0",
              "ref": "d",
              "text": "The register lists site-51383361-03. 8473401: When the rain stopped, the younger volunteers carried every box back inside. 291090: Once the shelves were empty, people brought the books down to the tram stop together. 6886867: The manager cancelled the appointment and put the newspapers back on their original shelf. 4561115: Once the shelves were empty, people brought the books down to the tram stop together. 408186 8088229 1040660 3201498"
            },
            {
              "id": "para-f059ce04dfc8e49c9b94e09a2e9b830a",
              "ref": "e",
              "text": "The register lists site-51383361-04. 8922683: The group met without a formal chair, since nobody had offered to lead the discussion. 2400308: After lunch, visitors could examine the notes next to the window near the staircase. 3300667: Several neighbours hoped to share the equipment, although the old timetable made that hard. 4099087: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 3119584 202411"
            },
            {
              "id": "para-9a0ba1ac701d71cff8eb67f75b8c6063",
              "ref": "f",
              "text": "The register lists site-51383361-05. 225224: Older visitors wanted a bench beside the water so they could rest during the walk. 6378262: One director worried that changing the entrance would make the building harder to find. 2766441: One director worried that changing the entrance would make the building harder to find. 9552723: At first, the application arrived in a sealed envelope that someone left by the main door. 3231725"
            },
            {
              "id": "para-89c9c0fa3441cc9a5d64193f51252edf",
              "ref": "g",
              "text": "The register lists site-51383361-06. 8977614: Older visitors wanted a bench beside the water so they could rest during the walk. 5167775: The night staff disagreed with the decision and asked the director to leave the gate open. 9436226: The manager cancelled the appointment and put the newspapers back on their original shelf. 3523876 8608047 3324577 9368884 3396377 3457938 9717100 3125293 3088892 2322078 3213579 6910206 7878340 3249558 8303234 905839"
            },
            {
              "id": "para-d641ae9972b6d71af8a18df038121e26",
              "ref": "h",
              "text": "The register lists site-51383361-07. 3783742: Once the shelves were empty, people brought the books down to the tram stop together. 6837458: The manager cancelled the appointment and put the newspapers back on their original shelf. 729913: The group met without a formal chair, since nobody had offered to lead the discussion. 2522483 1529068 1653905 3834062 8430408 979795 8962907 4515227 9315372 5148929 1366674 2538046 9222208 5604400 5428963 7474659 4143691"
            },
            {
              "id": "para-bce60fa0a0916e4c83e59b325b6dcbee",
              "ref": "i",
              "text": "The register lists site-51383361-08. 2184147: When the rain stopped, the younger volunteers carried every box back inside. 3647802: At first, the application arrived in a sealed envelope that someone left by the main door. 3997040: The manager cancelled the appointment and put the newspapers back on their original shelf. 5660876: Several neighbours hoped to share the equipment, although the old timetable made that hard. 8466887 6078694 8858559 1549981"
            },
            {
              "id": "para-f2b182cc413f50426c46fea544f617fa",
              "ref": "j",
              "text": "The register lists site-51383361-09. 1496972: The manager cancelled the appointment and put the newspapers back on their original shelf. 7136774: The manager cancelled the appointment and put the newspapers back on their original shelf. 5110747: Several neighbours hoped to share the equipment, although the old timetable made that hard. 4650284: The group met without a formal chair, since nobody had offered to lead the discussion. 4378645 1079501 2625646"
            },
            {
              "id": "para-30b935fcd19e7f0746aaf5b364ab8ea8",
              "ref": "k",
              "text": "The register lists site-51383361-10. 8535843: Older visitors wanted a bench beside the water so they could rest during the walk. 6589794: People agreed to keep detailed records and come back before the end of the month. 6953783: When the rain stopped, the younger volunteers carried every box back inside. 2477523: Before the holidays, the committee asked residents to write one observation on a postcard. 7560116 3698470 9179519 6589685"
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
              "text": "[a1] The register lists site-51383361-00, site-51383361-01, site-51383361-alternate. [a2] 784351: People agreed to keep detailed records and come back before the end of the month. [a3] 48589: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. [a4] 1425180: Several neighbours hoped to share the equipment, although the old timetable made that hard. [a5] 1015625 9379819 404557 8804673 9619077 177209 3886268 9872314 9913004 223986 2237763 6594086 707396 353454 7442749"
            },
            {
              "ref": "b",
              "text": "[b1] The register lists site-51383361-03. [b2] It is open. [b3] The cabinet and the ledger are locked, and the noticeboard is covered. [b4] 9781643: The new assistant was patient with callers and always let them explain what had happened. [b5] 6067062: After lunch, visitors could examine the notes next to the window near the staircase. [b6] 8283220: At first, the application arrived in a sealed envelope that someone left by the main door. [b7] 2379122"
            },
            {
              "ref": "c",
              "text": "[c1] The register lists site-51383361-02. [c2] 1179232: One director worried that changing the entrance would make the building harder to find. [c3] 8434263: People agreed to keep detailed records and come back before the end of the month. [c4] 6091996: One director worried that changing the entrance would make the building harder to find. [c5] 6767155: When the rain stopped, the younger volunteers carried every box back inside. [c6] 5649411 9209424 4455763 9484133 751717"
            },
            {
              "ref": "d",
              "text": "[d1] The register lists site-51383361-03. [d2] 8473401: When the rain stopped, the younger volunteers carried every box back inside. [d3] 291090: Once the shelves were empty, people brought the books down to the tram stop together. [d4] 6886867: The manager cancelled the appointment and put the newspapers back on their original shelf. [d5] 4561115: Once the shelves were empty, people brought the books down to the tram stop together. [d6] 408186 8088229 1040660 3201498"
            },
            {
              "ref": "e",
              "text": "[e1] The register lists site-51383361-04. [e2] 8922683: The group met without a formal chair, since nobody had offered to lead the discussion. [e3] 2400308: After lunch, visitors could examine the notes next to the window near the staircase. [e4] 3300667: Several neighbours hoped to share the equipment, although the old timetable made that hard. [e5] 4099087: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. [e6] 3119584 202411"
            },
            {
              "ref": "f",
              "text": "[f1] The register lists site-51383361-05. [f2] 225224: Older visitors wanted a bench beside the water so they could rest during the walk. [f3] 6378262: One director worried that changing the entrance would make the building harder to find. [f4] 2766441: One director worried that changing the entrance would make the building harder to find. [f5] 9552723: At first, the application arrived in a sealed envelope that someone left by the main door. [f6] 3231725"
            },
            {
              "ref": "g",
              "text": "[g1] The register lists site-51383361-06. [g2] 8977614: Older visitors wanted a bench beside the water so they could rest during the walk. [g3] 5167775: The night staff disagreed with the decision and asked the director to leave the gate open. [g4] 9436226: The manager cancelled the appointment and put the newspapers back on their original shelf. [g5] 3523876 8608047 3324577 9368884 3396377 3457938 9717100 3125293 3088892 2322078 3213579 6910206 7878340 3249558 8303234 905839"
            },
            {
              "ref": "h",
              "text": "[h1] The register lists site-51383361-07. [h2] 3783742: Once the shelves were empty, people brought the books down to the tram stop together. [h3] 6837458: The manager cancelled the appointment and put the newspapers back on their original shelf. [h4] 729913: The group met without a formal chair, since nobody had offered to lead the discussion. [h5] 2522483 1529068 1653905 3834062 8430408 979795 8962907 4515227 9315372 5148929 1366674 2538046 9222208 5604400 5428963 7474659 4143691"
            },
            {
              "ref": "i",
              "text": "[i1] The register lists site-51383361-08. [i2] 2184147: When the rain stopped, the younger volunteers carried every box back inside. [i3] 3647802: At first, the application arrived in a sealed envelope that someone left by the main door. [i4] 3997040: The manager cancelled the appointment and put the newspapers back on their original shelf. [i5] 5660876: Several neighbours hoped to share the equipment, although the old timetable made that hard. [i6] 8466887 6078694 8858559 1549981"
            },
            {
              "ref": "j",
              "text": "[j1] The register lists site-51383361-09. [j2] 1496972: The manager cancelled the appointment and put the newspapers back on their original shelf. [j3] 7136774: The manager cancelled the appointment and put the newspapers back on their original shelf. [j4] 5110747: Several neighbours hoped to share the equipment, although the old timetable made that hard. [j5] 4650284: The group met without a formal chair, since nobody had offered to lead the discussion. [j6] 4378645 1079501 2625646"
            },
            {
              "ref": "k",
              "text": "[k1] The register lists site-51383361-10. [k2] 8535843: Older visitors wanted a bench beside the water so they could rest during the walk. [k3] 6589794: People agreed to keep detailed records and come back before the end of the month. [k4] 6953783: When the rain stopped, the younger volunteers carried every box back inside. [k5] 2477523: Before the holidays, the committee asked residents to write one observation on a postcard. [k6] 7560116 3698470 9179519 6589685"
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
            "k5",
            "k6"
          ],
          "passage_version": "99a04adec823d88f639c30e153bb411819ccc806d40debf0e76c2603ac4ec6e7"
        }
      ],
      "questions": [
        {
          "id": "unit-07e8a478abffc88ffb57a543a2baa58b",
          "slot": "q-a-1",
          "family": "SHORT_ANSWER",
          "prompt": "What site-51383361 detail appears at number 1?",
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
          "id": "unit-8bd115fc91fae8c8c27b3211d05db1cd",
          "slot": "q-a-2",
          "family": "VOCABULARY_IN_CONTEXT",
          "prompt": "What site-51383361 detail appears at number 3?",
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
              "ref": "c",
              "text": "Detail 3 choice c"
            },
            {
              "ref": "d",
              "text": "Detail 3 choice d"
            }
          ],
          "reading_scope": {
            "mode": "contextual",
            "paragraph_refs": []
          }
        },
        {
          "id": "unit-537b088e6061f063ab4a72552cef15c3",
          "slot": "q-a-3",
          "family": "REFERENCE_IDENTIFICATION",
          "prompt": "In paragraph B, what does “It” refer to?",
          "competency": "R06",
          "passage": "passage-a",
          "difficulty": "A2",
          "options": [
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
            },
            {
              "ref": "b",
              "text": "The cabinet"
            }
          ],
          "expression": {
            "paragraph": "b",
            "text": "It",
            "highlighted_paragraph": "The register lists site-51383361-03. <u>It</u> is open. The cabinet and the ledger are locked, and the noticeboard is covered. 9781643: The new assistant was patient with callers and always let them explain what had happened. 6067062: After lunch, visitors could examine the notes next to the window near the staircase. 8283220: At first, the application arrived in a sealed envelope that someone left by the main door. 2379122"
          },
          "reading_scope": {
            "mode": "target_and_antecedent",
            "paragraph_refs": []
          }
        },
        {
          "id": "unit-c282bf7ff9a0259fe188da57e80bdd09",
          "slot": "q-a-4",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-51383361 detail appears at number 5?",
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
          "id": "unit-318a2d17b1df5c8b57393a02cd21b225",
          "slot": "q-a-5",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-51383361 detail appears at number 6?",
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
          "id": "unit-8faab66ff134187f7ec93ce5b103602d",
          "slot": "q-a-6",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-51383361 detail appears at number 7?",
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
          "id": "unit-5f45034223400a6112d28a16029ed33d",
          "slot": "q-a-7",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-51383361 detail appears at number 8?",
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
          "id": "unit-7c790eaf3fe1045c21a4ca07c243aa20",
          "slot": "q-a-8",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-51383361 detail appears at number 9?",
          "competency": "R07",
          "passage": "passage-a",
          "difficulty": "C1",
          "options": [
            {
              "ref": "d",
              "text": "Detail 9 choice d"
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
          "id": "unit-65971c437a9dfacec0fd09d3fc87eb2c",
          "slot": "q-a-9",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-51383361 detail appears at number 10?",
          "competency": "R09",
          "passage": "passage-a",
          "difficulty": "C2",
          "options": [
            {
              "ref": "d",
              "text": "Detail 10 choice d"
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
              "ref": "c",
              "text": "Detail 10 choice c"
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

### 2026-12-31 04:16:22 +0330 · review · decoded-response

[Event 67](events/000067-20261231-041622+0330-review-decoded-response.json)

```
{
  "units": [
    {
      "family": "SHORT_ANSWER",
      "question": "q-a-1",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "site-51383361-00",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-51383361-00",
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
            "text": "site-51383361-02",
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
            "text": "site-51383361-04",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "g",
            "text": "The register lists site-51383361-06",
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
            "text": "site-51383361-05",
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
            "text": "site-51383361-06",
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
            "text": "site-51383361-07",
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
            "text": "site-51383361-08",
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
            "text": "site-51383361-09",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "a",
            "text": "The register lists site-51383361-00, site-51383361-01, site-51383361-alternate",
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

### 2026-12-31 04:16:22 +0330 · review · normalized-response

[Event 68](events/000068-20261231-041622+0330-review-normalized-response.json)

```
{
  "units": [
    {
      "family": "SHORT_ANSWER",
      "question": "q-a-1",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "site-51383361-00",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-51383361-00",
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
            "text": "site-51383361-02",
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
            "text": "site-51383361-04",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "g",
            "text": "The register lists site-51383361-06",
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
            "text": "site-51383361-05",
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
            "text": "site-51383361-06",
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
            "text": "site-51383361-07",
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
            "text": "site-51383361-08",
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
            "text": "site-51383361-09",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "a",
            "text": "The register lists site-51383361-00, site-51383361-01, site-51383361-alternate",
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

### 2026-12-31 04:16:22 +0330 · review · validated-response

[Event 69](events/000069-20261231-041622+0330-review-validated-response.json)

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
      "answer": "site-51383361-00",
      "equivalent_answers": [],
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-51383361-00",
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
            "text": "site-51383361-02",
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
            "text": "site-51383361-04",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "g",
            "text": "The register lists site-51383361-06",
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
            "text": "site-51383361-05",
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
            "text": "site-51383361-06",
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
            "text": "site-51383361-07",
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
            "text": "site-51383361-08",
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
            "text": "site-51383361-09",
            "sentence_id": null,
            "context": null
          },
          {
            "paragraph": "a",
            "text": "The register lists site-51383361-00, site-51383361-01, site-51383361-alternate",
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

### 2026-12-31 04:16:22 +0330 · review · canonical-review

[Event 72](events/000072-20261231-041622+0330-review-canonical-review.json)

```
{
  "contract_id": "reading-module-review",
  "contract_version": "2.6.0",
  "units": [
    {
      "unit_id": "unit-07e8a478abffc88ffb57a543a2baa58b",
      "answer": "site-51383361-00",
      "evidence": {
        "anchors": [
          {
            "id": "span-3044a36e2d5da3ecf643029c320c2a2e",
            "passage_id": "passage-3d812456a434529e16691697dc18b199",
            "paragraph_id": "para-229a10b7d8ddd490ba9a6d96453bc7d5",
            "start": 19,
            "end": 35,
            "text": "site-51383361-00"
          }
        ],
        "searched_paragraph_ids": [],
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
      "unit_id": "unit-8bd115fc91fae8c8c27b3211d05db1cd",
      "answer": "option-7453f24ab382320601f79e9e48788143",
      "evidence": {
        "anchors": [
          {
            "id": "span-1a73a55ec34b6431e42cd1f711b09af8",
            "passage_id": "passage-3d812456a434529e16691697dc18b199",
            "paragraph_id": "para-27a318d9a44e13838729d00ea0e704f9",
            "start": 19,
            "end": 35,
            "text": "site-51383361-02"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-7453f24ab382320601f79e9e48788143",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a.",
          "distractor_check": null
        },
        {
          "option": "option-3b5ffd8595c10bbd4ccb0a383b9551b0",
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
          "option": "option-a5115cffc0ed942e028581b1c5c1c894",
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
          "option": "option-be75e7ae3ad659de57d15e2fb652988d",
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
      "unit_id": "unit-537b088e6061f063ab4a72552cef15c3",
      "answer": "option-a0355deb223488e6dce4da3f78f0ec03",
      "evidence": {
        "anchors": [
          {
            "id": "expression-71f462ea0856ddb0645e93ad7ce6f4ee",
            "passage_id": "passage-3d812456a434529e16691697dc18b199",
            "paragraph_id": "para-7afccee333f52127857901fad5a947cd",
            "start": 37,
            "end": 39,
            "text": "It"
          },
          {
            "id": "option-a0355deb223488e6dce4da3f78f0ec03",
            "passage_id": "passage-3d812456a434529e16691697dc18b199",
            "paragraph_id": "para-7afccee333f52127857901fad5a947cd",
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
          "option": "option-a0355deb223488e6dce4da3f78f0ec03",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a.",
          "distractor_check": null
        },
        {
          "option": "option-ebeebc746dc4b6bf13176ff3f24f183b",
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
          "option": "option-b81851669d4950b77702b7f0e13139b4",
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
          "option": "option-15c73f5ccf4e611075b1c128e8d5dba0",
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
      "unit_id": "unit-c282bf7ff9a0259fe188da57e80bdd09",
      "answer": "option-e5214b5a7d430bfeba38d36490272dd9",
      "evidence": {
        "anchors": [
          {
            "id": "span-7aa36cbfc95b0b2b3206c1ad32aea267",
            "passage_id": "passage-3d812456a434529e16691697dc18b199",
            "paragraph_id": "para-f059ce04dfc8e49c9b94e09a2e9b830a",
            "start": 19,
            "end": 35,
            "text": "site-51383361-04"
          },
          {
            "id": "span-8a7c2979c1e8f6ad696a624b32f8482a",
            "passage_id": "passage-3d812456a434529e16691697dc18b199",
            "paragraph_id": "para-89c9c0fa3441cc9a5d64193f51252edf",
            "start": 0,
            "end": 35,
            "text": "The register lists site-51383361-06"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-e5214b5a7d430bfeba38d36490272dd9",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a.",
          "distractor_check": null
        },
        {
          "option": "option-0dabac8aceac3508c05d9512656d8510",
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
          "option": "option-d22cce4f2e5c0c3792490ad961a04c19",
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
          "option": "option-a58611214761572f33506ee3df6250b3",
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
      "unit_id": "unit-318a2d17b1df5c8b57393a02cd21b225",
      "answer": "option-f2cbfbfc6a30c4f15281d422ea52fd71",
      "evidence": {
        "anchors": [
          {
            "id": "span-d3290d87cc7e00e346a7b743214cd2d8",
            "passage_id": "passage-3d812456a434529e16691697dc18b199",
            "paragraph_id": "para-9a0ba1ac701d71cff8eb67f75b8c6063",
            "start": 19,
            "end": 35,
            "text": "site-51383361-05"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-1d3d255692e96d8dccb0656d1098c38f",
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
          "option": "option-f2cbfbfc6a30c4f15281d422ea52fd71",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b.",
          "distractor_check": null
        },
        {
          "option": "option-c4e951773486e3c964f5b3018b40e7aa",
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
          "option": "option-a2bf81aff9704011eaba9c48e360f4ef",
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
      "unit_id": "unit-8faab66ff134187f7ec93ce5b103602d",
      "answer": "option-c4e951773486e3c964f5b3018b40e7aa",
      "evidence": {
        "anchors": [
          {
            "id": "span-cab1ff73804507d829aa35993ee8baaf",
            "passage_id": "passage-3d812456a434529e16691697dc18b199",
            "paragraph_id": "para-89c9c0fa3441cc9a5d64193f51252edf",
            "start": 19,
            "end": 35,
            "text": "site-51383361-06"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-1d3d255692e96d8dccb0656d1098c38f",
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
          "option": "option-f2cbfbfc6a30c4f15281d422ea52fd71",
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
          "option": "option-c4e951773486e3c964f5b3018b40e7aa",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c.",
          "distractor_check": null
        },
        {
          "option": "option-a2bf81aff9704011eaba9c48e360f4ef",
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
      "unit_id": "unit-5f45034223400a6112d28a16029ed33d",
      "answer": "option-a2bf81aff9704011eaba9c48e360f4ef",
      "evidence": {
        "anchors": [
          {
            "id": "span-8a91cb38e616044f9f7a883097e1ec17",
            "passage_id": "passage-3d812456a434529e16691697dc18b199",
            "paragraph_id": "para-d641ae9972b6d71af8a18df038121e26",
            "start": 19,
            "end": 35,
            "text": "site-51383361-07"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-1d3d255692e96d8dccb0656d1098c38f",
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
          "option": "option-f2cbfbfc6a30c4f15281d422ea52fd71",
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
          "option": "option-c4e951773486e3c964f5b3018b40e7aa",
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
          "option": "option-a2bf81aff9704011eaba9c48e360f4ef",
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
      "unit_id": "unit-7c790eaf3fe1045c21a4ca07c243aa20",
      "answer": "option-ac2b5d862abac9dc6b8ec30764b85c47",
      "evidence": {
        "anchors": [
          {
            "id": "span-fa19566764dfcea3cd679566d7c59bc9",
            "passage_id": "passage-3d812456a434529e16691697dc18b199",
            "paragraph_id": "para-bce60fa0a0916e4c83e59b325b6dcbee",
            "start": 19,
            "end": 35,
            "text": "site-51383361-08"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-ac2b5d862abac9dc6b8ec30764b85c47",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a.",
          "distractor_check": null
        },
        {
          "option": "option-4b0418626f23736191d003dcb2a95eaa",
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
          "option": "option-a41a8187de6b9b057455dabf6f0d1698",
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
          "option": "option-1a4764e2343caf8730cd5f4fb3b4df64",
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
      "unit_id": "unit-65971c437a9dfacec0fd09d3fc87eb2c",
      "answer": "option-6dda62c39c49516d97c016fcb71179e3",
      "evidence": {
        "anchors": [
          {
            "id": "span-61e3c5b8efd48e55c1637ca3f9397b49",
            "passage_id": "passage-3d812456a434529e16691697dc18b199",
            "paragraph_id": "para-f2b182cc413f50426c46fea544f617fa",
            "start": 19,
            "end": 35,
            "text": "site-51383361-09"
          },
          {
            "id": "span-8fda0adf8ac33ab9f2acbaed6e76d8b9",
            "passage_id": "passage-3d812456a434529e16691697dc18b199",
            "paragraph_id": "para-229a10b7d8ddd490ba9a6d96453bc7d5",
            "start": 0,
            "end": 78,
            "text": "The register lists site-51383361-00, site-51383361-01, site-51383361-alternate"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-6dda62c39c49516d97c016fcb71179e3",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a.",
          "distractor_check": null
        },
        {
          "option": "option-a6c783ac16a1dd02ecf2c0c48999caf7",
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
          "option": "option-d19a25fcaf4a86bbb0258b2d12035851",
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
          "option": "option-1969db5fe48004d70ffd80b6465d255f",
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
            "paragraph": "para-f2b182cc413f50426c46fea544f617fa",
            "contribution": "Synthetic contribution from j."
          },
          {
            "paragraph": "para-229a10b7d8ddd490ba9a6d96453bc7d5",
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
      "unit_id": "unit-07e8a478abffc88ffb57a543a2baa58b",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-8bd115fc91fae8c8c27b3211d05db1cd",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-537b088e6061f063ab4a72552cef15c3",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-c282bf7ff9a0259fe188da57e80bdd09",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-318a2d17b1df5c8b57393a02cd21b225",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-8faab66ff134187f7ec93ce5b103602d",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-5f45034223400a6112d28a16029ed33d",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-7c790eaf3fe1045c21a4ca07c243aa20",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-65971c437a9dfacec0fd09d3fc87eb2c",
      "source": "reviewer_selected"
    }
  ]
}
```

### 2026-12-31 04:16:22 +0330 · review · question-dependencies

[Event 73](events/000073-20261231-041622+0330-review-question-dependencies.json)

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
  "completed": "2026-12-31 04:16:23 +0330",
  "last_completed_stage": "approval",
  "final_rejection_reason": "Not available",
  "retry_number": 0,
  "recovery_count": 0,
  "inference_operations_started": 8,
  "generation_started_at": "2026-12-31T00:46:19.911256Z",
  "generation_completed_at": "2026-12-31T00:46:23.027764Z",
  "generation_duration_ms": 3106,
  "generation_duration_seconds": 3.106,
  "reason": null,
  "chain_operations": 8,
  "elapsed_ms": 3277,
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
