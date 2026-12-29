# Reading attempt

## Attempt overview

Created 2026-12-28 19:55:58 +0330 (Asia/Tehran). Noted status: approved.

```
{
  "logging_schema_version": 1,
  "attempt_id": "66f71613-bfd7-4dbe-92fe-2c26435040f6",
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

### 2026-12-28 19:55:59 +0330 · configuration · allocation-resolved

[Event 2](events/000002-20261228-195559+0330-configuration-allocation-resolved.json)

```
{
  "module_id": "1394a893-95c1-4251-9ae7-0ef78568250c",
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
    "deadline_at": "2026-12-28T16:40:59.396440+00:00"
  }
}
```

### 2026-12-28 19:56:00 +0330 · configuration · allocation-resolved

[Event 35](events/000035-20261228-195600+0330-configuration-allocation-resolved.json)

```
{
  "module_id": "a6cbc6ef-3fa0-48fd-bf15-3caddf267665",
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
    "deadline_at": "2026-12-28T16:40:59.396440+00:00"
  }
}
```

## Passage generation

### 2026-12-28 19:55:59 +0330 · passage · operation-started

[Event 4](events/000004-20261228-195559+0330-passage-operation-started.json)

```
{
  "module_id": "1394a893-95c1-4251-9ae7-0ef78568250c",
  "operation": "generate",
  "request": {
    "_candidate_id": "1394a893-95c1-4251-9ae7-0ef78568250c",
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

### 2026-12-28 19:55:59 +0330 · passage · decoded-response

[Event 5](events/000005-20261228-195559+0330-passage-decoded-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "site-65818177",
      "paragraphs": [
        {
          "ref": "a",
          "text": "The register lists site-65818177-00, site-65818177-01, site-65818177-09. 986604: Once the shelves were empty, people brought the books down to the tram stop together. 9432511: At first, the application arrived in a sealed envelope that someone left by the main door. 8415569: Older visitors wanted a bench beside the water so they could rest during the walk. 533711: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3301462 5752411 9558619 6798339 480510"
        },
        {
          "ref": "b",
          "text": "The register lists site-65818177-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 5463159: The manager cancelled the appointment and put the newspapers back on their original shelf. 4493789: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3646854: The manager cancelled the appointment and put the newspapers back on their original shelf. 9605874 4151418 5641700 1638814 5497991 8006079 5439584 4480577 6494589 8426356 8188166. An inspector visited the archive. She checked the seals."
        },
        {
          "ref": "c",
          "text": "The register lists site-65818177-02. 5487485: After lunch, visitors could examine the notes next to the window near the staircase. 1643011: When the rain stopped, the younger volunteers carried every box back inside. 3676039: After lunch, visitors could examine the notes next to the window near the staircase. 8911452: During the second visit, each child received a card with a picture of the garden. 5375947 946089 242181 1889070 1589357 2612391 4541466 6673251 4940903 4488601 2292582 8397426"
        },
        {
          "ref": "d",
          "text": "The register lists site-65818177-03. 8170826: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 1576902: During the second visit, each child received a card with a picture of the garden. 5211121: The new assistant was patient with callers and always let them explain what had happened. 2080848: During the second visit, each child received a card with a picture of the garden. 3741008 1445276 8140302 6188723 5237993 4840278 4768806"
        },
        {
          "ref": "e",
          "text": "The register lists site-65818177-04. 9223591: A month earlier, these changes would have seemed impossible to everyone in the room. 5278471: Older visitors wanted a bench beside the water so they could rest during the walk. 6300613: When the rain stopped, the younger volunteers carried every box back inside. 4138584: One director worried that changing the entrance would make the building harder to find. 6808321 6754115 2983322 1617469 9985649 9105928 5403651 978284 8854378 1303768 6678795 894963"
        },
        {
          "ref": "f",
          "text": "The register lists site-65818177-05. 7708494: The manager cancelled the appointment and put the newspapers back on their original shelf. 9338950: Several neighbours hoped to share the equipment, although the old timetable made that hard. 977064: The group met without a formal chair, since nobody had offered to lead the discussion. 8535362: One director worried that changing the entrance would make the building harder to find. 4274204 9758173 7625929 1826113 7898803 6769021 9057350 8995124 4008310 7236670"
        },
        {
          "ref": "g",
          "text": "The register lists site-65818177-06. 5025904: Once the shelves were empty, people brought the books down to the tram stop together. 2053116: The night staff disagreed with the decision and asked the director to leave the gate open. 206705: The new assistant was patient with callers and always let them explain what had happened. 1223154: People agreed to keep detailed records and come back before the end of the month. 3353251 4714968 2200760 9984759 6559984 2193747"
        },
        {
          "ref": "h",
          "text": "The register lists site-65818177-07. 4457082: People agreed to keep detailed records and come back before the end of the month. 7625104: Several neighbours hoped to share the equipment, although the old timetable made that hard. 1572849: One director worried that changing the entrance would make the building harder to find. 4330311: One director worried that changing the entrance would make the building harder to find. 4483063 6025600 5737911 9496432 8092784 5876277 3756888 9689906 7470545 1623785"
        },
        {
          "ref": "i",
          "text": "The register lists site-65818177-08. 7804708: Several neighbours hoped to share the equipment, although the old timetable made that hard. 7183442: The new assistant was patient with callers and always let them explain what had happened. 3061557: Several neighbours hoped to share the equipment, although the old timetable made that hard. 7226887: After lunch, visitors could examine the notes next to the window near the staircase. 9229569 1051942 4647526 6066125 9955280 9752166 711566 4936274 775324 6279299"
        }
      ]
    }
  ]
}
```

### 2026-12-28 19:55:59 +0330 · passage · validated-response

[Event 6](events/000006-20261228-195559+0330-passage-validated-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "site-65818177",
      "paragraphs": [
        {
          "ref": "a",
          "text": "The register lists site-65818177-00, site-65818177-01, site-65818177-09. 986604: Once the shelves were empty, people brought the books down to the tram stop together. 9432511: At first, the application arrived in a sealed envelope that someone left by the main door. 8415569: Older visitors wanted a bench beside the water so they could rest during the walk. 533711: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3301462 5752411 9558619 6798339 480510"
        },
        {
          "ref": "b",
          "text": "The register lists site-65818177-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 5463159: The manager cancelled the appointment and put the newspapers back on their original shelf. 4493789: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3646854: The manager cancelled the appointment and put the newspapers back on their original shelf. 9605874 4151418 5641700 1638814 5497991 8006079 5439584 4480577 6494589 8426356 8188166. An inspector visited the archive. She checked the seals."
        },
        {
          "ref": "c",
          "text": "The register lists site-65818177-02. 5487485: After lunch, visitors could examine the notes next to the window near the staircase. 1643011: When the rain stopped, the younger volunteers carried every box back inside. 3676039: After lunch, visitors could examine the notes next to the window near the staircase. 8911452: During the second visit, each child received a card with a picture of the garden. 5375947 946089 242181 1889070 1589357 2612391 4541466 6673251 4940903 4488601 2292582 8397426"
        },
        {
          "ref": "d",
          "text": "The register lists site-65818177-03. 8170826: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 1576902: During the second visit, each child received a card with a picture of the garden. 5211121: The new assistant was patient with callers and always let them explain what had happened. 2080848: During the second visit, each child received a card with a picture of the garden. 3741008 1445276 8140302 6188723 5237993 4840278 4768806"
        },
        {
          "ref": "e",
          "text": "The register lists site-65818177-04. 9223591: A month earlier, these changes would have seemed impossible to everyone in the room. 5278471: Older visitors wanted a bench beside the water so they could rest during the walk. 6300613: When the rain stopped, the younger volunteers carried every box back inside. 4138584: One director worried that changing the entrance would make the building harder to find. 6808321 6754115 2983322 1617469 9985649 9105928 5403651 978284 8854378 1303768 6678795 894963"
        },
        {
          "ref": "f",
          "text": "The register lists site-65818177-05. 7708494: The manager cancelled the appointment and put the newspapers back on their original shelf. 9338950: Several neighbours hoped to share the equipment, although the old timetable made that hard. 977064: The group met without a formal chair, since nobody had offered to lead the discussion. 8535362: One director worried that changing the entrance would make the building harder to find. 4274204 9758173 7625929 1826113 7898803 6769021 9057350 8995124 4008310 7236670"
        },
        {
          "ref": "g",
          "text": "The register lists site-65818177-06. 5025904: Once the shelves were empty, people brought the books down to the tram stop together. 2053116: The night staff disagreed with the decision and asked the director to leave the gate open. 206705: The new assistant was patient with callers and always let them explain what had happened. 1223154: People agreed to keep detailed records and come back before the end of the month. 3353251 4714968 2200760 9984759 6559984 2193747"
        },
        {
          "ref": "h",
          "text": "The register lists site-65818177-07. 4457082: People agreed to keep detailed records and come back before the end of the month. 7625104: Several neighbours hoped to share the equipment, although the old timetable made that hard. 1572849: One director worried that changing the entrance would make the building harder to find. 4330311: One director worried that changing the entrance would make the building harder to find. 4483063 6025600 5737911 9496432 8092784 5876277 3756888 9689906 7470545 1623785"
        },
        {
          "ref": "i",
          "text": "The register lists site-65818177-08. 7804708: Several neighbours hoped to share the equipment, although the old timetable made that hard. 7183442: The new assistant was patient with callers and always let them explain what had happened. 3061557: Several neighbours hoped to share the equipment, although the old timetable made that hard. 7226887: After lunch, visitors could examine the notes next to the window near the staircase. 9229569 1051942 4647526 6066125 9955280 9752166 711566 4936274 775324 6279299"
        }
      ]
    }
  ]
}
```

### 2026-12-28 19:55:59 +0330 · passage · passage-validation

[Event 8](events/000008-20261228-195559+0330-passage-passage-validation.json)

```
{
  "paragraph_words": [
    75,
    84,
    75,
    75,
    75,
    75,
    75,
    75,
    75
  ],
  "passage_words": 684,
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

### 2026-12-28 19:55:59 +0330 · passage · passage-frozen

[Event 18](events/000018-20261228-195559+0330-passage-passage-frozen.json)

```
[
  {
    "slot": "passage-a",
    "title": "site-65818177",
    "paragraphs": [
      {
        "ref": "a",
        "text": "The register lists site-65818177-00, site-65818177-01, site-65818177-09. 986604: Once the shelves were empty, people brought the books down to the tram stop together. 9432511: At first, the application arrived in a sealed envelope that someone left by the main door. 8415569: Older visitors wanted a bench beside the water so they could rest during the walk. 533711: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3301462 5752411 9558619 6798339 480510"
      },
      {
        "ref": "b",
        "text": "The register lists site-65818177-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 5463159: The manager cancelled the appointment and put the newspapers back on their original shelf. 4493789: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3646854: The manager cancelled the appointment and put the newspapers back on their original shelf. 9605874 4151418 5641700 1638814 5497991 8006079 5439584 4480577 6494589 8426356 8188166. An inspector visited the archive. She checked the seals."
      },
      {
        "ref": "c",
        "text": "The register lists site-65818177-02. 5487485: After lunch, visitors could examine the notes next to the window near the staircase. 1643011: When the rain stopped, the younger volunteers carried every box back inside. 3676039: After lunch, visitors could examine the notes next to the window near the staircase. 8911452: During the second visit, each child received a card with a picture of the garden. 5375947 946089 242181 1889070 1589357 2612391 4541466 6673251 4940903 4488601 2292582 8397426"
      },
      {
        "ref": "d",
        "text": "The register lists site-65818177-03. 8170826: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 1576902: During the second visit, each child received a card with a picture of the garden. 5211121: The new assistant was patient with callers and always let them explain what had happened. 2080848: During the second visit, each child received a card with a picture of the garden. 3741008 1445276 8140302 6188723 5237993 4840278 4768806"
      },
      {
        "ref": "e",
        "text": "The register lists site-65818177-04. 9223591: A month earlier, these changes would have seemed impossible to everyone in the room. 5278471: Older visitors wanted a bench beside the water so they could rest during the walk. 6300613: When the rain stopped, the younger volunteers carried every box back inside. 4138584: One director worried that changing the entrance would make the building harder to find. 6808321 6754115 2983322 1617469 9985649 9105928 5403651 978284 8854378 1303768 6678795 894963"
      },
      {
        "ref": "f",
        "text": "The register lists site-65818177-05. 7708494: The manager cancelled the appointment and put the newspapers back on their original shelf. 9338950: Several neighbours hoped to share the equipment, although the old timetable made that hard. 977064: The group met without a formal chair, since nobody had offered to lead the discussion. 8535362: One director worried that changing the entrance would make the building harder to find. 4274204 9758173 7625929 1826113 7898803 6769021 9057350 8995124 4008310 7236670"
      },
      {
        "ref": "g",
        "text": "The register lists site-65818177-06. 5025904: Once the shelves were empty, people brought the books down to the tram stop together. 2053116: The night staff disagreed with the decision and asked the director to leave the gate open. 206705: The new assistant was patient with callers and always let them explain what had happened. 1223154: People agreed to keep detailed records and come back before the end of the month. 3353251 4714968 2200760 9984759 6559984 2193747"
      },
      {
        "ref": "h",
        "text": "The register lists site-65818177-07. 4457082: People agreed to keep detailed records and come back before the end of the month. 7625104: Several neighbours hoped to share the equipment, although the old timetable made that hard. 1572849: One director worried that changing the entrance would make the building harder to find. 4330311: One director worried that changing the entrance would make the building harder to find. 4483063 6025600 5737911 9496432 8092784 5876277 3756888 9689906 7470545 1623785"
      },
      {
        "ref": "i",
        "text": "The register lists site-65818177-08. 7804708: Several neighbours hoped to share the equipment, although the old timetable made that hard. 7183442: The new assistant was patient with callers and always let them explain what had happened. 3061557: Several neighbours hoped to share the equipment, although the old timetable made that hard. 7226887: After lunch, visitors could examine the notes next to the window near the staircase. 9229569 1051942 4647526 6066125 9955280 9752166 711566 4936274 775324 6279299"
      }
    ]
  }
]
```

## Question generation

### 2026-12-28 19:55:59 +0330 · question_feasibility · operation-started

[Event 9](events/000009-20261228-195559+0330-question_feasibility-operation-started.json)

```
{
  "module_id": "1394a893-95c1-4251-9ae7-0ef78568250c",
  "operation": "generate",
  "request": {
    "_candidate_id": "1394a893-95c1-4251-9ae7-0ef78568250c",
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
        "title": "site-65818177",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-65818177-00, site-65818177-01, site-65818177-09. 986604: Once the shelves were empty, people brought the books down to the tram stop together. 9432511: At first, the application arrived in a sealed envelope that someone left by the main door. 8415569: Older visitors wanted a bench beside the water so they could rest during the walk. 533711: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3301462 5752411 9558619 6798339 480510"
          },
          {
            "ref": "b",
            "text": "The register lists site-65818177-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 5463159: The manager cancelled the appointment and put the newspapers back on their original shelf. 4493789: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3646854: The manager cancelled the appointment and put the newspapers back on their original shelf. 9605874 4151418 5641700 1638814 5497991 8006079 5439584 4480577 6494589 8426356 8188166. An inspector visited the archive. She checked the seals."
          },
          {
            "ref": "c",
            "text": "The register lists site-65818177-02. 5487485: After lunch, visitors could examine the notes next to the window near the staircase. 1643011: When the rain stopped, the younger volunteers carried every box back inside. 3676039: After lunch, visitors could examine the notes next to the window near the staircase. 8911452: During the second visit, each child received a card with a picture of the garden. 5375947 946089 242181 1889070 1589357 2612391 4541466 6673251 4940903 4488601 2292582 8397426"
          },
          {
            "ref": "d",
            "text": "The register lists site-65818177-03. 8170826: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 1576902: During the second visit, each child received a card with a picture of the garden. 5211121: The new assistant was patient with callers and always let them explain what had happened. 2080848: During the second visit, each child received a card with a picture of the garden. 3741008 1445276 8140302 6188723 5237993 4840278 4768806"
          },
          {
            "ref": "e",
            "text": "The register lists site-65818177-04. 9223591: A month earlier, these changes would have seemed impossible to everyone in the room. 5278471: Older visitors wanted a bench beside the water so they could rest during the walk. 6300613: When the rain stopped, the younger volunteers carried every box back inside. 4138584: One director worried that changing the entrance would make the building harder to find. 6808321 6754115 2983322 1617469 9985649 9105928 5403651 978284 8854378 1303768 6678795 894963"
          },
          {
            "ref": "f",
            "text": "The register lists site-65818177-05. 7708494: The manager cancelled the appointment and put the newspapers back on their original shelf. 9338950: Several neighbours hoped to share the equipment, although the old timetable made that hard. 977064: The group met without a formal chair, since nobody had offered to lead the discussion. 8535362: One director worried that changing the entrance would make the building harder to find. 4274204 9758173 7625929 1826113 7898803 6769021 9057350 8995124 4008310 7236670"
          },
          {
            "ref": "g",
            "text": "The register lists site-65818177-06. 5025904: Once the shelves were empty, people brought the books down to the tram stop together. 2053116: The night staff disagreed with the decision and asked the director to leave the gate open. 206705: The new assistant was patient with callers and always let them explain what had happened. 1223154: People agreed to keep detailed records and come back before the end of the month. 3353251 4714968 2200760 9984759 6559984 2193747"
          },
          {
            "ref": "h",
            "text": "The register lists site-65818177-07. 4457082: People agreed to keep detailed records and come back before the end of the month. 7625104: Several neighbours hoped to share the equipment, although the old timetable made that hard. 1572849: One director worried that changing the entrance would make the building harder to find. 4330311: One director worried that changing the entrance would make the building harder to find. 4483063 6025600 5737911 9496432 8092784 5876277 3756888 9689906 7470545 1623785"
          },
          {
            "ref": "i",
            "text": "The register lists site-65818177-08. 7804708: Several neighbours hoped to share the equipment, although the old timetable made that hard. 7183442: The new assistant was patient with callers and always let them explain what had happened. 3061557: Several neighbours hoped to share the equipment, although the old timetable made that hard. 7226887: After lunch, visitors could examine the notes next to the window near the staircase. 9229569 1051942 4647526 6066125 9955280 9752166 711566 4936274 775324 6279299"
          }
        ]
      }
    ],
    "passage_version": "328c4a986871d98b217141894c2856db1bb2d50fc2cdeb8ffe40e53b9fb18e4c",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 72,
        "text": "The register lists site-65818177-00, site-65818177-01, site-65818177-09."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 73,
        "end": 166,
        "text": "986604: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 167,
        "end": 266,
        "text": "9432511: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 267,
        "end": 358,
        "text": "8415569: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 359,
        "end": 458,
        "text": "533711: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "a6",
        "paragraph": "a",
        "start": 459,
        "end": 497,
        "text": "3301462 5752411 9558619 6798339 480510"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 36,
        "text": "The register lists site-65818177-03."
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
        "text": "5463159: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 220,
        "end": 320,
        "text": "4493789: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 321,
        "end": 420,
        "text": "3646854: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 421,
        "end": 509,
        "text": "9605874 4151418 5641700 1638814 5497991 8006079 5439584 4480577 6494589 8426356 8188166."
      },
      {
        "id": "b8",
        "paragraph": "b",
        "start": 510,
        "end": 543,
        "text": "An inspector visited the archive."
      },
      {
        "id": "b9",
        "paragraph": "b",
        "start": 544,
        "end": 566,
        "text": "She checked the seals."
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 36,
        "text": "The register lists site-65818177-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 37,
        "end": 130,
        "text": "5487485: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 131,
        "end": 216,
        "text": "1643011: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 217,
        "end": 310,
        "text": "3676039: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 311,
        "end": 401,
        "text": "8911452: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 402,
        "end": 495,
        "text": "5375947 946089 242181 1889070 1589357 2612391 4541466 6673251 4940903 4488601 2292582 8397426"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 36,
        "text": "The register lists site-65818177-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 37,
        "end": 135,
        "text": "8170826: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 136,
        "end": 226,
        "text": "1576902: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 227,
        "end": 325,
        "text": "5211121: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 326,
        "end": 416,
        "text": "2080848: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "d6",
        "paragraph": "d",
        "start": 417,
        "end": 472,
        "text": "3741008 1445276 8140302 6188723 5237993 4840278 4768806"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 36,
        "text": "The register lists site-65818177-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 37,
        "end": 130,
        "text": "9223591: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 131,
        "end": 222,
        "text": "5278471: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 223,
        "end": 308,
        "text": "6300613: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 309,
        "end": 405,
        "text": "4138584: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "e6",
        "paragraph": "e",
        "start": 406,
        "end": 499,
        "text": "6808321 6754115 2983322 1617469 9985649 9105928 5403651 978284 8854378 1303768 6678795 894963"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 36,
        "text": "The register lists site-65818177-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 37,
        "end": 136,
        "text": "7708494: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 137,
        "end": 237,
        "text": "9338950: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 238,
        "end": 332,
        "text": "977064: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 333,
        "end": 429,
        "text": "8535362: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "f6",
        "paragraph": "f",
        "start": 430,
        "end": 509,
        "text": "4274204 9758173 7625929 1826113 7898803 6769021 9057350 8995124 4008310 7236670"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 36,
        "text": "The register lists site-65818177-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 37,
        "end": 131,
        "text": "5025904: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 132,
        "end": 231,
        "text": "2053116: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 232,
        "end": 329,
        "text": "206705: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 330,
        "end": 420,
        "text": "1223154: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "start": 421,
        "end": 468,
        "text": "3353251 4714968 2200760 9984759 6559984 2193747"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 36,
        "text": "The register lists site-65818177-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 37,
        "end": 127,
        "text": "4457082: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 128,
        "end": 228,
        "text": "7625104: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 229,
        "end": 325,
        "text": "1572849: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 326,
        "end": 422,
        "text": "4330311: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "start": 423,
        "end": 502,
        "text": "4483063 6025600 5737911 9496432 8092784 5876277 3756888 9689906 7470545 1623785"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 36,
        "text": "The register lists site-65818177-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 37,
        "end": 137,
        "text": "7804708: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 138,
        "end": 236,
        "text": "7183442: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 237,
        "end": 337,
        "text": "3061557: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 338,
        "end": 431,
        "text": "7226887: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "start": 432,
        "end": 509,
        "text": "9229569 1051942 4647526 6066125 9955280 9752166 711566 4936274 775324 6279299"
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

### 2026-12-28 19:55:59 +0330 · question_feasibility · decoded-response

[Event 10](events/000010-20261228-195559+0330-question_feasibility-decoded-response.json)

```
{
  "passage_version": "328c4a986871d98b217141894c2856db1bb2d50fc2cdeb8ffe40e53b9fb18e4c",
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
    },
    {
      "id": "ref-inspector",
      "slot": "q-a-4",
      "reference_type": "pronoun",
      "target": {
        "paragraph": "b",
        "sentence_id": "b9",
        "text": "She"
      },
      "antecedent": {
        "paragraph": "b",
        "sentence_id": "b8",
        "text": "An inspector"
      },
      "context_sentence_ids": [
        "b8",
        "b9"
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

### 2026-12-28 19:55:59 +0330 · question_feasibility · validated-response

[Event 11](events/000011-20261228-195559+0330-question_feasibility-validated-response.json)

```
{
  "passage_version": "328c4a986871d98b217141894c2856db1bb2d50fc2cdeb8ffe40e53b9fb18e4c",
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
    },
    {
      "id": "ref-inspector",
      "slot": "q-a-4",
      "reference_type": "pronoun",
      "target": {
        "paragraph": "b",
        "text": "She",
        "sentence_id": "b9"
      },
      "antecedent": {
        "paragraph": "b",
        "text": "An inspector",
        "sentence_id": "b8"
      },
      "context_sentence_ids": [
        "b8",
        "b9"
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

### 2026-12-28 19:55:59 +0330 · reference_review · operation-started

[Event 13](events/000013-20261228-195559+0330-reference_review-operation-started.json)

```
{
  "module_id": "1394a893-95c1-4251-9ae7-0ef78568250c",
  "operation": "generate",
  "request": {
    "_candidate_id": "1394a893-95c1-4251-9ae7-0ef78568250c",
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
        "title": "site-65818177",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-65818177-00, site-65818177-01, site-65818177-09. 986604: Once the shelves were empty, people brought the books down to the tram stop together. 9432511: At first, the application arrived in a sealed envelope that someone left by the main door. 8415569: Older visitors wanted a bench beside the water so they could rest during the walk. 533711: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3301462 5752411 9558619 6798339 480510"
          },
          {
            "ref": "b",
            "text": "The register lists site-65818177-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 5463159: The manager cancelled the appointment and put the newspapers back on their original shelf. 4493789: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3646854: The manager cancelled the appointment and put the newspapers back on their original shelf. 9605874 4151418 5641700 1638814 5497991 8006079 5439584 4480577 6494589 8426356 8188166. An inspector visited the archive. She checked the seals."
          },
          {
            "ref": "c",
            "text": "The register lists site-65818177-02. 5487485: After lunch, visitors could examine the notes next to the window near the staircase. 1643011: When the rain stopped, the younger volunteers carried every box back inside. 3676039: After lunch, visitors could examine the notes next to the window near the staircase. 8911452: During the second visit, each child received a card with a picture of the garden. 5375947 946089 242181 1889070 1589357 2612391 4541466 6673251 4940903 4488601 2292582 8397426"
          },
          {
            "ref": "d",
            "text": "The register lists site-65818177-03. 8170826: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 1576902: During the second visit, each child received a card with a picture of the garden. 5211121: The new assistant was patient with callers and always let them explain what had happened. 2080848: During the second visit, each child received a card with a picture of the garden. 3741008 1445276 8140302 6188723 5237993 4840278 4768806"
          },
          {
            "ref": "e",
            "text": "The register lists site-65818177-04. 9223591: A month earlier, these changes would have seemed impossible to everyone in the room. 5278471: Older visitors wanted a bench beside the water so they could rest during the walk. 6300613: When the rain stopped, the younger volunteers carried every box back inside. 4138584: One director worried that changing the entrance would make the building harder to find. 6808321 6754115 2983322 1617469 9985649 9105928 5403651 978284 8854378 1303768 6678795 894963"
          },
          {
            "ref": "f",
            "text": "The register lists site-65818177-05. 7708494: The manager cancelled the appointment and put the newspapers back on their original shelf. 9338950: Several neighbours hoped to share the equipment, although the old timetable made that hard. 977064: The group met without a formal chair, since nobody had offered to lead the discussion. 8535362: One director worried that changing the entrance would make the building harder to find. 4274204 9758173 7625929 1826113 7898803 6769021 9057350 8995124 4008310 7236670"
          },
          {
            "ref": "g",
            "text": "The register lists site-65818177-06. 5025904: Once the shelves were empty, people brought the books down to the tram stop together. 2053116: The night staff disagreed with the decision and asked the director to leave the gate open. 206705: The new assistant was patient with callers and always let them explain what had happened. 1223154: People agreed to keep detailed records and come back before the end of the month. 3353251 4714968 2200760 9984759 6559984 2193747"
          },
          {
            "ref": "h",
            "text": "The register lists site-65818177-07. 4457082: People agreed to keep detailed records and come back before the end of the month. 7625104: Several neighbours hoped to share the equipment, although the old timetable made that hard. 1572849: One director worried that changing the entrance would make the building harder to find. 4330311: One director worried that changing the entrance would make the building harder to find. 4483063 6025600 5737911 9496432 8092784 5876277 3756888 9689906 7470545 1623785"
          },
          {
            "ref": "i",
            "text": "The register lists site-65818177-08. 7804708: Several neighbours hoped to share the equipment, although the old timetable made that hard. 7183442: The new assistant was patient with callers and always let them explain what had happened. 3061557: Several neighbours hoped to share the equipment, although the old timetable made that hard. 7226887: After lunch, visitors could examine the notes next to the window near the staircase. 9229569 1051942 4647526 6066125 9955280 9752166 711566 4936274 775324 6279299"
          }
        ]
      }
    ],
    "passage_version": "328c4a986871d98b217141894c2856db1bb2d50fc2cdeb8ffe40e53b9fb18e4c",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 72,
        "text": "The register lists site-65818177-00, site-65818177-01, site-65818177-09."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 73,
        "end": 166,
        "text": "986604: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 167,
        "end": 266,
        "text": "9432511: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 267,
        "end": 358,
        "text": "8415569: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 359,
        "end": 458,
        "text": "533711: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "a6",
        "paragraph": "a",
        "start": 459,
        "end": 497,
        "text": "3301462 5752411 9558619 6798339 480510"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 36,
        "text": "The register lists site-65818177-03."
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
        "text": "5463159: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 220,
        "end": 320,
        "text": "4493789: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 321,
        "end": 420,
        "text": "3646854: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 421,
        "end": 509,
        "text": "9605874 4151418 5641700 1638814 5497991 8006079 5439584 4480577 6494589 8426356 8188166."
      },
      {
        "id": "b8",
        "paragraph": "b",
        "start": 510,
        "end": 543,
        "text": "An inspector visited the archive."
      },
      {
        "id": "b9",
        "paragraph": "b",
        "start": 544,
        "end": 566,
        "text": "She checked the seals."
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 36,
        "text": "The register lists site-65818177-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 37,
        "end": 130,
        "text": "5487485: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 131,
        "end": 216,
        "text": "1643011: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 217,
        "end": 310,
        "text": "3676039: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 311,
        "end": 401,
        "text": "8911452: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 402,
        "end": 495,
        "text": "5375947 946089 242181 1889070 1589357 2612391 4541466 6673251 4940903 4488601 2292582 8397426"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 36,
        "text": "The register lists site-65818177-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 37,
        "end": 135,
        "text": "8170826: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 136,
        "end": 226,
        "text": "1576902: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 227,
        "end": 325,
        "text": "5211121: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 326,
        "end": 416,
        "text": "2080848: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "d6",
        "paragraph": "d",
        "start": 417,
        "end": 472,
        "text": "3741008 1445276 8140302 6188723 5237993 4840278 4768806"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 36,
        "text": "The register lists site-65818177-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 37,
        "end": 130,
        "text": "9223591: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 131,
        "end": 222,
        "text": "5278471: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 223,
        "end": 308,
        "text": "6300613: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 309,
        "end": 405,
        "text": "4138584: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "e6",
        "paragraph": "e",
        "start": 406,
        "end": 499,
        "text": "6808321 6754115 2983322 1617469 9985649 9105928 5403651 978284 8854378 1303768 6678795 894963"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 36,
        "text": "The register lists site-65818177-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 37,
        "end": 136,
        "text": "7708494: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 137,
        "end": 237,
        "text": "9338950: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 238,
        "end": 332,
        "text": "977064: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 333,
        "end": 429,
        "text": "8535362: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "f6",
        "paragraph": "f",
        "start": 430,
        "end": 509,
        "text": "4274204 9758173 7625929 1826113 7898803 6769021 9057350 8995124 4008310 7236670"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 36,
        "text": "The register lists site-65818177-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 37,
        "end": 131,
        "text": "5025904: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 132,
        "end": 231,
        "text": "2053116: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 232,
        "end": 329,
        "text": "206705: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 330,
        "end": 420,
        "text": "1223154: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "start": 421,
        "end": 468,
        "text": "3353251 4714968 2200760 9984759 6559984 2193747"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 36,
        "text": "The register lists site-65818177-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 37,
        "end": 127,
        "text": "4457082: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 128,
        "end": 228,
        "text": "7625104: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 229,
        "end": 325,
        "text": "1572849: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 326,
        "end": 422,
        "text": "4330311: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "start": 423,
        "end": 502,
        "text": "4483063 6025600 5737911 9496432 8092784 5876277 3756888 9689906 7470545 1623785"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 36,
        "text": "The register lists site-65818177-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 37,
        "end": 137,
        "text": "7804708: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 138,
        "end": 236,
        "text": "7183442: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 237,
        "end": 337,
        "text": "3061557: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 338,
        "end": 431,
        "text": "7226887: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "start": 432,
        "end": 509,
        "text": "9229569 1051942 4647526 6066125 9955280 9752166 711566 4936274 775324 6279299"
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
      },
      {
        "id": "ref-inspector",
        "slot": "q-a-4",
        "reference_type": "pronoun",
        "target": {
          "paragraph": "b",
          "text": "She",
          "sentence_id": "b9"
        },
        "context_sentence_ids": [
          "b8",
          "b9"
        ],
        "options": [
          "An inspector",
          "The cabinet",
          "the ledger",
          "the noticeboard"
        ]
      }
    ],
    "segment": "reference_review",
    "_http_reserve": 2
  }
}
```

### 2026-12-28 19:55:59 +0330 · reference_review · decoded-response

[Event 14](events/000014-20261228-195559+0330-reference_review-decoded-response.json)

```
{
  "passage_version": "328c4a986871d98b217141894c2856db1bb2d50fc2cdeb8ffe40e53b9fb18e4c",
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
    },
    {
      "id": "ref-inspector",
      "verdict": "unique",
      "resolved_antecedent": {
        "paragraph": "b",
        "sentence_id": "b8",
        "text": "An inspector"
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

### 2026-12-28 19:55:59 +0330 · reference_review · validated-response

[Event 15](events/000015-20261228-195559+0330-reference_review-validated-response.json)

```
{
  "passage_version": "328c4a986871d98b217141894c2856db1bb2d50fc2cdeb8ffe40e53b9fb18e4c",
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
    },
    {
      "id": "ref-inspector",
      "verdict": "unique",
      "resolved_antecedent": {
        "paragraph": "b",
        "text": "An inspector",
        "sentence_id": "b8"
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

### 2026-12-28 19:55:59 +0330 · questions · preflight-verdict

[Event 17](events/000017-20261228-195559+0330-questions-preflight-verdict.json)

```
{
  "passage_version": "328c4a986871d98b217141894c2856db1bb2d50fc2cdeb8ffe40e53b9fb18e4c",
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
    },
    {
      "candidate": {
        "id": "ref-inspector",
        "slot": "q-a-4",
        "reference_type": "pronoun",
        "target": {
          "paragraph": "b",
          "text": "She",
          "sentence_id": "b9"
        },
        "antecedent": {
          "paragraph": "b",
          "text": "An inspector",
          "sentence_id": "b8"
        },
        "context_sentence_ids": [
          "b8",
          "b9"
        ],
        "grammatical_explanation": "The pronoun resumes the preceding subject.",
        "distractors": [
          "The cabinet",
          "the ledger",
          "the noticeboard"
        ]
      },
      "review": {
        "id": "ref-inspector",
        "verdict": "unique",
        "resolved_antecedent": {
          "paragraph": "b",
          "text": "An inspector",
          "sentence_id": "b8"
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

### 2026-12-28 19:55:59 +0330 · questions · operation-started

[Event 19](events/000019-20261228-195559+0330-questions-operation-started.json)

```
{
  "module_id": "1394a893-95c1-4251-9ae7-0ef78568250c",
  "operation": "generate",
  "request": {
    "_candidate_id": "1394a893-95c1-4251-9ae7-0ef78568250c",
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
        "title": "site-65818177",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-65818177-00, site-65818177-01, site-65818177-09. 986604: Once the shelves were empty, people brought the books down to the tram stop together. 9432511: At first, the application arrived in a sealed envelope that someone left by the main door. 8415569: Older visitors wanted a bench beside the water so they could rest during the walk. 533711: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3301462 5752411 9558619 6798339 480510"
          },
          {
            "ref": "b",
            "text": "The register lists site-65818177-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 5463159: The manager cancelled the appointment and put the newspapers back on their original shelf. 4493789: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3646854: The manager cancelled the appointment and put the newspapers back on their original shelf. 9605874 4151418 5641700 1638814 5497991 8006079 5439584 4480577 6494589 8426356 8188166. An inspector visited the archive. She checked the seals."
          },
          {
            "ref": "c",
            "text": "The register lists site-65818177-02. 5487485: After lunch, visitors could examine the notes next to the window near the staircase. 1643011: When the rain stopped, the younger volunteers carried every box back inside. 3676039: After lunch, visitors could examine the notes next to the window near the staircase. 8911452: During the second visit, each child received a card with a picture of the garden. 5375947 946089 242181 1889070 1589357 2612391 4541466 6673251 4940903 4488601 2292582 8397426"
          },
          {
            "ref": "d",
            "text": "The register lists site-65818177-03. 8170826: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 1576902: During the second visit, each child received a card with a picture of the garden. 5211121: The new assistant was patient with callers and always let them explain what had happened. 2080848: During the second visit, each child received a card with a picture of the garden. 3741008 1445276 8140302 6188723 5237993 4840278 4768806"
          },
          {
            "ref": "e",
            "text": "The register lists site-65818177-04. 9223591: A month earlier, these changes would have seemed impossible to everyone in the room. 5278471: Older visitors wanted a bench beside the water so they could rest during the walk. 6300613: When the rain stopped, the younger volunteers carried every box back inside. 4138584: One director worried that changing the entrance would make the building harder to find. 6808321 6754115 2983322 1617469 9985649 9105928 5403651 978284 8854378 1303768 6678795 894963"
          },
          {
            "ref": "f",
            "text": "The register lists site-65818177-05. 7708494: The manager cancelled the appointment and put the newspapers back on their original shelf. 9338950: Several neighbours hoped to share the equipment, although the old timetable made that hard. 977064: The group met without a formal chair, since nobody had offered to lead the discussion. 8535362: One director worried that changing the entrance would make the building harder to find. 4274204 9758173 7625929 1826113 7898803 6769021 9057350 8995124 4008310 7236670"
          },
          {
            "ref": "g",
            "text": "The register lists site-65818177-06. 5025904: Once the shelves were empty, people brought the books down to the tram stop together. 2053116: The night staff disagreed with the decision and asked the director to leave the gate open. 206705: The new assistant was patient with callers and always let them explain what had happened. 1223154: People agreed to keep detailed records and come back before the end of the month. 3353251 4714968 2200760 9984759 6559984 2193747"
          },
          {
            "ref": "h",
            "text": "The register lists site-65818177-07. 4457082: People agreed to keep detailed records and come back before the end of the month. 7625104: Several neighbours hoped to share the equipment, although the old timetable made that hard. 1572849: One director worried that changing the entrance would make the building harder to find. 4330311: One director worried that changing the entrance would make the building harder to find. 4483063 6025600 5737911 9496432 8092784 5876277 3756888 9689906 7470545 1623785"
          },
          {
            "ref": "i",
            "text": "The register lists site-65818177-08. 7804708: Several neighbours hoped to share the equipment, although the old timetable made that hard. 7183442: The new assistant was patient with callers and always let them explain what had happened. 3061557: Several neighbours hoped to share the equipment, although the old timetable made that hard. 7226887: After lunch, visitors could examine the notes next to the window near the staircase. 9229569 1051942 4647526 6066125 9955280 9752166 711566 4936274 775324 6279299"
          }
        ]
      }
    ],
    "passage_version": "328c4a986871d98b217141894c2856db1bb2d50fc2cdeb8ffe40e53b9fb18e4c",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 72,
        "text": "The register lists site-65818177-00, site-65818177-01, site-65818177-09."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 73,
        "end": 166,
        "text": "986604: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 167,
        "end": 266,
        "text": "9432511: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 267,
        "end": 358,
        "text": "8415569: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 359,
        "end": 458,
        "text": "533711: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "a6",
        "paragraph": "a",
        "start": 459,
        "end": 497,
        "text": "3301462 5752411 9558619 6798339 480510"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 36,
        "text": "The register lists site-65818177-03."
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
        "text": "5463159: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 220,
        "end": 320,
        "text": "4493789: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 321,
        "end": 420,
        "text": "3646854: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 421,
        "end": 509,
        "text": "9605874 4151418 5641700 1638814 5497991 8006079 5439584 4480577 6494589 8426356 8188166."
      },
      {
        "id": "b8",
        "paragraph": "b",
        "start": 510,
        "end": 543,
        "text": "An inspector visited the archive."
      },
      {
        "id": "b9",
        "paragraph": "b",
        "start": 544,
        "end": 566,
        "text": "She checked the seals."
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 36,
        "text": "The register lists site-65818177-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 37,
        "end": 130,
        "text": "5487485: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 131,
        "end": 216,
        "text": "1643011: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 217,
        "end": 310,
        "text": "3676039: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 311,
        "end": 401,
        "text": "8911452: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 402,
        "end": 495,
        "text": "5375947 946089 242181 1889070 1589357 2612391 4541466 6673251 4940903 4488601 2292582 8397426"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 36,
        "text": "The register lists site-65818177-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 37,
        "end": 135,
        "text": "8170826: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 136,
        "end": 226,
        "text": "1576902: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 227,
        "end": 325,
        "text": "5211121: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 326,
        "end": 416,
        "text": "2080848: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "d6",
        "paragraph": "d",
        "start": 417,
        "end": 472,
        "text": "3741008 1445276 8140302 6188723 5237993 4840278 4768806"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 36,
        "text": "The register lists site-65818177-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 37,
        "end": 130,
        "text": "9223591: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 131,
        "end": 222,
        "text": "5278471: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 223,
        "end": 308,
        "text": "6300613: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 309,
        "end": 405,
        "text": "4138584: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "e6",
        "paragraph": "e",
        "start": 406,
        "end": 499,
        "text": "6808321 6754115 2983322 1617469 9985649 9105928 5403651 978284 8854378 1303768 6678795 894963"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 36,
        "text": "The register lists site-65818177-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 37,
        "end": 136,
        "text": "7708494: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 137,
        "end": 237,
        "text": "9338950: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 238,
        "end": 332,
        "text": "977064: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 333,
        "end": 429,
        "text": "8535362: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "f6",
        "paragraph": "f",
        "start": 430,
        "end": 509,
        "text": "4274204 9758173 7625929 1826113 7898803 6769021 9057350 8995124 4008310 7236670"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 36,
        "text": "The register lists site-65818177-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 37,
        "end": 131,
        "text": "5025904: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 132,
        "end": 231,
        "text": "2053116: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 232,
        "end": 329,
        "text": "206705: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 330,
        "end": 420,
        "text": "1223154: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "start": 421,
        "end": 468,
        "text": "3353251 4714968 2200760 9984759 6559984 2193747"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 36,
        "text": "The register lists site-65818177-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 37,
        "end": 127,
        "text": "4457082: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 128,
        "end": 228,
        "text": "7625104: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 229,
        "end": 325,
        "text": "1572849: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 326,
        "end": 422,
        "text": "4330311: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "start": 423,
        "end": 502,
        "text": "4483063 6025600 5737911 9496432 8092784 5876277 3756888 9689906 7470545 1623785"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 36,
        "text": "The register lists site-65818177-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 37,
        "end": 137,
        "text": "7804708: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 138,
        "end": 236,
        "text": "7183442: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 237,
        "end": 337,
        "text": "3061557: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 338,
        "end": 431,
        "text": "7226887: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "start": 432,
        "end": 509,
        "text": "9229569 1051942 4647526 6066125 9955280 9752166 711566 4936274 775324 6279299"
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
      },
      {
        "id": "ref-inspector",
        "slot": "q-a-4",
        "reference_type": "pronoun",
        "target": {
          "paragraph": "b",
          "text": "She",
          "sentence_id": "b9"
        },
        "antecedent": {
          "paragraph": "b",
          "text": "An inspector",
          "sentence_id": "b8"
        },
        "context_sentence_ids": [
          "b8",
          "b9"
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

### 2026-12-28 19:55:59 +0330 · questions · decoded-response

[Event 20](events/000020-20261228-195559+0330-questions-decoded-response.json)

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
      "prompt": "What site-65818177 detail appears at number 1?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-65818177-00"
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
            "text": "site-65818177-00"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-2",
      "prompt": "What site-65818177 detail appears at number 2?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-65818177-01"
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
            "text": "site-65818177-01"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-3",
      "prompt": "What site-65818177 detail appears at number 3?",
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
            "text": "site-65818177-02"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-4",
      "prompt": "What site-65818177 detail appears at number 4?",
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
      "prompt": "What site-65818177 detail appears at number 5?",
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
            "text": "site-65818177-04"
          },
          {
            "paragraph": "g",
            "text": "The register lists site-65818177-06"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-6",
      "prompt": "What site-65818177 detail appears at number 6?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-e",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "site-65818177-05"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-7",
      "prompt": "What site-65818177 detail appears at number 7?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-e",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-65818177-06"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-8",
      "prompt": "What site-65818177 detail appears at number 8?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-e",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-65818177-07"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-9",
      "prompt": "What site-65818177 detail appears at number 9?",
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
            "text": "site-65818177-08"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-10",
      "prompt": "What site-65818177 detail appears at number 10?",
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
            "text": "site-65818177-09"
          },
          {
            "paragraph": "c",
            "text": "The register lists site-65818177-02"
          }
        ],
        "sentence_ids": []
      }
    }
  ],
  "rationale": "Offline fixture"
}
```

### 2026-12-28 19:55:59 +0330 · questions · validated-response

[Event 21](events/000021-20261228-195559+0330-questions-validated-response.json)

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
      "prompt": "What site-65818177 detail appears at number 1?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-65818177-00"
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
            "text": "site-65818177-00"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-2",
      "prompt": "What site-65818177 detail appears at number 2?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-65818177-01"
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
            "text": "site-65818177-01"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-3",
      "prompt": "What site-65818177 detail appears at number 3?",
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
            "text": "site-65818177-02"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-4",
      "prompt": "What site-65818177 detail appears at number 4?",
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
      "prompt": "What site-65818177 detail appears at number 5?",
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
            "text": "site-65818177-04"
          },
          {
            "paragraph": "g",
            "text": "The register lists site-65818177-06"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-6",
      "prompt": "What site-65818177 detail appears at number 6?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-e",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "site-65818177-05"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-7",
      "prompt": "What site-65818177 detail appears at number 7?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-e",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-65818177-06"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-8",
      "prompt": "What site-65818177 detail appears at number 8?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-e",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-65818177-07"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-9",
      "prompt": "What site-65818177 detail appears at number 9?",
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
            "text": "site-65818177-08"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-10",
      "prompt": "What site-65818177 detail appears at number 10?",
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
            "text": "site-65818177-09"
          },
          {
            "paragraph": "c",
            "text": "The register lists site-65818177-02"
          }
        ],
        "sentence_ids": []
      }
    }
  ],
  "rationale": "Offline fixture"
}
```

### 2026-12-28 19:55:59 +0330 · questions · candidate-validated

[Event 23](events/000023-20261228-195559+0330-questions-candidate-validated.json)

```
{
  "questions": [
    {
      "difficulty": "A1",
      "id": "unit-1a34da6bbafb7dee931f8c2766b83a52",
      "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
      "target_band": "B2",
      "competency": "R02",
      "prompt": "What site-65818177 detail appears at number 1?",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 4
      }
    },
    {
      "difficulty": "A1",
      "id": "unit-e53c16240ad55109b6d3658295c24762",
      "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
      "target_band": "B2",
      "competency": "R02",
      "prompt": "What site-65818177 detail appears at number 2?",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 4
      }
    },
    {
      "difficulty": "A2",
      "id": "unit-5e542844dac0e6d2b5e40cd6b15db5ee",
      "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
      "target_band": "B2",
      "competency": "R03",
      "prompt": "What site-65818177 detail appears at number 3?",
      "family": "VOCABULARY_IN_CONTEXT",
      "response": {
        "options": [
          {
            "id": "option-496d759c5fe81a9fe6dcf26591f6c81a",
            "text": "Option a"
          },
          {
            "id": "option-4d2998bb7b11e0f28cf006e87c3cfcf5",
            "text": "Option c"
          },
          {
            "id": "option-825821d24a3baab394ca0064da07188e",
            "text": "Option b"
          },
          {
            "id": "option-a3ac6e3ab74089798bd09105fa803d7d",
            "text": "Option d"
          }
        ]
      }
    },
    {
      "difficulty": "A2",
      "id": "unit-22c0ab4d712c68eaf16461346977bdc7",
      "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
      "target_band": "B2",
      "competency": "R06",
      "prompt": "In paragraph B, what does “It” refer to?",
      "family": "REFERENCE_IDENTIFICATION",
      "response": {
        "options": [
          {
            "id": "option-736e630d502c3cde371cbde53776b10d",
            "text": "The cabinet"
          },
          {
            "id": "option-a3ef5d42e09b6dcd3a488853dc7c1dc3",
            "text": "The register"
          },
          {
            "id": "option-acbac2e991fd1e47adafea2d0704f5ef",
            "text": "the noticeboard"
          },
          {
            "id": "option-dea0a652a85db1eaffd50ef4e497f1ee",
            "text": "the ledger"
          }
        ],
        "expression": {
          "id": "expression-52cc022a585268c5ea7e60b1a4a1f2d9",
          "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
          "paragraph_id": "para-74a74c519f53df61a71d5b6f6eefbf43",
          "start": 37,
          "end": 39,
          "text": "It"
        }
      }
    },
    {
      "difficulty": "B1",
      "id": "unit-0fca192b007409f027d5a46a2b7bedf5",
      "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
      "target_band": "B2",
      "competency": "R01",
      "prompt": "What site-65818177 detail appears at number 5?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-33c68e3e62c1a1bde2f146394e4e63cd",
            "text": "Option d"
          },
          {
            "id": "option-792850f59102a03bb7159f70b509d35a",
            "text": "Option c"
          },
          {
            "id": "option-8ee38112d09c6bed2391d801ca871064",
            "text": "Option b"
          },
          {
            "id": "option-ee74b524a6b0608c43a92af5a8199db6",
            "text": "Option a"
          }
        ]
      }
    },
    {
      "difficulty": "B1",
      "task_id": "group-bd8e94814cdea3687ac411f7bcd0e556",
      "id": "unit-b224cb8bd225b36bcfe6e5237f4407eb",
      "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
      "target_band": "B2",
      "competency": "R04",
      "prompt": "What site-65818177 detail appears at number 6?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-bd8e94814cdea3687ac411f7bcd0e556"
      }
    },
    {
      "difficulty": "B2",
      "task_id": "group-bd8e94814cdea3687ac411f7bcd0e556",
      "id": "unit-bf4c1150d1a304ef187da16b7a1aa012",
      "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
      "target_band": "B2",
      "competency": "R08",
      "prompt": "What site-65818177 detail appears at number 7?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-bd8e94814cdea3687ac411f7bcd0e556"
      }
    },
    {
      "difficulty": "C2",
      "task_id": "group-bd8e94814cdea3687ac411f7bcd0e556",
      "id": "unit-0fa1d9badb1829b018434fd19e207317",
      "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
      "target_band": "B2",
      "competency": "R05",
      "prompt": "What site-65818177 detail appears at number 8?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-bd8e94814cdea3687ac411f7bcd0e556"
      }
    },
    {
      "difficulty": "C1",
      "id": "unit-038d220d156df3f1dd11d59297161828",
      "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
      "target_band": "B2",
      "competency": "R07",
      "prompt": "What site-65818177 detail appears at number 9?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-1a0f9804ddaac264be2b01f489835c25",
            "text": "Option d"
          },
          {
            "id": "option-3c44b9c2c8b25713326d466aab71d3f3",
            "text": "Option a"
          },
          {
            "id": "option-dc589d09be33ad1a5b3ca4bdec75617c",
            "text": "Option c"
          },
          {
            "id": "option-ef3b6c5f1a431ae2c2a9a71fa18ece54",
            "text": "Option b"
          }
        ]
      }
    },
    {
      "difficulty": "C2",
      "id": "unit-41e45025def98cab554750460ae1c8d6",
      "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
      "target_band": "B2",
      "competency": "R09",
      "prompt": "What site-65818177 detail appears at number 10?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-1d89f4c13d9a2cabd0ffe55c86c84767",
            "text": "Option a"
          },
          {
            "id": "option-75bfe4c42fa3c9e8d4095d5906084cb5",
            "text": "Option c"
          },
          {
            "id": "option-7f60fbf295aa26cf9acb2174b7fd346e",
            "text": "Option b"
          },
          {
            "id": "option-d9effa0adc6e2103e18d70a4404e9886",
            "text": "Option d"
          }
        ]
      }
    }
  ],
  "author_answers": [
    {
      "unit_id": "unit-1a34da6bbafb7dee931f8c2766b83a52",
      "answer": [
        "site-65818177-00"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-3749f5bccb202ed7393981b9183c4bd6",
            "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
            "paragraph_id": "para-8bed1c8d323d85c4f350c9b62904d29c",
            "start": 19,
            "end": 35,
            "text": "site-65818177-00"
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
      "unit_id": "unit-e53c16240ad55109b6d3658295c24762",
      "answer": [
        "site-65818177-01"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-930a95db5ec59047085c146d47b325e7",
            "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
            "paragraph_id": "para-8bed1c8d323d85c4f350c9b62904d29c",
            "start": 37,
            "end": 53,
            "text": "site-65818177-01"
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
      "unit_id": "unit-5e542844dac0e6d2b5e40cd6b15db5ee",
      "answer": "option-496d759c5fe81a9fe6dcf26591f6c81a",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-a48cadd47d1a9c1bde4045bd7839a7d9",
            "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
            "paragraph_id": "para-53588d4f3acd0fff836fc4b7d1e0c864",
            "start": 19,
            "end": 35,
            "text": "site-65818177-02"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-22c0ab4d712c68eaf16461346977bdc7",
      "answer": "option-a3ef5d42e09b6dcd3a488853dc7c1dc3",
      "justification": "The pronoun resumes the preceding subject.",
      "evidence": {
        "anchors": [
          {
            "id": "expression-52cc022a585268c5ea7e60b1a4a1f2d9",
            "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
            "paragraph_id": "para-74a74c519f53df61a71d5b6f6eefbf43",
            "start": 37,
            "end": 39,
            "text": "It"
          },
          {
            "id": "option-a3ef5d42e09b6dcd3a488853dc7c1dc3",
            "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
            "paragraph_id": "para-74a74c519f53df61a71d5b6f6eefbf43",
            "start": 0,
            "end": 12,
            "text": "The register"
          },
          {
            "id": "span-48419ff2c6ad3c2102b9afd91326596a",
            "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
            "paragraph_id": "para-74a74c519f53df61a71d5b6f6eefbf43",
            "start": 0,
            "end": 36,
            "text": "The register lists site-65818177-03."
          },
          {
            "id": "span-160d1f63cccf64939206844dcc6db190",
            "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
            "paragraph_id": "para-74a74c519f53df61a71d5b6f6eefbf43",
            "start": 37,
            "end": 48,
            "text": "It is open."
          },
          {
            "id": "span-10b66a98a9e49a28e6f3032b65f664c1",
            "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
            "paragraph_id": "para-74a74c519f53df61a71d5b6f6eefbf43",
            "start": 49,
            "end": 119,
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
      "unit_id": "unit-0fca192b007409f027d5a46a2b7bedf5",
      "answer": "option-ee74b524a6b0608c43a92af5a8199db6",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-c8202d0adb979044737180ddf958226e",
            "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
            "paragraph_id": "para-0303835b1a390cef5a15b5aec9e80a48",
            "start": 19,
            "end": 35,
            "text": "site-65818177-04"
          },
          {
            "id": "span-7ec826dd47b7ce4d62fae8e7a875d8b3",
            "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
            "paragraph_id": "para-edafd6d830914fb2c9f1d531b242d81a",
            "start": 0,
            "end": 35,
            "text": "The register lists site-65818177-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-b224cb8bd225b36bcfe6e5237f4407eb",
      "answer": "option-9ff92571dabb81b55269937e7714ac56",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-bf401d8e16550968767231030d399e5a",
            "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
            "paragraph_id": "para-dd35400bf31aaca49a494fc7c7d8a114",
            "start": 19,
            "end": 35,
            "text": "site-65818177-05"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-bf4c1150d1a304ef187da16b7a1aa012",
      "answer": "option-41af5b6af4363eee1ab183d6e2d6804c",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-725a27c927918702611a0aa7b01c9317",
            "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
            "paragraph_id": "para-edafd6d830914fb2c9f1d531b242d81a",
            "start": 19,
            "end": 35,
            "text": "site-65818177-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-0fa1d9badb1829b018434fd19e207317",
      "answer": "option-0505a715a67a505092b4f8fcec9c38ab",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-0f976fa282e90be9251df26aef838ab1",
            "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
            "paragraph_id": "para-687b5ebcd97596743396ab8e3aab19cd",
            "start": 19,
            "end": 35,
            "text": "site-65818177-07"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-038d220d156df3f1dd11d59297161828",
      "answer": "option-3c44b9c2c8b25713326d466aab71d3f3",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-8fb864c83ce7af99fbaa00b60cd6bead",
            "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
            "paragraph_id": "para-99a7aa674a56f4008b5d3e1ae386e8d4",
            "start": 19,
            "end": 35,
            "text": "site-65818177-08"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-41e45025def98cab554750460ae1c8d6",
      "answer": "option-1d89f4c13d9a2cabd0ffe55c86c84767",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-2776252de447f14c924f02e7e64a2ba9",
            "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
            "paragraph_id": "para-8bed1c8d323d85c4f350c9b62904d29c",
            "start": 55,
            "end": 71,
            "text": "site-65818177-09"
          },
          {
            "id": "span-e393295d2d365d1bf0e7ac69924dc633",
            "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
            "paragraph_id": "para-53588d4f3acd0fff836fc4b7d1e0c864",
            "start": 0,
            "end": 35,
            "text": "The register lists site-65818177-02"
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
      "id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
      "ordinal": 1,
      "target_band": "B2",
      "genre": "opinion_article",
      "topic": "public services",
      "reading_purpose": "information_and_argument",
      "title": "site-65818177",
      "word_count": 684,
      "paragraphs": [
        {
          "id": "para-8bed1c8d323d85c4f350c9b62904d29c",
          "text": "The register lists site-65818177-00, site-65818177-01, site-65818177-09. 986604: Once the shelves were empty, people brought the books down to the tram stop together. 9432511: At first, the application arrived in a sealed envelope that someone left by the main door. 8415569: Older visitors wanted a bench beside the water so they could rest during the walk. 533711: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3301462 5752411 9558619 6798339 480510"
        },
        {
          "id": "para-74a74c519f53df61a71d5b6f6eefbf43",
          "text": "The register lists site-65818177-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 5463159: The manager cancelled the appointment and put the newspapers back on their original shelf. 4493789: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3646854: The manager cancelled the appointment and put the newspapers back on their original shelf. 9605874 4151418 5641700 1638814 5497991 8006079 5439584 4480577 6494589 8426356 8188166. An inspector visited the archive. She checked the seals."
        },
        {
          "id": "para-53588d4f3acd0fff836fc4b7d1e0c864",
          "text": "The register lists site-65818177-02. 5487485: After lunch, visitors could examine the notes next to the window near the staircase. 1643011: When the rain stopped, the younger volunteers carried every box back inside. 3676039: After lunch, visitors could examine the notes next to the window near the staircase. 8911452: During the second visit, each child received a card with a picture of the garden. 5375947 946089 242181 1889070 1589357 2612391 4541466 6673251 4940903 4488601 2292582 8397426"
        },
        {
          "id": "para-7a5dc2ea120c30c8cd25934ac1ab5137",
          "text": "The register lists site-65818177-03. 8170826: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 1576902: During the second visit, each child received a card with a picture of the garden. 5211121: The new assistant was patient with callers and always let them explain what had happened. 2080848: During the second visit, each child received a card with a picture of the garden. 3741008 1445276 8140302 6188723 5237993 4840278 4768806"
        },
        {
          "id": "para-0303835b1a390cef5a15b5aec9e80a48",
          "text": "The register lists site-65818177-04. 9223591: A month earlier, these changes would have seemed impossible to everyone in the room. 5278471: Older visitors wanted a bench beside the water so they could rest during the walk. 6300613: When the rain stopped, the younger volunteers carried every box back inside. 4138584: One director worried that changing the entrance would make the building harder to find. 6808321 6754115 2983322 1617469 9985649 9105928 5403651 978284 8854378 1303768 6678795 894963"
        },
        {
          "id": "para-dd35400bf31aaca49a494fc7c7d8a114",
          "text": "The register lists site-65818177-05. 7708494: The manager cancelled the appointment and put the newspapers back on their original shelf. 9338950: Several neighbours hoped to share the equipment, although the old timetable made that hard. 977064: The group met without a formal chair, since nobody had offered to lead the discussion. 8535362: One director worried that changing the entrance would make the building harder to find. 4274204 9758173 7625929 1826113 7898803 6769021 9057350 8995124 4008310 7236670"
        },
        {
          "id": "para-edafd6d830914fb2c9f1d531b242d81a",
          "text": "The register lists site-65818177-06. 5025904: Once the shelves were empty, people brought the books down to the tram stop together. 2053116: The night staff disagreed with the decision and asked the director to leave the gate open. 206705: The new assistant was patient with callers and always let them explain what had happened. 1223154: People agreed to keep detailed records and come back before the end of the month. 3353251 4714968 2200760 9984759 6559984 2193747"
        },
        {
          "id": "para-687b5ebcd97596743396ab8e3aab19cd",
          "text": "The register lists site-65818177-07. 4457082: People agreed to keep detailed records and come back before the end of the month. 7625104: Several neighbours hoped to share the equipment, although the old timetable made that hard. 1572849: One director worried that changing the entrance would make the building harder to find. 4330311: One director worried that changing the entrance would make the building harder to find. 4483063 6025600 5737911 9496432 8092784 5876277 3756888 9689906 7470545 1623785"
        },
        {
          "id": "para-99a7aa674a56f4008b5d3e1ae386e8d4",
          "text": "The register lists site-65818177-08. 7804708: Several neighbours hoped to share the equipment, although the old timetable made that hard. 7183442: The new assistant was patient with callers and always let them explain what had happened. 3061557: Several neighbours hoped to share the equipment, although the old timetable made that hard. 7226887: After lunch, visitors could examine the notes next to the window near the staircase. 9229569 1051942 4647526 6066125 9955280 9752166 711566 4936274 775324 6279299"
        }
      ]
    }
  ],
  "allocation_slots": {
    "q-a-1": {
      "question_id": "unit-1a34da6bbafb7dee931f8c2766b83a52",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-2": {
      "question_id": "unit-e53c16240ad55109b6d3658295c24762",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-3": {
      "question_id": "unit-5e542844dac0e6d2b5e40cd6b15db5ee",
      "reading_operation": "Use surrounding language to determine the intended sense of a word or phrase."
    },
    "q-a-4": {
      "question_id": "unit-22c0ab4d712c68eaf16461346977bdc7",
      "reading_operation": "Resolve a referring expression or interpret a cohesive link."
    },
    "q-a-5": {
      "question_id": "unit-0fca192b007409f027d5a46a2b7bedf5",
      "reading_operation": "Identify the main message or summarize the text as a whole."
    },
    "q-a-6": {
      "question_id": "unit-b224cb8bd225b36bcfe6e5237f4407eb",
      "reading_operation": "Derive a warranted implication from textual clues."
    },
    "q-a-7": {
      "question_id": "unit-bf4c1150d1a304ef187da16b7a1aa012",
      "reading_operation": "Explain the relationship between a claim, reason, and evidence using the text."
    },
    "q-a-8": {
      "question_id": "unit-0fa1d9badb1829b018434fd19e207317",
      "reading_operation": "Identify the function, order, or relationship of parts of the discourse."
    },
    "q-a-9": {
      "question_id": "unit-038d220d156df3f1dd11d59297161828",
      "reading_operation": "Identify the author's position or communicative intent from textual evidence."
    },
    "q-a-10": {
      "question_id": "unit-41e45025def98cab554750460ae1c8d6",
      "reading_operation": "Integrate information from separated parts of the same passage into a single supported interpretation."
    }
  }
}
```

### 2026-12-28 19:56:00 +0330 · questions · candidate-validated

[Event 41](events/000041-20261228-195600+0330-questions-candidate-validated.json)

```
{
  "questions": [
    {
      "difficulty": "A1",
      "id": "unit-1a34da6bbafb7dee931f8c2766b83a52",
      "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
      "target_band": "B2",
      "competency": "R02",
      "prompt": "What site-65818177 detail appears at number 1?",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 4
      }
    },
    {
      "difficulty": "A1",
      "id": "unit-e53c16240ad55109b6d3658295c24762",
      "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
      "target_band": "B2",
      "competency": "R02",
      "prompt": "What site-65818177 detail appears at number 2?",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 4
      }
    },
    {
      "difficulty": "A2",
      "id": "unit-5e542844dac0e6d2b5e40cd6b15db5ee",
      "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
      "target_band": "B2",
      "competency": "R03",
      "prompt": "What site-65818177 detail appears at number 3?",
      "family": "VOCABULARY_IN_CONTEXT",
      "response": {
        "options": [
          {
            "id": "option-496d759c5fe81a9fe6dcf26591f6c81a",
            "text": "Option a"
          },
          {
            "id": "option-4d2998bb7b11e0f28cf006e87c3cfcf5",
            "text": "Option c"
          },
          {
            "id": "option-825821d24a3baab394ca0064da07188e",
            "text": "Option b"
          },
          {
            "id": "option-a3ac6e3ab74089798bd09105fa803d7d",
            "text": "Option d"
          }
        ]
      }
    },
    {
      "difficulty": "A2",
      "id": "unit-22c0ab4d712c68eaf16461346977bdc7",
      "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
      "target_band": "B2",
      "competency": "R06",
      "prompt": "In paragraph B, what does “She” refer to?",
      "family": "REFERENCE_IDENTIFICATION",
      "response": {
        "options": [
          {
            "id": "option-736e630d502c3cde371cbde53776b10d",
            "text": "The cabinet"
          },
          {
            "id": "option-a3ef5d42e09b6dcd3a488853dc7c1dc3",
            "text": "An inspector"
          },
          {
            "id": "option-acbac2e991fd1e47adafea2d0704f5ef",
            "text": "the noticeboard"
          },
          {
            "id": "option-dea0a652a85db1eaffd50ef4e497f1ee",
            "text": "the ledger"
          }
        ],
        "expression": {
          "id": "expression-52cc022a585268c5ea7e60b1a4a1f2d9",
          "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
          "paragraph_id": "para-74a74c519f53df61a71d5b6f6eefbf43",
          "start": 544,
          "end": 547,
          "text": "She"
        }
      }
    },
    {
      "difficulty": "B1",
      "id": "unit-0fca192b007409f027d5a46a2b7bedf5",
      "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
      "target_band": "B2",
      "competency": "R01",
      "prompt": "What site-65818177 detail appears at number 5?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-33c68e3e62c1a1bde2f146394e4e63cd",
            "text": "Option d"
          },
          {
            "id": "option-792850f59102a03bb7159f70b509d35a",
            "text": "Option c"
          },
          {
            "id": "option-8ee38112d09c6bed2391d801ca871064",
            "text": "Option b"
          },
          {
            "id": "option-ee74b524a6b0608c43a92af5a8199db6",
            "text": "Option a"
          }
        ]
      }
    },
    {
      "difficulty": "B1",
      "task_id": "group-bd8e94814cdea3687ac411f7bcd0e556",
      "id": "unit-b224cb8bd225b36bcfe6e5237f4407eb",
      "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
      "target_band": "B2",
      "competency": "R04",
      "prompt": "What site-65818177 detail appears at number 6?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-bd8e94814cdea3687ac411f7bcd0e556"
      }
    },
    {
      "difficulty": "B2",
      "task_id": "group-bd8e94814cdea3687ac411f7bcd0e556",
      "id": "unit-bf4c1150d1a304ef187da16b7a1aa012",
      "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
      "target_band": "B2",
      "competency": "R08",
      "prompt": "What site-65818177 detail appears at number 7?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-bd8e94814cdea3687ac411f7bcd0e556"
      }
    },
    {
      "difficulty": "C2",
      "task_id": "group-bd8e94814cdea3687ac411f7bcd0e556",
      "id": "unit-0fa1d9badb1829b018434fd19e207317",
      "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
      "target_band": "B2",
      "competency": "R05",
      "prompt": "What site-65818177 detail appears at number 8?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-bd8e94814cdea3687ac411f7bcd0e556"
      }
    },
    {
      "difficulty": "C1",
      "id": "unit-038d220d156df3f1dd11d59297161828",
      "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
      "target_band": "B2",
      "competency": "R07",
      "prompt": "What site-65818177 detail appears at number 9?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-1a0f9804ddaac264be2b01f489835c25",
            "text": "Option d"
          },
          {
            "id": "option-3c44b9c2c8b25713326d466aab71d3f3",
            "text": "Option a"
          },
          {
            "id": "option-dc589d09be33ad1a5b3ca4bdec75617c",
            "text": "Option c"
          },
          {
            "id": "option-ef3b6c5f1a431ae2c2a9a71fa18ece54",
            "text": "Option b"
          }
        ]
      }
    },
    {
      "difficulty": "C2",
      "id": "unit-41e45025def98cab554750460ae1c8d6",
      "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
      "target_band": "B2",
      "competency": "R09",
      "prompt": "What site-65818177 detail appears at number 10?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-1d89f4c13d9a2cabd0ffe55c86c84767",
            "text": "Option a"
          },
          {
            "id": "option-75bfe4c42fa3c9e8d4095d5906084cb5",
            "text": "Option c"
          },
          {
            "id": "option-7f60fbf295aa26cf9acb2174b7fd346e",
            "text": "Option b"
          },
          {
            "id": "option-d9effa0adc6e2103e18d70a4404e9886",
            "text": "Option d"
          }
        ]
      }
    }
  ],
  "author_answers": [
    {
      "unit_id": "unit-1a34da6bbafb7dee931f8c2766b83a52",
      "answer": [
        "site-65818177-00"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-3749f5bccb202ed7393981b9183c4bd6",
            "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
            "paragraph_id": "para-8bed1c8d323d85c4f350c9b62904d29c",
            "start": 19,
            "end": 35,
            "text": "site-65818177-00"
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
      "unit_id": "unit-e53c16240ad55109b6d3658295c24762",
      "answer": [
        "site-65818177-01"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-930a95db5ec59047085c146d47b325e7",
            "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
            "paragraph_id": "para-8bed1c8d323d85c4f350c9b62904d29c",
            "start": 37,
            "end": 53,
            "text": "site-65818177-01"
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
      "unit_id": "unit-5e542844dac0e6d2b5e40cd6b15db5ee",
      "answer": "option-496d759c5fe81a9fe6dcf26591f6c81a",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-a48cadd47d1a9c1bde4045bd7839a7d9",
            "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
            "paragraph_id": "para-53588d4f3acd0fff836fc4b7d1e0c864",
            "start": 19,
            "end": 35,
            "text": "site-65818177-02"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-22c0ab4d712c68eaf16461346977bdc7",
      "answer": "option-a3ef5d42e09b6dcd3a488853dc7c1dc3",
      "justification": "The pronoun resumes the preceding subject.",
      "evidence": {
        "anchors": [
          {
            "id": "expression-52cc022a585268c5ea7e60b1a4a1f2d9",
            "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
            "paragraph_id": "para-74a74c519f53df61a71d5b6f6eefbf43",
            "start": 544,
            "end": 547,
            "text": "She"
          },
          {
            "id": "option-a3ef5d42e09b6dcd3a488853dc7c1dc3",
            "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
            "paragraph_id": "para-74a74c519f53df61a71d5b6f6eefbf43",
            "start": 510,
            "end": 522,
            "text": "An inspector"
          },
          {
            "id": "span-17a9d46fdcd1c2822d3eae4b11131bbe",
            "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
            "paragraph_id": "para-74a74c519f53df61a71d5b6f6eefbf43",
            "start": 510,
            "end": 543,
            "text": "An inspector visited the archive."
          },
          {
            "id": "span-1be46a6efa29e7851c9f6c303b9e5287",
            "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
            "paragraph_id": "para-74a74c519f53df61a71d5b6f6eefbf43",
            "start": 544,
            "end": 566,
            "text": "She checked the seals."
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-0fca192b007409f027d5a46a2b7bedf5",
      "answer": "option-ee74b524a6b0608c43a92af5a8199db6",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-c8202d0adb979044737180ddf958226e",
            "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
            "paragraph_id": "para-0303835b1a390cef5a15b5aec9e80a48",
            "start": 19,
            "end": 35,
            "text": "site-65818177-04"
          },
          {
            "id": "span-7ec826dd47b7ce4d62fae8e7a875d8b3",
            "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
            "paragraph_id": "para-edafd6d830914fb2c9f1d531b242d81a",
            "start": 0,
            "end": 35,
            "text": "The register lists site-65818177-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-b224cb8bd225b36bcfe6e5237f4407eb",
      "answer": "option-9ff92571dabb81b55269937e7714ac56",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-bf401d8e16550968767231030d399e5a",
            "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
            "paragraph_id": "para-dd35400bf31aaca49a494fc7c7d8a114",
            "start": 19,
            "end": 35,
            "text": "site-65818177-05"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-bf4c1150d1a304ef187da16b7a1aa012",
      "answer": "option-41af5b6af4363eee1ab183d6e2d6804c",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-725a27c927918702611a0aa7b01c9317",
            "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
            "paragraph_id": "para-edafd6d830914fb2c9f1d531b242d81a",
            "start": 19,
            "end": 35,
            "text": "site-65818177-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-0fa1d9badb1829b018434fd19e207317",
      "answer": "option-0505a715a67a505092b4f8fcec9c38ab",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-0f976fa282e90be9251df26aef838ab1",
            "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
            "paragraph_id": "para-687b5ebcd97596743396ab8e3aab19cd",
            "start": 19,
            "end": 35,
            "text": "site-65818177-07"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-038d220d156df3f1dd11d59297161828",
      "answer": "option-3c44b9c2c8b25713326d466aab71d3f3",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-8fb864c83ce7af99fbaa00b60cd6bead",
            "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
            "paragraph_id": "para-99a7aa674a56f4008b5d3e1ae386e8d4",
            "start": 19,
            "end": 35,
            "text": "site-65818177-08"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-41e45025def98cab554750460ae1c8d6",
      "answer": "option-1d89f4c13d9a2cabd0ffe55c86c84767",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-2776252de447f14c924f02e7e64a2ba9",
            "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
            "paragraph_id": "para-8bed1c8d323d85c4f350c9b62904d29c",
            "start": 55,
            "end": 71,
            "text": "site-65818177-09"
          },
          {
            "id": "span-e393295d2d365d1bf0e7ac69924dc633",
            "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
            "paragraph_id": "para-53588d4f3acd0fff836fc4b7d1e0c864",
            "start": 0,
            "end": 35,
            "text": "The register lists site-65818177-02"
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
      "id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
      "ordinal": 1,
      "target_band": "B2",
      "genre": "opinion_article",
      "topic": "public services",
      "reading_purpose": "information_and_argument",
      "title": "site-65818177",
      "word_count": 684,
      "paragraphs": [
        {
          "id": "para-8bed1c8d323d85c4f350c9b62904d29c",
          "text": "The register lists site-65818177-00, site-65818177-01, site-65818177-09. 986604: Once the shelves were empty, people brought the books down to the tram stop together. 9432511: At first, the application arrived in a sealed envelope that someone left by the main door. 8415569: Older visitors wanted a bench beside the water so they could rest during the walk. 533711: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3301462 5752411 9558619 6798339 480510"
        },
        {
          "id": "para-74a74c519f53df61a71d5b6f6eefbf43",
          "text": "The register lists site-65818177-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 5463159: The manager cancelled the appointment and put the newspapers back on their original shelf. 4493789: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3646854: The manager cancelled the appointment and put the newspapers back on their original shelf. 9605874 4151418 5641700 1638814 5497991 8006079 5439584 4480577 6494589 8426356 8188166. An inspector visited the archive. She checked the seals."
        },
        {
          "id": "para-53588d4f3acd0fff836fc4b7d1e0c864",
          "text": "The register lists site-65818177-02. 5487485: After lunch, visitors could examine the notes next to the window near the staircase. 1643011: When the rain stopped, the younger volunteers carried every box back inside. 3676039: After lunch, visitors could examine the notes next to the window near the staircase. 8911452: During the second visit, each child received a card with a picture of the garden. 5375947 946089 242181 1889070 1589357 2612391 4541466 6673251 4940903 4488601 2292582 8397426"
        },
        {
          "id": "para-7a5dc2ea120c30c8cd25934ac1ab5137",
          "text": "The register lists site-65818177-03. 8170826: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 1576902: During the second visit, each child received a card with a picture of the garden. 5211121: The new assistant was patient with callers and always let them explain what had happened. 2080848: During the second visit, each child received a card with a picture of the garden. 3741008 1445276 8140302 6188723 5237993 4840278 4768806"
        },
        {
          "id": "para-0303835b1a390cef5a15b5aec9e80a48",
          "text": "The register lists site-65818177-04. 9223591: A month earlier, these changes would have seemed impossible to everyone in the room. 5278471: Older visitors wanted a bench beside the water so they could rest during the walk. 6300613: When the rain stopped, the younger volunteers carried every box back inside. 4138584: One director worried that changing the entrance would make the building harder to find. 6808321 6754115 2983322 1617469 9985649 9105928 5403651 978284 8854378 1303768 6678795 894963"
        },
        {
          "id": "para-dd35400bf31aaca49a494fc7c7d8a114",
          "text": "The register lists site-65818177-05. 7708494: The manager cancelled the appointment and put the newspapers back on their original shelf. 9338950: Several neighbours hoped to share the equipment, although the old timetable made that hard. 977064: The group met without a formal chair, since nobody had offered to lead the discussion. 8535362: One director worried that changing the entrance would make the building harder to find. 4274204 9758173 7625929 1826113 7898803 6769021 9057350 8995124 4008310 7236670"
        },
        {
          "id": "para-edafd6d830914fb2c9f1d531b242d81a",
          "text": "The register lists site-65818177-06. 5025904: Once the shelves were empty, people brought the books down to the tram stop together. 2053116: The night staff disagreed with the decision and asked the director to leave the gate open. 206705: The new assistant was patient with callers and always let them explain what had happened. 1223154: People agreed to keep detailed records and come back before the end of the month. 3353251 4714968 2200760 9984759 6559984 2193747"
        },
        {
          "id": "para-687b5ebcd97596743396ab8e3aab19cd",
          "text": "The register lists site-65818177-07. 4457082: People agreed to keep detailed records and come back before the end of the month. 7625104: Several neighbours hoped to share the equipment, although the old timetable made that hard. 1572849: One director worried that changing the entrance would make the building harder to find. 4330311: One director worried that changing the entrance would make the building harder to find. 4483063 6025600 5737911 9496432 8092784 5876277 3756888 9689906 7470545 1623785"
        },
        {
          "id": "para-99a7aa674a56f4008b5d3e1ae386e8d4",
          "text": "The register lists site-65818177-08. 7804708: Several neighbours hoped to share the equipment, although the old timetable made that hard. 7183442: The new assistant was patient with callers and always let them explain what had happened. 3061557: Several neighbours hoped to share the equipment, although the old timetable made that hard. 7226887: After lunch, visitors could examine the notes next to the window near the staircase. 9229569 1051942 4647526 6066125 9955280 9752166 711566 4936274 775324 6279299"
        }
      ]
    }
  ],
  "allocation_slots": {
    "q-a-1": {
      "question_id": "unit-1a34da6bbafb7dee931f8c2766b83a52",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-2": {
      "question_id": "unit-e53c16240ad55109b6d3658295c24762",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-3": {
      "question_id": "unit-5e542844dac0e6d2b5e40cd6b15db5ee",
      "reading_operation": "Use surrounding language to determine the intended sense of a word or phrase."
    },
    "q-a-4": {
      "question_id": "unit-22c0ab4d712c68eaf16461346977bdc7",
      "reading_operation": "Resolve a referring expression or interpret a cohesive link."
    },
    "q-a-5": {
      "question_id": "unit-0fca192b007409f027d5a46a2b7bedf5",
      "reading_operation": "Identify the main message or summarize the text as a whole."
    },
    "q-a-6": {
      "question_id": "unit-b224cb8bd225b36bcfe6e5237f4407eb",
      "reading_operation": "Derive a warranted implication from textual clues."
    },
    "q-a-7": {
      "question_id": "unit-bf4c1150d1a304ef187da16b7a1aa012",
      "reading_operation": "Explain the relationship between a claim, reason, and evidence using the text."
    },
    "q-a-8": {
      "question_id": "unit-0fa1d9badb1829b018434fd19e207317",
      "reading_operation": "Identify the function, order, or relationship of parts of the discourse."
    },
    "q-a-9": {
      "question_id": "unit-038d220d156df3f1dd11d59297161828",
      "reading_operation": "Identify the author's position or communicative intent from textual evidence."
    },
    "q-a-10": {
      "question_id": "unit-41e45025def98cab554750460ae1c8d6",
      "reading_operation": "Integrate information from separated parts of the same passage into a single supported interpretation."
    }
  }
}
```

## Independent answers

### 2026-12-28 19:56:00 +0330 · review · independent-answers

[Event 29](events/000029-20261228-195600+0330-review-independent-answers.json)

```
[
  {
    "unit_id": "unit-1a34da6bbafb7dee931f8c2766b83a52",
    "answer": "site-65818177-00",
    "evidence": {
      "anchors": [
        {
          "id": "span-6ed32cf8bd7beb902e17ef53b595fc46",
          "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
          "paragraph_id": "para-8bed1c8d323d85c4f350c9b62904d29c",
          "start": 19,
          "end": 35,
          "text": "site-65818177-00"
        }
      ],
      "searched_paragraph_ids": [],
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
      "site-65818177-00"
    ],
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-e53c16240ad55109b6d3658295c24762",
    "answer": "site-65818177-01",
    "evidence": {
      "anchors": [
        {
          "id": "span-14280c42bc5a41638e513c0a47e866ab",
          "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
          "paragraph_id": "para-8bed1c8d323d85c4f350c9b62904d29c",
          "start": 37,
          "end": 53,
          "text": "site-65818177-01"
        }
      ],
      "searched_paragraph_ids": [],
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
      "site-65818177-01"
    ],
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-5e542844dac0e6d2b5e40cd6b15db5ee",
    "answer": "option-496d759c5fe81a9fe6dcf26591f6c81a",
    "evidence": {
      "anchors": [
        {
          "id": "span-cc9655509332e088fecea61b3a0fe124",
          "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
          "paragraph_id": "para-53588d4f3acd0fff836fc4b7d1e0c864",
          "start": 19,
          "end": 35,
          "text": "site-65818177-02"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-496d759c5fe81a9fe6dcf26591f6c81a",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-825821d24a3baab394ca0064da07188e",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-4d2998bb7b11e0f28cf006e87c3cfcf5",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-a3ac6e3ab74089798bd09105fa803d7d",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-496d759c5fe81a9fe6dcf26591f6c81a",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-22c0ab4d712c68eaf16461346977bdc7",
    "answer": "option-a3ef5d42e09b6dcd3a488853dc7c1dc3",
    "evidence": {
      "anchors": [
        {
          "id": "expression-52cc022a585268c5ea7e60b1a4a1f2d9",
          "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
          "paragraph_id": "para-74a74c519f53df61a71d5b6f6eefbf43",
          "start": 37,
          "end": 39,
          "text": "It"
        },
        {
          "id": "option-a3ef5d42e09b6dcd3a488853dc7c1dc3",
          "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
          "paragraph_id": "para-74a74c519f53df61a71d5b6f6eefbf43",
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
        "option": "option-a3ef5d42e09b6dcd3a488853dc7c1dc3",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-736e630d502c3cde371cbde53776b10d",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-dea0a652a85db1eaffd50ef4e497f1ee",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-acbac2e991fd1e47adafea2d0704f5ef",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-a3ef5d42e09b6dcd3a488853dc7c1dc3",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-0fca192b007409f027d5a46a2b7bedf5",
    "answer": "option-ee74b524a6b0608c43a92af5a8199db6",
    "evidence": {
      "anchors": [
        {
          "id": "span-f715d184e3700903fc3aa31b40645ed9",
          "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
          "paragraph_id": "para-0303835b1a390cef5a15b5aec9e80a48",
          "start": 19,
          "end": 35,
          "text": "site-65818177-04"
        },
        {
          "id": "span-079d3065595f59f47e1cadb2d32b0abe",
          "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
          "paragraph_id": "para-edafd6d830914fb2c9f1d531b242d81a",
          "start": 0,
          "end": 35,
          "text": "The register lists site-65818177-06"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-ee74b524a6b0608c43a92af5a8199db6",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-8ee38112d09c6bed2391d801ca871064",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-792850f59102a03bb7159f70b509d35a",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-33c68e3e62c1a1bde2f146394e4e63cd",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-ee74b524a6b0608c43a92af5a8199db6",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-b224cb8bd225b36bcfe6e5237f4407eb",
    "answer": "option-9ff92571dabb81b55269937e7714ac56",
    "evidence": {
      "anchors": [
        {
          "id": "span-280f3564b38368ecf48e6152d7e2777f",
          "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
          "paragraph_id": "para-dd35400bf31aaca49a494fc7c7d8a114",
          "start": 19,
          "end": 35,
          "text": "site-65818177-05"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-7b9ec51d5d44c506d1c21a515ac3390d",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-9ff92571dabb81b55269937e7714ac56",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-41af5b6af4363eee1ab183d6e2d6804c",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-0505a715a67a505092b4f8fcec9c38ab",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-9ff92571dabb81b55269937e7714ac56",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-bf4c1150d1a304ef187da16b7a1aa012",
    "answer": "option-41af5b6af4363eee1ab183d6e2d6804c",
    "evidence": {
      "anchors": [
        {
          "id": "span-293903c51059ca2b0c3dca21116e54a3",
          "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
          "paragraph_id": "para-edafd6d830914fb2c9f1d531b242d81a",
          "start": 19,
          "end": 35,
          "text": "site-65818177-06"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-7b9ec51d5d44c506d1c21a515ac3390d",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-9ff92571dabb81b55269937e7714ac56",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-41af5b6af4363eee1ab183d6e2d6804c",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-0505a715a67a505092b4f8fcec9c38ab",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-41af5b6af4363eee1ab183d6e2d6804c",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-0fa1d9badb1829b018434fd19e207317",
    "answer": "option-0505a715a67a505092b4f8fcec9c38ab",
    "evidence": {
      "anchors": [
        {
          "id": "span-9c475b9592439e6cb4974211e519f4d7",
          "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
          "paragraph_id": "para-687b5ebcd97596743396ab8e3aab19cd",
          "start": 19,
          "end": 35,
          "text": "site-65818177-07"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-7b9ec51d5d44c506d1c21a515ac3390d",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-9ff92571dabb81b55269937e7714ac56",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-41af5b6af4363eee1ab183d6e2d6804c",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-0505a715a67a505092b4f8fcec9c38ab",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-0505a715a67a505092b4f8fcec9c38ab",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-038d220d156df3f1dd11d59297161828",
    "answer": "option-3c44b9c2c8b25713326d466aab71d3f3",
    "evidence": {
      "anchors": [
        {
          "id": "span-49a40919e6a2ecab00a314cd5c3b3139",
          "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
          "paragraph_id": "para-99a7aa674a56f4008b5d3e1ae386e8d4",
          "start": 19,
          "end": 35,
          "text": "site-65818177-08"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-3c44b9c2c8b25713326d466aab71d3f3",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-ef3b6c5f1a431ae2c2a9a71fa18ece54",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-dc589d09be33ad1a5b3ca4bdec75617c",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-1a0f9804ddaac264be2b01f489835c25",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-3c44b9c2c8b25713326d466aab71d3f3",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-41e45025def98cab554750460ae1c8d6",
    "answer": "option-1d89f4c13d9a2cabd0ffe55c86c84767",
    "evidence": {
      "anchors": [
        {
          "id": "span-edd25f22b46d777d1dfaaf624945c410",
          "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
          "paragraph_id": "para-8bed1c8d323d85c4f350c9b62904d29c",
          "start": 55,
          "end": 71,
          "text": "site-65818177-09"
        },
        {
          "id": "span-698b7d13231cadba899487a7e5ad05e4",
          "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
          "paragraph_id": "para-53588d4f3acd0fff836fc4b7d1e0c864",
          "start": 0,
          "end": 35,
          "text": "The register lists site-65818177-02"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-1d89f4c13d9a2cabd0ffe55c86c84767",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-7f60fbf295aa26cf9acb2174b7fd346e",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-75bfe4c42fa3c9e8d4095d5906084cb5",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-d9effa0adc6e2103e18d70a4404e9886",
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
          "paragraph": "para-8bed1c8d323d85c4f350c9b62904d29c",
          "contribution": "Synthetic contribution from a."
        },
        {
          "paragraph": "para-53588d4f3acd0fff836fc4b7d1e0c864",
          "contribution": "Synthetic contribution from c."
        }
      ],
      "explanation": "Synthetic fixture combines the specified contributions."
    },
    "author_answer": "option-1d89f4c13d9a2cabd0ffe55c86c84767",
    "key_agreement": true,
    "evidence_validation": "passed"
  }
]
```

### 2026-12-28 19:56:00 +0330 · review · independent-answers

[Event 48](events/000048-20261228-195600+0330-review-independent-answers.json)

```
[
  {
    "unit_id": "unit-1a34da6bbafb7dee931f8c2766b83a52",
    "answer": "site-65818177-00",
    "evidence": {
      "anchors": [
        {
          "id": "span-fd15e8c819f52146bc2aa2234b3369c7",
          "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
          "paragraph_id": "para-8bed1c8d323d85c4f350c9b62904d29c",
          "start": 19,
          "end": 35,
          "text": "site-65818177-00"
        }
      ],
      "searched_paragraph_ids": [],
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
      "site-65818177-00"
    ],
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-e53c16240ad55109b6d3658295c24762",
    "answer": "site-65818177-01",
    "evidence": {
      "anchors": [
        {
          "id": "span-e8b040856d82e8de00b780aafa676ee4",
          "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
          "paragraph_id": "para-8bed1c8d323d85c4f350c9b62904d29c",
          "start": 37,
          "end": 53,
          "text": "site-65818177-01"
        }
      ],
      "searched_paragraph_ids": [],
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
      "site-65818177-01"
    ],
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-5e542844dac0e6d2b5e40cd6b15db5ee",
    "answer": "option-496d759c5fe81a9fe6dcf26591f6c81a",
    "evidence": {
      "anchors": [
        {
          "id": "span-3ea5b7787f1d0f6452ebd34f5edd9a6a",
          "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
          "paragraph_id": "para-53588d4f3acd0fff836fc4b7d1e0c864",
          "start": 19,
          "end": 35,
          "text": "site-65818177-02"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-496d759c5fe81a9fe6dcf26591f6c81a",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-825821d24a3baab394ca0064da07188e",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-4d2998bb7b11e0f28cf006e87c3cfcf5",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-a3ac6e3ab74089798bd09105fa803d7d",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-496d759c5fe81a9fe6dcf26591f6c81a",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-22c0ab4d712c68eaf16461346977bdc7",
    "answer": "option-a3ef5d42e09b6dcd3a488853dc7c1dc3",
    "evidence": {
      "anchors": [
        {
          "id": "expression-52cc022a585268c5ea7e60b1a4a1f2d9",
          "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
          "paragraph_id": "para-74a74c519f53df61a71d5b6f6eefbf43",
          "start": 544,
          "end": 547,
          "text": "She"
        },
        {
          "id": "option-a3ef5d42e09b6dcd3a488853dc7c1dc3",
          "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
          "paragraph_id": "para-74a74c519f53df61a71d5b6f6eefbf43",
          "start": 510,
          "end": 522,
          "text": "An inspector"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-a3ef5d42e09b6dcd3a488853dc7c1dc3",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-736e630d502c3cde371cbde53776b10d",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-dea0a652a85db1eaffd50ef4e497f1ee",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-acbac2e991fd1e47adafea2d0704f5ef",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-a3ef5d42e09b6dcd3a488853dc7c1dc3",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-0fca192b007409f027d5a46a2b7bedf5",
    "answer": "option-ee74b524a6b0608c43a92af5a8199db6",
    "evidence": {
      "anchors": [
        {
          "id": "span-f5757252b48bb0ed3215f0d83bc46ec9",
          "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
          "paragraph_id": "para-0303835b1a390cef5a15b5aec9e80a48",
          "start": 19,
          "end": 35,
          "text": "site-65818177-04"
        },
        {
          "id": "span-46463d049f0b59df2f343fc903eb8327",
          "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
          "paragraph_id": "para-edafd6d830914fb2c9f1d531b242d81a",
          "start": 0,
          "end": 35,
          "text": "The register lists site-65818177-06"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-ee74b524a6b0608c43a92af5a8199db6",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-8ee38112d09c6bed2391d801ca871064",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-792850f59102a03bb7159f70b509d35a",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-33c68e3e62c1a1bde2f146394e4e63cd",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-ee74b524a6b0608c43a92af5a8199db6",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-b224cb8bd225b36bcfe6e5237f4407eb",
    "answer": "option-9ff92571dabb81b55269937e7714ac56",
    "evidence": {
      "anchors": [
        {
          "id": "span-98ed3d405efe0e21b5acce63e0efe021",
          "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
          "paragraph_id": "para-dd35400bf31aaca49a494fc7c7d8a114",
          "start": 19,
          "end": 35,
          "text": "site-65818177-05"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-7b9ec51d5d44c506d1c21a515ac3390d",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-9ff92571dabb81b55269937e7714ac56",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-41af5b6af4363eee1ab183d6e2d6804c",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-0505a715a67a505092b4f8fcec9c38ab",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-9ff92571dabb81b55269937e7714ac56",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-bf4c1150d1a304ef187da16b7a1aa012",
    "answer": "option-41af5b6af4363eee1ab183d6e2d6804c",
    "evidence": {
      "anchors": [
        {
          "id": "span-c22ddd197a852df5ff52ac06b8be42c5",
          "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
          "paragraph_id": "para-edafd6d830914fb2c9f1d531b242d81a",
          "start": 19,
          "end": 35,
          "text": "site-65818177-06"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-7b9ec51d5d44c506d1c21a515ac3390d",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-9ff92571dabb81b55269937e7714ac56",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-41af5b6af4363eee1ab183d6e2d6804c",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-0505a715a67a505092b4f8fcec9c38ab",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-41af5b6af4363eee1ab183d6e2d6804c",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-0fa1d9badb1829b018434fd19e207317",
    "answer": "option-0505a715a67a505092b4f8fcec9c38ab",
    "evidence": {
      "anchors": [
        {
          "id": "span-8db669f7f5ede8af034dda34f047837f",
          "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
          "paragraph_id": "para-687b5ebcd97596743396ab8e3aab19cd",
          "start": 19,
          "end": 35,
          "text": "site-65818177-07"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-7b9ec51d5d44c506d1c21a515ac3390d",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-9ff92571dabb81b55269937e7714ac56",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-41af5b6af4363eee1ab183d6e2d6804c",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-0505a715a67a505092b4f8fcec9c38ab",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-0505a715a67a505092b4f8fcec9c38ab",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-038d220d156df3f1dd11d59297161828",
    "answer": "option-3c44b9c2c8b25713326d466aab71d3f3",
    "evidence": {
      "anchors": [
        {
          "id": "span-ebce9af42baf8a2a5cee5ce8b50e3abc",
          "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
          "paragraph_id": "para-99a7aa674a56f4008b5d3e1ae386e8d4",
          "start": 19,
          "end": 35,
          "text": "site-65818177-08"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-3c44b9c2c8b25713326d466aab71d3f3",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-ef3b6c5f1a431ae2c2a9a71fa18ece54",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-dc589d09be33ad1a5b3ca4bdec75617c",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-1a0f9804ddaac264be2b01f489835c25",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-3c44b9c2c8b25713326d466aab71d3f3",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-41e45025def98cab554750460ae1c8d6",
    "answer": "option-1d89f4c13d9a2cabd0ffe55c86c84767",
    "evidence": {
      "anchors": [
        {
          "id": "span-f38b4109b7f0e26d070de44093c95992",
          "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
          "paragraph_id": "para-8bed1c8d323d85c4f350c9b62904d29c",
          "start": 55,
          "end": 71,
          "text": "site-65818177-09"
        },
        {
          "id": "span-bb76c8558943d4d8d3a0bdf905687c7c",
          "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
          "paragraph_id": "para-53588d4f3acd0fff836fc4b7d1e0c864",
          "start": 0,
          "end": 35,
          "text": "The register lists site-65818177-02"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-1d89f4c13d9a2cabd0ffe55c86c84767",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-7f60fbf295aa26cf9acb2174b7fd346e",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-75bfe4c42fa3c9e8d4095d5906084cb5",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-d9effa0adc6e2103e18d70a4404e9886",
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
          "paragraph": "para-8bed1c8d323d85c4f350c9b62904d29c",
          "contribution": "Synthetic contribution from a."
        },
        {
          "paragraph": "para-53588d4f3acd0fff836fc4b7d1e0c864",
          "contribution": "Synthetic contribution from c."
        }
      ],
      "explanation": "Synthetic fixture combines the specified contributions."
    },
    "author_answer": "option-1d89f4c13d9a2cabd0ffe55c86c84767",
    "key_agreement": true,
    "evidence_validation": "passed"
  }
]
```

## Reviews

### 2026-12-28 19:55:59 +0330 · review · operation-started

[Event 24](events/000024-20261228-195559+0330-review-operation-started.json)

```
{
  "module_id": "1394a893-95c1-4251-9ae7-0ef78568250c",
  "operation": "review",
  "request": {
    "public": {
      "passages": [
        {
          "id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
          "slot": "passage-a",
          "band": "B2",
          "genre": "opinion_article",
          "topic": "public services",
          "purpose": "information_and_argument",
          "title": "site-65818177",
          "paragraphs": [
            {
              "id": "para-8bed1c8d323d85c4f350c9b62904d29c",
              "ref": "a",
              "text": "The register lists site-65818177-00, site-65818177-01, site-65818177-09. 986604: Once the shelves were empty, people brought the books down to the tram stop together. 9432511: At first, the application arrived in a sealed envelope that someone left by the main door. 8415569: Older visitors wanted a bench beside the water so they could rest during the walk. 533711: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3301462 5752411 9558619 6798339 480510"
            },
            {
              "id": "para-74a74c519f53df61a71d5b6f6eefbf43",
              "ref": "b",
              "text": "The register lists site-65818177-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 5463159: The manager cancelled the appointment and put the newspapers back on their original shelf. 4493789: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3646854: The manager cancelled the appointment and put the newspapers back on their original shelf. 9605874 4151418 5641700 1638814 5497991 8006079 5439584 4480577 6494589 8426356 8188166. An inspector visited the archive. She checked the seals."
            },
            {
              "id": "para-53588d4f3acd0fff836fc4b7d1e0c864",
              "ref": "c",
              "text": "The register lists site-65818177-02. 5487485: After lunch, visitors could examine the notes next to the window near the staircase. 1643011: When the rain stopped, the younger volunteers carried every box back inside. 3676039: After lunch, visitors could examine the notes next to the window near the staircase. 8911452: During the second visit, each child received a card with a picture of the garden. 5375947 946089 242181 1889070 1589357 2612391 4541466 6673251 4940903 4488601 2292582 8397426"
            },
            {
              "id": "para-7a5dc2ea120c30c8cd25934ac1ab5137",
              "ref": "d",
              "text": "The register lists site-65818177-03. 8170826: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 1576902: During the second visit, each child received a card with a picture of the garden. 5211121: The new assistant was patient with callers and always let them explain what had happened. 2080848: During the second visit, each child received a card with a picture of the garden. 3741008 1445276 8140302 6188723 5237993 4840278 4768806"
            },
            {
              "id": "para-0303835b1a390cef5a15b5aec9e80a48",
              "ref": "e",
              "text": "The register lists site-65818177-04. 9223591: A month earlier, these changes would have seemed impossible to everyone in the room. 5278471: Older visitors wanted a bench beside the water so they could rest during the walk. 6300613: When the rain stopped, the younger volunteers carried every box back inside. 4138584: One director worried that changing the entrance would make the building harder to find. 6808321 6754115 2983322 1617469 9985649 9105928 5403651 978284 8854378 1303768 6678795 894963"
            },
            {
              "id": "para-dd35400bf31aaca49a494fc7c7d8a114",
              "ref": "f",
              "text": "The register lists site-65818177-05. 7708494: The manager cancelled the appointment and put the newspapers back on their original shelf. 9338950: Several neighbours hoped to share the equipment, although the old timetable made that hard. 977064: The group met without a formal chair, since nobody had offered to lead the discussion. 8535362: One director worried that changing the entrance would make the building harder to find. 4274204 9758173 7625929 1826113 7898803 6769021 9057350 8995124 4008310 7236670"
            },
            {
              "id": "para-edafd6d830914fb2c9f1d531b242d81a",
              "ref": "g",
              "text": "The register lists site-65818177-06. 5025904: Once the shelves were empty, people brought the books down to the tram stop together. 2053116: The night staff disagreed with the decision and asked the director to leave the gate open. 206705: The new assistant was patient with callers and always let them explain what had happened. 1223154: People agreed to keep detailed records and come back before the end of the month. 3353251 4714968 2200760 9984759 6559984 2193747"
            },
            {
              "id": "para-687b5ebcd97596743396ab8e3aab19cd",
              "ref": "h",
              "text": "The register lists site-65818177-07. 4457082: People agreed to keep detailed records and come back before the end of the month. 7625104: Several neighbours hoped to share the equipment, although the old timetable made that hard. 1572849: One director worried that changing the entrance would make the building harder to find. 4330311: One director worried that changing the entrance would make the building harder to find. 4483063 6025600 5737911 9496432 8092784 5876277 3756888 9689906 7470545 1623785"
            },
            {
              "id": "para-99a7aa674a56f4008b5d3e1ae386e8d4",
              "ref": "i",
              "text": "The register lists site-65818177-08. 7804708: Several neighbours hoped to share the equipment, although the old timetable made that hard. 7183442: The new assistant was patient with callers and always let them explain what had happened. 3061557: Several neighbours hoped to share the equipment, although the old timetable made that hard. 7226887: After lunch, visitors could examine the notes next to the window near the staircase. 9229569 1051942 4647526 6066125 9955280 9752166 711566 4936274 775324 6279299"
            }
          ],
          "groups": [
            {
              "ref": "g-e",
              "reuse": false,
              "options": [
                {
                  "ref": "d",
                  "text": "Option d"
                },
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
                }
              ],
              "instructions": "Complete the task.",
              "headers": "[redacted]"
            }
          ],
          "sentences": [
            {
              "ref": "a",
              "text": "[a1] The register lists site-65818177-00, site-65818177-01, site-65818177-09. [a2] 986604: Once the shelves were empty, people brought the books down to the tram stop together. [a3] 9432511: At first, the application arrived in a sealed envelope that someone left by the main door. [a4] 8415569: Older visitors wanted a bench beside the water so they could rest during the walk. [a5] 533711: Several neighbours hoped to share the equipment, although the old timetable made that hard. [a6] 3301462 5752411 9558619 6798339 480510"
            },
            {
              "ref": "b",
              "text": "[b1] The register lists site-65818177-03. [b2] It is open. [b3] The cabinet and the ledger are locked, and the noticeboard is covered. [b4] 5463159: The manager cancelled the appointment and put the newspapers back on their original shelf. [b5] 4493789: Several neighbours hoped to share the equipment, although the old timetable made that hard. [b6] 3646854: The manager cancelled the appointment and put the newspapers back on their original shelf. [b7] 9605874 4151418 5641700 1638814 5497991 8006079 5439584 4480577 6494589 8426356 8188166. [b8] An inspector visited the archive. [b9] She checked the seals."
            },
            {
              "ref": "c",
              "text": "[c1] The register lists site-65818177-02. [c2] 5487485: After lunch, visitors could examine the notes next to the window near the staircase. [c3] 1643011: When the rain stopped, the younger volunteers carried every box back inside. [c4] 3676039: After lunch, visitors could examine the notes next to the window near the staircase. [c5] 8911452: During the second visit, each child received a card with a picture of the garden. [c6] 5375947 946089 242181 1889070 1589357 2612391 4541466 6673251 4940903 4488601 2292582 8397426"
            },
            {
              "ref": "d",
              "text": "[d1] The register lists site-65818177-03. [d2] 8170826: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. [d3] 1576902: During the second visit, each child received a card with a picture of the garden. [d4] 5211121: The new assistant was patient with callers and always let them explain what had happened. [d5] 2080848: During the second visit, each child received a card with a picture of the garden. [d6] 3741008 1445276 8140302 6188723 5237993 4840278 4768806"
            },
            {
              "ref": "e",
              "text": "[e1] The register lists site-65818177-04. [e2] 9223591: A month earlier, these changes would have seemed impossible to everyone in the room. [e3] 5278471: Older visitors wanted a bench beside the water so they could rest during the walk. [e4] 6300613: When the rain stopped, the younger volunteers carried every box back inside. [e5] 4138584: One director worried that changing the entrance would make the building harder to find. [e6] 6808321 6754115 2983322 1617469 9985649 9105928 5403651 978284 8854378 1303768 6678795 894963"
            },
            {
              "ref": "f",
              "text": "[f1] The register lists site-65818177-05. [f2] 7708494: The manager cancelled the appointment and put the newspapers back on their original shelf. [f3] 9338950: Several neighbours hoped to share the equipment, although the old timetable made that hard. [f4] 977064: The group met without a formal chair, since nobody had offered to lead the discussion. [f5] 8535362: One director worried that changing the entrance would make the building harder to find. [f6] 4274204 9758173 7625929 1826113 7898803 6769021 9057350 8995124 4008310 7236670"
            },
            {
              "ref": "g",
              "text": "[g1] The register lists site-65818177-06. [g2] 5025904: Once the shelves were empty, people brought the books down to the tram stop together. [g3] 2053116: The night staff disagreed with the decision and asked the director to leave the gate open. [g4] 206705: The new assistant was patient with callers and always let them explain what had happened. [g5] 1223154: People agreed to keep detailed records and come back before the end of the month. [g6] 3353251 4714968 2200760 9984759 6559984 2193747"
            },
            {
              "ref": "h",
              "text": "[h1] The register lists site-65818177-07. [h2] 4457082: People agreed to keep detailed records and come back before the end of the month. [h3] 7625104: Several neighbours hoped to share the equipment, although the old timetable made that hard. [h4] 1572849: One director worried that changing the entrance would make the building harder to find. [h5] 4330311: One director worried that changing the entrance would make the building harder to find. [h6] 4483063 6025600 5737911 9496432 8092784 5876277 3756888 9689906 7470545 1623785"
            },
            {
              "ref": "i",
              "text": "[i1] The register lists site-65818177-08. [i2] 7804708: Several neighbours hoped to share the equipment, although the old timetable made that hard. [i3] 7183442: The new assistant was patient with callers and always let them explain what had happened. [i4] 3061557: Several neighbours hoped to share the equipment, although the old timetable made that hard. [i5] 7226887: After lunch, visitors could examine the notes next to the window near the staircase. [i6] 9229569 1051942 4647526 6066125 9955280 9752166 711566 4936274 775324 6279299"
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
            "b8",
            "b9",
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
          "passage_version": "328c4a986871d98b217141894c2856db1bb2d50fc2cdeb8ffe40e53b9fb18e4c"
        }
      ],
      "questions": [
        {
          "id": "unit-1a34da6bbafb7dee931f8c2766b83a52",
          "slot": "q-a-1",
          "family": "SHORT_ANSWER",
          "prompt": "What site-65818177 detail appears at number 1?",
          "competency": "R02",
          "passage": "passage-a",
          "difficulty": "A1",
          "max_words": 4,
          "contextual_scope": "opening"
        },
        {
          "id": "unit-e53c16240ad55109b6d3658295c24762",
          "slot": "q-a-2",
          "family": "SHORT_ANSWER",
          "prompt": "What site-65818177 detail appears at number 2?",
          "competency": "R02",
          "passage": "passage-a",
          "difficulty": "A1",
          "max_words": 4,
          "contextual_scope": "opening"
        },
        {
          "id": "unit-5e542844dac0e6d2b5e40cd6b15db5ee",
          "slot": "q-a-3",
          "family": "VOCABULARY_IN_CONTEXT",
          "prompt": "What site-65818177 detail appears at number 3?",
          "competency": "R03",
          "passage": "passage-a",
          "difficulty": "A2",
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
        },
        {
          "id": "unit-22c0ab4d712c68eaf16461346977bdc7",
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
            "text": "It"
          },
          "contextual_scope": "target_and_antecedent"
        },
        {
          "id": "unit-0fca192b007409f027d5a46a2b7bedf5",
          "slot": "q-a-5",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-65818177 detail appears at number 5?",
          "competency": "R01",
          "passage": "passage-a",
          "difficulty": "B1",
          "options": [
            {
              "ref": "d",
              "text": "Option d"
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
              "ref": "a",
              "text": "Option a"
            }
          ],
          "contextual_scope": "whole_passage"
        },
        {
          "id": "unit-b224cb8bd225b36bcfe6e5237f4407eb",
          "slot": "q-a-6",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-65818177 detail appears at number 6?",
          "competency": "R04",
          "passage": "passage-a",
          "difficulty": "B1",
          "group": "g-e",
          "contextual_scope": "contextual"
        },
        {
          "id": "unit-bf4c1150d1a304ef187da16b7a1aa012",
          "slot": "q-a-7",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-65818177 detail appears at number 7?",
          "competency": "R08",
          "passage": "passage-a",
          "difficulty": "B2",
          "group": "g-e",
          "contextual_scope": "contextual"
        },
        {
          "id": "unit-0fa1d9badb1829b018434fd19e207317",
          "slot": "q-a-8",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-65818177 detail appears at number 8?",
          "competency": "R05",
          "passage": "passage-a",
          "difficulty": "C2",
          "group": "g-e",
          "contextual_scope": "contextual"
        },
        {
          "id": "unit-038d220d156df3f1dd11d59297161828",
          "slot": "q-a-9",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-65818177 detail appears at number 9?",
          "competency": "R07",
          "passage": "passage-a",
          "difficulty": "C1",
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
          "contextual_scope": "whole_passage_search"
        },
        {
          "id": "unit-41e45025def98cab554750460ae1c8d6",
          "slot": "q-a-10",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-65818177 detail appears at number 10?",
          "competency": "R09",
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
          "contextual_scope": "cross_paragraph"
        }
      ]
    }
  }
}
```

### 2026-12-28 19:56:00 +0330 · review · decoded-response

[Event 25](events/000025-20261228-195600+0330-review-decoded-response.json)

```
{
  "units": [
    {
      "family": "SHORT_ANSWER",
      "question": "q-a-1",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "site-65818177-00",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-65818177-00"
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
      "answer": "site-65818177-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-65818177-01"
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
            "text": "site-65818177-02"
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
            "text": "site-65818177-04"
          },
          {
            "paragraph": "g",
            "text": "The register lists site-65818177-06"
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
            "text": "site-65818177-05"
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
            "text": "site-65818177-06"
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
            "text": "site-65818177-07"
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
            "text": "site-65818177-08"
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
            "text": "site-65818177-09"
          },
          {
            "paragraph": "c",
            "text": "The register lists site-65818177-02"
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
      "dimension": "reference",
      "affected": [
        "q-a-4"
      ],
      "severity": "major",
      "reason": "The original target is ambiguous."
    }
  ]
}
```

### 2026-12-28 19:56:00 +0330 · review · normalized-response

[Event 26](events/000026-20261228-195600+0330-review-normalized-response.json)

```
{
  "units": [
    {
      "family": "SHORT_ANSWER",
      "question": "q-a-1",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "site-65818177-00",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-65818177-00"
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
      "answer": "site-65818177-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-65818177-01"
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
            "text": "site-65818177-02"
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
            "text": "site-65818177-04"
          },
          {
            "paragraph": "g",
            "text": "The register lists site-65818177-06"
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
            "text": "site-65818177-05"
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
            "text": "site-65818177-06"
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
            "text": "site-65818177-07"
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
            "text": "site-65818177-08"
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
            "text": "site-65818177-09"
          },
          {
            "paragraph": "c",
            "text": "The register lists site-65818177-02"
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
      "dimension": "reference",
      "affected": [
        "q-a-4"
      ],
      "severity": "major",
      "reason": "The original target is ambiguous."
    }
  ]
}
```

### 2026-12-28 19:56:00 +0330 · review · validated-response

[Event 27](events/000027-20261228-195600+0330-review-validated-response.json)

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
      "dimension": "reference",
      "severity": "major",
      "affected": [
        "q-a-4"
      ],
      "reason": "The original target is ambiguous.",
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
      "answer": "site-65818177-00",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-65818177-00"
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
      "answer": "site-65818177-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-65818177-01"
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
            "text": "site-65818177-02"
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
            "text": "site-65818177-04"
          },
          {
            "paragraph": "g",
            "text": "The register lists site-65818177-06"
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
            "text": "site-65818177-05"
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
            "text": "site-65818177-06"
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
            "text": "site-65818177-07"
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
            "text": "site-65818177-08"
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
            "text": "site-65818177-09"
          },
          {
            "paragraph": "c",
            "text": "The register lists site-65818177-02"
          }
        ],
        "sentence_ids": []
      }
    }
  ]
}
```

### 2026-12-28 19:56:00 +0330 · review · canonical-review

[Event 30](events/000030-20261228-195600+0330-review-canonical-review.json)

```
{
  "contract_id": "reading-module-review",
  "contract_version": "2.6.0",
  "units": [
    {
      "unit_id": "unit-1a34da6bbafb7dee931f8c2766b83a52",
      "answer": "site-65818177-00",
      "evidence": {
        "anchors": [
          {
            "id": "span-6ed32cf8bd7beb902e17ef53b595fc46",
            "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
            "paragraph_id": "para-8bed1c8d323d85c4f350c9b62904d29c",
            "start": 19,
            "end": 35,
            "text": "site-65818177-00"
          }
        ],
        "searched_paragraph_ids": [],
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
      "unit_id": "unit-e53c16240ad55109b6d3658295c24762",
      "answer": "site-65818177-01",
      "evidence": {
        "anchors": [
          {
            "id": "span-14280c42bc5a41638e513c0a47e866ab",
            "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
            "paragraph_id": "para-8bed1c8d323d85c4f350c9b62904d29c",
            "start": 37,
            "end": 53,
            "text": "site-65818177-01"
          }
        ],
        "searched_paragraph_ids": [],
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
      "unit_id": "unit-5e542844dac0e6d2b5e40cd6b15db5ee",
      "answer": "option-496d759c5fe81a9fe6dcf26591f6c81a",
      "evidence": {
        "anchors": [
          {
            "id": "span-cc9655509332e088fecea61b3a0fe124",
            "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
            "paragraph_id": "para-53588d4f3acd0fff836fc4b7d1e0c864",
            "start": 19,
            "end": 35,
            "text": "site-65818177-02"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-496d759c5fe81a9fe6dcf26591f6c81a",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-825821d24a3baab394ca0064da07188e",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-4d2998bb7b11e0f28cf006e87c3cfcf5",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-a3ac6e3ab74089798bd09105fa803d7d",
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
      "unit_id": "unit-22c0ab4d712c68eaf16461346977bdc7",
      "answer": "option-a3ef5d42e09b6dcd3a488853dc7c1dc3",
      "evidence": {
        "anchors": [
          {
            "id": "expression-52cc022a585268c5ea7e60b1a4a1f2d9",
            "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
            "paragraph_id": "para-74a74c519f53df61a71d5b6f6eefbf43",
            "start": 37,
            "end": 39,
            "text": "It"
          },
          {
            "id": "option-a3ef5d42e09b6dcd3a488853dc7c1dc3",
            "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
            "paragraph_id": "para-74a74c519f53df61a71d5b6f6eefbf43",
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
          "option": "option-a3ef5d42e09b6dcd3a488853dc7c1dc3",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-736e630d502c3cde371cbde53776b10d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-dea0a652a85db1eaffd50ef4e497f1ee",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-acbac2e991fd1e47adafea2d0704f5ef",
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
      "unit_id": "unit-0fca192b007409f027d5a46a2b7bedf5",
      "answer": "option-ee74b524a6b0608c43a92af5a8199db6",
      "evidence": {
        "anchors": [
          {
            "id": "span-f715d184e3700903fc3aa31b40645ed9",
            "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
            "paragraph_id": "para-0303835b1a390cef5a15b5aec9e80a48",
            "start": 19,
            "end": 35,
            "text": "site-65818177-04"
          },
          {
            "id": "span-079d3065595f59f47e1cadb2d32b0abe",
            "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
            "paragraph_id": "para-edafd6d830914fb2c9f1d531b242d81a",
            "start": 0,
            "end": 35,
            "text": "The register lists site-65818177-06"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-ee74b524a6b0608c43a92af5a8199db6",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-8ee38112d09c6bed2391d801ca871064",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-792850f59102a03bb7159f70b509d35a",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-33c68e3e62c1a1bde2f146394e4e63cd",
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
      "unit_id": "unit-b224cb8bd225b36bcfe6e5237f4407eb",
      "answer": "option-9ff92571dabb81b55269937e7714ac56",
      "evidence": {
        "anchors": [
          {
            "id": "span-280f3564b38368ecf48e6152d7e2777f",
            "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
            "paragraph_id": "para-dd35400bf31aaca49a494fc7c7d8a114",
            "start": 19,
            "end": 35,
            "text": "site-65818177-05"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-7b9ec51d5d44c506d1c21a515ac3390d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-9ff92571dabb81b55269937e7714ac56",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-41af5b6af4363eee1ab183d6e2d6804c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-0505a715a67a505092b4f8fcec9c38ab",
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
      "unit_id": "unit-bf4c1150d1a304ef187da16b7a1aa012",
      "answer": "option-41af5b6af4363eee1ab183d6e2d6804c",
      "evidence": {
        "anchors": [
          {
            "id": "span-293903c51059ca2b0c3dca21116e54a3",
            "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
            "paragraph_id": "para-edafd6d830914fb2c9f1d531b242d81a",
            "start": 19,
            "end": 35,
            "text": "site-65818177-06"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-7b9ec51d5d44c506d1c21a515ac3390d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-9ff92571dabb81b55269937e7714ac56",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-41af5b6af4363eee1ab183d6e2d6804c",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-0505a715a67a505092b4f8fcec9c38ab",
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
      "unit_id": "unit-0fa1d9badb1829b018434fd19e207317",
      "answer": "option-0505a715a67a505092b4f8fcec9c38ab",
      "evidence": {
        "anchors": [
          {
            "id": "span-9c475b9592439e6cb4974211e519f4d7",
            "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
            "paragraph_id": "para-687b5ebcd97596743396ab8e3aab19cd",
            "start": 19,
            "end": 35,
            "text": "site-65818177-07"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-7b9ec51d5d44c506d1c21a515ac3390d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-9ff92571dabb81b55269937e7714ac56",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-41af5b6af4363eee1ab183d6e2d6804c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-0505a715a67a505092b4f8fcec9c38ab",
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
      "unit_id": "unit-038d220d156df3f1dd11d59297161828",
      "answer": "option-3c44b9c2c8b25713326d466aab71d3f3",
      "evidence": {
        "anchors": [
          {
            "id": "span-49a40919e6a2ecab00a314cd5c3b3139",
            "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
            "paragraph_id": "para-99a7aa674a56f4008b5d3e1ae386e8d4",
            "start": 19,
            "end": 35,
            "text": "site-65818177-08"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-3c44b9c2c8b25713326d466aab71d3f3",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-ef3b6c5f1a431ae2c2a9a71fa18ece54",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-dc589d09be33ad1a5b3ca4bdec75617c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-1a0f9804ddaac264be2b01f489835c25",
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
      "unit_id": "unit-41e45025def98cab554750460ae1c8d6",
      "answer": "option-1d89f4c13d9a2cabd0ffe55c86c84767",
      "evidence": {
        "anchors": [
          {
            "id": "span-edd25f22b46d777d1dfaaf624945c410",
            "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
            "paragraph_id": "para-8bed1c8d323d85c4f350c9b62904d29c",
            "start": 55,
            "end": 71,
            "text": "site-65818177-09"
          },
          {
            "id": "span-698b7d13231cadba899487a7e5ad05e4",
            "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
            "paragraph_id": "para-53588d4f3acd0fff836fc4b7d1e0c864",
            "start": 0,
            "end": 35,
            "text": "The register lists site-65818177-02"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-1d89f4c13d9a2cabd0ffe55c86c84767",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-7f60fbf295aa26cf9acb2174b7fd346e",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-75bfe4c42fa3c9e8d4095d5906084cb5",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-d9effa0adc6e2103e18d70a4404e9886",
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
            "paragraph": "para-8bed1c8d323d85c4f350c9b62904d29c",
            "contribution": "Synthetic contribution from a."
          },
          {
            "paragraph": "para-53588d4f3acd0fff836fc4b7d1e0c864",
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
      "dimension": "reference",
      "affected_ids": [
        "unit-22c0ab4d712c68eaf16461346977bdc7"
      ],
      "reason": "The original target is ambiguous.",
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
      "unit_id": "unit-1a34da6bbafb7dee931f8c2766b83a52",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-e53c16240ad55109b6d3658295c24762",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-5e542844dac0e6d2b5e40cd6b15db5ee",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-22c0ab4d712c68eaf16461346977bdc7",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-0fca192b007409f027d5a46a2b7bedf5",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-b224cb8bd225b36bcfe6e5237f4407eb",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-bf4c1150d1a304ef187da16b7a1aa012",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-0fa1d9badb1829b018434fd19e207317",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-038d220d156df3f1dd11d59297161828",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-41e45025def98cab554750460ae1c8d6",
      "source": "reviewer_selected"
    }
  ]
}
```

### 2026-12-28 19:56:00 +0330 · review · question-dependencies

[Event 31](events/000031-20261228-195600+0330-review-question-dependencies.json)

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

### 2026-12-28 19:56:00 +0330 · review · operation-started

[Event 43](events/000043-20261228-195600+0330-review-operation-started.json)

```
{
  "module_id": "a6cbc6ef-3fa0-48fd-bf15-3caddf267665",
  "operation": "review",
  "request": {
    "public": {
      "passages": [
        {
          "id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
          "slot": "passage-a",
          "band": "B2",
          "genre": "opinion_article",
          "topic": "public services",
          "purpose": "information_and_argument",
          "title": "site-65818177",
          "paragraphs": [
            {
              "id": "para-8bed1c8d323d85c4f350c9b62904d29c",
              "ref": "a",
              "text": "The register lists site-65818177-00, site-65818177-01, site-65818177-09. 986604: Once the shelves were empty, people brought the books down to the tram stop together. 9432511: At first, the application arrived in a sealed envelope that someone left by the main door. 8415569: Older visitors wanted a bench beside the water so they could rest during the walk. 533711: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3301462 5752411 9558619 6798339 480510"
            },
            {
              "id": "para-74a74c519f53df61a71d5b6f6eefbf43",
              "ref": "b",
              "text": "The register lists site-65818177-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 5463159: The manager cancelled the appointment and put the newspapers back on their original shelf. 4493789: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3646854: The manager cancelled the appointment and put the newspapers back on their original shelf. 9605874 4151418 5641700 1638814 5497991 8006079 5439584 4480577 6494589 8426356 8188166. An inspector visited the archive. She checked the seals."
            },
            {
              "id": "para-53588d4f3acd0fff836fc4b7d1e0c864",
              "ref": "c",
              "text": "The register lists site-65818177-02. 5487485: After lunch, visitors could examine the notes next to the window near the staircase. 1643011: When the rain stopped, the younger volunteers carried every box back inside. 3676039: After lunch, visitors could examine the notes next to the window near the staircase. 8911452: During the second visit, each child received a card with a picture of the garden. 5375947 946089 242181 1889070 1589357 2612391 4541466 6673251 4940903 4488601 2292582 8397426"
            },
            {
              "id": "para-7a5dc2ea120c30c8cd25934ac1ab5137",
              "ref": "d",
              "text": "The register lists site-65818177-03. 8170826: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 1576902: During the second visit, each child received a card with a picture of the garden. 5211121: The new assistant was patient with callers and always let them explain what had happened. 2080848: During the second visit, each child received a card with a picture of the garden. 3741008 1445276 8140302 6188723 5237993 4840278 4768806"
            },
            {
              "id": "para-0303835b1a390cef5a15b5aec9e80a48",
              "ref": "e",
              "text": "The register lists site-65818177-04. 9223591: A month earlier, these changes would have seemed impossible to everyone in the room. 5278471: Older visitors wanted a bench beside the water so they could rest during the walk. 6300613: When the rain stopped, the younger volunteers carried every box back inside. 4138584: One director worried that changing the entrance would make the building harder to find. 6808321 6754115 2983322 1617469 9985649 9105928 5403651 978284 8854378 1303768 6678795 894963"
            },
            {
              "id": "para-dd35400bf31aaca49a494fc7c7d8a114",
              "ref": "f",
              "text": "The register lists site-65818177-05. 7708494: The manager cancelled the appointment and put the newspapers back on their original shelf. 9338950: Several neighbours hoped to share the equipment, although the old timetable made that hard. 977064: The group met without a formal chair, since nobody had offered to lead the discussion. 8535362: One director worried that changing the entrance would make the building harder to find. 4274204 9758173 7625929 1826113 7898803 6769021 9057350 8995124 4008310 7236670"
            },
            {
              "id": "para-edafd6d830914fb2c9f1d531b242d81a",
              "ref": "g",
              "text": "The register lists site-65818177-06. 5025904: Once the shelves were empty, people brought the books down to the tram stop together. 2053116: The night staff disagreed with the decision and asked the director to leave the gate open. 206705: The new assistant was patient with callers and always let them explain what had happened. 1223154: People agreed to keep detailed records and come back before the end of the month. 3353251 4714968 2200760 9984759 6559984 2193747"
            },
            {
              "id": "para-687b5ebcd97596743396ab8e3aab19cd",
              "ref": "h",
              "text": "The register lists site-65818177-07. 4457082: People agreed to keep detailed records and come back before the end of the month. 7625104: Several neighbours hoped to share the equipment, although the old timetable made that hard. 1572849: One director worried that changing the entrance would make the building harder to find. 4330311: One director worried that changing the entrance would make the building harder to find. 4483063 6025600 5737911 9496432 8092784 5876277 3756888 9689906 7470545 1623785"
            },
            {
              "id": "para-99a7aa674a56f4008b5d3e1ae386e8d4",
              "ref": "i",
              "text": "The register lists site-65818177-08. 7804708: Several neighbours hoped to share the equipment, although the old timetable made that hard. 7183442: The new assistant was patient with callers and always let them explain what had happened. 3061557: Several neighbours hoped to share the equipment, although the old timetable made that hard. 7226887: After lunch, visitors could examine the notes next to the window near the staircase. 9229569 1051942 4647526 6066125 9955280 9752166 711566 4936274 775324 6279299"
            }
          ],
          "groups": [
            {
              "ref": "g-e",
              "reuse": false,
              "options": [
                {
                  "ref": "d",
                  "text": "Option d"
                },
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
                }
              ],
              "instructions": "Complete the task.",
              "headers": "[redacted]"
            }
          ],
          "sentences": [
            {
              "ref": "a",
              "text": "[a1] The register lists site-65818177-00, site-65818177-01, site-65818177-09. [a2] 986604: Once the shelves were empty, people brought the books down to the tram stop together. [a3] 9432511: At first, the application arrived in a sealed envelope that someone left by the main door. [a4] 8415569: Older visitors wanted a bench beside the water so they could rest during the walk. [a5] 533711: Several neighbours hoped to share the equipment, although the old timetable made that hard. [a6] 3301462 5752411 9558619 6798339 480510"
            },
            {
              "ref": "b",
              "text": "[b1] The register lists site-65818177-03. [b2] It is open. [b3] The cabinet and the ledger are locked, and the noticeboard is covered. [b4] 5463159: The manager cancelled the appointment and put the newspapers back on their original shelf. [b5] 4493789: Several neighbours hoped to share the equipment, although the old timetable made that hard. [b6] 3646854: The manager cancelled the appointment and put the newspapers back on their original shelf. [b7] 9605874 4151418 5641700 1638814 5497991 8006079 5439584 4480577 6494589 8426356 8188166. [b8] An inspector visited the archive. [b9] She checked the seals."
            },
            {
              "ref": "c",
              "text": "[c1] The register lists site-65818177-02. [c2] 5487485: After lunch, visitors could examine the notes next to the window near the staircase. [c3] 1643011: When the rain stopped, the younger volunteers carried every box back inside. [c4] 3676039: After lunch, visitors could examine the notes next to the window near the staircase. [c5] 8911452: During the second visit, each child received a card with a picture of the garden. [c6] 5375947 946089 242181 1889070 1589357 2612391 4541466 6673251 4940903 4488601 2292582 8397426"
            },
            {
              "ref": "d",
              "text": "[d1] The register lists site-65818177-03. [d2] 8170826: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. [d3] 1576902: During the second visit, each child received a card with a picture of the garden. [d4] 5211121: The new assistant was patient with callers and always let them explain what had happened. [d5] 2080848: During the second visit, each child received a card with a picture of the garden. [d6] 3741008 1445276 8140302 6188723 5237993 4840278 4768806"
            },
            {
              "ref": "e",
              "text": "[e1] The register lists site-65818177-04. [e2] 9223591: A month earlier, these changes would have seemed impossible to everyone in the room. [e3] 5278471: Older visitors wanted a bench beside the water so they could rest during the walk. [e4] 6300613: When the rain stopped, the younger volunteers carried every box back inside. [e5] 4138584: One director worried that changing the entrance would make the building harder to find. [e6] 6808321 6754115 2983322 1617469 9985649 9105928 5403651 978284 8854378 1303768 6678795 894963"
            },
            {
              "ref": "f",
              "text": "[f1] The register lists site-65818177-05. [f2] 7708494: The manager cancelled the appointment and put the newspapers back on their original shelf. [f3] 9338950: Several neighbours hoped to share the equipment, although the old timetable made that hard. [f4] 977064: The group met without a formal chair, since nobody had offered to lead the discussion. [f5] 8535362: One director worried that changing the entrance would make the building harder to find. [f6] 4274204 9758173 7625929 1826113 7898803 6769021 9057350 8995124 4008310 7236670"
            },
            {
              "ref": "g",
              "text": "[g1] The register lists site-65818177-06. [g2] 5025904: Once the shelves were empty, people brought the books down to the tram stop together. [g3] 2053116: The night staff disagreed with the decision and asked the director to leave the gate open. [g4] 206705: The new assistant was patient with callers and always let them explain what had happened. [g5] 1223154: People agreed to keep detailed records and come back before the end of the month. [g6] 3353251 4714968 2200760 9984759 6559984 2193747"
            },
            {
              "ref": "h",
              "text": "[h1] The register lists site-65818177-07. [h2] 4457082: People agreed to keep detailed records and come back before the end of the month. [h3] 7625104: Several neighbours hoped to share the equipment, although the old timetable made that hard. [h4] 1572849: One director worried that changing the entrance would make the building harder to find. [h5] 4330311: One director worried that changing the entrance would make the building harder to find. [h6] 4483063 6025600 5737911 9496432 8092784 5876277 3756888 9689906 7470545 1623785"
            },
            {
              "ref": "i",
              "text": "[i1] The register lists site-65818177-08. [i2] 7804708: Several neighbours hoped to share the equipment, although the old timetable made that hard. [i3] 7183442: The new assistant was patient with callers and always let them explain what had happened. [i4] 3061557: Several neighbours hoped to share the equipment, although the old timetable made that hard. [i5] 7226887: After lunch, visitors could examine the notes next to the window near the staircase. [i6] 9229569 1051942 4647526 6066125 9955280 9752166 711566 4936274 775324 6279299"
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
            "b8",
            "b9",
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
          "passage_version": "328c4a986871d98b217141894c2856db1bb2d50fc2cdeb8ffe40e53b9fb18e4c"
        }
      ],
      "questions": [
        {
          "id": "unit-1a34da6bbafb7dee931f8c2766b83a52",
          "slot": "q-a-1",
          "family": "SHORT_ANSWER",
          "prompt": "What site-65818177 detail appears at number 1?",
          "competency": "R02",
          "passage": "passage-a",
          "difficulty": "A1",
          "max_words": 4,
          "contextual_scope": "opening"
        },
        {
          "id": "unit-e53c16240ad55109b6d3658295c24762",
          "slot": "q-a-2",
          "family": "SHORT_ANSWER",
          "prompt": "What site-65818177 detail appears at number 2?",
          "competency": "R02",
          "passage": "passage-a",
          "difficulty": "A1",
          "max_words": 4,
          "contextual_scope": "opening"
        },
        {
          "id": "unit-5e542844dac0e6d2b5e40cd6b15db5ee",
          "slot": "q-a-3",
          "family": "VOCABULARY_IN_CONTEXT",
          "prompt": "What site-65818177 detail appears at number 3?",
          "competency": "R03",
          "passage": "passage-a",
          "difficulty": "A2",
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
        },
        {
          "id": "unit-22c0ab4d712c68eaf16461346977bdc7",
          "slot": "q-a-4",
          "family": "REFERENCE_IDENTIFICATION",
          "prompt": "In paragraph B, what does “She” refer to?",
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
              "text": "An inspector"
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
            "text": "She"
          },
          "contextual_scope": "target_and_antecedent"
        },
        {
          "id": "unit-0fca192b007409f027d5a46a2b7bedf5",
          "slot": "q-a-5",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-65818177 detail appears at number 5?",
          "competency": "R01",
          "passage": "passage-a",
          "difficulty": "B1",
          "options": [
            {
              "ref": "d",
              "text": "Option d"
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
              "ref": "a",
              "text": "Option a"
            }
          ],
          "contextual_scope": "whole_passage"
        },
        {
          "id": "unit-b224cb8bd225b36bcfe6e5237f4407eb",
          "slot": "q-a-6",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-65818177 detail appears at number 6?",
          "competency": "R04",
          "passage": "passage-a",
          "difficulty": "B1",
          "group": "g-e",
          "contextual_scope": "contextual"
        },
        {
          "id": "unit-bf4c1150d1a304ef187da16b7a1aa012",
          "slot": "q-a-7",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-65818177 detail appears at number 7?",
          "competency": "R08",
          "passage": "passage-a",
          "difficulty": "B2",
          "group": "g-e",
          "contextual_scope": "contextual"
        },
        {
          "id": "unit-0fa1d9badb1829b018434fd19e207317",
          "slot": "q-a-8",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-65818177 detail appears at number 8?",
          "competency": "R05",
          "passage": "passage-a",
          "difficulty": "C2",
          "group": "g-e",
          "contextual_scope": "contextual"
        },
        {
          "id": "unit-038d220d156df3f1dd11d59297161828",
          "slot": "q-a-9",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-65818177 detail appears at number 9?",
          "competency": "R07",
          "passage": "passage-a",
          "difficulty": "C1",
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
          "contextual_scope": "whole_passage_search"
        },
        {
          "id": "unit-41e45025def98cab554750460ae1c8d6",
          "slot": "q-a-10",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-65818177 detail appears at number 10?",
          "competency": "R09",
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
          "contextual_scope": "cross_paragraph"
        }
      ]
    }
  }
}
```

### 2026-12-28 19:56:00 +0330 · review · decoded-response

[Event 44](events/000044-20261228-195600+0330-review-decoded-response.json)

```
{
  "units": [
    {
      "family": "SHORT_ANSWER",
      "question": "q-a-1",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "site-65818177-00",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-65818177-00"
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
      "answer": "site-65818177-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-65818177-01"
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
            "text": "site-65818177-02"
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
            "text": "She"
          },
          {
            "paragraph": "b",
            "text": "An inspector"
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
            "text": "site-65818177-04"
          },
          {
            "paragraph": "g",
            "text": "The register lists site-65818177-06"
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
            "text": "site-65818177-05"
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
            "text": "site-65818177-06"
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
            "text": "site-65818177-07"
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
            "text": "site-65818177-08"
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
            "text": "site-65818177-09"
          },
          {
            "paragraph": "c",
            "text": "The register lists site-65818177-02"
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

### 2026-12-28 19:56:00 +0330 · review · normalized-response

[Event 45](events/000045-20261228-195600+0330-review-normalized-response.json)

```
{
  "units": [
    {
      "family": "SHORT_ANSWER",
      "question": "q-a-1",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "site-65818177-00",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-65818177-00"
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
      "answer": "site-65818177-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-65818177-01"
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
            "text": "site-65818177-02"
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
            "text": "She"
          },
          {
            "paragraph": "b",
            "text": "An inspector"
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
            "text": "site-65818177-04"
          },
          {
            "paragraph": "g",
            "text": "The register lists site-65818177-06"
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
            "text": "site-65818177-05"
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
            "text": "site-65818177-06"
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
            "text": "site-65818177-07"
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
            "text": "site-65818177-08"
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
            "text": "site-65818177-09"
          },
          {
            "paragraph": "c",
            "text": "The register lists site-65818177-02"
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

### 2026-12-28 19:56:00 +0330 · review · validated-response

[Event 46](events/000046-20261228-195600+0330-review-validated-response.json)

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
      "answer": "site-65818177-00",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-65818177-00"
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
      "answer": "site-65818177-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-65818177-01"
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
            "text": "site-65818177-02"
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
            "text": "She"
          },
          {
            "paragraph": "b",
            "text": "An inspector"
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
            "text": "site-65818177-04"
          },
          {
            "paragraph": "g",
            "text": "The register lists site-65818177-06"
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
            "text": "site-65818177-05"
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
            "text": "site-65818177-06"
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
            "text": "site-65818177-07"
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
            "text": "site-65818177-08"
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
            "text": "site-65818177-09"
          },
          {
            "paragraph": "c",
            "text": "The register lists site-65818177-02"
          }
        ],
        "sentence_ids": []
      }
    }
  ]
}
```

### 2026-12-28 19:56:00 +0330 · review · canonical-review

[Event 49](events/000049-20261228-195600+0330-review-canonical-review.json)

```
{
  "contract_id": "reading-module-review",
  "contract_version": "2.6.0",
  "units": [
    {
      "unit_id": "unit-1a34da6bbafb7dee931f8c2766b83a52",
      "answer": "site-65818177-00",
      "evidence": {
        "anchors": [
          {
            "id": "span-fd15e8c819f52146bc2aa2234b3369c7",
            "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
            "paragraph_id": "para-8bed1c8d323d85c4f350c9b62904d29c",
            "start": 19,
            "end": 35,
            "text": "site-65818177-00"
          }
        ],
        "searched_paragraph_ids": [],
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
      "unit_id": "unit-e53c16240ad55109b6d3658295c24762",
      "answer": "site-65818177-01",
      "evidence": {
        "anchors": [
          {
            "id": "span-e8b040856d82e8de00b780aafa676ee4",
            "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
            "paragraph_id": "para-8bed1c8d323d85c4f350c9b62904d29c",
            "start": 37,
            "end": 53,
            "text": "site-65818177-01"
          }
        ],
        "searched_paragraph_ids": [],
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
      "unit_id": "unit-5e542844dac0e6d2b5e40cd6b15db5ee",
      "answer": "option-496d759c5fe81a9fe6dcf26591f6c81a",
      "evidence": {
        "anchors": [
          {
            "id": "span-3ea5b7787f1d0f6452ebd34f5edd9a6a",
            "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
            "paragraph_id": "para-53588d4f3acd0fff836fc4b7d1e0c864",
            "start": 19,
            "end": 35,
            "text": "site-65818177-02"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-496d759c5fe81a9fe6dcf26591f6c81a",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-825821d24a3baab394ca0064da07188e",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-4d2998bb7b11e0f28cf006e87c3cfcf5",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-a3ac6e3ab74089798bd09105fa803d7d",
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
      "unit_id": "unit-22c0ab4d712c68eaf16461346977bdc7",
      "answer": "option-a3ef5d42e09b6dcd3a488853dc7c1dc3",
      "evidence": {
        "anchors": [
          {
            "id": "expression-52cc022a585268c5ea7e60b1a4a1f2d9",
            "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
            "paragraph_id": "para-74a74c519f53df61a71d5b6f6eefbf43",
            "start": 544,
            "end": 547,
            "text": "She"
          },
          {
            "id": "option-a3ef5d42e09b6dcd3a488853dc7c1dc3",
            "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
            "paragraph_id": "para-74a74c519f53df61a71d5b6f6eefbf43",
            "start": 510,
            "end": 522,
            "text": "An inspector"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-a3ef5d42e09b6dcd3a488853dc7c1dc3",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-736e630d502c3cde371cbde53776b10d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-dea0a652a85db1eaffd50ef4e497f1ee",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-acbac2e991fd1e47adafea2d0704f5ef",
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
      "unit_id": "unit-0fca192b007409f027d5a46a2b7bedf5",
      "answer": "option-ee74b524a6b0608c43a92af5a8199db6",
      "evidence": {
        "anchors": [
          {
            "id": "span-f5757252b48bb0ed3215f0d83bc46ec9",
            "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
            "paragraph_id": "para-0303835b1a390cef5a15b5aec9e80a48",
            "start": 19,
            "end": 35,
            "text": "site-65818177-04"
          },
          {
            "id": "span-46463d049f0b59df2f343fc903eb8327",
            "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
            "paragraph_id": "para-edafd6d830914fb2c9f1d531b242d81a",
            "start": 0,
            "end": 35,
            "text": "The register lists site-65818177-06"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-ee74b524a6b0608c43a92af5a8199db6",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-8ee38112d09c6bed2391d801ca871064",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-792850f59102a03bb7159f70b509d35a",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-33c68e3e62c1a1bde2f146394e4e63cd",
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
      "unit_id": "unit-b224cb8bd225b36bcfe6e5237f4407eb",
      "answer": "option-9ff92571dabb81b55269937e7714ac56",
      "evidence": {
        "anchors": [
          {
            "id": "span-98ed3d405efe0e21b5acce63e0efe021",
            "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
            "paragraph_id": "para-dd35400bf31aaca49a494fc7c7d8a114",
            "start": 19,
            "end": 35,
            "text": "site-65818177-05"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-7b9ec51d5d44c506d1c21a515ac3390d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-9ff92571dabb81b55269937e7714ac56",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-41af5b6af4363eee1ab183d6e2d6804c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-0505a715a67a505092b4f8fcec9c38ab",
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
      "unit_id": "unit-bf4c1150d1a304ef187da16b7a1aa012",
      "answer": "option-41af5b6af4363eee1ab183d6e2d6804c",
      "evidence": {
        "anchors": [
          {
            "id": "span-c22ddd197a852df5ff52ac06b8be42c5",
            "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
            "paragraph_id": "para-edafd6d830914fb2c9f1d531b242d81a",
            "start": 19,
            "end": 35,
            "text": "site-65818177-06"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-7b9ec51d5d44c506d1c21a515ac3390d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-9ff92571dabb81b55269937e7714ac56",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-41af5b6af4363eee1ab183d6e2d6804c",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-0505a715a67a505092b4f8fcec9c38ab",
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
      "unit_id": "unit-0fa1d9badb1829b018434fd19e207317",
      "answer": "option-0505a715a67a505092b4f8fcec9c38ab",
      "evidence": {
        "anchors": [
          {
            "id": "span-8db669f7f5ede8af034dda34f047837f",
            "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
            "paragraph_id": "para-687b5ebcd97596743396ab8e3aab19cd",
            "start": 19,
            "end": 35,
            "text": "site-65818177-07"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-7b9ec51d5d44c506d1c21a515ac3390d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-9ff92571dabb81b55269937e7714ac56",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-41af5b6af4363eee1ab183d6e2d6804c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-0505a715a67a505092b4f8fcec9c38ab",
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
      "unit_id": "unit-038d220d156df3f1dd11d59297161828",
      "answer": "option-3c44b9c2c8b25713326d466aab71d3f3",
      "evidence": {
        "anchors": [
          {
            "id": "span-ebce9af42baf8a2a5cee5ce8b50e3abc",
            "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
            "paragraph_id": "para-99a7aa674a56f4008b5d3e1ae386e8d4",
            "start": 19,
            "end": 35,
            "text": "site-65818177-08"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-3c44b9c2c8b25713326d466aab71d3f3",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-ef3b6c5f1a431ae2c2a9a71fa18ece54",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-dc589d09be33ad1a5b3ca4bdec75617c",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-1a0f9804ddaac264be2b01f489835c25",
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
      "unit_id": "unit-41e45025def98cab554750460ae1c8d6",
      "answer": "option-1d89f4c13d9a2cabd0ffe55c86c84767",
      "evidence": {
        "anchors": [
          {
            "id": "span-f38b4109b7f0e26d070de44093c95992",
            "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
            "paragraph_id": "para-8bed1c8d323d85c4f350c9b62904d29c",
            "start": 55,
            "end": 71,
            "text": "site-65818177-09"
          },
          {
            "id": "span-bb76c8558943d4d8d3a0bdf905687c7c",
            "passage_id": "passage-2cd37560ad3dd74ae226d42bfcfd90a8",
            "paragraph_id": "para-53588d4f3acd0fff836fc4b7d1e0c864",
            "start": 0,
            "end": 35,
            "text": "The register lists site-65818177-02"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-1d89f4c13d9a2cabd0ffe55c86c84767",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-7f60fbf295aa26cf9acb2174b7fd346e",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-75bfe4c42fa3c9e8d4095d5906084cb5",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-d9effa0adc6e2103e18d70a4404e9886",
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
            "paragraph": "para-8bed1c8d323d85c4f350c9b62904d29c",
            "contribution": "Synthetic contribution from a."
          },
          {
            "paragraph": "para-53588d4f3acd0fff836fc4b7d1e0c864",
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
      "unit_id": "unit-1a34da6bbafb7dee931f8c2766b83a52",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-e53c16240ad55109b6d3658295c24762",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-5e542844dac0e6d2b5e40cd6b15db5ee",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-22c0ab4d712c68eaf16461346977bdc7",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-0fca192b007409f027d5a46a2b7bedf5",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-b224cb8bd225b36bcfe6e5237f4407eb",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-bf4c1150d1a304ef187da16b7a1aa012",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-0fa1d9badb1829b018434fd19e207317",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-038d220d156df3f1dd11d59297161828",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-41e45025def98cab554750460ae1c8d6",
      "source": "reviewer_selected"
    }
  ]
}
```

### 2026-12-28 19:56:00 +0330 · review · question-dependencies

[Event 50](events/000050-20261228-195600+0330-review-question-dependencies.json)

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

### 2026-12-28 19:56:00 +0330 · review · validation-rejected

[Event 32](events/000032-20261228-195600+0330-review-validation-rejected.json)

```
{
  "defects": [
    {
      "stage": "review",
      "code": "review_reference",
      "entity": "q-a-4",
      "path": [
        "questions",
        "q-a-4",
        "options"
      ],
      "observed": {
        "reason": "The original target is ambiguous.",
        "affected_ids": [
          "unit-22c0ab4d712c68eaf16461346977bdc7"
        ],
        "affected_slots": [
          "q-a-4"
        ],
        "evidence_identifiers": [],
        "relationship": null
      },
      "category": "educational",
      "severity": "major",
      "expected": "Ask for an unambiguous antecedent supported by the frozen context.",
      "required_correction": "Ask for an unambiguous antecedent supported by the frozen context.",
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
        "b8",
        "b9",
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
        "question_prompt": "In paragraph B, what does “It” refer to?",
        "expression": {
          "paragraph": "b",
          "text": "It"
        },
        "proposed_antecedent": null,
        "paragraphs": [
          {
            "ref": "b",
            "text": "The register lists site-65818177-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 5463159: The manager cancelled the appointment and put the newspapers back on their original shelf. 4493789: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3646854: The manager cancelled the appointment and put the newspapers back on their original shelf. 9605874 4151418 5641700 1638814 5497991 8006079 5439584 4480577 6494589 8426356 8188166. An inspector visited the archive. She checked the seals."
          }
        ],
        "sentence_ids": [
          "b1",
          "b2",
          "b3",
          "b4",
          "b5",
          "b6",
          "b7",
          "b8",
          "b9"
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

### 2026-12-28 19:56:00 +0330 · refine · before-refinement

[Event 36](events/000036-20261228-195600+0330-refine-before-refinement.json)

```
{
  "draft": {
    "passages": [
      {
        "slot": "passage-a",
        "title": "site-65818177",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-65818177-00, site-65818177-01, site-65818177-09. 986604: Once the shelves were empty, people brought the books down to the tram stop together. 9432511: At first, the application arrived in a sealed envelope that someone left by the main door. 8415569: Older visitors wanted a bench beside the water so they could rest during the walk. 533711: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3301462 5752411 9558619 6798339 480510"
          },
          {
            "ref": "b",
            "text": "The register lists site-65818177-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 5463159: The manager cancelled the appointment and put the newspapers back on their original shelf. 4493789: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3646854: The manager cancelled the appointment and put the newspapers back on their original shelf. 9605874 4151418 5641700 1638814 5497991 8006079 5439584 4480577 6494589 8426356 8188166. An inspector visited the archive. She checked the seals."
          },
          {
            "ref": "c",
            "text": "The register lists site-65818177-02. 5487485: After lunch, visitors could examine the notes next to the window near the staircase. 1643011: When the rain stopped, the younger volunteers carried every box back inside. 3676039: After lunch, visitors could examine the notes next to the window near the staircase. 8911452: During the second visit, each child received a card with a picture of the garden. 5375947 946089 242181 1889070 1589357 2612391 4541466 6673251 4940903 4488601 2292582 8397426"
          },
          {
            "ref": "d",
            "text": "The register lists site-65818177-03. 8170826: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 1576902: During the second visit, each child received a card with a picture of the garden. 5211121: The new assistant was patient with callers and always let them explain what had happened. 2080848: During the second visit, each child received a card with a picture of the garden. 3741008 1445276 8140302 6188723 5237993 4840278 4768806"
          },
          {
            "ref": "e",
            "text": "The register lists site-65818177-04. 9223591: A month earlier, these changes would have seemed impossible to everyone in the room. 5278471: Older visitors wanted a bench beside the water so they could rest during the walk. 6300613: When the rain stopped, the younger volunteers carried every box back inside. 4138584: One director worried that changing the entrance would make the building harder to find. 6808321 6754115 2983322 1617469 9985649 9105928 5403651 978284 8854378 1303768 6678795 894963"
          },
          {
            "ref": "f",
            "text": "The register lists site-65818177-05. 7708494: The manager cancelled the appointment and put the newspapers back on their original shelf. 9338950: Several neighbours hoped to share the equipment, although the old timetable made that hard. 977064: The group met without a formal chair, since nobody had offered to lead the discussion. 8535362: One director worried that changing the entrance would make the building harder to find. 4274204 9758173 7625929 1826113 7898803 6769021 9057350 8995124 4008310 7236670"
          },
          {
            "ref": "g",
            "text": "The register lists site-65818177-06. 5025904: Once the shelves were empty, people brought the books down to the tram stop together. 2053116: The night staff disagreed with the decision and asked the director to leave the gate open. 206705: The new assistant was patient with callers and always let them explain what had happened. 1223154: People agreed to keep detailed records and come back before the end of the month. 3353251 4714968 2200760 9984759 6559984 2193747"
          },
          {
            "ref": "h",
            "text": "The register lists site-65818177-07. 4457082: People agreed to keep detailed records and come back before the end of the month. 7625104: Several neighbours hoped to share the equipment, although the old timetable made that hard. 1572849: One director worried that changing the entrance would make the building harder to find. 4330311: One director worried that changing the entrance would make the building harder to find. 4483063 6025600 5737911 9496432 8092784 5876277 3756888 9689906 7470545 1623785"
          },
          {
            "ref": "i",
            "text": "The register lists site-65818177-08. 7804708: Several neighbours hoped to share the equipment, although the old timetable made that hard. 7183442: The new assistant was patient with callers and always let them explain what had happened. 3061557: Several neighbours hoped to share the equipment, although the old timetable made that hard. 7226887: After lunch, visitors could examine the notes next to the window near the staircase. 9229569 1051942 4647526 6066125 9955280 9752166 711566 4936274 775324 6279299"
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
        "prompt": "What site-65818177 detail appears at number 1?",
        "justification": "Fixture",
        "family": "SHORT_ANSWER",
        "answer": [
          "site-65818177-00"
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
              "text": "site-65818177-00"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-2",
        "prompt": "What site-65818177 detail appears at number 2?",
        "justification": "Fixture",
        "family": "SHORT_ANSWER",
        "answer": [
          "site-65818177-01"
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
              "text": "site-65818177-01"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-3",
        "prompt": "What site-65818177 detail appears at number 3?",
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
              "text": "site-65818177-02"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-4",
        "prompt": "What site-65818177 detail appears at number 4?",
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
        "prompt": "What site-65818177 detail appears at number 5?",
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
              "text": "site-65818177-04"
            },
            {
              "paragraph": "g",
              "text": "The register lists site-65818177-06"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-6",
        "prompt": "What site-65818177 detail appears at number 6?",
        "justification": "Fixture",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "group": "g-e",
        "answer": "b",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "f",
              "text": "site-65818177-05"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-7",
        "prompt": "What site-65818177 detail appears at number 7?",
        "justification": "Fixture",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "group": "g-e",
        "answer": "c",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "g",
              "text": "site-65818177-06"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-8",
        "prompt": "What site-65818177 detail appears at number 8?",
        "justification": "Fixture",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "group": "g-e",
        "answer": "d",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "h",
              "text": "site-65818177-07"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-9",
        "prompt": "What site-65818177 detail appears at number 9?",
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
              "text": "site-65818177-08"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-10",
        "prompt": "What site-65818177 detail appears at number 10?",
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
              "text": "site-65818177-09"
            },
            {
              "paragraph": "c",
              "text": "The register lists site-65818177-02"
            }
          ],
          "sentence_ids": []
        }
      }
    ],
    "rationale": "Offline fixture"
  },
  "scope": [
    "q-a-4"
  ],
  "defects": [
    {
      "stage": "review",
      "code": "review_reference",
      "entity": "q-a-4",
      "path": [
        "questions",
        "q-a-4",
        "options"
      ],
      "observed": {
        "reason": "The original target is ambiguous.",
        "affected_ids": [
          "unit-22c0ab4d712c68eaf16461346977bdc7"
        ],
        "affected_slots": [
          "q-a-4"
        ],
        "evidence_identifiers": [],
        "relationship": null
      },
      "category": "educational",
      "severity": "major",
      "expected": "Ask for an unambiguous antecedent supported by the frozen context.",
      "required_correction": "Ask for an unambiguous antecedent supported by the frozen context.",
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
        "b8",
        "b9",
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
        "question_prompt": "What site-65818177 detail appears at number 4?",
        "expression": {
          "paragraph": "b",
          "text": "It"
        },
        "proposed_antecedent": {
          "paragraph": "b",
          "text": "The register"
        },
        "paragraphs": [
          {
            "ref": "b",
            "text": "The register lists site-65818177-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 5463159: The manager cancelled the appointment and put the newspapers back on their original shelf. 4493789: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3646854: The manager cancelled the appointment and put the newspapers back on their original shelf. 9605874 4151418 5641700 1638814 5497991 8006079 5439584 4480577 6494589 8426356 8188166. An inspector visited the archive. She checked the seals."
          }
        ],
        "sentence_ids": [
          "b1",
          "b2",
          "b3",
          "b4",
          "b5",
          "b6",
          "b7",
          "b8",
          "b9"
        ],
        "full_passage_in_packet": true
      },
      "recoverability": "refine_question",
      "question_id": "unit-22c0ab4d712c68eaf16461346977bdc7",
      "slot_id": "q-a-4",
      "family": "REFERENCE_IDENTIFICATION",
      "competency": "R06",
      "difficulty": "A2",
      "defective_field": [
        "options"
      ],
      "reviewer_explanation": "The original target is ambiguous.",
      "supporting_evidence": {
        "author": {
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
        "independent": []
      },
      "repair_action": "reconstruct_reference",
      "editable_fields": null,
      "repair_scope": [
        "q-a-4"
      ]
    }
  ],
  "frozen_passage_fingerprint": "c8c62e8c52d7a269d971804c4d2f6dc1cf1e4dbdcf746058de29a1dde6430fc2"
}
```

### 2026-12-28 19:56:00 +0330 · refine · operation-started

[Event 37](events/000037-20261228-195600+0330-refine-operation-started.json)

```
{
  "module_id": "a6cbc6ef-3fa0-48fd-bf15-3caddf267665",
  "operation": "refine",
  "request": {
    "_candidate_id": "a6cbc6ef-3fa0-48fd-bf15-3caddf267665",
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
            "slot": "q-a-4",
            "family": "REFERENCE_IDENTIFICATION",
            "competency": "R06",
            "difficulty": "A2"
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
        "code": "review_reference",
        "entity": "q-a-4",
        "path": [
          "questions",
          "q-a-4",
          "options"
        ],
        "observed": {
          "reason": "The original target is ambiguous.",
          "affected_ids": [
            "unit-22c0ab4d712c68eaf16461346977bdc7"
          ],
          "affected_slots": [
            "q-a-4"
          ],
          "evidence_identifiers": [],
          "relationship": null
        },
        "category": "educational",
        "severity": "major",
        "expected": "Ask for an unambiguous antecedent supported by the frozen context.",
        "required_correction": "Ask for an unambiguous antecedent supported by the frozen context.",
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
          "b8",
          "b9",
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
          "question_prompt": "What site-65818177 detail appears at number 4?",
          "expression": {
            "paragraph": "b",
            "text": "It"
          },
          "proposed_antecedent": {
            "paragraph": "b",
            "text": "The register"
          },
          "paragraphs": [
            {
              "ref": "b",
              "text": "The register lists site-65818177-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 5463159: The manager cancelled the appointment and put the newspapers back on their original shelf. 4493789: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3646854: The manager cancelled the appointment and put the newspapers back on their original shelf. 9605874 4151418 5641700 1638814 5497991 8006079 5439584 4480577 6494589 8426356 8188166. An inspector visited the archive. She checked the seals."
            }
          ],
          "sentence_ids": [
            "b1",
            "b2",
            "b3",
            "b4",
            "b5",
            "b6",
            "b7",
            "b8",
            "b9"
          ],
          "full_passage_in_packet": true
        },
        "recoverability": "refine_question",
        "question_id": "unit-22c0ab4d712c68eaf16461346977bdc7",
        "slot_id": "q-a-4",
        "family": "REFERENCE_IDENTIFICATION",
        "competency": "R06",
        "difficulty": "A2",
        "defective_field": [
          "options"
        ],
        "reviewer_explanation": "The original target is ambiguous.",
        "supporting_evidence": {
          "author": {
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
          "independent": []
        },
        "repair_action": "reconstruct_reference",
        "editable_fields": null,
        "repair_scope": [
          "q-a-4"
        ]
      }
    ],
    "previous_draft": {
      "passages": [
        {
          "slot": "passage-a",
          "title": "site-65818177",
          "paragraphs": [
            {
              "ref": "a",
              "text": "The register lists site-65818177-00, site-65818177-01, site-65818177-09. 986604: Once the shelves were empty, people brought the books down to the tram stop together. 9432511: At first, the application arrived in a sealed envelope that someone left by the main door. 8415569: Older visitors wanted a bench beside the water so they could rest during the walk. 533711: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3301462 5752411 9558619 6798339 480510"
            },
            {
              "ref": "b",
              "text": "The register lists site-65818177-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 5463159: The manager cancelled the appointment and put the newspapers back on their original shelf. 4493789: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3646854: The manager cancelled the appointment and put the newspapers back on their original shelf. 9605874 4151418 5641700 1638814 5497991 8006079 5439584 4480577 6494589 8426356 8188166. An inspector visited the archive. She checked the seals."
            },
            {
              "ref": "c",
              "text": "The register lists site-65818177-02. 5487485: After lunch, visitors could examine the notes next to the window near the staircase. 1643011: When the rain stopped, the younger volunteers carried every box back inside. 3676039: After lunch, visitors could examine the notes next to the window near the staircase. 8911452: During the second visit, each child received a card with a picture of the garden. 5375947 946089 242181 1889070 1589357 2612391 4541466 6673251 4940903 4488601 2292582 8397426"
            },
            {
              "ref": "d",
              "text": "The register lists site-65818177-03. 8170826: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 1576902: During the second visit, each child received a card with a picture of the garden. 5211121: The new assistant was patient with callers and always let them explain what had happened. 2080848: During the second visit, each child received a card with a picture of the garden. 3741008 1445276 8140302 6188723 5237993 4840278 4768806"
            },
            {
              "ref": "e",
              "text": "The register lists site-65818177-04. 9223591: A month earlier, these changes would have seemed impossible to everyone in the room. 5278471: Older visitors wanted a bench beside the water so they could rest during the walk. 6300613: When the rain stopped, the younger volunteers carried every box back inside. 4138584: One director worried that changing the entrance would make the building harder to find. 6808321 6754115 2983322 1617469 9985649 9105928 5403651 978284 8854378 1303768 6678795 894963"
            },
            {
              "ref": "f",
              "text": "The register lists site-65818177-05. 7708494: The manager cancelled the appointment and put the newspapers back on their original shelf. 9338950: Several neighbours hoped to share the equipment, although the old timetable made that hard. 977064: The group met without a formal chair, since nobody had offered to lead the discussion. 8535362: One director worried that changing the entrance would make the building harder to find. 4274204 9758173 7625929 1826113 7898803 6769021 9057350 8995124 4008310 7236670"
            },
            {
              "ref": "g",
              "text": "The register lists site-65818177-06. 5025904: Once the shelves were empty, people brought the books down to the tram stop together. 2053116: The night staff disagreed with the decision and asked the director to leave the gate open. 206705: The new assistant was patient with callers and always let them explain what had happened. 1223154: People agreed to keep detailed records and come back before the end of the month. 3353251 4714968 2200760 9984759 6559984 2193747"
            },
            {
              "ref": "h",
              "text": "The register lists site-65818177-07. 4457082: People agreed to keep detailed records and come back before the end of the month. 7625104: Several neighbours hoped to share the equipment, although the old timetable made that hard. 1572849: One director worried that changing the entrance would make the building harder to find. 4330311: One director worried that changing the entrance would make the building harder to find. 4483063 6025600 5737911 9496432 8092784 5876277 3756888 9689906 7470545 1623785"
            },
            {
              "ref": "i",
              "text": "The register lists site-65818177-08. 7804708: Several neighbours hoped to share the equipment, although the old timetable made that hard. 7183442: The new assistant was patient with callers and always let them explain what had happened. 3061557: Several neighbours hoped to share the equipment, although the old timetable made that hard. 7226887: After lunch, visitors could examine the notes next to the window near the staircase. 9229569 1051942 4647526 6066125 9955280 9752166 711566 4936274 775324 6279299"
            }
          ],
          "groups": []
        }
      ],
      "questions": [
        {
          "slot": "q-a-4",
          "prompt": "What site-65818177 detail appears at number 4?",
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
        }
      ]
    },
    "repair_scope": [
      "q-a-4"
    ],
    "question_dependencies": [],
    "slot_feasibility": [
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
      }
    ],
    "approved_references": [
      {
        "id": "ref-inspector",
        "slot": "q-a-4",
        "reference_type": "pronoun",
        "target": {
          "paragraph": "b",
          "text": "She",
          "sentence_id": "b9"
        },
        "antecedent": {
          "paragraph": "b",
          "text": "An inspector",
          "sentence_id": "b8"
        },
        "context_sentence_ids": [
          "b8",
          "b9"
        ],
        "grammatical_explanation": "The pronoun resumes the preceding subject.",
        "distractors": [
          "The cabinet",
          "the ledger",
          "the noticeboard"
        ]
      }
    ],
    "sentences": [
      {
        "ref": "a",
        "text": "[a1] The register lists site-65818177-00, site-65818177-01, site-65818177-09. [a2] 986604: Once the shelves were empty, people brought the books down to the tram stop together. [a3] 9432511: At first, the application arrived in a sealed envelope that someone left by the main door. [a4] 8415569: Older visitors wanted a bench beside the water so they could rest during the walk. [a5] 533711: Several neighbours hoped to share the equipment, although the old timetable made that hard. [a6] 3301462 5752411 9558619 6798339 480510"
      },
      {
        "ref": "b",
        "text": "[b1] The register lists site-65818177-03. [b2] It is open. [b3] The cabinet and the ledger are locked, and the noticeboard is covered. [b4] 5463159: The manager cancelled the appointment and put the newspapers back on their original shelf. [b5] 4493789: Several neighbours hoped to share the equipment, although the old timetable made that hard. [b6] 3646854: The manager cancelled the appointment and put the newspapers back on their original shelf. [b7] 9605874 4151418 5641700 1638814 5497991 8006079 5439584 4480577 6494589 8426356 8188166. [b8] An inspector visited the archive. [b9] She checked the seals."
      },
      {
        "ref": "c",
        "text": "[c1] The register lists site-65818177-02. [c2] 5487485: After lunch, visitors could examine the notes next to the window near the staircase. [c3] 1643011: When the rain stopped, the younger volunteers carried every box back inside. [c4] 3676039: After lunch, visitors could examine the notes next to the window near the staircase. [c5] 8911452: During the second visit, each child received a card with a picture of the garden. [c6] 5375947 946089 242181 1889070 1589357 2612391 4541466 6673251 4940903 4488601 2292582 8397426"
      },
      {
        "ref": "d",
        "text": "[d1] The register lists site-65818177-03. [d2] 8170826: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. [d3] 1576902: During the second visit, each child received a card with a picture of the garden. [d4] 5211121: The new assistant was patient with callers and always let them explain what had happened. [d5] 2080848: During the second visit, each child received a card with a picture of the garden. [d6] 3741008 1445276 8140302 6188723 5237993 4840278 4768806"
      },
      {
        "ref": "e",
        "text": "[e1] The register lists site-65818177-04. [e2] 9223591: A month earlier, these changes would have seemed impossible to everyone in the room. [e3] 5278471: Older visitors wanted a bench beside the water so they could rest during the walk. [e4] 6300613: When the rain stopped, the younger volunteers carried every box back inside. [e5] 4138584: One director worried that changing the entrance would make the building harder to find. [e6] 6808321 6754115 2983322 1617469 9985649 9105928 5403651 978284 8854378 1303768 6678795 894963"
      },
      {
        "ref": "f",
        "text": "[f1] The register lists site-65818177-05. [f2] 7708494: The manager cancelled the appointment and put the newspapers back on their original shelf. [f3] 9338950: Several neighbours hoped to share the equipment, although the old timetable made that hard. [f4] 977064: The group met without a formal chair, since nobody had offered to lead the discussion. [f5] 8535362: One director worried that changing the entrance would make the building harder to find. [f6] 4274204 9758173 7625929 1826113 7898803 6769021 9057350 8995124 4008310 7236670"
      },
      {
        "ref": "g",
        "text": "[g1] The register lists site-65818177-06. [g2] 5025904: Once the shelves were empty, people brought the books down to the tram stop together. [g3] 2053116: The night staff disagreed with the decision and asked the director to leave the gate open. [g4] 206705: The new assistant was patient with callers and always let them explain what had happened. [g5] 1223154: People agreed to keep detailed records and come back before the end of the month. [g6] 3353251 4714968 2200760 9984759 6559984 2193747"
      },
      {
        "ref": "h",
        "text": "[h1] The register lists site-65818177-07. [h2] 4457082: People agreed to keep detailed records and come back before the end of the month. [h3] 7625104: Several neighbours hoped to share the equipment, although the old timetable made that hard. [h4] 1572849: One director worried that changing the entrance would make the building harder to find. [h5] 4330311: One director worried that changing the entrance would make the building harder to find. [h6] 4483063 6025600 5737911 9496432 8092784 5876277 3756888 9689906 7470545 1623785"
      },
      {
        "ref": "i",
        "text": "[i1] The register lists site-65818177-08. [i2] 7804708: Several neighbours hoped to share the equipment, although the old timetable made that hard. [i3] 7183442: The new assistant was patient with callers and always let them explain what had happened. [i4] 3061557: Several neighbours hoped to share the equipment, although the old timetable made that hard. [i5] 7226887: After lunch, visitors could examine the notes next to the window near the staircase. [i6] 9229569 1051942 4647526 6066125 9955280 9752166 711566 4936274 775324 6279299"
      }
    ],
    "passage_version": "328c4a986871d98b217141894c2856db1bb2d50fc2cdeb8ffe40e53b9fb18e4c",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 72,
        "text": "The register lists site-65818177-00, site-65818177-01, site-65818177-09."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 73,
        "end": 166,
        "text": "986604: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 167,
        "end": 266,
        "text": "9432511: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 267,
        "end": 358,
        "text": "8415569: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 359,
        "end": 458,
        "text": "533711: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "a6",
        "paragraph": "a",
        "start": 459,
        "end": 497,
        "text": "3301462 5752411 9558619 6798339 480510"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 36,
        "text": "The register lists site-65818177-03."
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
        "text": "5463159: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 220,
        "end": 320,
        "text": "4493789: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 321,
        "end": 420,
        "text": "3646854: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 421,
        "end": 509,
        "text": "9605874 4151418 5641700 1638814 5497991 8006079 5439584 4480577 6494589 8426356 8188166."
      },
      {
        "id": "b8",
        "paragraph": "b",
        "start": 510,
        "end": 543,
        "text": "An inspector visited the archive."
      },
      {
        "id": "b9",
        "paragraph": "b",
        "start": 544,
        "end": 566,
        "text": "She checked the seals."
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 36,
        "text": "The register lists site-65818177-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 37,
        "end": 130,
        "text": "5487485: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 131,
        "end": 216,
        "text": "1643011: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 217,
        "end": 310,
        "text": "3676039: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 311,
        "end": 401,
        "text": "8911452: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 402,
        "end": 495,
        "text": "5375947 946089 242181 1889070 1589357 2612391 4541466 6673251 4940903 4488601 2292582 8397426"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 36,
        "text": "The register lists site-65818177-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 37,
        "end": 135,
        "text": "8170826: Someone suggested putting the sign on the corner, where the afternoon sun would reach it."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 136,
        "end": 226,
        "text": "1576902: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 227,
        "end": 325,
        "text": "5211121: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 326,
        "end": 416,
        "text": "2080848: During the second visit, each child received a card with a picture of the garden."
      },
      {
        "id": "d6",
        "paragraph": "d",
        "start": 417,
        "end": 472,
        "text": "3741008 1445276 8140302 6188723 5237993 4840278 4768806"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 36,
        "text": "The register lists site-65818177-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 37,
        "end": 130,
        "text": "9223591: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 131,
        "end": 222,
        "text": "5278471: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 223,
        "end": 308,
        "text": "6300613: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 309,
        "end": 405,
        "text": "4138584: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "e6",
        "paragraph": "e",
        "start": 406,
        "end": 499,
        "text": "6808321 6754115 2983322 1617469 9985649 9105928 5403651 978284 8854378 1303768 6678795 894963"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 36,
        "text": "The register lists site-65818177-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 37,
        "end": 136,
        "text": "7708494: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 137,
        "end": 237,
        "text": "9338950: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 238,
        "end": 332,
        "text": "977064: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 333,
        "end": 429,
        "text": "8535362: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "f6",
        "paragraph": "f",
        "start": 430,
        "end": 509,
        "text": "4274204 9758173 7625929 1826113 7898803 6769021 9057350 8995124 4008310 7236670"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 36,
        "text": "The register lists site-65818177-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 37,
        "end": 131,
        "text": "5025904: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 132,
        "end": 231,
        "text": "2053116: The night staff disagreed with the decision and asked the director to leave the gate open."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 232,
        "end": 329,
        "text": "206705: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 330,
        "end": 420,
        "text": "1223154: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "start": 421,
        "end": 468,
        "text": "3353251 4714968 2200760 9984759 6559984 2193747"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 36,
        "text": "The register lists site-65818177-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 37,
        "end": 127,
        "text": "4457082: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 128,
        "end": 228,
        "text": "7625104: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 229,
        "end": 325,
        "text": "1572849: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 326,
        "end": 422,
        "text": "4330311: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "start": 423,
        "end": 502,
        "text": "4483063 6025600 5737911 9496432 8092784 5876277 3756888 9689906 7470545 1623785"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 36,
        "text": "The register lists site-65818177-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 37,
        "end": 137,
        "text": "7804708: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 138,
        "end": 236,
        "text": "7183442: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 237,
        "end": 337,
        "text": "3061557: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 338,
        "end": 431,
        "text": "7226887: After lunch, visitors could examine the notes next to the window near the staircase."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "start": 432,
        "end": 509,
        "text": "9229569 1051942 4647526 6066125 9955280 9752166 711566 4936274 775324 6279299"
      }
    ]
  }
}
```

### 2026-12-28 19:56:00 +0330 · refine · decoded-response

[Event 38](events/000038-20261228-195600+0330-refine-decoded-response.json)

```
{
  "questions": {
    "q-a-4": {
      "slot": "q-a-4",
      "prompt": "What site-65818177 detail appears at number 4?",
      "justification": "Fixture",
      "family": "REFERENCE_IDENTIFICATION",
      "options": [
        {
          "ref": "a",
          "text": "An inspector"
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
        "text": "She"
      },
      "referent": {
        "paragraph": "b",
        "text": "An inspector"
      },
      "additional_anchors": []
    }
  }
}
```

### 2026-12-28 19:56:00 +0330 · refine · validated-response

[Event 39](events/000039-20261228-195600+0330-refine-validated-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "site-65818177",
      "paragraphs": [
        {
          "ref": "a",
          "text": "The register lists site-65818177-00, site-65818177-01, site-65818177-09. 986604: Once the shelves were empty, people brought the books down to the tram stop together. 9432511: At first, the application arrived in a sealed envelope that someone left by the main door. 8415569: Older visitors wanted a bench beside the water so they could rest during the walk. 533711: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3301462 5752411 9558619 6798339 480510"
        },
        {
          "ref": "b",
          "text": "The register lists site-65818177-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 5463159: The manager cancelled the appointment and put the newspapers back on their original shelf. 4493789: Several neighbours hoped to share the equipment, although the old timetable made that hard. 3646854: The manager cancelled the appointment and put the newspapers back on their original shelf. 9605874 4151418 5641700 1638814 5497991 8006079 5439584 4480577 6494589 8426356 8188166. An inspector visited the archive. She checked the seals."
        },
        {
          "ref": "c",
          "text": "The register lists site-65818177-02. 5487485: After lunch, visitors could examine the notes next to the window near the staircase. 1643011: When the rain stopped, the younger volunteers carried every box back inside. 3676039: After lunch, visitors could examine the notes next to the window near the staircase. 8911452: During the second visit, each child received a card with a picture of the garden. 5375947 946089 242181 1889070 1589357 2612391 4541466 6673251 4940903 4488601 2292582 8397426"
        },
        {
          "ref": "d",
          "text": "The register lists site-65818177-03. 8170826: Someone suggested putting the sign on the corner, where the afternoon sun would reach it. 1576902: During the second visit, each child received a card with a picture of the garden. 5211121: The new assistant was patient with callers and always let them explain what had happened. 2080848: During the second visit, each child received a card with a picture of the garden. 3741008 1445276 8140302 6188723 5237993 4840278 4768806"
        },
        {
          "ref": "e",
          "text": "The register lists site-65818177-04. 9223591: A month earlier, these changes would have seemed impossible to everyone in the room. 5278471: Older visitors wanted a bench beside the water so they could rest during the walk. 6300613: When the rain stopped, the younger volunteers carried every box back inside. 4138584: One director worried that changing the entrance would make the building harder to find. 6808321 6754115 2983322 1617469 9985649 9105928 5403651 978284 8854378 1303768 6678795 894963"
        },
        {
          "ref": "f",
          "text": "The register lists site-65818177-05. 7708494: The manager cancelled the appointment and put the newspapers back on their original shelf. 9338950: Several neighbours hoped to share the equipment, although the old timetable made that hard. 977064: The group met without a formal chair, since nobody had offered to lead the discussion. 8535362: One director worried that changing the entrance would make the building harder to find. 4274204 9758173 7625929 1826113 7898803 6769021 9057350 8995124 4008310 7236670"
        },
        {
          "ref": "g",
          "text": "The register lists site-65818177-06. 5025904: Once the shelves were empty, people brought the books down to the tram stop together. 2053116: The night staff disagreed with the decision and asked the director to leave the gate open. 206705: The new assistant was patient with callers and always let them explain what had happened. 1223154: People agreed to keep detailed records and come back before the end of the month. 3353251 4714968 2200760 9984759 6559984 2193747"
        },
        {
          "ref": "h",
          "text": "The register lists site-65818177-07. 4457082: People agreed to keep detailed records and come back before the end of the month. 7625104: Several neighbours hoped to share the equipment, although the old timetable made that hard. 1572849: One director worried that changing the entrance would make the building harder to find. 4330311: One director worried that changing the entrance would make the building harder to find. 4483063 6025600 5737911 9496432 8092784 5876277 3756888 9689906 7470545 1623785"
        },
        {
          "ref": "i",
          "text": "The register lists site-65818177-08. 7804708: Several neighbours hoped to share the equipment, although the old timetable made that hard. 7183442: The new assistant was patient with callers and always let them explain what had happened. 3061557: Several neighbours hoped to share the equipment, although the old timetable made that hard. 7226887: After lunch, visitors could examine the notes next to the window near the staircase. 9229569 1051942 4647526 6066125 9955280 9752166 711566 4936274 775324 6279299"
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
      "prompt": "What site-65818177 detail appears at number 1?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-65818177-00"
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
            "text": "site-65818177-00"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-2",
      "prompt": "What site-65818177 detail appears at number 2?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-65818177-01"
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
            "text": "site-65818177-01"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-3",
      "prompt": "What site-65818177 detail appears at number 3?",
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
            "text": "site-65818177-02"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-4",
      "prompt": "What site-65818177 detail appears at number 4?",
      "justification": "Fixture",
      "family": "REFERENCE_IDENTIFICATION",
      "options": [
        {
          "ref": "a",
          "text": "An inspector"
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
        "text": "She"
      },
      "referent": {
        "paragraph": "b",
        "text": "An inspector"
      },
      "additional_anchors": []
    },
    {
      "slot": "q-a-5",
      "prompt": "What site-65818177 detail appears at number 5?",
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
            "text": "site-65818177-04"
          },
          {
            "paragraph": "g",
            "text": "The register lists site-65818177-06"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-6",
      "prompt": "What site-65818177 detail appears at number 6?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-e",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "site-65818177-05"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-7",
      "prompt": "What site-65818177 detail appears at number 7?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-e",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-65818177-06"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-8",
      "prompt": "What site-65818177 detail appears at number 8?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-e",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-65818177-07"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-9",
      "prompt": "What site-65818177 detail appears at number 9?",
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
            "text": "site-65818177-08"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-10",
      "prompt": "What site-65818177 detail appears at number 10?",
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
            "text": "site-65818177-09"
          },
          {
            "paragraph": "c",
            "text": "The register lists site-65818177-02"
          }
        ],
        "sentence_ids": []
      }
    }
  ],
  "rationale": "Offline fixture"
}
```

### 2026-12-28 19:56:00 +0330 · refine · refinement-validated

[Event 42](events/000042-20261228-195600+0330-refine-refinement-validated.json)

```
{
  "scope": [
    "q-a-4"
  ],
  "changes": [
    {
      "slot": "q-a-4",
      "before": {
        "slot": "q-a-4",
        "prompt": "What site-65818177 detail appears at number 4?",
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
      "after": {
        "slot": "q-a-4",
        "prompt": "What site-65818177 detail appears at number 4?",
        "justification": "Fixture",
        "family": "REFERENCE_IDENTIFICATION",
        "options": [
          {
            "ref": "a",
            "text": "An inspector"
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
          "text": "She"
        },
        "referent": {
          "paragraph": "b",
          "text": "An inspector"
        },
        "additional_anchors": []
      }
    }
  ],
  "unchanged_slots": [
    "q-a-1",
    "q-a-10",
    "q-a-2",
    "q-a-3",
    "q-a-5",
    "q-a-6",
    "q-a-7",
    "q-a-8",
    "q-a-9"
  ],
  "frozen_passage_fingerprint": "d68068b6c24b90aea818cfcc5fe2381ced3cfbf35a07eb15e456813f0b34f832",
  "requires_fresh_review": true
}
```

### 2026-12-28 19:56:00 +0330 · refine · fresh-review-decision

[Event 51](events/000051-20261228-195600+0330-refine-fresh-review-decision.json)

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
  "completed": "2026-12-28 19:56:00 +0330",
  "last_completed_stage": "approval",
  "final_rejection_reason": "Not available",
  "retry_number": 0,
  "recovery_count": 0,
  "inference_operations_started": 7,
  "reason": null,
  "chain_operations": 7,
  "elapsed_ms": 2010,
  "usage": {
    "operations": 7,
    "requests_attempted": 0,
    "responses_received": 0,
    "validation_failures": 0,
    "total_tokens": {
      "sum": 70,
      "observations": 7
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
