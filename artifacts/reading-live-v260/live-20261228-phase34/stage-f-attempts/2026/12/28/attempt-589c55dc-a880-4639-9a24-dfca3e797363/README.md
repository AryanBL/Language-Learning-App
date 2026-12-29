# Reading attempt

## Attempt overview

Created 2026-12-28 19:55:52 +0330 (Asia/Tehran). Noted status: approved.

```
{
  "logging_schema_version": 1,
  "attempt_id": "589c55dc-a880-4639-9a24-dfca3e797363",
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

### 2026-12-28 19:55:52 +0330 · configuration · allocation-resolved

[Event 2](events/000002-20261228-195552+0330-configuration-allocation-resolved.json)

```
{
  "module_id": "899ce0f9-9667-4f41-82a9-7f523b9e8d80",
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
    "deadline_at": "2026-12-28T16:40:52.963108+00:00"
  }
}
```

### 2026-12-28 19:55:54 +0330 · configuration · allocation-resolved

[Event 35](events/000035-20261228-195554+0330-configuration-allocation-resolved.json)

```
{
  "module_id": "f70e457f-7ad2-4ff4-824f-5f10bf50902e",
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
    "deadline_at": "2026-12-28T16:40:52.963108+00:00"
  }
}
```

## Passage generation

### 2026-12-28 19:55:53 +0330 · passage · operation-started

[Event 4](events/000004-20261228-195553+0330-passage-operation-started.json)

```
{
  "module_id": "899ce0f9-9667-4f41-82a9-7f523b9e8d80",
  "operation": "generate",
  "request": {
    "_candidate_id": "899ce0f9-9667-4f41-82a9-7f523b9e8d80",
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

### 2026-12-28 19:55:53 +0330 · passage · decoded-response

[Event 5](events/000005-20261228-195553+0330-passage-decoded-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "site-63789530",
      "paragraphs": [
        {
          "ref": "a",
          "text": "The register lists site-63789530-00, site-63789530-01, site-63789530-09. 9481180: The new assistant was patient with callers and always let them explain what had happened. 5890969: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9485066: Once the shelves were empty, people brought the books down to the tram stop together. 2203886: Once the shelves were empty, people brought the books down to the tram stop together. 7307560 4912349 6112463 8713716 216926 2822669"
        },
        {
          "ref": "b",
          "text": "The register lists site-63789530-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 7586165: When the rain stopped, the younger volunteers carried every box back inside. 1329109: A month earlier, these changes would have seemed impossible to everyone in the room. 4195447: Several neighbours hoped to share the equipment, although the old timetable made that hard. 351612 5718323 4565814 2039488 2409622 9659307 3162334 1937006 9739127 2715636 7001914 8090849 8947040"
        },
        {
          "ref": "c",
          "text": "The register lists site-63789530-02. 8728034: The manager cancelled the appointment and put the newspapers back on their original shelf. 8218118: Once the shelves were empty, people brought the books down to the tram stop together. 7075324: A month earlier, these changes would have seemed impossible to everyone in the room. 4925772: Older visitors wanted a bench beside the water so they could rest during the walk. 9730270 2188166 9270976 5223515 2641041 1706134 4944751 991492 9519663"
        },
        {
          "ref": "d",
          "text": "The register lists site-63789530-03. 8759344: Older visitors wanted a bench beside the water so they could rest during the walk. 3768392: One director worried that changing the entrance would make the building harder to find. 8895877: The group met without a formal chair, since nobody had offered to lead the discussion. 2240361: The new assistant was patient with callers and always let them explain what had happened. 3064252 8339364 8548979 5759721 942817 6791071 9694543 1539823"
        },
        {
          "ref": "e",
          "text": "The register lists site-63789530-04. 3376212: Before the holidays, the committee asked residents to write one observation on a postcard. 7688375: People agreed to keep detailed records and come back before the end of the month. 1205539: One director worried that changing the entrance would make the building harder to find. 4210738: Several neighbours hoped to share the equipment, although the old timetable made that hard. 4710908 7344909 1610085 3512228 3269216 9063197 4838483 2805703 6320616 8482463"
        },
        {
          "ref": "f",
          "text": "The register lists site-63789530-05. 138660: People agreed to keep detailed records and come back before the end of the month. 5359196: The group met without a formal chair, since nobody had offered to lead the discussion. 1176905: Several neighbours hoped to share the equipment, although the old timetable made that hard. 8423073: Older visitors wanted a bench beside the water so they could rest during the walk. 1770007 7016581 9441999 1146307 855808 2863355 6486609 7993521"
        },
        {
          "ref": "g",
          "text": "The register lists site-63789530-06. 5166175: Several neighbours hoped to share the equipment, although the old timetable made that hard. 5343239: The manager cancelled the appointment and put the newspapers back on their original shelf. 2480242: The group met without a formal chair, since nobody had offered to lead the discussion. 4772646: At first, the application arrived in a sealed envelope that someone left by the main door. 1702758 7439771 6147259 4665554 2450182 2704473 7941529 5210328"
        },
        {
          "ref": "h",
          "text": "The register lists site-63789530-07. 3904088: The manager cancelled the appointment and put the newspapers back on their original shelf. 4223724: One director worried that changing the entrance would make the building harder to find. 7100868: A month earlier, these changes would have seemed impossible to everyone in the room. 9368584: People agreed to keep detailed records and come back before the end of the month. 1985667 9665085 5320063 5873785 322240 6683265 9831783 3701826 8817890 1587650"
        },
        {
          "ref": "i",
          "text": "The register lists site-63789530-08. 9421090: Before the holidays, the committee asked residents to write one observation on a postcard. 1454633: Before the holidays, the committee asked residents to write one observation on a postcard. 8266828: Several neighbours hoped to share the equipment, although the old timetable made that hard. 8286202: People agreed to keep detailed records and come back before the end of the month. 8564677 2904383 4577650 8284395 8333923 4866276 2166972 4174892 3875838 3849507"
        }
      ]
    }
  ]
}
```

### 2026-12-28 19:55:53 +0330 · passage · validated-response

[Event 6](events/000006-20261228-195553+0330-passage-validated-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "site-63789530",
      "paragraphs": [
        {
          "ref": "a",
          "text": "The register lists site-63789530-00, site-63789530-01, site-63789530-09. 9481180: The new assistant was patient with callers and always let them explain what had happened. 5890969: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9485066: Once the shelves were empty, people brought the books down to the tram stop together. 2203886: Once the shelves were empty, people brought the books down to the tram stop together. 7307560 4912349 6112463 8713716 216926 2822669"
        },
        {
          "ref": "b",
          "text": "The register lists site-63789530-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 7586165: When the rain stopped, the younger volunteers carried every box back inside. 1329109: A month earlier, these changes would have seemed impossible to everyone in the room. 4195447: Several neighbours hoped to share the equipment, although the old timetable made that hard. 351612 5718323 4565814 2039488 2409622 9659307 3162334 1937006 9739127 2715636 7001914 8090849 8947040"
        },
        {
          "ref": "c",
          "text": "The register lists site-63789530-02. 8728034: The manager cancelled the appointment and put the newspapers back on their original shelf. 8218118: Once the shelves were empty, people brought the books down to the tram stop together. 7075324: A month earlier, these changes would have seemed impossible to everyone in the room. 4925772: Older visitors wanted a bench beside the water so they could rest during the walk. 9730270 2188166 9270976 5223515 2641041 1706134 4944751 991492 9519663"
        },
        {
          "ref": "d",
          "text": "The register lists site-63789530-03. 8759344: Older visitors wanted a bench beside the water so they could rest during the walk. 3768392: One director worried that changing the entrance would make the building harder to find. 8895877: The group met without a formal chair, since nobody had offered to lead the discussion. 2240361: The new assistant was patient with callers and always let them explain what had happened. 3064252 8339364 8548979 5759721 942817 6791071 9694543 1539823"
        },
        {
          "ref": "e",
          "text": "The register lists site-63789530-04. 3376212: Before the holidays, the committee asked residents to write one observation on a postcard. 7688375: People agreed to keep detailed records and come back before the end of the month. 1205539: One director worried that changing the entrance would make the building harder to find. 4210738: Several neighbours hoped to share the equipment, although the old timetable made that hard. 4710908 7344909 1610085 3512228 3269216 9063197 4838483 2805703 6320616 8482463"
        },
        {
          "ref": "f",
          "text": "The register lists site-63789530-05. 138660: People agreed to keep detailed records and come back before the end of the month. 5359196: The group met without a formal chair, since nobody had offered to lead the discussion. 1176905: Several neighbours hoped to share the equipment, although the old timetable made that hard. 8423073: Older visitors wanted a bench beside the water so they could rest during the walk. 1770007 7016581 9441999 1146307 855808 2863355 6486609 7993521"
        },
        {
          "ref": "g",
          "text": "The register lists site-63789530-06. 5166175: Several neighbours hoped to share the equipment, although the old timetable made that hard. 5343239: The manager cancelled the appointment and put the newspapers back on their original shelf. 2480242: The group met without a formal chair, since nobody had offered to lead the discussion. 4772646: At first, the application arrived in a sealed envelope that someone left by the main door. 1702758 7439771 6147259 4665554 2450182 2704473 7941529 5210328"
        },
        {
          "ref": "h",
          "text": "The register lists site-63789530-07. 3904088: The manager cancelled the appointment and put the newspapers back on their original shelf. 4223724: One director worried that changing the entrance would make the building harder to find. 7100868: A month earlier, these changes would have seemed impossible to everyone in the room. 9368584: People agreed to keep detailed records and come back before the end of the month. 1985667 9665085 5320063 5873785 322240 6683265 9831783 3701826 8817890 1587650"
        },
        {
          "ref": "i",
          "text": "The register lists site-63789530-08. 9421090: Before the holidays, the committee asked residents to write one observation on a postcard. 1454633: Before the holidays, the committee asked residents to write one observation on a postcard. 8266828: Several neighbours hoped to share the equipment, although the old timetable made that hard. 8286202: People agreed to keep detailed records and come back before the end of the month. 8564677 2904383 4577650 8284395 8333923 4866276 2166972 4174892 3875838 3849507"
        }
      ]
    }
  ]
}
```

### 2026-12-28 19:55:53 +0330 · passage · passage-validation

[Event 8](events/000008-20261228-195553+0330-passage-passage-validation.json)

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

### 2026-12-28 19:55:53 +0330 · passage · passage-frozen

[Event 18](events/000018-20261228-195553+0330-passage-passage-frozen.json)

```
[
  {
    "slot": "passage-a",
    "title": "site-63789530",
    "paragraphs": [
      {
        "ref": "a",
        "text": "The register lists site-63789530-00, site-63789530-01, site-63789530-09. 9481180: The new assistant was patient with callers and always let them explain what had happened. 5890969: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9485066: Once the shelves were empty, people brought the books down to the tram stop together. 2203886: Once the shelves were empty, people brought the books down to the tram stop together. 7307560 4912349 6112463 8713716 216926 2822669"
      },
      {
        "ref": "b",
        "text": "The register lists site-63789530-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 7586165: When the rain stopped, the younger volunteers carried every box back inside. 1329109: A month earlier, these changes would have seemed impossible to everyone in the room. 4195447: Several neighbours hoped to share the equipment, although the old timetable made that hard. 351612 5718323 4565814 2039488 2409622 9659307 3162334 1937006 9739127 2715636 7001914 8090849 8947040"
      },
      {
        "ref": "c",
        "text": "The register lists site-63789530-02. 8728034: The manager cancelled the appointment and put the newspapers back on their original shelf. 8218118: Once the shelves were empty, people brought the books down to the tram stop together. 7075324: A month earlier, these changes would have seemed impossible to everyone in the room. 4925772: Older visitors wanted a bench beside the water so they could rest during the walk. 9730270 2188166 9270976 5223515 2641041 1706134 4944751 991492 9519663"
      },
      {
        "ref": "d",
        "text": "The register lists site-63789530-03. 8759344: Older visitors wanted a bench beside the water so they could rest during the walk. 3768392: One director worried that changing the entrance would make the building harder to find. 8895877: The group met without a formal chair, since nobody had offered to lead the discussion. 2240361: The new assistant was patient with callers and always let them explain what had happened. 3064252 8339364 8548979 5759721 942817 6791071 9694543 1539823"
      },
      {
        "ref": "e",
        "text": "The register lists site-63789530-04. 3376212: Before the holidays, the committee asked residents to write one observation on a postcard. 7688375: People agreed to keep detailed records and come back before the end of the month. 1205539: One director worried that changing the entrance would make the building harder to find. 4210738: Several neighbours hoped to share the equipment, although the old timetable made that hard. 4710908 7344909 1610085 3512228 3269216 9063197 4838483 2805703 6320616 8482463"
      },
      {
        "ref": "f",
        "text": "The register lists site-63789530-05. 138660: People agreed to keep detailed records and come back before the end of the month. 5359196: The group met without a formal chair, since nobody had offered to lead the discussion. 1176905: Several neighbours hoped to share the equipment, although the old timetable made that hard. 8423073: Older visitors wanted a bench beside the water so they could rest during the walk. 1770007 7016581 9441999 1146307 855808 2863355 6486609 7993521"
      },
      {
        "ref": "g",
        "text": "The register lists site-63789530-06. 5166175: Several neighbours hoped to share the equipment, although the old timetable made that hard. 5343239: The manager cancelled the appointment and put the newspapers back on their original shelf. 2480242: The group met without a formal chair, since nobody had offered to lead the discussion. 4772646: At first, the application arrived in a sealed envelope that someone left by the main door. 1702758 7439771 6147259 4665554 2450182 2704473 7941529 5210328"
      },
      {
        "ref": "h",
        "text": "The register lists site-63789530-07. 3904088: The manager cancelled the appointment and put the newspapers back on their original shelf. 4223724: One director worried that changing the entrance would make the building harder to find. 7100868: A month earlier, these changes would have seemed impossible to everyone in the room. 9368584: People agreed to keep detailed records and come back before the end of the month. 1985667 9665085 5320063 5873785 322240 6683265 9831783 3701826 8817890 1587650"
      },
      {
        "ref": "i",
        "text": "The register lists site-63789530-08. 9421090: Before the holidays, the committee asked residents to write one observation on a postcard. 1454633: Before the holidays, the committee asked residents to write one observation on a postcard. 8266828: Several neighbours hoped to share the equipment, although the old timetable made that hard. 8286202: People agreed to keep detailed records and come back before the end of the month. 8564677 2904383 4577650 8284395 8333923 4866276 2166972 4174892 3875838 3849507"
      }
    ]
  }
]
```

## Question generation

### 2026-12-28 19:55:53 +0330 · question_feasibility · operation-started

[Event 9](events/000009-20261228-195553+0330-question_feasibility-operation-started.json)

```
{
  "module_id": "899ce0f9-9667-4f41-82a9-7f523b9e8d80",
  "operation": "generate",
  "request": {
    "_candidate_id": "899ce0f9-9667-4f41-82a9-7f523b9e8d80",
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
        "title": "site-63789530",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-63789530-00, site-63789530-01, site-63789530-09. 9481180: The new assistant was patient with callers and always let them explain what had happened. 5890969: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9485066: Once the shelves were empty, people brought the books down to the tram stop together. 2203886: Once the shelves were empty, people brought the books down to the tram stop together. 7307560 4912349 6112463 8713716 216926 2822669"
          },
          {
            "ref": "b",
            "text": "The register lists site-63789530-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 7586165: When the rain stopped, the younger volunteers carried every box back inside. 1329109: A month earlier, these changes would have seemed impossible to everyone in the room. 4195447: Several neighbours hoped to share the equipment, although the old timetable made that hard. 351612 5718323 4565814 2039488 2409622 9659307 3162334 1937006 9739127 2715636 7001914 8090849 8947040"
          },
          {
            "ref": "c",
            "text": "The register lists site-63789530-02. 8728034: The manager cancelled the appointment and put the newspapers back on their original shelf. 8218118: Once the shelves were empty, people brought the books down to the tram stop together. 7075324: A month earlier, these changes would have seemed impossible to everyone in the room. 4925772: Older visitors wanted a bench beside the water so they could rest during the walk. 9730270 2188166 9270976 5223515 2641041 1706134 4944751 991492 9519663"
          },
          {
            "ref": "d",
            "text": "The register lists site-63789530-03. 8759344: Older visitors wanted a bench beside the water so they could rest during the walk. 3768392: One director worried that changing the entrance would make the building harder to find. 8895877: The group met without a formal chair, since nobody had offered to lead the discussion. 2240361: The new assistant was patient with callers and always let them explain what had happened. 3064252 8339364 8548979 5759721 942817 6791071 9694543 1539823"
          },
          {
            "ref": "e",
            "text": "The register lists site-63789530-04. 3376212: Before the holidays, the committee asked residents to write one observation on a postcard. 7688375: People agreed to keep detailed records and come back before the end of the month. 1205539: One director worried that changing the entrance would make the building harder to find. 4210738: Several neighbours hoped to share the equipment, although the old timetable made that hard. 4710908 7344909 1610085 3512228 3269216 9063197 4838483 2805703 6320616 8482463"
          },
          {
            "ref": "f",
            "text": "The register lists site-63789530-05. 138660: People agreed to keep detailed records and come back before the end of the month. 5359196: The group met without a formal chair, since nobody had offered to lead the discussion. 1176905: Several neighbours hoped to share the equipment, although the old timetable made that hard. 8423073: Older visitors wanted a bench beside the water so they could rest during the walk. 1770007 7016581 9441999 1146307 855808 2863355 6486609 7993521"
          },
          {
            "ref": "g",
            "text": "The register lists site-63789530-06. 5166175: Several neighbours hoped to share the equipment, although the old timetable made that hard. 5343239: The manager cancelled the appointment and put the newspapers back on their original shelf. 2480242: The group met without a formal chair, since nobody had offered to lead the discussion. 4772646: At first, the application arrived in a sealed envelope that someone left by the main door. 1702758 7439771 6147259 4665554 2450182 2704473 7941529 5210328"
          },
          {
            "ref": "h",
            "text": "The register lists site-63789530-07. 3904088: The manager cancelled the appointment and put the newspapers back on their original shelf. 4223724: One director worried that changing the entrance would make the building harder to find. 7100868: A month earlier, these changes would have seemed impossible to everyone in the room. 9368584: People agreed to keep detailed records and come back before the end of the month. 1985667 9665085 5320063 5873785 322240 6683265 9831783 3701826 8817890 1587650"
          },
          {
            "ref": "i",
            "text": "The register lists site-63789530-08. 9421090: Before the holidays, the committee asked residents to write one observation on a postcard. 1454633: Before the holidays, the committee asked residents to write one observation on a postcard. 8266828: Several neighbours hoped to share the equipment, although the old timetable made that hard. 8286202: People agreed to keep detailed records and come back before the end of the month. 8564677 2904383 4577650 8284395 8333923 4866276 2166972 4174892 3875838 3849507"
          }
        ]
      }
    ],
    "passage_version": "e3aa4844ddb098a3eebc649df905053e73e2e959b46c0cb0eb52c051247f0cfd",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 72,
        "text": "The register lists site-63789530-00, site-63789530-01, site-63789530-09."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 73,
        "end": 171,
        "text": "9481180: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 172,
        "end": 272,
        "text": "5890969: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 273,
        "end": 367,
        "text": "9485066: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 368,
        "end": 462,
        "text": "2203886: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "a6",
        "paragraph": "a",
        "start": 463,
        "end": 509,
        "text": "7307560 4912349 6112463 8713716 216926 2822669"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 36,
        "text": "The register lists site-63789530-03."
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
        "end": 205,
        "text": "7586165: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 206,
        "end": 299,
        "text": "1329109: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 300,
        "end": 400,
        "text": "4195447: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 401,
        "end": 503,
        "text": "351612 5718323 4565814 2039488 2409622 9659307 3162334 1937006 9739127 2715636 7001914 8090849 8947040"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 36,
        "text": "The register lists site-63789530-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 37,
        "end": 136,
        "text": "8728034: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 137,
        "end": 231,
        "text": "8218118: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 232,
        "end": 325,
        "text": "7075324: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 326,
        "end": 417,
        "text": "4925772: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 418,
        "end": 488,
        "text": "9730270 2188166 9270976 5223515 2641041 1706134 4944751 991492 9519663"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 36,
        "text": "The register lists site-63789530-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 37,
        "end": 128,
        "text": "8759344: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 129,
        "end": 225,
        "text": "3768392: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 226,
        "end": 321,
        "text": "8895877: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 322,
        "end": 420,
        "text": "2240361: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "d6",
        "paragraph": "d",
        "start": 421,
        "end": 483,
        "text": "3064252 8339364 8548979 5759721 942817 6791071 9694543 1539823"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 36,
        "text": "The register lists site-63789530-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 37,
        "end": 136,
        "text": "3376212: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 137,
        "end": 227,
        "text": "7688375: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 228,
        "end": 324,
        "text": "1205539: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 325,
        "end": 425,
        "text": "4210738: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "e6",
        "paragraph": "e",
        "start": 426,
        "end": 505,
        "text": "4710908 7344909 1610085 3512228 3269216 9063197 4838483 2805703 6320616 8482463"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 36,
        "text": "The register lists site-63789530-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 37,
        "end": 126,
        "text": "138660: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 127,
        "end": 222,
        "text": "5359196: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 223,
        "end": 323,
        "text": "1176905: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 324,
        "end": 415,
        "text": "8423073: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "f6",
        "paragraph": "f",
        "start": 416,
        "end": 478,
        "text": "1770007 7016581 9441999 1146307 855808 2863355 6486609 7993521"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 36,
        "text": "The register lists site-63789530-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 37,
        "end": 137,
        "text": "5166175: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 138,
        "end": 237,
        "text": "5343239: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 238,
        "end": 333,
        "text": "2480242: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 334,
        "end": 433,
        "text": "4772646: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "start": 434,
        "end": 497,
        "text": "1702758 7439771 6147259 4665554 2450182 2704473 7941529 5210328"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 36,
        "text": "The register lists site-63789530-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 37,
        "end": 136,
        "text": "3904088: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 137,
        "end": 233,
        "text": "4223724: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 234,
        "end": 327,
        "text": "7100868: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 328,
        "end": 418,
        "text": "9368584: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "start": 419,
        "end": 497,
        "text": "1985667 9665085 5320063 5873785 322240 6683265 9831783 3701826 8817890 1587650"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 36,
        "text": "The register lists site-63789530-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 37,
        "end": 136,
        "text": "9421090: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 137,
        "end": 236,
        "text": "1454633: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 237,
        "end": 337,
        "text": "8266828: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 338,
        "end": 428,
        "text": "8286202: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "start": 429,
        "end": 508,
        "text": "8564677 2904383 4577650 8284395 8333923 4866276 2166972 4174892 3875838 3849507"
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

### 2026-12-28 19:55:53 +0330 · question_feasibility · decoded-response

[Event 10](events/000010-20261228-195553+0330-question_feasibility-decoded-response.json)

```
{
  "passage_version": "e3aa4844ddb098a3eebc649df905053e73e2e959b46c0cb0eb52c051247f0cfd",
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

### 2026-12-28 19:55:53 +0330 · question_feasibility · validated-response

[Event 11](events/000011-20261228-195553+0330-question_feasibility-validated-response.json)

```
{
  "passage_version": "e3aa4844ddb098a3eebc649df905053e73e2e959b46c0cb0eb52c051247f0cfd",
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

### 2026-12-28 19:55:53 +0330 · reference_review · operation-started

[Event 13](events/000013-20261228-195553+0330-reference_review-operation-started.json)

```
{
  "module_id": "899ce0f9-9667-4f41-82a9-7f523b9e8d80",
  "operation": "generate",
  "request": {
    "_candidate_id": "899ce0f9-9667-4f41-82a9-7f523b9e8d80",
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
        "title": "site-63789530",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-63789530-00, site-63789530-01, site-63789530-09. 9481180: The new assistant was patient with callers and always let them explain what had happened. 5890969: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9485066: Once the shelves were empty, people brought the books down to the tram stop together. 2203886: Once the shelves were empty, people brought the books down to the tram stop together. 7307560 4912349 6112463 8713716 216926 2822669"
          },
          {
            "ref": "b",
            "text": "The register lists site-63789530-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 7586165: When the rain stopped, the younger volunteers carried every box back inside. 1329109: A month earlier, these changes would have seemed impossible to everyone in the room. 4195447: Several neighbours hoped to share the equipment, although the old timetable made that hard. 351612 5718323 4565814 2039488 2409622 9659307 3162334 1937006 9739127 2715636 7001914 8090849 8947040"
          },
          {
            "ref": "c",
            "text": "The register lists site-63789530-02. 8728034: The manager cancelled the appointment and put the newspapers back on their original shelf. 8218118: Once the shelves were empty, people brought the books down to the tram stop together. 7075324: A month earlier, these changes would have seemed impossible to everyone in the room. 4925772: Older visitors wanted a bench beside the water so they could rest during the walk. 9730270 2188166 9270976 5223515 2641041 1706134 4944751 991492 9519663"
          },
          {
            "ref": "d",
            "text": "The register lists site-63789530-03. 8759344: Older visitors wanted a bench beside the water so they could rest during the walk. 3768392: One director worried that changing the entrance would make the building harder to find. 8895877: The group met without a formal chair, since nobody had offered to lead the discussion. 2240361: The new assistant was patient with callers and always let them explain what had happened. 3064252 8339364 8548979 5759721 942817 6791071 9694543 1539823"
          },
          {
            "ref": "e",
            "text": "The register lists site-63789530-04. 3376212: Before the holidays, the committee asked residents to write one observation on a postcard. 7688375: People agreed to keep detailed records and come back before the end of the month. 1205539: One director worried that changing the entrance would make the building harder to find. 4210738: Several neighbours hoped to share the equipment, although the old timetable made that hard. 4710908 7344909 1610085 3512228 3269216 9063197 4838483 2805703 6320616 8482463"
          },
          {
            "ref": "f",
            "text": "The register lists site-63789530-05. 138660: People agreed to keep detailed records and come back before the end of the month. 5359196: The group met without a formal chair, since nobody had offered to lead the discussion. 1176905: Several neighbours hoped to share the equipment, although the old timetable made that hard. 8423073: Older visitors wanted a bench beside the water so they could rest during the walk. 1770007 7016581 9441999 1146307 855808 2863355 6486609 7993521"
          },
          {
            "ref": "g",
            "text": "The register lists site-63789530-06. 5166175: Several neighbours hoped to share the equipment, although the old timetable made that hard. 5343239: The manager cancelled the appointment and put the newspapers back on their original shelf. 2480242: The group met without a formal chair, since nobody had offered to lead the discussion. 4772646: At first, the application arrived in a sealed envelope that someone left by the main door. 1702758 7439771 6147259 4665554 2450182 2704473 7941529 5210328"
          },
          {
            "ref": "h",
            "text": "The register lists site-63789530-07. 3904088: The manager cancelled the appointment and put the newspapers back on their original shelf. 4223724: One director worried that changing the entrance would make the building harder to find. 7100868: A month earlier, these changes would have seemed impossible to everyone in the room. 9368584: People agreed to keep detailed records and come back before the end of the month. 1985667 9665085 5320063 5873785 322240 6683265 9831783 3701826 8817890 1587650"
          },
          {
            "ref": "i",
            "text": "The register lists site-63789530-08. 9421090: Before the holidays, the committee asked residents to write one observation on a postcard. 1454633: Before the holidays, the committee asked residents to write one observation on a postcard. 8266828: Several neighbours hoped to share the equipment, although the old timetable made that hard. 8286202: People agreed to keep detailed records and come back before the end of the month. 8564677 2904383 4577650 8284395 8333923 4866276 2166972 4174892 3875838 3849507"
          }
        ]
      }
    ],
    "passage_version": "e3aa4844ddb098a3eebc649df905053e73e2e959b46c0cb0eb52c051247f0cfd",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 72,
        "text": "The register lists site-63789530-00, site-63789530-01, site-63789530-09."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 73,
        "end": 171,
        "text": "9481180: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 172,
        "end": 272,
        "text": "5890969: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 273,
        "end": 367,
        "text": "9485066: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 368,
        "end": 462,
        "text": "2203886: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "a6",
        "paragraph": "a",
        "start": 463,
        "end": 509,
        "text": "7307560 4912349 6112463 8713716 216926 2822669"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 36,
        "text": "The register lists site-63789530-03."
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
        "end": 205,
        "text": "7586165: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 206,
        "end": 299,
        "text": "1329109: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 300,
        "end": 400,
        "text": "4195447: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 401,
        "end": 503,
        "text": "351612 5718323 4565814 2039488 2409622 9659307 3162334 1937006 9739127 2715636 7001914 8090849 8947040"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 36,
        "text": "The register lists site-63789530-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 37,
        "end": 136,
        "text": "8728034: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 137,
        "end": 231,
        "text": "8218118: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 232,
        "end": 325,
        "text": "7075324: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 326,
        "end": 417,
        "text": "4925772: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 418,
        "end": 488,
        "text": "9730270 2188166 9270976 5223515 2641041 1706134 4944751 991492 9519663"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 36,
        "text": "The register lists site-63789530-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 37,
        "end": 128,
        "text": "8759344: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 129,
        "end": 225,
        "text": "3768392: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 226,
        "end": 321,
        "text": "8895877: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 322,
        "end": 420,
        "text": "2240361: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "d6",
        "paragraph": "d",
        "start": 421,
        "end": 483,
        "text": "3064252 8339364 8548979 5759721 942817 6791071 9694543 1539823"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 36,
        "text": "The register lists site-63789530-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 37,
        "end": 136,
        "text": "3376212: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 137,
        "end": 227,
        "text": "7688375: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 228,
        "end": 324,
        "text": "1205539: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 325,
        "end": 425,
        "text": "4210738: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "e6",
        "paragraph": "e",
        "start": 426,
        "end": 505,
        "text": "4710908 7344909 1610085 3512228 3269216 9063197 4838483 2805703 6320616 8482463"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 36,
        "text": "The register lists site-63789530-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 37,
        "end": 126,
        "text": "138660: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 127,
        "end": 222,
        "text": "5359196: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 223,
        "end": 323,
        "text": "1176905: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 324,
        "end": 415,
        "text": "8423073: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "f6",
        "paragraph": "f",
        "start": 416,
        "end": 478,
        "text": "1770007 7016581 9441999 1146307 855808 2863355 6486609 7993521"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 36,
        "text": "The register lists site-63789530-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 37,
        "end": 137,
        "text": "5166175: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 138,
        "end": 237,
        "text": "5343239: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 238,
        "end": 333,
        "text": "2480242: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 334,
        "end": 433,
        "text": "4772646: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "start": 434,
        "end": 497,
        "text": "1702758 7439771 6147259 4665554 2450182 2704473 7941529 5210328"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 36,
        "text": "The register lists site-63789530-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 37,
        "end": 136,
        "text": "3904088: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 137,
        "end": 233,
        "text": "4223724: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 234,
        "end": 327,
        "text": "7100868: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 328,
        "end": 418,
        "text": "9368584: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "start": 419,
        "end": 497,
        "text": "1985667 9665085 5320063 5873785 322240 6683265 9831783 3701826 8817890 1587650"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 36,
        "text": "The register lists site-63789530-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 37,
        "end": 136,
        "text": "9421090: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 137,
        "end": 236,
        "text": "1454633: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 237,
        "end": 337,
        "text": "8266828: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 338,
        "end": 428,
        "text": "8286202: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "start": 429,
        "end": 508,
        "text": "8564677 2904383 4577650 8284395 8333923 4866276 2166972 4174892 3875838 3849507"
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

### 2026-12-28 19:55:53 +0330 · reference_review · decoded-response

[Event 14](events/000014-20261228-195553+0330-reference_review-decoded-response.json)

```
{
  "passage_version": "e3aa4844ddb098a3eebc649df905053e73e2e959b46c0cb0eb52c051247f0cfd",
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

### 2026-12-28 19:55:53 +0330 · reference_review · validated-response

[Event 15](events/000015-20261228-195553+0330-reference_review-validated-response.json)

```
{
  "passage_version": "e3aa4844ddb098a3eebc649df905053e73e2e959b46c0cb0eb52c051247f0cfd",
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

### 2026-12-28 19:55:53 +0330 · questions · preflight-verdict

[Event 17](events/000017-20261228-195553+0330-questions-preflight-verdict.json)

```
{
  "passage_version": "e3aa4844ddb098a3eebc649df905053e73e2e959b46c0cb0eb52c051247f0cfd",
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

### 2026-12-28 19:55:53 +0330 · questions · operation-started

[Event 19](events/000019-20261228-195553+0330-questions-operation-started.json)

```
{
  "module_id": "899ce0f9-9667-4f41-82a9-7f523b9e8d80",
  "operation": "generate",
  "request": {
    "_candidate_id": "899ce0f9-9667-4f41-82a9-7f523b9e8d80",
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
        "title": "site-63789530",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-63789530-00, site-63789530-01, site-63789530-09. 9481180: The new assistant was patient with callers and always let them explain what had happened. 5890969: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9485066: Once the shelves were empty, people brought the books down to the tram stop together. 2203886: Once the shelves were empty, people brought the books down to the tram stop together. 7307560 4912349 6112463 8713716 216926 2822669"
          },
          {
            "ref": "b",
            "text": "The register lists site-63789530-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 7586165: When the rain stopped, the younger volunteers carried every box back inside. 1329109: A month earlier, these changes would have seemed impossible to everyone in the room. 4195447: Several neighbours hoped to share the equipment, although the old timetable made that hard. 351612 5718323 4565814 2039488 2409622 9659307 3162334 1937006 9739127 2715636 7001914 8090849 8947040"
          },
          {
            "ref": "c",
            "text": "The register lists site-63789530-02. 8728034: The manager cancelled the appointment and put the newspapers back on their original shelf. 8218118: Once the shelves were empty, people brought the books down to the tram stop together. 7075324: A month earlier, these changes would have seemed impossible to everyone in the room. 4925772: Older visitors wanted a bench beside the water so they could rest during the walk. 9730270 2188166 9270976 5223515 2641041 1706134 4944751 991492 9519663"
          },
          {
            "ref": "d",
            "text": "The register lists site-63789530-03. 8759344: Older visitors wanted a bench beside the water so they could rest during the walk. 3768392: One director worried that changing the entrance would make the building harder to find. 8895877: The group met without a formal chair, since nobody had offered to lead the discussion. 2240361: The new assistant was patient with callers and always let them explain what had happened. 3064252 8339364 8548979 5759721 942817 6791071 9694543 1539823"
          },
          {
            "ref": "e",
            "text": "The register lists site-63789530-04. 3376212: Before the holidays, the committee asked residents to write one observation on a postcard. 7688375: People agreed to keep detailed records and come back before the end of the month. 1205539: One director worried that changing the entrance would make the building harder to find. 4210738: Several neighbours hoped to share the equipment, although the old timetable made that hard. 4710908 7344909 1610085 3512228 3269216 9063197 4838483 2805703 6320616 8482463"
          },
          {
            "ref": "f",
            "text": "The register lists site-63789530-05. 138660: People agreed to keep detailed records and come back before the end of the month. 5359196: The group met without a formal chair, since nobody had offered to lead the discussion. 1176905: Several neighbours hoped to share the equipment, although the old timetable made that hard. 8423073: Older visitors wanted a bench beside the water so they could rest during the walk. 1770007 7016581 9441999 1146307 855808 2863355 6486609 7993521"
          },
          {
            "ref": "g",
            "text": "The register lists site-63789530-06. 5166175: Several neighbours hoped to share the equipment, although the old timetable made that hard. 5343239: The manager cancelled the appointment and put the newspapers back on their original shelf. 2480242: The group met without a formal chair, since nobody had offered to lead the discussion. 4772646: At first, the application arrived in a sealed envelope that someone left by the main door. 1702758 7439771 6147259 4665554 2450182 2704473 7941529 5210328"
          },
          {
            "ref": "h",
            "text": "The register lists site-63789530-07. 3904088: The manager cancelled the appointment and put the newspapers back on their original shelf. 4223724: One director worried that changing the entrance would make the building harder to find. 7100868: A month earlier, these changes would have seemed impossible to everyone in the room. 9368584: People agreed to keep detailed records and come back before the end of the month. 1985667 9665085 5320063 5873785 322240 6683265 9831783 3701826 8817890 1587650"
          },
          {
            "ref": "i",
            "text": "The register lists site-63789530-08. 9421090: Before the holidays, the committee asked residents to write one observation on a postcard. 1454633: Before the holidays, the committee asked residents to write one observation on a postcard. 8266828: Several neighbours hoped to share the equipment, although the old timetable made that hard. 8286202: People agreed to keep detailed records and come back before the end of the month. 8564677 2904383 4577650 8284395 8333923 4866276 2166972 4174892 3875838 3849507"
          }
        ]
      }
    ],
    "passage_version": "e3aa4844ddb098a3eebc649df905053e73e2e959b46c0cb0eb52c051247f0cfd",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 72,
        "text": "The register lists site-63789530-00, site-63789530-01, site-63789530-09."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 73,
        "end": 171,
        "text": "9481180: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 172,
        "end": 272,
        "text": "5890969: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 273,
        "end": 367,
        "text": "9485066: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 368,
        "end": 462,
        "text": "2203886: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "a6",
        "paragraph": "a",
        "start": 463,
        "end": 509,
        "text": "7307560 4912349 6112463 8713716 216926 2822669"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 36,
        "text": "The register lists site-63789530-03."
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
        "end": 205,
        "text": "7586165: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 206,
        "end": 299,
        "text": "1329109: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 300,
        "end": 400,
        "text": "4195447: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 401,
        "end": 503,
        "text": "351612 5718323 4565814 2039488 2409622 9659307 3162334 1937006 9739127 2715636 7001914 8090849 8947040"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 36,
        "text": "The register lists site-63789530-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 37,
        "end": 136,
        "text": "8728034: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 137,
        "end": 231,
        "text": "8218118: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 232,
        "end": 325,
        "text": "7075324: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 326,
        "end": 417,
        "text": "4925772: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 418,
        "end": 488,
        "text": "9730270 2188166 9270976 5223515 2641041 1706134 4944751 991492 9519663"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 36,
        "text": "The register lists site-63789530-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 37,
        "end": 128,
        "text": "8759344: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 129,
        "end": 225,
        "text": "3768392: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 226,
        "end": 321,
        "text": "8895877: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 322,
        "end": 420,
        "text": "2240361: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "d6",
        "paragraph": "d",
        "start": 421,
        "end": 483,
        "text": "3064252 8339364 8548979 5759721 942817 6791071 9694543 1539823"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 36,
        "text": "The register lists site-63789530-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 37,
        "end": 136,
        "text": "3376212: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 137,
        "end": 227,
        "text": "7688375: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 228,
        "end": 324,
        "text": "1205539: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 325,
        "end": 425,
        "text": "4210738: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "e6",
        "paragraph": "e",
        "start": 426,
        "end": 505,
        "text": "4710908 7344909 1610085 3512228 3269216 9063197 4838483 2805703 6320616 8482463"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 36,
        "text": "The register lists site-63789530-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 37,
        "end": 126,
        "text": "138660: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 127,
        "end": 222,
        "text": "5359196: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 223,
        "end": 323,
        "text": "1176905: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 324,
        "end": 415,
        "text": "8423073: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "f6",
        "paragraph": "f",
        "start": 416,
        "end": 478,
        "text": "1770007 7016581 9441999 1146307 855808 2863355 6486609 7993521"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 36,
        "text": "The register lists site-63789530-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 37,
        "end": 137,
        "text": "5166175: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 138,
        "end": 237,
        "text": "5343239: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 238,
        "end": 333,
        "text": "2480242: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 334,
        "end": 433,
        "text": "4772646: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "start": 434,
        "end": 497,
        "text": "1702758 7439771 6147259 4665554 2450182 2704473 7941529 5210328"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 36,
        "text": "The register lists site-63789530-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 37,
        "end": 136,
        "text": "3904088: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 137,
        "end": 233,
        "text": "4223724: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 234,
        "end": 327,
        "text": "7100868: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 328,
        "end": 418,
        "text": "9368584: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "start": 419,
        "end": 497,
        "text": "1985667 9665085 5320063 5873785 322240 6683265 9831783 3701826 8817890 1587650"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 36,
        "text": "The register lists site-63789530-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 37,
        "end": 136,
        "text": "9421090: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 137,
        "end": 236,
        "text": "1454633: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 237,
        "end": 337,
        "text": "8266828: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 338,
        "end": 428,
        "text": "8286202: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "start": 429,
        "end": 508,
        "text": "8564677 2904383 4577650 8284395 8333923 4866276 2166972 4174892 3875838 3849507"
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

### 2026-12-28 19:55:53 +0330 · questions · decoded-response

[Event 20](events/000020-20261228-195553+0330-questions-decoded-response.json)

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
      "prompt": "What site-63789530 detail appears at number 1?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-63789530-00"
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
            "text": "site-63789530-00"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-2",
      "prompt": "What site-63789530 detail appears at number 2?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-63789530-01"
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
            "text": "site-63789530-01"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-3",
      "prompt": "What site-63789530 detail appears at number 3?",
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
            "text": "site-63789530-02"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-4",
      "prompt": "What site-63789530 detail appears at number 4?",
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
      "prompt": "What site-63789530 detail appears at number 5?",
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
            "text": "site-63789530-04"
          },
          {
            "paragraph": "g",
            "text": "The register lists site-63789530-06"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-6",
      "prompt": "What site-63789530 detail appears at number 6?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-e",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "site-63789530-05"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-7",
      "prompt": "What site-63789530 detail appears at number 7?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-e",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-63789530-06"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-8",
      "prompt": "What site-63789530 detail appears at number 8?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-e",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-63789530-07"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-9",
      "prompt": "What site-63789530 detail appears at number 9?",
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
            "text": "site-63789530-08"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-10",
      "prompt": "What site-63789530 detail appears at number 10?",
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
            "text": "site-63789530-09"
          },
          {
            "paragraph": "c",
            "text": "The register lists site-63789530-02"
          }
        ],
        "sentence_ids": []
      }
    }
  ],
  "rationale": "Offline fixture"
}
```

### 2026-12-28 19:55:53 +0330 · questions · validated-response

[Event 21](events/000021-20261228-195553+0330-questions-validated-response.json)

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
      "prompt": "What site-63789530 detail appears at number 1?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-63789530-00"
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
            "text": "site-63789530-00"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-2",
      "prompt": "What site-63789530 detail appears at number 2?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-63789530-01"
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
            "text": "site-63789530-01"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-3",
      "prompt": "What site-63789530 detail appears at number 3?",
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
            "text": "site-63789530-02"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-4",
      "prompt": "What site-63789530 detail appears at number 4?",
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
      "prompt": "What site-63789530 detail appears at number 5?",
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
            "text": "site-63789530-04"
          },
          {
            "paragraph": "g",
            "text": "The register lists site-63789530-06"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-6",
      "prompt": "What site-63789530 detail appears at number 6?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-e",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "site-63789530-05"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-7",
      "prompt": "What site-63789530 detail appears at number 7?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-e",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-63789530-06"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-8",
      "prompt": "What site-63789530 detail appears at number 8?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-e",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-63789530-07"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-9",
      "prompt": "What site-63789530 detail appears at number 9?",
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
            "text": "site-63789530-08"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-10",
      "prompt": "What site-63789530 detail appears at number 10?",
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
            "text": "site-63789530-09"
          },
          {
            "paragraph": "c",
            "text": "The register lists site-63789530-02"
          }
        ],
        "sentence_ids": []
      }
    }
  ],
  "rationale": "Offline fixture"
}
```

### 2026-12-28 19:55:53 +0330 · questions · candidate-validated

[Event 23](events/000023-20261228-195553+0330-questions-candidate-validated.json)

```
{
  "questions": [
    {
      "difficulty": "A1",
      "id": "unit-b8e476aa51d81d1d825720fcef9bf36a",
      "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
      "target_band": "B2",
      "competency": "R02",
      "prompt": "What site-63789530 detail appears at number 1?",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 4
      }
    },
    {
      "difficulty": "A1",
      "id": "unit-3ac12ed1c7fdf42e5e6f5e21457a0b98",
      "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
      "target_band": "B2",
      "competency": "R02",
      "prompt": "What site-63789530 detail appears at number 2?",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 4
      }
    },
    {
      "difficulty": "A2",
      "id": "unit-bf78621b1563538bb69e2d18c7d2a3bf",
      "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
      "target_band": "B2",
      "competency": "R03",
      "prompt": "What site-63789530 detail appears at number 3?",
      "family": "VOCABULARY_IN_CONTEXT",
      "response": {
        "options": [
          {
            "id": "option-77faeb91d87788de775ae06b10ec5060",
            "text": "Option d"
          },
          {
            "id": "option-8680611c1b8242a8f6159ec954145d5d",
            "text": "Option a"
          },
          {
            "id": "option-ab0470dd841f4e3434ebfe23cd9f537e",
            "text": "Option b"
          },
          {
            "id": "option-dc3850771ba0a7ea4a914bba7f242299",
            "text": "Option c"
          }
        ]
      }
    },
    {
      "difficulty": "A2",
      "id": "unit-b97ab8d08ac49ea80cc833a3598e6676",
      "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
      "target_band": "B2",
      "competency": "R06",
      "prompt": "In paragraph B, what does “It” refer to?",
      "family": "REFERENCE_IDENTIFICATION",
      "response": {
        "options": [
          {
            "id": "option-12f73ccca24dc64942bbfb95c0e2c533",
            "text": "The register"
          },
          {
            "id": "option-1ffbbd70dabf760fb6bd2f328f1ce733",
            "text": "The cabinet"
          },
          {
            "id": "option-b10f10b790009cd5f94a934deae669dc",
            "text": "the noticeboard"
          },
          {
            "id": "option-d4261ce5326a907774cc1d2f35522e3e",
            "text": "the ledger"
          }
        ],
        "expression": {
          "id": "expression-d96347129ba948df3f18ff8f61896f5a",
          "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
          "paragraph_id": "para-edd9b17d5c768ccbc10ea698dbcf567d",
          "start": 37,
          "end": 39,
          "text": "It"
        }
      }
    },
    {
      "difficulty": "B1",
      "id": "unit-854c4f81e8ee0cb378d79ce535d4ef76",
      "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
      "target_band": "B2",
      "competency": "R01",
      "prompt": "What site-63789530 detail appears at number 5?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-47309f838fe9f42172e8e0f089783169",
            "text": "Option d"
          },
          {
            "id": "option-6e6541eb59d6e5c74e5dc1cb82ea18a4",
            "text": "Option a"
          },
          {
            "id": "option-92d9be16fd2f5135df3cfdee06460a59",
            "text": "Option c"
          },
          {
            "id": "option-f40f437934f69df7d6ce2c522238e611",
            "text": "Option b"
          }
        ]
      }
    },
    {
      "difficulty": "B1",
      "task_id": "group-713e6375a71136140db93873311b4f9e",
      "id": "unit-eeeeb298c56d270273b7a99478a4899c",
      "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
      "target_band": "B2",
      "competency": "R04",
      "prompt": "What site-63789530 detail appears at number 6?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-713e6375a71136140db93873311b4f9e"
      }
    },
    {
      "difficulty": "B2",
      "task_id": "group-713e6375a71136140db93873311b4f9e",
      "id": "unit-cd0b1323dd483ad4f17bba2b8d32ed1b",
      "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
      "target_band": "B2",
      "competency": "R08",
      "prompt": "What site-63789530 detail appears at number 7?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-713e6375a71136140db93873311b4f9e"
      }
    },
    {
      "difficulty": "C2",
      "task_id": "group-713e6375a71136140db93873311b4f9e",
      "id": "unit-ea425a734924f29dd27919351a710c48",
      "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
      "target_band": "B2",
      "competency": "R05",
      "prompt": "What site-63789530 detail appears at number 8?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-713e6375a71136140db93873311b4f9e"
      }
    },
    {
      "difficulty": "C1",
      "id": "unit-2168271c974975e226f31dac11dfd2ae",
      "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
      "target_band": "B2",
      "competency": "R07",
      "prompt": "What site-63789530 detail appears at number 9?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-03e9cab4f09c67c875fc8bd9293f0b0a",
            "text": "Option c"
          },
          {
            "id": "option-2cbf554ebe771e1f6ba06c184a2314ab",
            "text": "Option a"
          },
          {
            "id": "option-93947cc197cbbdc2deecc604a8db8937",
            "text": "Option b"
          },
          {
            "id": "option-b855c336390388694db1903f27a34a6e",
            "text": "Option d"
          }
        ]
      }
    },
    {
      "difficulty": "C2",
      "id": "unit-b7b354fddb47ac3dbffa0b8e92e3372d",
      "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
      "target_band": "B2",
      "competency": "R09",
      "prompt": "What site-63789530 detail appears at number 10?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-0d4c4c5b493bede457ea58811ee5099d",
            "text": "Option b"
          },
          {
            "id": "option-2aecdb5476801db6d3c8455758e24771",
            "text": "Option c"
          },
          {
            "id": "option-80275881ebe25f32101fe89c4ee95209",
            "text": "Option a"
          },
          {
            "id": "option-a8a7a8e82f1515006d55a0c0f72ca097",
            "text": "Option d"
          }
        ]
      }
    }
  ],
  "author_answers": [
    {
      "unit_id": "unit-b8e476aa51d81d1d825720fcef9bf36a",
      "answer": [
        "site-63789530-00"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-2e11feae6fed1d8dbc2a123efa037444",
            "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
            "paragraph_id": "para-7dcfe04018736238d4575c20f65a3e08",
            "start": 19,
            "end": 35,
            "text": "site-63789530-00"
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
      "unit_id": "unit-3ac12ed1c7fdf42e5e6f5e21457a0b98",
      "answer": [
        "site-63789530-01"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-9c9a8a12cb7b6e941366963e2e7ede30",
            "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
            "paragraph_id": "para-7dcfe04018736238d4575c20f65a3e08",
            "start": 37,
            "end": 53,
            "text": "site-63789530-01"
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
      "unit_id": "unit-bf78621b1563538bb69e2d18c7d2a3bf",
      "answer": "option-8680611c1b8242a8f6159ec954145d5d",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-b44477b5c4492c22d003abe7852778d8",
            "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
            "paragraph_id": "para-5eb2191e6389dbe10ea0cece66169a12",
            "start": 19,
            "end": 35,
            "text": "site-63789530-02"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-b97ab8d08ac49ea80cc833a3598e6676",
      "answer": "option-12f73ccca24dc64942bbfb95c0e2c533",
      "justification": "The pronoun resumes the preceding subject.",
      "evidence": {
        "anchors": [
          {
            "id": "expression-d96347129ba948df3f18ff8f61896f5a",
            "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
            "paragraph_id": "para-edd9b17d5c768ccbc10ea698dbcf567d",
            "start": 37,
            "end": 39,
            "text": "It"
          },
          {
            "id": "option-12f73ccca24dc64942bbfb95c0e2c533",
            "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
            "paragraph_id": "para-edd9b17d5c768ccbc10ea698dbcf567d",
            "start": 0,
            "end": 12,
            "text": "The register"
          },
          {
            "id": "span-a985064074829cdebfbf159d3eda98aa",
            "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
            "paragraph_id": "para-edd9b17d5c768ccbc10ea698dbcf567d",
            "start": 0,
            "end": 36,
            "text": "The register lists site-63789530-03."
          },
          {
            "id": "span-dadfbca746a054daf6f6b7c5b4916db1",
            "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
            "paragraph_id": "para-edd9b17d5c768ccbc10ea698dbcf567d",
            "start": 37,
            "end": 48,
            "text": "It is open."
          },
          {
            "id": "span-e39fc264fadb2749d865f30655c98053",
            "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
            "paragraph_id": "para-edd9b17d5c768ccbc10ea698dbcf567d",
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
      "unit_id": "unit-854c4f81e8ee0cb378d79ce535d4ef76",
      "answer": "option-6e6541eb59d6e5c74e5dc1cb82ea18a4",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-1675595e299c7106caaa93173f5a168e",
            "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
            "paragraph_id": "para-69bf570b9aeb27f2ec041a150141db09",
            "start": 19,
            "end": 35,
            "text": "site-63789530-04"
          },
          {
            "id": "span-916c6f917cebfc28dadd592a0daffc93",
            "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
            "paragraph_id": "para-3296977108699644af7e6b502e1d5448",
            "start": 0,
            "end": 35,
            "text": "The register lists site-63789530-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-eeeeb298c56d270273b7a99478a4899c",
      "answer": "option-39258b8788aadb3bf17111a0ddf0d7db",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-1fb1c16b38a90dbf0ec75fd1bb18bbdb",
            "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
            "paragraph_id": "para-29932fe847286dcbcc34a0043cac61af",
            "start": 19,
            "end": 35,
            "text": "site-63789530-05"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-cd0b1323dd483ad4f17bba2b8d32ed1b",
      "answer": "option-9e42d4b88d74fb41328220a606db39c3",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-750ae4b2944657e7c7371d415d80979b",
            "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
            "paragraph_id": "para-3296977108699644af7e6b502e1d5448",
            "start": 19,
            "end": 35,
            "text": "site-63789530-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-ea425a734924f29dd27919351a710c48",
      "answer": "option-61f1c11cc3f4715327a5dd4d42d49e25",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-c3c77c6578b198f37fa33798516e9af7",
            "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
            "paragraph_id": "para-e529351e3787e824bafaf9b22b615d55",
            "start": 19,
            "end": 35,
            "text": "site-63789530-07"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-2168271c974975e226f31dac11dfd2ae",
      "answer": "option-2cbf554ebe771e1f6ba06c184a2314ab",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-734c40cda293decff95163de4e0b47c6",
            "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
            "paragraph_id": "para-63ea56e72badffa2711df46104195fe0",
            "start": 19,
            "end": 35,
            "text": "site-63789530-08"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-b7b354fddb47ac3dbffa0b8e92e3372d",
      "answer": "option-80275881ebe25f32101fe89c4ee95209",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-6d70d536c5adc257649fabfb36e4a626",
            "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
            "paragraph_id": "para-7dcfe04018736238d4575c20f65a3e08",
            "start": 55,
            "end": 71,
            "text": "site-63789530-09"
          },
          {
            "id": "span-5b4a93b70e5468d9cd01afe48da87463",
            "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
            "paragraph_id": "para-5eb2191e6389dbe10ea0cece66169a12",
            "start": 0,
            "end": 35,
            "text": "The register lists site-63789530-02"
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
      "id": "passage-48a37d7a7326a58a75d090a5b7754a51",
      "ordinal": 1,
      "target_band": "B2",
      "genre": "opinion_article",
      "topic": "public services",
      "reading_purpose": "information_and_argument",
      "title": "site-63789530",
      "word_count": 675,
      "paragraphs": [
        {
          "id": "para-7dcfe04018736238d4575c20f65a3e08",
          "text": "The register lists site-63789530-00, site-63789530-01, site-63789530-09. 9481180: The new assistant was patient with callers and always let them explain what had happened. 5890969: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9485066: Once the shelves were empty, people brought the books down to the tram stop together. 2203886: Once the shelves were empty, people brought the books down to the tram stop together. 7307560 4912349 6112463 8713716 216926 2822669"
        },
        {
          "id": "para-edd9b17d5c768ccbc10ea698dbcf567d",
          "text": "The register lists site-63789530-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 7586165: When the rain stopped, the younger volunteers carried every box back inside. 1329109: A month earlier, these changes would have seemed impossible to everyone in the room. 4195447: Several neighbours hoped to share the equipment, although the old timetable made that hard. 351612 5718323 4565814 2039488 2409622 9659307 3162334 1937006 9739127 2715636 7001914 8090849 8947040"
        },
        {
          "id": "para-5eb2191e6389dbe10ea0cece66169a12",
          "text": "The register lists site-63789530-02. 8728034: The manager cancelled the appointment and put the newspapers back on their original shelf. 8218118: Once the shelves were empty, people brought the books down to the tram stop together. 7075324: A month earlier, these changes would have seemed impossible to everyone in the room. 4925772: Older visitors wanted a bench beside the water so they could rest during the walk. 9730270 2188166 9270976 5223515 2641041 1706134 4944751 991492 9519663"
        },
        {
          "id": "para-6868684572d3f1035c3401f40e5e0a4d",
          "text": "The register lists site-63789530-03. 8759344: Older visitors wanted a bench beside the water so they could rest during the walk. 3768392: One director worried that changing the entrance would make the building harder to find. 8895877: The group met without a formal chair, since nobody had offered to lead the discussion. 2240361: The new assistant was patient with callers and always let them explain what had happened. 3064252 8339364 8548979 5759721 942817 6791071 9694543 1539823"
        },
        {
          "id": "para-69bf570b9aeb27f2ec041a150141db09",
          "text": "The register lists site-63789530-04. 3376212: Before the holidays, the committee asked residents to write one observation on a postcard. 7688375: People agreed to keep detailed records and come back before the end of the month. 1205539: One director worried that changing the entrance would make the building harder to find. 4210738: Several neighbours hoped to share the equipment, although the old timetable made that hard. 4710908 7344909 1610085 3512228 3269216 9063197 4838483 2805703 6320616 8482463"
        },
        {
          "id": "para-29932fe847286dcbcc34a0043cac61af",
          "text": "The register lists site-63789530-05. 138660: People agreed to keep detailed records and come back before the end of the month. 5359196: The group met without a formal chair, since nobody had offered to lead the discussion. 1176905: Several neighbours hoped to share the equipment, although the old timetable made that hard. 8423073: Older visitors wanted a bench beside the water so they could rest during the walk. 1770007 7016581 9441999 1146307 855808 2863355 6486609 7993521"
        },
        {
          "id": "para-3296977108699644af7e6b502e1d5448",
          "text": "The register lists site-63789530-06. 5166175: Several neighbours hoped to share the equipment, although the old timetable made that hard. 5343239: The manager cancelled the appointment and put the newspapers back on their original shelf. 2480242: The group met without a formal chair, since nobody had offered to lead the discussion. 4772646: At first, the application arrived in a sealed envelope that someone left by the main door. 1702758 7439771 6147259 4665554 2450182 2704473 7941529 5210328"
        },
        {
          "id": "para-e529351e3787e824bafaf9b22b615d55",
          "text": "The register lists site-63789530-07. 3904088: The manager cancelled the appointment and put the newspapers back on their original shelf. 4223724: One director worried that changing the entrance would make the building harder to find. 7100868: A month earlier, these changes would have seemed impossible to everyone in the room. 9368584: People agreed to keep detailed records and come back before the end of the month. 1985667 9665085 5320063 5873785 322240 6683265 9831783 3701826 8817890 1587650"
        },
        {
          "id": "para-63ea56e72badffa2711df46104195fe0",
          "text": "The register lists site-63789530-08. 9421090: Before the holidays, the committee asked residents to write one observation on a postcard. 1454633: Before the holidays, the committee asked residents to write one observation on a postcard. 8266828: Several neighbours hoped to share the equipment, although the old timetable made that hard. 8286202: People agreed to keep detailed records and come back before the end of the month. 8564677 2904383 4577650 8284395 8333923 4866276 2166972 4174892 3875838 3849507"
        }
      ]
    }
  ],
  "allocation_slots": {
    "q-a-1": {
      "question_id": "unit-b8e476aa51d81d1d825720fcef9bf36a",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-2": {
      "question_id": "unit-3ac12ed1c7fdf42e5e6f5e21457a0b98",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-3": {
      "question_id": "unit-bf78621b1563538bb69e2d18c7d2a3bf",
      "reading_operation": "Use surrounding language to determine the intended sense of a word or phrase."
    },
    "q-a-4": {
      "question_id": "unit-b97ab8d08ac49ea80cc833a3598e6676",
      "reading_operation": "Resolve a referring expression or interpret a cohesive link."
    },
    "q-a-5": {
      "question_id": "unit-854c4f81e8ee0cb378d79ce535d4ef76",
      "reading_operation": "Identify the main message or summarize the text as a whole."
    },
    "q-a-6": {
      "question_id": "unit-eeeeb298c56d270273b7a99478a4899c",
      "reading_operation": "Derive a warranted implication from textual clues."
    },
    "q-a-7": {
      "question_id": "unit-cd0b1323dd483ad4f17bba2b8d32ed1b",
      "reading_operation": "Explain the relationship between a claim, reason, and evidence using the text."
    },
    "q-a-8": {
      "question_id": "unit-ea425a734924f29dd27919351a710c48",
      "reading_operation": "Identify the function, order, or relationship of parts of the discourse."
    },
    "q-a-9": {
      "question_id": "unit-2168271c974975e226f31dac11dfd2ae",
      "reading_operation": "Identify the author's position or communicative intent from textual evidence."
    },
    "q-a-10": {
      "question_id": "unit-b7b354fddb47ac3dbffa0b8e92e3372d",
      "reading_operation": "Integrate information from separated parts of the same passage into a single supported interpretation."
    }
  }
}
```

### 2026-12-28 19:55:54 +0330 · questions · candidate-validated

[Event 41](events/000041-20261228-195554+0330-questions-candidate-validated.json)

```
{
  "questions": [
    {
      "difficulty": "A1",
      "id": "unit-b8e476aa51d81d1d825720fcef9bf36a",
      "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
      "target_band": "B2",
      "competency": "R02",
      "prompt": "What site-63789530 detail appears at number 1?",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 4
      }
    },
    {
      "difficulty": "A1",
      "id": "unit-3ac12ed1c7fdf42e5e6f5e21457a0b98",
      "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
      "target_band": "B2",
      "competency": "R02",
      "prompt": "What site-63789530 detail appears at number 2?",
      "family": "SHORT_ANSWER",
      "response": {
        "max_words": 4
      }
    },
    {
      "difficulty": "A2",
      "id": "unit-bf78621b1563538bb69e2d18c7d2a3bf",
      "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
      "target_band": "B2",
      "competency": "R03",
      "prompt": "What site-63789530 detail appears at number 3?",
      "family": "VOCABULARY_IN_CONTEXT",
      "response": {
        "options": [
          {
            "id": "option-77faeb91d87788de775ae06b10ec5060",
            "text": "Option d"
          },
          {
            "id": "option-8680611c1b8242a8f6159ec954145d5d",
            "text": "Option a"
          },
          {
            "id": "option-ab0470dd841f4e3434ebfe23cd9f537e",
            "text": "Option b"
          },
          {
            "id": "option-dc3850771ba0a7ea4a914bba7f242299",
            "text": "Option c"
          }
        ]
      }
    },
    {
      "difficulty": "A2",
      "id": "unit-b97ab8d08ac49ea80cc833a3598e6676",
      "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
      "target_band": "B2",
      "competency": "R06",
      "prompt": "In paragraph B, what does “It” refer to?",
      "family": "REFERENCE_IDENTIFICATION",
      "response": {
        "options": [
          {
            "id": "option-12f73ccca24dc64942bbfb95c0e2c533",
            "text": "The register"
          },
          {
            "id": "option-1ffbbd70dabf760fb6bd2f328f1ce733",
            "text": "The cabinet"
          },
          {
            "id": "option-b10f10b790009cd5f94a934deae669dc",
            "text": "the noticeboard"
          },
          {
            "id": "option-d4261ce5326a907774cc1d2f35522e3e",
            "text": "the ledger"
          }
        ],
        "expression": {
          "id": "expression-d96347129ba948df3f18ff8f61896f5a",
          "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
          "paragraph_id": "para-edd9b17d5c768ccbc10ea698dbcf567d",
          "start": 37,
          "end": 39,
          "text": "It"
        }
      }
    },
    {
      "difficulty": "B1",
      "id": "unit-854c4f81e8ee0cb378d79ce535d4ef76",
      "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
      "target_band": "B2",
      "competency": "R01",
      "prompt": "What site-63789530 detail appears at number 5?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-47309f838fe9f42172e8e0f089783169",
            "text": "Option d"
          },
          {
            "id": "option-6e6541eb59d6e5c74e5dc1cb82ea18a4",
            "text": "Option a"
          },
          {
            "id": "option-92d9be16fd2f5135df3cfdee06460a59",
            "text": "Option c"
          },
          {
            "id": "option-f40f437934f69df7d6ce2c522238e611",
            "text": "A new plausible alternative."
          }
        ]
      }
    },
    {
      "difficulty": "B1",
      "task_id": "group-713e6375a71136140db93873311b4f9e",
      "id": "unit-eeeeb298c56d270273b7a99478a4899c",
      "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
      "target_band": "B2",
      "competency": "R04",
      "prompt": "What site-63789530 detail appears at number 6?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-713e6375a71136140db93873311b4f9e"
      }
    },
    {
      "difficulty": "B2",
      "task_id": "group-713e6375a71136140db93873311b4f9e",
      "id": "unit-cd0b1323dd483ad4f17bba2b8d32ed1b",
      "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
      "target_band": "B2",
      "competency": "R08",
      "prompt": "What site-63789530 detail appears at number 7?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-713e6375a71136140db93873311b4f9e"
      }
    },
    {
      "difficulty": "C2",
      "task_id": "group-713e6375a71136140db93873311b4f9e",
      "id": "unit-ea425a734924f29dd27919351a710c48",
      "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
      "target_band": "B2",
      "competency": "R05",
      "prompt": "What site-63789530 detail appears at number 8?",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "response": {
        "group_id": "group-713e6375a71136140db93873311b4f9e"
      }
    },
    {
      "difficulty": "C1",
      "id": "unit-2168271c974975e226f31dac11dfd2ae",
      "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
      "target_band": "B2",
      "competency": "R07",
      "prompt": "What site-63789530 detail appears at number 9?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-03e9cab4f09c67c875fc8bd9293f0b0a",
            "text": "Option c"
          },
          {
            "id": "option-2cbf554ebe771e1f6ba06c184a2314ab",
            "text": "Option a"
          },
          {
            "id": "option-93947cc197cbbdc2deecc604a8db8937",
            "text": "Option b"
          },
          {
            "id": "option-b855c336390388694db1903f27a34a6e",
            "text": "Option d"
          }
        ]
      }
    },
    {
      "difficulty": "C2",
      "id": "unit-b7b354fddb47ac3dbffa0b8e92e3372d",
      "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
      "target_band": "B2",
      "competency": "R09",
      "prompt": "What site-63789530 detail appears at number 10?",
      "family": "MULTIPLE_CHOICE",
      "response": {
        "options": [
          {
            "id": "option-0d4c4c5b493bede457ea58811ee5099d",
            "text": "Option b"
          },
          {
            "id": "option-2aecdb5476801db6d3c8455758e24771",
            "text": "Option c"
          },
          {
            "id": "option-80275881ebe25f32101fe89c4ee95209",
            "text": "Option a"
          },
          {
            "id": "option-a8a7a8e82f1515006d55a0c0f72ca097",
            "text": "Option d"
          }
        ]
      }
    }
  ],
  "author_answers": [
    {
      "unit_id": "unit-b8e476aa51d81d1d825720fcef9bf36a",
      "answer": [
        "site-63789530-00"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-2e11feae6fed1d8dbc2a123efa037444",
            "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
            "paragraph_id": "para-7dcfe04018736238d4575c20f65a3e08",
            "start": 19,
            "end": 35,
            "text": "site-63789530-00"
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
      "unit_id": "unit-3ac12ed1c7fdf42e5e6f5e21457a0b98",
      "answer": [
        "site-63789530-01"
      ],
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-9c9a8a12cb7b6e941366963e2e7ede30",
            "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
            "paragraph_id": "para-7dcfe04018736238d4575c20f65a3e08",
            "start": 37,
            "end": 53,
            "text": "site-63789530-01"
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
      "unit_id": "unit-bf78621b1563538bb69e2d18c7d2a3bf",
      "answer": "option-8680611c1b8242a8f6159ec954145d5d",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-b44477b5c4492c22d003abe7852778d8",
            "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
            "paragraph_id": "para-5eb2191e6389dbe10ea0cece66169a12",
            "start": 19,
            "end": 35,
            "text": "site-63789530-02"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-b97ab8d08ac49ea80cc833a3598e6676",
      "answer": "option-12f73ccca24dc64942bbfb95c0e2c533",
      "justification": "The pronoun resumes the preceding subject.",
      "evidence": {
        "anchors": [
          {
            "id": "expression-d96347129ba948df3f18ff8f61896f5a",
            "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
            "paragraph_id": "para-edd9b17d5c768ccbc10ea698dbcf567d",
            "start": 37,
            "end": 39,
            "text": "It"
          },
          {
            "id": "option-12f73ccca24dc64942bbfb95c0e2c533",
            "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
            "paragraph_id": "para-edd9b17d5c768ccbc10ea698dbcf567d",
            "start": 0,
            "end": 12,
            "text": "The register"
          },
          {
            "id": "span-a985064074829cdebfbf159d3eda98aa",
            "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
            "paragraph_id": "para-edd9b17d5c768ccbc10ea698dbcf567d",
            "start": 0,
            "end": 36,
            "text": "The register lists site-63789530-03."
          },
          {
            "id": "span-dadfbca746a054daf6f6b7c5b4916db1",
            "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
            "paragraph_id": "para-edd9b17d5c768ccbc10ea698dbcf567d",
            "start": 37,
            "end": 48,
            "text": "It is open."
          },
          {
            "id": "span-e39fc264fadb2749d865f30655c98053",
            "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
            "paragraph_id": "para-edd9b17d5c768ccbc10ea698dbcf567d",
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
      "unit_id": "unit-854c4f81e8ee0cb378d79ce535d4ef76",
      "answer": "option-6e6541eb59d6e5c74e5dc1cb82ea18a4",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-1675595e299c7106caaa93173f5a168e",
            "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
            "paragraph_id": "para-69bf570b9aeb27f2ec041a150141db09",
            "start": 19,
            "end": 35,
            "text": "site-63789530-04"
          },
          {
            "id": "span-916c6f917cebfc28dadd592a0daffc93",
            "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
            "paragraph_id": "para-3296977108699644af7e6b502e1d5448",
            "start": 0,
            "end": 35,
            "text": "The register lists site-63789530-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-eeeeb298c56d270273b7a99478a4899c",
      "answer": "option-39258b8788aadb3bf17111a0ddf0d7db",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-1fb1c16b38a90dbf0ec75fd1bb18bbdb",
            "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
            "paragraph_id": "para-29932fe847286dcbcc34a0043cac61af",
            "start": 19,
            "end": 35,
            "text": "site-63789530-05"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-cd0b1323dd483ad4f17bba2b8d32ed1b",
      "answer": "option-9e42d4b88d74fb41328220a606db39c3",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-750ae4b2944657e7c7371d415d80979b",
            "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
            "paragraph_id": "para-3296977108699644af7e6b502e1d5448",
            "start": 19,
            "end": 35,
            "text": "site-63789530-06"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-ea425a734924f29dd27919351a710c48",
      "answer": "option-61f1c11cc3f4715327a5dd4d42d49e25",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-c3c77c6578b198f37fa33798516e9af7",
            "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
            "paragraph_id": "para-e529351e3787e824bafaf9b22b615d55",
            "start": 19,
            "end": 35,
            "text": "site-63789530-07"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-2168271c974975e226f31dac11dfd2ae",
      "answer": "option-2cbf554ebe771e1f6ba06c184a2314ab",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-734c40cda293decff95163de4e0b47c6",
            "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
            "paragraph_id": "para-63ea56e72badffa2711df46104195fe0",
            "start": 19,
            "end": 35,
            "text": "site-63789530-08"
          }
        ],
        "searched_paragraph_ids": [],
        "support_absent": null,
        "contradiction_absent": null
      },
      "normalization": null
    },
    {
      "unit_id": "unit-b7b354fddb47ac3dbffa0b8e92e3372d",
      "answer": "option-80275881ebe25f32101fe89c4ee95209",
      "justification": "Fixture",
      "evidence": {
        "anchors": [
          {
            "id": "span-6d70d536c5adc257649fabfb36e4a626",
            "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
            "paragraph_id": "para-7dcfe04018736238d4575c20f65a3e08",
            "start": 55,
            "end": 71,
            "text": "site-63789530-09"
          },
          {
            "id": "span-5b4a93b70e5468d9cd01afe48da87463",
            "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
            "paragraph_id": "para-5eb2191e6389dbe10ea0cece66169a12",
            "start": 0,
            "end": 35,
            "text": "The register lists site-63789530-02"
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
      "id": "passage-48a37d7a7326a58a75d090a5b7754a51",
      "ordinal": 1,
      "target_band": "B2",
      "genre": "opinion_article",
      "topic": "public services",
      "reading_purpose": "information_and_argument",
      "title": "site-63789530",
      "word_count": 675,
      "paragraphs": [
        {
          "id": "para-7dcfe04018736238d4575c20f65a3e08",
          "text": "The register lists site-63789530-00, site-63789530-01, site-63789530-09. 9481180: The new assistant was patient with callers and always let them explain what had happened. 5890969: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9485066: Once the shelves were empty, people brought the books down to the tram stop together. 2203886: Once the shelves were empty, people brought the books down to the tram stop together. 7307560 4912349 6112463 8713716 216926 2822669"
        },
        {
          "id": "para-edd9b17d5c768ccbc10ea698dbcf567d",
          "text": "The register lists site-63789530-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 7586165: When the rain stopped, the younger volunteers carried every box back inside. 1329109: A month earlier, these changes would have seemed impossible to everyone in the room. 4195447: Several neighbours hoped to share the equipment, although the old timetable made that hard. 351612 5718323 4565814 2039488 2409622 9659307 3162334 1937006 9739127 2715636 7001914 8090849 8947040"
        },
        {
          "id": "para-5eb2191e6389dbe10ea0cece66169a12",
          "text": "The register lists site-63789530-02. 8728034: The manager cancelled the appointment and put the newspapers back on their original shelf. 8218118: Once the shelves were empty, people brought the books down to the tram stop together. 7075324: A month earlier, these changes would have seemed impossible to everyone in the room. 4925772: Older visitors wanted a bench beside the water so they could rest during the walk. 9730270 2188166 9270976 5223515 2641041 1706134 4944751 991492 9519663"
        },
        {
          "id": "para-6868684572d3f1035c3401f40e5e0a4d",
          "text": "The register lists site-63789530-03. 8759344: Older visitors wanted a bench beside the water so they could rest during the walk. 3768392: One director worried that changing the entrance would make the building harder to find. 8895877: The group met without a formal chair, since nobody had offered to lead the discussion. 2240361: The new assistant was patient with callers and always let them explain what had happened. 3064252 8339364 8548979 5759721 942817 6791071 9694543 1539823"
        },
        {
          "id": "para-69bf570b9aeb27f2ec041a150141db09",
          "text": "The register lists site-63789530-04. 3376212: Before the holidays, the committee asked residents to write one observation on a postcard. 7688375: People agreed to keep detailed records and come back before the end of the month. 1205539: One director worried that changing the entrance would make the building harder to find. 4210738: Several neighbours hoped to share the equipment, although the old timetable made that hard. 4710908 7344909 1610085 3512228 3269216 9063197 4838483 2805703 6320616 8482463"
        },
        {
          "id": "para-29932fe847286dcbcc34a0043cac61af",
          "text": "The register lists site-63789530-05. 138660: People agreed to keep detailed records and come back before the end of the month. 5359196: The group met without a formal chair, since nobody had offered to lead the discussion. 1176905: Several neighbours hoped to share the equipment, although the old timetable made that hard. 8423073: Older visitors wanted a bench beside the water so they could rest during the walk. 1770007 7016581 9441999 1146307 855808 2863355 6486609 7993521"
        },
        {
          "id": "para-3296977108699644af7e6b502e1d5448",
          "text": "The register lists site-63789530-06. 5166175: Several neighbours hoped to share the equipment, although the old timetable made that hard. 5343239: The manager cancelled the appointment and put the newspapers back on their original shelf. 2480242: The group met without a formal chair, since nobody had offered to lead the discussion. 4772646: At first, the application arrived in a sealed envelope that someone left by the main door. 1702758 7439771 6147259 4665554 2450182 2704473 7941529 5210328"
        },
        {
          "id": "para-e529351e3787e824bafaf9b22b615d55",
          "text": "The register lists site-63789530-07. 3904088: The manager cancelled the appointment and put the newspapers back on their original shelf. 4223724: One director worried that changing the entrance would make the building harder to find. 7100868: A month earlier, these changes would have seemed impossible to everyone in the room. 9368584: People agreed to keep detailed records and come back before the end of the month. 1985667 9665085 5320063 5873785 322240 6683265 9831783 3701826 8817890 1587650"
        },
        {
          "id": "para-63ea56e72badffa2711df46104195fe0",
          "text": "The register lists site-63789530-08. 9421090: Before the holidays, the committee asked residents to write one observation on a postcard. 1454633: Before the holidays, the committee asked residents to write one observation on a postcard. 8266828: Several neighbours hoped to share the equipment, although the old timetable made that hard. 8286202: People agreed to keep detailed records and come back before the end of the month. 8564677 2904383 4577650 8284395 8333923 4866276 2166972 4174892 3875838 3849507"
        }
      ]
    }
  ],
  "allocation_slots": {
    "q-a-1": {
      "question_id": "unit-b8e476aa51d81d1d825720fcef9bf36a",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-2": {
      "question_id": "unit-3ac12ed1c7fdf42e5e6f5e21457a0b98",
      "reading_operation": "Locate or paraphrase information expressly stated in the passage."
    },
    "q-a-3": {
      "question_id": "unit-bf78621b1563538bb69e2d18c7d2a3bf",
      "reading_operation": "Use surrounding language to determine the intended sense of a word or phrase."
    },
    "q-a-4": {
      "question_id": "unit-b97ab8d08ac49ea80cc833a3598e6676",
      "reading_operation": "Resolve a referring expression or interpret a cohesive link."
    },
    "q-a-5": {
      "question_id": "unit-854c4f81e8ee0cb378d79ce535d4ef76",
      "reading_operation": "Identify the main message or summarize the text as a whole."
    },
    "q-a-6": {
      "question_id": "unit-eeeeb298c56d270273b7a99478a4899c",
      "reading_operation": "Derive a warranted implication from textual clues."
    },
    "q-a-7": {
      "question_id": "unit-cd0b1323dd483ad4f17bba2b8d32ed1b",
      "reading_operation": "Explain the relationship between a claim, reason, and evidence using the text."
    },
    "q-a-8": {
      "question_id": "unit-ea425a734924f29dd27919351a710c48",
      "reading_operation": "Identify the function, order, or relationship of parts of the discourse."
    },
    "q-a-9": {
      "question_id": "unit-2168271c974975e226f31dac11dfd2ae",
      "reading_operation": "Identify the author's position or communicative intent from textual evidence."
    },
    "q-a-10": {
      "question_id": "unit-b7b354fddb47ac3dbffa0b8e92e3372d",
      "reading_operation": "Integrate information from separated parts of the same passage into a single supported interpretation."
    }
  }
}
```

## Independent answers

### 2026-12-28 19:55:54 +0330 · review · independent-answers

[Event 29](events/000029-20261228-195554+0330-review-independent-answers.json)

```
[
  {
    "unit_id": "unit-b8e476aa51d81d1d825720fcef9bf36a",
    "answer": "site-63789530-00",
    "evidence": {
      "anchors": [
        {
          "id": "span-0c7c6c8691e4ffa17fe7525e39d0c75f",
          "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
          "paragraph_id": "para-7dcfe04018736238d4575c20f65a3e08",
          "start": 19,
          "end": 35,
          "text": "site-63789530-00"
        }
      ],
      "searched_paragraph_ids": [],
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
      "site-63789530-00"
    ],
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-3ac12ed1c7fdf42e5e6f5e21457a0b98",
    "answer": "site-63789530-01",
    "evidence": {
      "anchors": [
        {
          "id": "span-26b2f7d232de143de898cf2d40890acb",
          "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
          "paragraph_id": "para-7dcfe04018736238d4575c20f65a3e08",
          "start": 37,
          "end": 53,
          "text": "site-63789530-01"
        }
      ],
      "searched_paragraph_ids": [],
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
      "site-63789530-01"
    ],
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-bf78621b1563538bb69e2d18c7d2a3bf",
    "answer": "option-8680611c1b8242a8f6159ec954145d5d",
    "evidence": {
      "anchors": [
        {
          "id": "span-9f6e6d99449bfb332bdea407dc2b5118",
          "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
          "paragraph_id": "para-5eb2191e6389dbe10ea0cece66169a12",
          "start": 19,
          "end": 35,
          "text": "site-63789530-02"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-8680611c1b8242a8f6159ec954145d5d",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-ab0470dd841f4e3434ebfe23cd9f537e",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-dc3850771ba0a7ea4a914bba7f242299",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-77faeb91d87788de775ae06b10ec5060",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-8680611c1b8242a8f6159ec954145d5d",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-b97ab8d08ac49ea80cc833a3598e6676",
    "answer": "option-12f73ccca24dc64942bbfb95c0e2c533",
    "evidence": {
      "anchors": [
        {
          "id": "expression-d96347129ba948df3f18ff8f61896f5a",
          "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
          "paragraph_id": "para-edd9b17d5c768ccbc10ea698dbcf567d",
          "start": 37,
          "end": 39,
          "text": "It"
        },
        {
          "id": "option-12f73ccca24dc64942bbfb95c0e2c533",
          "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
          "paragraph_id": "para-edd9b17d5c768ccbc10ea698dbcf567d",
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
        "option": "option-12f73ccca24dc64942bbfb95c0e2c533",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-1ffbbd70dabf760fb6bd2f328f1ce733",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-d4261ce5326a907774cc1d2f35522e3e",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-b10f10b790009cd5f94a934deae669dc",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-12f73ccca24dc64942bbfb95c0e2c533",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-854c4f81e8ee0cb378d79ce535d4ef76",
    "answer": null,
    "evidence": null,
    "explanation": "Options a and b are both defensible.",
    "confidence": null,
    "unsolved_reason": "ambiguous",
    "ambiguous": true,
    "unanswerable": false,
    "external_knowledge": false,
    "option_evaluations": [
      {
        "option": "option-6e6541eb59d6e5c74e5dc1cb82ea18a4",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-f40f437934f69df7d6ce2c522238e611",
        "support": "supported",
        "defensible": true,
        "partially_correct": true,
        "ambiguous": true,
        "explanation": "Option b expresses a competing reading of the same criterion."
      },
      {
        "option": "option-92d9be16fd2f5135df3cfdee06460a59",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-47309f838fe9f42172e8e0f089783169",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-6e6541eb59d6e5c74e5dc1cb82ea18a4",
    "key_agreement": false,
    "evidence_validation": "unavailable"
  },
  {
    "unit_id": "unit-eeeeb298c56d270273b7a99478a4899c",
    "answer": "option-39258b8788aadb3bf17111a0ddf0d7db",
    "evidence": {
      "anchors": [
        {
          "id": "span-d976f8b9fb0a244b9df3299a17f29bdc",
          "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
          "paragraph_id": "para-29932fe847286dcbcc34a0043cac61af",
          "start": 19,
          "end": 35,
          "text": "site-63789530-05"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-647980ea806f6149cbb19727c9a9ab07",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-39258b8788aadb3bf17111a0ddf0d7db",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-9e42d4b88d74fb41328220a606db39c3",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-61f1c11cc3f4715327a5dd4d42d49e25",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-39258b8788aadb3bf17111a0ddf0d7db",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-cd0b1323dd483ad4f17bba2b8d32ed1b",
    "answer": "option-9e42d4b88d74fb41328220a606db39c3",
    "evidence": {
      "anchors": [
        {
          "id": "span-d3829a47b30004bc96424b687214864c",
          "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
          "paragraph_id": "para-3296977108699644af7e6b502e1d5448",
          "start": 19,
          "end": 35,
          "text": "site-63789530-06"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-647980ea806f6149cbb19727c9a9ab07",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-39258b8788aadb3bf17111a0ddf0d7db",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-9e42d4b88d74fb41328220a606db39c3",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-61f1c11cc3f4715327a5dd4d42d49e25",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-9e42d4b88d74fb41328220a606db39c3",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-ea425a734924f29dd27919351a710c48",
    "answer": "option-61f1c11cc3f4715327a5dd4d42d49e25",
    "evidence": {
      "anchors": [
        {
          "id": "span-8d2cbd79eb62f371837c95ad0f1948b4",
          "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
          "paragraph_id": "para-e529351e3787e824bafaf9b22b615d55",
          "start": 19,
          "end": 35,
          "text": "site-63789530-07"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-647980ea806f6149cbb19727c9a9ab07",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-39258b8788aadb3bf17111a0ddf0d7db",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-9e42d4b88d74fb41328220a606db39c3",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-61f1c11cc3f4715327a5dd4d42d49e25",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-61f1c11cc3f4715327a5dd4d42d49e25",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-2168271c974975e226f31dac11dfd2ae",
    "answer": "option-2cbf554ebe771e1f6ba06c184a2314ab",
    "evidence": {
      "anchors": [
        {
          "id": "span-6e67a5477645adc5a602252a8b7a8ba9",
          "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
          "paragraph_id": "para-63ea56e72badffa2711df46104195fe0",
          "start": 19,
          "end": 35,
          "text": "site-63789530-08"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-2cbf554ebe771e1f6ba06c184a2314ab",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-93947cc197cbbdc2deecc604a8db8937",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-03e9cab4f09c67c875fc8bd9293f0b0a",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-b855c336390388694db1903f27a34a6e",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-2cbf554ebe771e1f6ba06c184a2314ab",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-b7b354fddb47ac3dbffa0b8e92e3372d",
    "answer": "option-80275881ebe25f32101fe89c4ee95209",
    "evidence": {
      "anchors": [
        {
          "id": "span-d9d49e163435eaa539df58ea5e61b3fb",
          "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
          "paragraph_id": "para-7dcfe04018736238d4575c20f65a3e08",
          "start": 55,
          "end": 71,
          "text": "site-63789530-09"
        },
        {
          "id": "span-19bee56fc82dba2913d3b49734344c13",
          "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
          "paragraph_id": "para-5eb2191e6389dbe10ea0cece66169a12",
          "start": 0,
          "end": 35,
          "text": "The register lists site-63789530-02"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-80275881ebe25f32101fe89c4ee95209",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-0d4c4c5b493bede457ea58811ee5099d",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-2aecdb5476801db6d3c8455758e24771",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-a8a7a8e82f1515006d55a0c0f72ca097",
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
          "paragraph": "para-7dcfe04018736238d4575c20f65a3e08",
          "contribution": "Synthetic contribution from a."
        },
        {
          "paragraph": "para-5eb2191e6389dbe10ea0cece66169a12",
          "contribution": "Synthetic contribution from c."
        }
      ],
      "explanation": "Synthetic fixture combines the specified contributions."
    },
    "author_answer": "option-80275881ebe25f32101fe89c4ee95209",
    "key_agreement": true,
    "evidence_validation": "passed"
  }
]
```

### 2026-12-28 19:55:54 +0330 · review · independent-answers

[Event 48](events/000048-20261228-195554+0330-review-independent-answers.json)

```
[
  {
    "unit_id": "unit-b8e476aa51d81d1d825720fcef9bf36a",
    "answer": "site-63789530-00",
    "evidence": {
      "anchors": [
        {
          "id": "span-3358c08079f91d1eac1e8aedfc75a8de",
          "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
          "paragraph_id": "para-7dcfe04018736238d4575c20f65a3e08",
          "start": 19,
          "end": 35,
          "text": "site-63789530-00"
        }
      ],
      "searched_paragraph_ids": [],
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
      "site-63789530-00"
    ],
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-3ac12ed1c7fdf42e5e6f5e21457a0b98",
    "answer": "site-63789530-01",
    "evidence": {
      "anchors": [
        {
          "id": "span-2b3daa54115543ac7cb43d64fddcfdc4",
          "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
          "paragraph_id": "para-7dcfe04018736238d4575c20f65a3e08",
          "start": 37,
          "end": 53,
          "text": "site-63789530-01"
        }
      ],
      "searched_paragraph_ids": [],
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
      "site-63789530-01"
    ],
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-bf78621b1563538bb69e2d18c7d2a3bf",
    "answer": "option-8680611c1b8242a8f6159ec954145d5d",
    "evidence": {
      "anchors": [
        {
          "id": "span-a7d490bdc3517de0984d8de84b3ebebc",
          "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
          "paragraph_id": "para-5eb2191e6389dbe10ea0cece66169a12",
          "start": 19,
          "end": 35,
          "text": "site-63789530-02"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-8680611c1b8242a8f6159ec954145d5d",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-ab0470dd841f4e3434ebfe23cd9f537e",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-dc3850771ba0a7ea4a914bba7f242299",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-77faeb91d87788de775ae06b10ec5060",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-8680611c1b8242a8f6159ec954145d5d",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-b97ab8d08ac49ea80cc833a3598e6676",
    "answer": "option-12f73ccca24dc64942bbfb95c0e2c533",
    "evidence": {
      "anchors": [
        {
          "id": "expression-d96347129ba948df3f18ff8f61896f5a",
          "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
          "paragraph_id": "para-edd9b17d5c768ccbc10ea698dbcf567d",
          "start": 37,
          "end": 39,
          "text": "It"
        },
        {
          "id": "option-12f73ccca24dc64942bbfb95c0e2c533",
          "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
          "paragraph_id": "para-edd9b17d5c768ccbc10ea698dbcf567d",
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
        "option": "option-12f73ccca24dc64942bbfb95c0e2c533",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-1ffbbd70dabf760fb6bd2f328f1ce733",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-d4261ce5326a907774cc1d2f35522e3e",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-b10f10b790009cd5f94a934deae669dc",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-12f73ccca24dc64942bbfb95c0e2c533",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-854c4f81e8ee0cb378d79ce535d4ef76",
    "answer": "option-6e6541eb59d6e5c74e5dc1cb82ea18a4",
    "evidence": {
      "anchors": [
        {
          "id": "span-3984ffb57a38edb05ce60f3c80c2d36b",
          "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
          "paragraph_id": "para-69bf570b9aeb27f2ec041a150141db09",
          "start": 19,
          "end": 35,
          "text": "site-63789530-04"
        },
        {
          "id": "span-ea93f757ea306a700a94dab076a0e633",
          "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
          "paragraph_id": "para-3296977108699644af7e6b502e1d5448",
          "start": 0,
          "end": 35,
          "text": "The register lists site-63789530-06"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-6e6541eb59d6e5c74e5dc1cb82ea18a4",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-f40f437934f69df7d6ce2c522238e611",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-92d9be16fd2f5135df3cfdee06460a59",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-47309f838fe9f42172e8e0f089783169",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-6e6541eb59d6e5c74e5dc1cb82ea18a4",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-eeeeb298c56d270273b7a99478a4899c",
    "answer": "option-39258b8788aadb3bf17111a0ddf0d7db",
    "evidence": {
      "anchors": [
        {
          "id": "span-688f6091ef5be8e0b7a313c8210304f7",
          "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
          "paragraph_id": "para-29932fe847286dcbcc34a0043cac61af",
          "start": 19,
          "end": 35,
          "text": "site-63789530-05"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-647980ea806f6149cbb19727c9a9ab07",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-39258b8788aadb3bf17111a0ddf0d7db",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-9e42d4b88d74fb41328220a606db39c3",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-61f1c11cc3f4715327a5dd4d42d49e25",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-39258b8788aadb3bf17111a0ddf0d7db",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-cd0b1323dd483ad4f17bba2b8d32ed1b",
    "answer": "option-9e42d4b88d74fb41328220a606db39c3",
    "evidence": {
      "anchors": [
        {
          "id": "span-4ac0cbf07cbe864620126b09e4f4185e",
          "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
          "paragraph_id": "para-3296977108699644af7e6b502e1d5448",
          "start": 19,
          "end": 35,
          "text": "site-63789530-06"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-647980ea806f6149cbb19727c9a9ab07",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-39258b8788aadb3bf17111a0ddf0d7db",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-9e42d4b88d74fb41328220a606db39c3",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-61f1c11cc3f4715327a5dd4d42d49e25",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-9e42d4b88d74fb41328220a606db39c3",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-ea425a734924f29dd27919351a710c48",
    "answer": "option-61f1c11cc3f4715327a5dd4d42d49e25",
    "evidence": {
      "anchors": [
        {
          "id": "span-bbc788f8c1655fafab317ad47c96d12a",
          "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
          "paragraph_id": "para-e529351e3787e824bafaf9b22b615d55",
          "start": 19,
          "end": 35,
          "text": "site-63789530-07"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-647980ea806f6149cbb19727c9a9ab07",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-39258b8788aadb3bf17111a0ddf0d7db",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-9e42d4b88d74fb41328220a606db39c3",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-61f1c11cc3f4715327a5dd4d42d49e25",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-61f1c11cc3f4715327a5dd4d42d49e25",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-2168271c974975e226f31dac11dfd2ae",
    "answer": "option-2cbf554ebe771e1f6ba06c184a2314ab",
    "evidence": {
      "anchors": [
        {
          "id": "span-a20ffb87f1849b95a3f9ccf5fcd556f6",
          "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
          "paragraph_id": "para-63ea56e72badffa2711df46104195fe0",
          "start": 19,
          "end": 35,
          "text": "site-63789530-08"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-2cbf554ebe771e1f6ba06c184a2314ab",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-93947cc197cbbdc2deecc604a8db8937",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-03e9cab4f09c67c875fc8bd9293f0b0a",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-b855c336390388694db1903f27a34a6e",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option d."
      }
    ],
    "synthesis": null,
    "author_answer": "option-2cbf554ebe771e1f6ba06c184a2314ab",
    "key_agreement": true,
    "evidence_validation": "passed"
  },
  {
    "unit_id": "unit-b7b354fddb47ac3dbffa0b8e92e3372d",
    "answer": "option-80275881ebe25f32101fe89c4ee95209",
    "evidence": {
      "anchors": [
        {
          "id": "span-9dff20b2d6ee257cd8a2dc0ac231e048",
          "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
          "paragraph_id": "para-7dcfe04018736238d4575c20f65a3e08",
          "start": 55,
          "end": 71,
          "text": "site-63789530-09"
        },
        {
          "id": "span-d53f843cc4fe3f9fdfc8e6454a10cd97",
          "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
          "paragraph_id": "para-5eb2191e6389dbe10ea0cece66169a12",
          "start": 0,
          "end": 35,
          "text": "The register lists site-63789530-02"
        }
      ],
      "searched_paragraph_ids": [],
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
        "option": "option-80275881ebe25f32101fe89c4ee95209",
        "support": "supported",
        "defensible": true,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option a."
      },
      {
        "option": "option-0d4c4c5b493bede457ea58811ee5099d",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option b."
      },
      {
        "option": "option-2aecdb5476801db6d3c8455758e24771",
        "support": "contradicted",
        "defensible": false,
        "partially_correct": false,
        "ambiguous": false,
        "explanation": "Synthetic fixture verdict for option c."
      },
      {
        "option": "option-a8a7a8e82f1515006d55a0c0f72ca097",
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
          "paragraph": "para-7dcfe04018736238d4575c20f65a3e08",
          "contribution": "Synthetic contribution from a."
        },
        {
          "paragraph": "para-5eb2191e6389dbe10ea0cece66169a12",
          "contribution": "Synthetic contribution from c."
        }
      ],
      "explanation": "Synthetic fixture combines the specified contributions."
    },
    "author_answer": "option-80275881ebe25f32101fe89c4ee95209",
    "key_agreement": true,
    "evidence_validation": "passed"
  }
]
```

## Reviews

### 2026-12-28 19:55:53 +0330 · review · operation-started

[Event 24](events/000024-20261228-195553+0330-review-operation-started.json)

```
{
  "module_id": "899ce0f9-9667-4f41-82a9-7f523b9e8d80",
  "operation": "review",
  "request": {
    "public": {
      "passages": [
        {
          "id": "passage-48a37d7a7326a58a75d090a5b7754a51",
          "slot": "passage-a",
          "band": "B2",
          "genre": "opinion_article",
          "topic": "public services",
          "purpose": "information_and_argument",
          "title": "site-63789530",
          "paragraphs": [
            {
              "id": "para-7dcfe04018736238d4575c20f65a3e08",
              "ref": "a",
              "text": "The register lists site-63789530-00, site-63789530-01, site-63789530-09. 9481180: The new assistant was patient with callers and always let them explain what had happened. 5890969: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9485066: Once the shelves were empty, people brought the books down to the tram stop together. 2203886: Once the shelves were empty, people brought the books down to the tram stop together. 7307560 4912349 6112463 8713716 216926 2822669"
            },
            {
              "id": "para-edd9b17d5c768ccbc10ea698dbcf567d",
              "ref": "b",
              "text": "The register lists site-63789530-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 7586165: When the rain stopped, the younger volunteers carried every box back inside. 1329109: A month earlier, these changes would have seemed impossible to everyone in the room. 4195447: Several neighbours hoped to share the equipment, although the old timetable made that hard. 351612 5718323 4565814 2039488 2409622 9659307 3162334 1937006 9739127 2715636 7001914 8090849 8947040"
            },
            {
              "id": "para-5eb2191e6389dbe10ea0cece66169a12",
              "ref": "c",
              "text": "The register lists site-63789530-02. 8728034: The manager cancelled the appointment and put the newspapers back on their original shelf. 8218118: Once the shelves were empty, people brought the books down to the tram stop together. 7075324: A month earlier, these changes would have seemed impossible to everyone in the room. 4925772: Older visitors wanted a bench beside the water so they could rest during the walk. 9730270 2188166 9270976 5223515 2641041 1706134 4944751 991492 9519663"
            },
            {
              "id": "para-6868684572d3f1035c3401f40e5e0a4d",
              "ref": "d",
              "text": "The register lists site-63789530-03. 8759344: Older visitors wanted a bench beside the water so they could rest during the walk. 3768392: One director worried that changing the entrance would make the building harder to find. 8895877: The group met without a formal chair, since nobody had offered to lead the discussion. 2240361: The new assistant was patient with callers and always let them explain what had happened. 3064252 8339364 8548979 5759721 942817 6791071 9694543 1539823"
            },
            {
              "id": "para-69bf570b9aeb27f2ec041a150141db09",
              "ref": "e",
              "text": "The register lists site-63789530-04. 3376212: Before the holidays, the committee asked residents to write one observation on a postcard. 7688375: People agreed to keep detailed records and come back before the end of the month. 1205539: One director worried that changing the entrance would make the building harder to find. 4210738: Several neighbours hoped to share the equipment, although the old timetable made that hard. 4710908 7344909 1610085 3512228 3269216 9063197 4838483 2805703 6320616 8482463"
            },
            {
              "id": "para-29932fe847286dcbcc34a0043cac61af",
              "ref": "f",
              "text": "The register lists site-63789530-05. 138660: People agreed to keep detailed records and come back before the end of the month. 5359196: The group met without a formal chair, since nobody had offered to lead the discussion. 1176905: Several neighbours hoped to share the equipment, although the old timetable made that hard. 8423073: Older visitors wanted a bench beside the water so they could rest during the walk. 1770007 7016581 9441999 1146307 855808 2863355 6486609 7993521"
            },
            {
              "id": "para-3296977108699644af7e6b502e1d5448",
              "ref": "g",
              "text": "The register lists site-63789530-06. 5166175: Several neighbours hoped to share the equipment, although the old timetable made that hard. 5343239: The manager cancelled the appointment and put the newspapers back on their original shelf. 2480242: The group met without a formal chair, since nobody had offered to lead the discussion. 4772646: At first, the application arrived in a sealed envelope that someone left by the main door. 1702758 7439771 6147259 4665554 2450182 2704473 7941529 5210328"
            },
            {
              "id": "para-e529351e3787e824bafaf9b22b615d55",
              "ref": "h",
              "text": "The register lists site-63789530-07. 3904088: The manager cancelled the appointment and put the newspapers back on their original shelf. 4223724: One director worried that changing the entrance would make the building harder to find. 7100868: A month earlier, these changes would have seemed impossible to everyone in the room. 9368584: People agreed to keep detailed records and come back before the end of the month. 1985667 9665085 5320063 5873785 322240 6683265 9831783 3701826 8817890 1587650"
            },
            {
              "id": "para-63ea56e72badffa2711df46104195fe0",
              "ref": "i",
              "text": "The register lists site-63789530-08. 9421090: Before the holidays, the committee asked residents to write one observation on a postcard. 1454633: Before the holidays, the committee asked residents to write one observation on a postcard. 8266828: Several neighbours hoped to share the equipment, although the old timetable made that hard. 8286202: People agreed to keep detailed records and come back before the end of the month. 8564677 2904383 4577650 8284395 8333923 4866276 2166972 4174892 3875838 3849507"
            }
          ],
          "groups": [
            {
              "ref": "g-e",
              "reuse": false,
              "options": [
                {
                  "ref": "b",
                  "text": "Option b"
                },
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
                }
              ],
              "instructions": "Complete the task.",
              "headers": "[redacted]"
            }
          ],
          "sentences": [
            {
              "ref": "a",
              "text": "[a1] The register lists site-63789530-00, site-63789530-01, site-63789530-09. [a2] 9481180: The new assistant was patient with callers and always let them explain what had happened. [a3] 5890969: Several neighbours hoped to share the equipment, although the old timetable made that hard. [a4] 9485066: Once the shelves were empty, people brought the books down to the tram stop together. [a5] 2203886: Once the shelves were empty, people brought the books down to the tram stop together. [a6] 7307560 4912349 6112463 8713716 216926 2822669"
            },
            {
              "ref": "b",
              "text": "[b1] The register lists site-63789530-03. [b2] It is open. [b3] The cabinet and the ledger are locked, and the noticeboard is covered. [b4] 7586165: When the rain stopped, the younger volunteers carried every box back inside. [b5] 1329109: A month earlier, these changes would have seemed impossible to everyone in the room. [b6] 4195447: Several neighbours hoped to share the equipment, although the old timetable made that hard. [b7] 351612 5718323 4565814 2039488 2409622 9659307 3162334 1937006 9739127 2715636 7001914 8090849 8947040"
            },
            {
              "ref": "c",
              "text": "[c1] The register lists site-63789530-02. [c2] 8728034: The manager cancelled the appointment and put the newspapers back on their original shelf. [c3] 8218118: Once the shelves were empty, people brought the books down to the tram stop together. [c4] 7075324: A month earlier, these changes would have seemed impossible to everyone in the room. [c5] 4925772: Older visitors wanted a bench beside the water so they could rest during the walk. [c6] 9730270 2188166 9270976 5223515 2641041 1706134 4944751 991492 9519663"
            },
            {
              "ref": "d",
              "text": "[d1] The register lists site-63789530-03. [d2] 8759344: Older visitors wanted a bench beside the water so they could rest during the walk. [d3] 3768392: One director worried that changing the entrance would make the building harder to find. [d4] 8895877: The group met without a formal chair, since nobody had offered to lead the discussion. [d5] 2240361: The new assistant was patient with callers and always let them explain what had happened. [d6] 3064252 8339364 8548979 5759721 942817 6791071 9694543 1539823"
            },
            {
              "ref": "e",
              "text": "[e1] The register lists site-63789530-04. [e2] 3376212: Before the holidays, the committee asked residents to write one observation on a postcard. [e3] 7688375: People agreed to keep detailed records and come back before the end of the month. [e4] 1205539: One director worried that changing the entrance would make the building harder to find. [e5] 4210738: Several neighbours hoped to share the equipment, although the old timetable made that hard. [e6] 4710908 7344909 1610085 3512228 3269216 9063197 4838483 2805703 6320616 8482463"
            },
            {
              "ref": "f",
              "text": "[f1] The register lists site-63789530-05. [f2] 138660: People agreed to keep detailed records and come back before the end of the month. [f3] 5359196: The group met without a formal chair, since nobody had offered to lead the discussion. [f4] 1176905: Several neighbours hoped to share the equipment, although the old timetable made that hard. [f5] 8423073: Older visitors wanted a bench beside the water so they could rest during the walk. [f6] 1770007 7016581 9441999 1146307 855808 2863355 6486609 7993521"
            },
            {
              "ref": "g",
              "text": "[g1] The register lists site-63789530-06. [g2] 5166175: Several neighbours hoped to share the equipment, although the old timetable made that hard. [g3] 5343239: The manager cancelled the appointment and put the newspapers back on their original shelf. [g4] 2480242: The group met without a formal chair, since nobody had offered to lead the discussion. [g5] 4772646: At first, the application arrived in a sealed envelope that someone left by the main door. [g6] 1702758 7439771 6147259 4665554 2450182 2704473 7941529 5210328"
            },
            {
              "ref": "h",
              "text": "[h1] The register lists site-63789530-07. [h2] 3904088: The manager cancelled the appointment and put the newspapers back on their original shelf. [h3] 4223724: One director worried that changing the entrance would make the building harder to find. [h4] 7100868: A month earlier, these changes would have seemed impossible to everyone in the room. [h5] 9368584: People agreed to keep detailed records and come back before the end of the month. [h6] 1985667 9665085 5320063 5873785 322240 6683265 9831783 3701826 8817890 1587650"
            },
            {
              "ref": "i",
              "text": "[i1] The register lists site-63789530-08. [i2] 9421090: Before the holidays, the committee asked residents to write one observation on a postcard. [i3] 1454633: Before the holidays, the committee asked residents to write one observation on a postcard. [i4] 8266828: Several neighbours hoped to share the equipment, although the old timetable made that hard. [i5] 8286202: People agreed to keep detailed records and come back before the end of the month. [i6] 8564677 2904383 4577650 8284395 8333923 4866276 2166972 4174892 3875838 3849507"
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
          "passage_version": "e3aa4844ddb098a3eebc649df905053e73e2e959b46c0cb0eb52c051247f0cfd"
        }
      ],
      "questions": [
        {
          "id": "unit-b8e476aa51d81d1d825720fcef9bf36a",
          "slot": "q-a-1",
          "family": "SHORT_ANSWER",
          "prompt": "What site-63789530 detail appears at number 1?",
          "competency": "R02",
          "passage": "passage-a",
          "difficulty": "A1",
          "max_words": 4,
          "contextual_scope": "opening"
        },
        {
          "id": "unit-3ac12ed1c7fdf42e5e6f5e21457a0b98",
          "slot": "q-a-2",
          "family": "SHORT_ANSWER",
          "prompt": "What site-63789530 detail appears at number 2?",
          "competency": "R02",
          "passage": "passage-a",
          "difficulty": "A1",
          "max_words": 4,
          "contextual_scope": "opening"
        },
        {
          "id": "unit-bf78621b1563538bb69e2d18c7d2a3bf",
          "slot": "q-a-3",
          "family": "VOCABULARY_IN_CONTEXT",
          "prompt": "What site-63789530 detail appears at number 3?",
          "competency": "R03",
          "passage": "passage-a",
          "difficulty": "A2",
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
              "ref": "b",
              "text": "Option b"
            },
            {
              "ref": "c",
              "text": "Option c"
            }
          ],
          "contextual_scope": "contextual"
        },
        {
          "id": "unit-b97ab8d08ac49ea80cc833a3598e6676",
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
          "id": "unit-854c4f81e8ee0cb378d79ce535d4ef76",
          "slot": "q-a-5",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-63789530 detail appears at number 5?",
          "competency": "R01",
          "passage": "passage-a",
          "difficulty": "B1",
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
          "contextual_scope": "whole_passage"
        },
        {
          "id": "unit-eeeeb298c56d270273b7a99478a4899c",
          "slot": "q-a-6",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-63789530 detail appears at number 6?",
          "competency": "R04",
          "passage": "passage-a",
          "difficulty": "B1",
          "group": "g-e",
          "contextual_scope": "contextual"
        },
        {
          "id": "unit-cd0b1323dd483ad4f17bba2b8d32ed1b",
          "slot": "q-a-7",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-63789530 detail appears at number 7?",
          "competency": "R08",
          "passage": "passage-a",
          "difficulty": "B2",
          "group": "g-e",
          "contextual_scope": "contextual"
        },
        {
          "id": "unit-ea425a734924f29dd27919351a710c48",
          "slot": "q-a-8",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-63789530 detail appears at number 8?",
          "competency": "R05",
          "passage": "passage-a",
          "difficulty": "C2",
          "group": "g-e",
          "contextual_scope": "contextual"
        },
        {
          "id": "unit-2168271c974975e226f31dac11dfd2ae",
          "slot": "q-a-9",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-63789530 detail appears at number 9?",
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
          "id": "unit-b7b354fddb47ac3dbffa0b8e92e3372d",
          "slot": "q-a-10",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-63789530 detail appears at number 10?",
          "competency": "R09",
          "passage": "passage-a",
          "difficulty": "C2",
          "options": [
            {
              "ref": "b",
              "text": "Option b"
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

### 2026-12-28 19:55:53 +0330 · review · decoded-response

[Event 25](events/000025-20261228-195553+0330-review-decoded-response.json)

```
{
  "units": [
    {
      "family": "SHORT_ANSWER",
      "question": "q-a-1",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "site-63789530-00",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-63789530-00"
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
      "answer": "site-63789530-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-63789530-01"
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
            "text": "site-63789530-02"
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
      "question": "q-a-5",
      "family": "UNSOLVED",
      "reason": "ambiguous",
      "explanation": "Options a and b are both defensible.",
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
          "support": "supported",
          "defensible": true,
          "partially_correct": true,
          "ambiguous": true,
          "explanation": "Option b expresses a competing reading of the same criterion."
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
            "text": "site-63789530-05"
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
            "text": "site-63789530-06"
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
            "text": "site-63789530-07"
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
            "text": "site-63789530-08"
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
            "text": "site-63789530-09"
          },
          {
            "paragraph": "c",
            "text": "The register lists site-63789530-02"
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
    "distractors_plausible": false,
    "free_of_cross_item_leakage": true,
    "fair_and_accessible": true,
    "topic_and_genre_fit": true,
    "writing_burden_appropriate": true,
    "passages_independent": true
  },
  "findings": [
    {
      "dimension": "ambiguity",
      "severity": "blocking",
      "affected": [
        "q-a-5"
      ],
      "reason": "Option b is a second answer to the existing stem."
    },
    {
      "dimension": "distractors",
      "affected": [
        "q-a-5"
      ],
      "severity": "major",
      "reason": "One option is defensible."
    }
  ]
}
```

### 2026-12-28 19:55:54 +0330 · review · normalized-response

[Event 26](events/000026-20261228-195554+0330-review-normalized-response.json)

```
{
  "units": [
    {
      "family": "SHORT_ANSWER",
      "question": "q-a-1",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "site-63789530-00",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-63789530-00"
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
      "answer": "site-63789530-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-63789530-01"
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
            "text": "site-63789530-02"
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
      "question": "q-a-5",
      "family": "UNSOLVED",
      "reason": "ambiguous",
      "explanation": "Options a and b are both defensible.",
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
          "support": "supported",
          "defensible": true,
          "partially_correct": true,
          "ambiguous": true,
          "explanation": "Option b expresses a competing reading of the same criterion."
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
            "text": "site-63789530-05"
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
            "text": "site-63789530-06"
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
            "text": "site-63789530-07"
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
            "text": "site-63789530-08"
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
            "text": "site-63789530-09"
          },
          {
            "paragraph": "c",
            "text": "The register lists site-63789530-02"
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
    "distractors_plausible": false,
    "free_of_cross_item_leakage": true,
    "fair_and_accessible": true,
    "topic_and_genre_fit": true,
    "writing_burden_appropriate": true,
    "passages_independent": true
  },
  "findings": [
    {
      "dimension": "ambiguity",
      "severity": "blocking",
      "affected": [
        "q-a-5"
      ],
      "reason": "Option b is a second answer to the existing stem."
    },
    {
      "dimension": "distractors",
      "affected": [
        "q-a-5"
      ],
      "severity": "major",
      "reason": "One option is defensible."
    }
  ]
}
```

### 2026-12-28 19:55:54 +0330 · review · validated-response

[Event 27](events/000027-20261228-195554+0330-review-validated-response.json)

```
{
  "quality": {
    "cefr_plausible": true,
    "competency_fit": true,
    "distractors_plausible": false,
    "free_of_cross_item_leakage": true,
    "fair_and_accessible": true,
    "topic_and_genre_fit": true,
    "writing_burden_appropriate": true,
    "passages_independent": true
  },
  "findings": [
    {
      "dimension": "ambiguity",
      "severity": "blocking",
      "affected": [
        "q-a-5"
      ],
      "reason": "Option b is a second answer to the existing stem.",
      "evidence": [],
      "scope": null,
      "intended_difficulty": null,
      "estimated_difficulty": null,
      "reading_operation": null,
      "relationship": null
    },
    {
      "dimension": "distractors",
      "severity": "major",
      "affected": [
        "q-a-5"
      ],
      "reason": "One option is defensible.",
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
      "answer": "site-63789530-00",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-63789530-00"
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
      "answer": "site-63789530-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-63789530-01"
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
            "text": "site-63789530-02"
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
      "explanation": "Options a and b are both defensible.",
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
          "support": "supported",
          "defensible": true,
          "partially_correct": true,
          "ambiguous": true,
          "explanation": "Option b expresses a competing reading of the same criterion."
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
      "family": "UNSOLVED",
      "question": "q-a-5",
      "reason": "ambiguous"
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
            "text": "site-63789530-05"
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
            "text": "site-63789530-06"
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
            "text": "site-63789530-07"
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
            "text": "site-63789530-08"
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
            "text": "site-63789530-09"
          },
          {
            "paragraph": "c",
            "text": "The register lists site-63789530-02"
          }
        ],
        "sentence_ids": []
      }
    }
  ]
}
```

### 2026-12-28 19:55:54 +0330 · review · canonical-review

[Event 30](events/000030-20261228-195554+0330-review-canonical-review.json)

```
{
  "contract_id": "reading-module-review",
  "contract_version": "2.6.0",
  "units": [
    {
      "unit_id": "unit-b8e476aa51d81d1d825720fcef9bf36a",
      "answer": "site-63789530-00",
      "evidence": {
        "anchors": [
          {
            "id": "span-0c7c6c8691e4ffa17fe7525e39d0c75f",
            "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
            "paragraph_id": "para-7dcfe04018736238d4575c20f65a3e08",
            "start": 19,
            "end": 35,
            "text": "site-63789530-00"
          }
        ],
        "searched_paragraph_ids": [],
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
      "unit_id": "unit-3ac12ed1c7fdf42e5e6f5e21457a0b98",
      "answer": "site-63789530-01",
      "evidence": {
        "anchors": [
          {
            "id": "span-26b2f7d232de143de898cf2d40890acb",
            "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
            "paragraph_id": "para-7dcfe04018736238d4575c20f65a3e08",
            "start": 37,
            "end": 53,
            "text": "site-63789530-01"
          }
        ],
        "searched_paragraph_ids": [],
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
      "unit_id": "unit-bf78621b1563538bb69e2d18c7d2a3bf",
      "answer": "option-8680611c1b8242a8f6159ec954145d5d",
      "evidence": {
        "anchors": [
          {
            "id": "span-9f6e6d99449bfb332bdea407dc2b5118",
            "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
            "paragraph_id": "para-5eb2191e6389dbe10ea0cece66169a12",
            "start": 19,
            "end": 35,
            "text": "site-63789530-02"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-8680611c1b8242a8f6159ec954145d5d",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-ab0470dd841f4e3434ebfe23cd9f537e",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-dc3850771ba0a7ea4a914bba7f242299",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-77faeb91d87788de775ae06b10ec5060",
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
      "unit_id": "unit-b97ab8d08ac49ea80cc833a3598e6676",
      "answer": "option-12f73ccca24dc64942bbfb95c0e2c533",
      "evidence": {
        "anchors": [
          {
            "id": "expression-d96347129ba948df3f18ff8f61896f5a",
            "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
            "paragraph_id": "para-edd9b17d5c768ccbc10ea698dbcf567d",
            "start": 37,
            "end": 39,
            "text": "It"
          },
          {
            "id": "option-12f73ccca24dc64942bbfb95c0e2c533",
            "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
            "paragraph_id": "para-edd9b17d5c768ccbc10ea698dbcf567d",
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
          "option": "option-12f73ccca24dc64942bbfb95c0e2c533",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-1ffbbd70dabf760fb6bd2f328f1ce733",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-d4261ce5326a907774cc1d2f35522e3e",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-b10f10b790009cd5f94a934deae669dc",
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
      "unit_id": "unit-854c4f81e8ee0cb378d79ce535d4ef76",
      "answer": null,
      "evidence": null,
      "explanation": "Options a and b are both defensible.",
      "confidence": null,
      "unsolved_reason": "ambiguous",
      "ambiguous": true,
      "unanswerable": false,
      "external_knowledge": false,
      "option_evaluations": [
        {
          "option": "option-6e6541eb59d6e5c74e5dc1cb82ea18a4",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-f40f437934f69df7d6ce2c522238e611",
          "support": "supported",
          "defensible": true,
          "partially_correct": true,
          "ambiguous": true,
          "explanation": "Option b expresses a competing reading of the same criterion."
        },
        {
          "option": "option-92d9be16fd2f5135df3cfdee06460a59",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-47309f838fe9f42172e8e0f089783169",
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
      "unit_id": "unit-eeeeb298c56d270273b7a99478a4899c",
      "answer": "option-39258b8788aadb3bf17111a0ddf0d7db",
      "evidence": {
        "anchors": [
          {
            "id": "span-d976f8b9fb0a244b9df3299a17f29bdc",
            "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
            "paragraph_id": "para-29932fe847286dcbcc34a0043cac61af",
            "start": 19,
            "end": 35,
            "text": "site-63789530-05"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-647980ea806f6149cbb19727c9a9ab07",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-39258b8788aadb3bf17111a0ddf0d7db",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-9e42d4b88d74fb41328220a606db39c3",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-61f1c11cc3f4715327a5dd4d42d49e25",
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
      "unit_id": "unit-cd0b1323dd483ad4f17bba2b8d32ed1b",
      "answer": "option-9e42d4b88d74fb41328220a606db39c3",
      "evidence": {
        "anchors": [
          {
            "id": "span-d3829a47b30004bc96424b687214864c",
            "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
            "paragraph_id": "para-3296977108699644af7e6b502e1d5448",
            "start": 19,
            "end": 35,
            "text": "site-63789530-06"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-647980ea806f6149cbb19727c9a9ab07",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-39258b8788aadb3bf17111a0ddf0d7db",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-9e42d4b88d74fb41328220a606db39c3",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-61f1c11cc3f4715327a5dd4d42d49e25",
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
      "unit_id": "unit-ea425a734924f29dd27919351a710c48",
      "answer": "option-61f1c11cc3f4715327a5dd4d42d49e25",
      "evidence": {
        "anchors": [
          {
            "id": "span-8d2cbd79eb62f371837c95ad0f1948b4",
            "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
            "paragraph_id": "para-e529351e3787e824bafaf9b22b615d55",
            "start": 19,
            "end": 35,
            "text": "site-63789530-07"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-647980ea806f6149cbb19727c9a9ab07",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-39258b8788aadb3bf17111a0ddf0d7db",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-9e42d4b88d74fb41328220a606db39c3",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-61f1c11cc3f4715327a5dd4d42d49e25",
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
      "unit_id": "unit-2168271c974975e226f31dac11dfd2ae",
      "answer": "option-2cbf554ebe771e1f6ba06c184a2314ab",
      "evidence": {
        "anchors": [
          {
            "id": "span-6e67a5477645adc5a602252a8b7a8ba9",
            "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
            "paragraph_id": "para-63ea56e72badffa2711df46104195fe0",
            "start": 19,
            "end": 35,
            "text": "site-63789530-08"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-2cbf554ebe771e1f6ba06c184a2314ab",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-93947cc197cbbdc2deecc604a8db8937",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-03e9cab4f09c67c875fc8bd9293f0b0a",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-b855c336390388694db1903f27a34a6e",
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
      "unit_id": "unit-b7b354fddb47ac3dbffa0b8e92e3372d",
      "answer": "option-80275881ebe25f32101fe89c4ee95209",
      "evidence": {
        "anchors": [
          {
            "id": "span-d9d49e163435eaa539df58ea5e61b3fb",
            "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
            "paragraph_id": "para-7dcfe04018736238d4575c20f65a3e08",
            "start": 55,
            "end": 71,
            "text": "site-63789530-09"
          },
          {
            "id": "span-19bee56fc82dba2913d3b49734344c13",
            "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
            "paragraph_id": "para-5eb2191e6389dbe10ea0cece66169a12",
            "start": 0,
            "end": 35,
            "text": "The register lists site-63789530-02"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-80275881ebe25f32101fe89c4ee95209",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-0d4c4c5b493bede457ea58811ee5099d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-2aecdb5476801db6d3c8455758e24771",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-a8a7a8e82f1515006d55a0c0f72ca097",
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
            "paragraph": "para-7dcfe04018736238d4575c20f65a3e08",
            "contribution": "Synthetic contribution from a."
          },
          {
            "paragraph": "para-5eb2191e6389dbe10ea0cece66169a12",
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
    "distractors_plausible": false,
    "free_of_cross_item_leakage": true,
    "fair_and_accessible": true,
    "topic_and_genre_fit": true,
    "writing_burden_appropriate": true,
    "passages_independent": true
  },
  "findings": [
    {
      "dimension": "ambiguity",
      "affected_ids": [
        "unit-854c4f81e8ee0cb378d79ce535d4ef76"
      ],
      "reason": "Option b is a second answer to the existing stem.",
      "severity": "blocking",
      "evidence_ids": [],
      "scope": null,
      "intended_difficulty": null,
      "estimated_difficulty": null,
      "reading_operation": null,
      "relationship": null
    },
    {
      "dimension": "distractors",
      "affected_ids": [
        "unit-854c4f81e8ee0cb378d79ce535d4ef76"
      ],
      "reason": "One option is defensible.",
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
      "unit_id": "unit-b8e476aa51d81d1d825720fcef9bf36a",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-3ac12ed1c7fdf42e5e6f5e21457a0b98",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-bf78621b1563538bb69e2d18c7d2a3bf",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-b97ab8d08ac49ea80cc833a3598e6676",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-854c4f81e8ee0cb378d79ce535d4ef76",
      "source": "unavailable"
    },
    {
      "unit_id": "unit-eeeeb298c56d270273b7a99478a4899c",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-cd0b1323dd483ad4f17bba2b8d32ed1b",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-ea425a734924f29dd27919351a710c48",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-2168271c974975e226f31dac11dfd2ae",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-b7b354fddb47ac3dbffa0b8e92e3372d",
      "source": "reviewer_selected"
    }
  ]
}
```

### 2026-12-28 19:55:54 +0330 · review · question-dependencies

[Event 31](events/000031-20261228-195554+0330-review-question-dependencies.json)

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
    }
  ]
}
```

### 2026-12-28 19:55:54 +0330 · review · operation-started

[Event 43](events/000043-20261228-195554+0330-review-operation-started.json)

```
{
  "module_id": "f70e457f-7ad2-4ff4-824f-5f10bf50902e",
  "operation": "review",
  "request": {
    "public": {
      "passages": [
        {
          "id": "passage-48a37d7a7326a58a75d090a5b7754a51",
          "slot": "passage-a",
          "band": "B2",
          "genre": "opinion_article",
          "topic": "public services",
          "purpose": "information_and_argument",
          "title": "site-63789530",
          "paragraphs": [
            {
              "id": "para-7dcfe04018736238d4575c20f65a3e08",
              "ref": "a",
              "text": "The register lists site-63789530-00, site-63789530-01, site-63789530-09. 9481180: The new assistant was patient with callers and always let them explain what had happened. 5890969: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9485066: Once the shelves were empty, people brought the books down to the tram stop together. 2203886: Once the shelves were empty, people brought the books down to the tram stop together. 7307560 4912349 6112463 8713716 216926 2822669"
            },
            {
              "id": "para-edd9b17d5c768ccbc10ea698dbcf567d",
              "ref": "b",
              "text": "The register lists site-63789530-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 7586165: When the rain stopped, the younger volunteers carried every box back inside. 1329109: A month earlier, these changes would have seemed impossible to everyone in the room. 4195447: Several neighbours hoped to share the equipment, although the old timetable made that hard. 351612 5718323 4565814 2039488 2409622 9659307 3162334 1937006 9739127 2715636 7001914 8090849 8947040"
            },
            {
              "id": "para-5eb2191e6389dbe10ea0cece66169a12",
              "ref": "c",
              "text": "The register lists site-63789530-02. 8728034: The manager cancelled the appointment and put the newspapers back on their original shelf. 8218118: Once the shelves were empty, people brought the books down to the tram stop together. 7075324: A month earlier, these changes would have seemed impossible to everyone in the room. 4925772: Older visitors wanted a bench beside the water so they could rest during the walk. 9730270 2188166 9270976 5223515 2641041 1706134 4944751 991492 9519663"
            },
            {
              "id": "para-6868684572d3f1035c3401f40e5e0a4d",
              "ref": "d",
              "text": "The register lists site-63789530-03. 8759344: Older visitors wanted a bench beside the water so they could rest during the walk. 3768392: One director worried that changing the entrance would make the building harder to find. 8895877: The group met without a formal chair, since nobody had offered to lead the discussion. 2240361: The new assistant was patient with callers and always let them explain what had happened. 3064252 8339364 8548979 5759721 942817 6791071 9694543 1539823"
            },
            {
              "id": "para-69bf570b9aeb27f2ec041a150141db09",
              "ref": "e",
              "text": "The register lists site-63789530-04. 3376212: Before the holidays, the committee asked residents to write one observation on a postcard. 7688375: People agreed to keep detailed records and come back before the end of the month. 1205539: One director worried that changing the entrance would make the building harder to find. 4210738: Several neighbours hoped to share the equipment, although the old timetable made that hard. 4710908 7344909 1610085 3512228 3269216 9063197 4838483 2805703 6320616 8482463"
            },
            {
              "id": "para-29932fe847286dcbcc34a0043cac61af",
              "ref": "f",
              "text": "The register lists site-63789530-05. 138660: People agreed to keep detailed records and come back before the end of the month. 5359196: The group met without a formal chair, since nobody had offered to lead the discussion. 1176905: Several neighbours hoped to share the equipment, although the old timetable made that hard. 8423073: Older visitors wanted a bench beside the water so they could rest during the walk. 1770007 7016581 9441999 1146307 855808 2863355 6486609 7993521"
            },
            {
              "id": "para-3296977108699644af7e6b502e1d5448",
              "ref": "g",
              "text": "The register lists site-63789530-06. 5166175: Several neighbours hoped to share the equipment, although the old timetable made that hard. 5343239: The manager cancelled the appointment and put the newspapers back on their original shelf. 2480242: The group met without a formal chair, since nobody had offered to lead the discussion. 4772646: At first, the application arrived in a sealed envelope that someone left by the main door. 1702758 7439771 6147259 4665554 2450182 2704473 7941529 5210328"
            },
            {
              "id": "para-e529351e3787e824bafaf9b22b615d55",
              "ref": "h",
              "text": "The register lists site-63789530-07. 3904088: The manager cancelled the appointment and put the newspapers back on their original shelf. 4223724: One director worried that changing the entrance would make the building harder to find. 7100868: A month earlier, these changes would have seemed impossible to everyone in the room. 9368584: People agreed to keep detailed records and come back before the end of the month. 1985667 9665085 5320063 5873785 322240 6683265 9831783 3701826 8817890 1587650"
            },
            {
              "id": "para-63ea56e72badffa2711df46104195fe0",
              "ref": "i",
              "text": "The register lists site-63789530-08. 9421090: Before the holidays, the committee asked residents to write one observation on a postcard. 1454633: Before the holidays, the committee asked residents to write one observation on a postcard. 8266828: Several neighbours hoped to share the equipment, although the old timetable made that hard. 8286202: People agreed to keep detailed records and come back before the end of the month. 8564677 2904383 4577650 8284395 8333923 4866276 2166972 4174892 3875838 3849507"
            }
          ],
          "groups": [
            {
              "ref": "g-e",
              "reuse": false,
              "options": [
                {
                  "ref": "b",
                  "text": "Option b"
                },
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
                }
              ],
              "instructions": "Complete the task.",
              "headers": "[redacted]"
            }
          ],
          "sentences": [
            {
              "ref": "a",
              "text": "[a1] The register lists site-63789530-00, site-63789530-01, site-63789530-09. [a2] 9481180: The new assistant was patient with callers and always let them explain what had happened. [a3] 5890969: Several neighbours hoped to share the equipment, although the old timetable made that hard. [a4] 9485066: Once the shelves were empty, people brought the books down to the tram stop together. [a5] 2203886: Once the shelves were empty, people brought the books down to the tram stop together. [a6] 7307560 4912349 6112463 8713716 216926 2822669"
            },
            {
              "ref": "b",
              "text": "[b1] The register lists site-63789530-03. [b2] It is open. [b3] The cabinet and the ledger are locked, and the noticeboard is covered. [b4] 7586165: When the rain stopped, the younger volunteers carried every box back inside. [b5] 1329109: A month earlier, these changes would have seemed impossible to everyone in the room. [b6] 4195447: Several neighbours hoped to share the equipment, although the old timetable made that hard. [b7] 351612 5718323 4565814 2039488 2409622 9659307 3162334 1937006 9739127 2715636 7001914 8090849 8947040"
            },
            {
              "ref": "c",
              "text": "[c1] The register lists site-63789530-02. [c2] 8728034: The manager cancelled the appointment and put the newspapers back on their original shelf. [c3] 8218118: Once the shelves were empty, people brought the books down to the tram stop together. [c4] 7075324: A month earlier, these changes would have seemed impossible to everyone in the room. [c5] 4925772: Older visitors wanted a bench beside the water so they could rest during the walk. [c6] 9730270 2188166 9270976 5223515 2641041 1706134 4944751 991492 9519663"
            },
            {
              "ref": "d",
              "text": "[d1] The register lists site-63789530-03. [d2] 8759344: Older visitors wanted a bench beside the water so they could rest during the walk. [d3] 3768392: One director worried that changing the entrance would make the building harder to find. [d4] 8895877: The group met without a formal chair, since nobody had offered to lead the discussion. [d5] 2240361: The new assistant was patient with callers and always let them explain what had happened. [d6] 3064252 8339364 8548979 5759721 942817 6791071 9694543 1539823"
            },
            {
              "ref": "e",
              "text": "[e1] The register lists site-63789530-04. [e2] 3376212: Before the holidays, the committee asked residents to write one observation on a postcard. [e3] 7688375: People agreed to keep detailed records and come back before the end of the month. [e4] 1205539: One director worried that changing the entrance would make the building harder to find. [e5] 4210738: Several neighbours hoped to share the equipment, although the old timetable made that hard. [e6] 4710908 7344909 1610085 3512228 3269216 9063197 4838483 2805703 6320616 8482463"
            },
            {
              "ref": "f",
              "text": "[f1] The register lists site-63789530-05. [f2] 138660: People agreed to keep detailed records and come back before the end of the month. [f3] 5359196: The group met without a formal chair, since nobody had offered to lead the discussion. [f4] 1176905: Several neighbours hoped to share the equipment, although the old timetable made that hard. [f5] 8423073: Older visitors wanted a bench beside the water so they could rest during the walk. [f6] 1770007 7016581 9441999 1146307 855808 2863355 6486609 7993521"
            },
            {
              "ref": "g",
              "text": "[g1] The register lists site-63789530-06. [g2] 5166175: Several neighbours hoped to share the equipment, although the old timetable made that hard. [g3] 5343239: The manager cancelled the appointment and put the newspapers back on their original shelf. [g4] 2480242: The group met without a formal chair, since nobody had offered to lead the discussion. [g5] 4772646: At first, the application arrived in a sealed envelope that someone left by the main door. [g6] 1702758 7439771 6147259 4665554 2450182 2704473 7941529 5210328"
            },
            {
              "ref": "h",
              "text": "[h1] The register lists site-63789530-07. [h2] 3904088: The manager cancelled the appointment and put the newspapers back on their original shelf. [h3] 4223724: One director worried that changing the entrance would make the building harder to find. [h4] 7100868: A month earlier, these changes would have seemed impossible to everyone in the room. [h5] 9368584: People agreed to keep detailed records and come back before the end of the month. [h6] 1985667 9665085 5320063 5873785 322240 6683265 9831783 3701826 8817890 1587650"
            },
            {
              "ref": "i",
              "text": "[i1] The register lists site-63789530-08. [i2] 9421090: Before the holidays, the committee asked residents to write one observation on a postcard. [i3] 1454633: Before the holidays, the committee asked residents to write one observation on a postcard. [i4] 8266828: Several neighbours hoped to share the equipment, although the old timetable made that hard. [i5] 8286202: People agreed to keep detailed records and come back before the end of the month. [i6] 8564677 2904383 4577650 8284395 8333923 4866276 2166972 4174892 3875838 3849507"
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
          "passage_version": "e3aa4844ddb098a3eebc649df905053e73e2e959b46c0cb0eb52c051247f0cfd"
        }
      ],
      "questions": [
        {
          "id": "unit-b8e476aa51d81d1d825720fcef9bf36a",
          "slot": "q-a-1",
          "family": "SHORT_ANSWER",
          "prompt": "What site-63789530 detail appears at number 1?",
          "competency": "R02",
          "passage": "passage-a",
          "difficulty": "A1",
          "max_words": 4,
          "contextual_scope": "opening"
        },
        {
          "id": "unit-3ac12ed1c7fdf42e5e6f5e21457a0b98",
          "slot": "q-a-2",
          "family": "SHORT_ANSWER",
          "prompt": "What site-63789530 detail appears at number 2?",
          "competency": "R02",
          "passage": "passage-a",
          "difficulty": "A1",
          "max_words": 4,
          "contextual_scope": "opening"
        },
        {
          "id": "unit-bf78621b1563538bb69e2d18c7d2a3bf",
          "slot": "q-a-3",
          "family": "VOCABULARY_IN_CONTEXT",
          "prompt": "What site-63789530 detail appears at number 3?",
          "competency": "R03",
          "passage": "passage-a",
          "difficulty": "A2",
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
              "ref": "b",
              "text": "Option b"
            },
            {
              "ref": "c",
              "text": "Option c"
            }
          ],
          "contextual_scope": "contextual"
        },
        {
          "id": "unit-b97ab8d08ac49ea80cc833a3598e6676",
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
          "id": "unit-854c4f81e8ee0cb378d79ce535d4ef76",
          "slot": "q-a-5",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-63789530 detail appears at number 5?",
          "competency": "R01",
          "passage": "passage-a",
          "difficulty": "B1",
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
              "text": "A new plausible alternative."
            }
          ],
          "contextual_scope": "whole_passage"
        },
        {
          "id": "unit-eeeeb298c56d270273b7a99478a4899c",
          "slot": "q-a-6",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-63789530 detail appears at number 6?",
          "competency": "R04",
          "passage": "passage-a",
          "difficulty": "B1",
          "group": "g-e",
          "contextual_scope": "contextual"
        },
        {
          "id": "unit-cd0b1323dd483ad4f17bba2b8d32ed1b",
          "slot": "q-a-7",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-63789530 detail appears at number 7?",
          "competency": "R08",
          "passage": "passage-a",
          "difficulty": "B2",
          "group": "g-e",
          "contextual_scope": "contextual"
        },
        {
          "id": "unit-ea425a734924f29dd27919351a710c48",
          "slot": "q-a-8",
          "family": "MATCHING_SENTENCE_ENDINGS",
          "prompt": "What site-63789530 detail appears at number 8?",
          "competency": "R05",
          "passage": "passage-a",
          "difficulty": "C2",
          "group": "g-e",
          "contextual_scope": "contextual"
        },
        {
          "id": "unit-2168271c974975e226f31dac11dfd2ae",
          "slot": "q-a-9",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-63789530 detail appears at number 9?",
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
          "id": "unit-b7b354fddb47ac3dbffa0b8e92e3372d",
          "slot": "q-a-10",
          "family": "MULTIPLE_CHOICE",
          "prompt": "What site-63789530 detail appears at number 10?",
          "competency": "R09",
          "passage": "passage-a",
          "difficulty": "C2",
          "options": [
            {
              "ref": "b",
              "text": "Option b"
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

### 2026-12-28 19:55:54 +0330 · review · decoded-response

[Event 44](events/000044-20261228-195554+0330-review-decoded-response.json)

```
{
  "units": [
    {
      "family": "SHORT_ANSWER",
      "question": "q-a-1",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "site-63789530-00",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-63789530-00"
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
      "answer": "site-63789530-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-63789530-01"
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
            "text": "site-63789530-02"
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
            "text": "site-63789530-04"
          },
          {
            "paragraph": "g",
            "text": "The register lists site-63789530-06"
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
            "text": "site-63789530-05"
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
            "text": "site-63789530-06"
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
            "text": "site-63789530-07"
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
            "text": "site-63789530-08"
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
            "text": "site-63789530-09"
          },
          {
            "paragraph": "c",
            "text": "The register lists site-63789530-02"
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

### 2026-12-28 19:55:54 +0330 · review · normalized-response

[Event 45](events/000045-20261228-195554+0330-review-normalized-response.json)

```
{
  "units": [
    {
      "family": "SHORT_ANSWER",
      "question": "q-a-1",
      "explanation": "Synthetic fixture evidence supports this response.",
      "answer": "site-63789530-00",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-63789530-00"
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
      "answer": "site-63789530-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-63789530-01"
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
            "text": "site-63789530-02"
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
            "text": "site-63789530-04"
          },
          {
            "paragraph": "g",
            "text": "The register lists site-63789530-06"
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
            "text": "site-63789530-05"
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
            "text": "site-63789530-06"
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
            "text": "site-63789530-07"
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
            "text": "site-63789530-08"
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
            "text": "site-63789530-09"
          },
          {
            "paragraph": "c",
            "text": "The register lists site-63789530-02"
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

### 2026-12-28 19:55:54 +0330 · review · validated-response

[Event 46](events/000046-20261228-195554+0330-review-validated-response.json)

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
      "answer": "site-63789530-00",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-63789530-00"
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
      "answer": "site-63789530-01",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "a",
            "text": "site-63789530-01"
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
            "text": "site-63789530-02"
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
            "text": "site-63789530-04"
          },
          {
            "paragraph": "g",
            "text": "The register lists site-63789530-06"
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
            "text": "site-63789530-05"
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
            "text": "site-63789530-06"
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
            "text": "site-63789530-07"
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
            "text": "site-63789530-08"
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
            "text": "site-63789530-09"
          },
          {
            "paragraph": "c",
            "text": "The register lists site-63789530-02"
          }
        ],
        "sentence_ids": []
      }
    }
  ]
}
```

### 2026-12-28 19:55:54 +0330 · review · canonical-review

[Event 49](events/000049-20261228-195554+0330-review-canonical-review.json)

```
{
  "contract_id": "reading-module-review",
  "contract_version": "2.6.0",
  "units": [
    {
      "unit_id": "unit-b8e476aa51d81d1d825720fcef9bf36a",
      "answer": "site-63789530-00",
      "evidence": {
        "anchors": [
          {
            "id": "span-3358c08079f91d1eac1e8aedfc75a8de",
            "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
            "paragraph_id": "para-7dcfe04018736238d4575c20f65a3e08",
            "start": 19,
            "end": 35,
            "text": "site-63789530-00"
          }
        ],
        "searched_paragraph_ids": [],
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
      "unit_id": "unit-3ac12ed1c7fdf42e5e6f5e21457a0b98",
      "answer": "site-63789530-01",
      "evidence": {
        "anchors": [
          {
            "id": "span-2b3daa54115543ac7cb43d64fddcfdc4",
            "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
            "paragraph_id": "para-7dcfe04018736238d4575c20f65a3e08",
            "start": 37,
            "end": 53,
            "text": "site-63789530-01"
          }
        ],
        "searched_paragraph_ids": [],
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
      "unit_id": "unit-bf78621b1563538bb69e2d18c7d2a3bf",
      "answer": "option-8680611c1b8242a8f6159ec954145d5d",
      "evidence": {
        "anchors": [
          {
            "id": "span-a7d490bdc3517de0984d8de84b3ebebc",
            "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
            "paragraph_id": "para-5eb2191e6389dbe10ea0cece66169a12",
            "start": 19,
            "end": 35,
            "text": "site-63789530-02"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-8680611c1b8242a8f6159ec954145d5d",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-ab0470dd841f4e3434ebfe23cd9f537e",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-dc3850771ba0a7ea4a914bba7f242299",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-77faeb91d87788de775ae06b10ec5060",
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
      "unit_id": "unit-b97ab8d08ac49ea80cc833a3598e6676",
      "answer": "option-12f73ccca24dc64942bbfb95c0e2c533",
      "evidence": {
        "anchors": [
          {
            "id": "expression-d96347129ba948df3f18ff8f61896f5a",
            "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
            "paragraph_id": "para-edd9b17d5c768ccbc10ea698dbcf567d",
            "start": 37,
            "end": 39,
            "text": "It"
          },
          {
            "id": "option-12f73ccca24dc64942bbfb95c0e2c533",
            "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
            "paragraph_id": "para-edd9b17d5c768ccbc10ea698dbcf567d",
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
          "option": "option-12f73ccca24dc64942bbfb95c0e2c533",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-1ffbbd70dabf760fb6bd2f328f1ce733",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-d4261ce5326a907774cc1d2f35522e3e",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-b10f10b790009cd5f94a934deae669dc",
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
      "unit_id": "unit-854c4f81e8ee0cb378d79ce535d4ef76",
      "answer": "option-6e6541eb59d6e5c74e5dc1cb82ea18a4",
      "evidence": {
        "anchors": [
          {
            "id": "span-3984ffb57a38edb05ce60f3c80c2d36b",
            "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
            "paragraph_id": "para-69bf570b9aeb27f2ec041a150141db09",
            "start": 19,
            "end": 35,
            "text": "site-63789530-04"
          },
          {
            "id": "span-ea93f757ea306a700a94dab076a0e633",
            "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
            "paragraph_id": "para-3296977108699644af7e6b502e1d5448",
            "start": 0,
            "end": 35,
            "text": "The register lists site-63789530-06"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-6e6541eb59d6e5c74e5dc1cb82ea18a4",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-f40f437934f69df7d6ce2c522238e611",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-92d9be16fd2f5135df3cfdee06460a59",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-47309f838fe9f42172e8e0f089783169",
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
      "unit_id": "unit-eeeeb298c56d270273b7a99478a4899c",
      "answer": "option-39258b8788aadb3bf17111a0ddf0d7db",
      "evidence": {
        "anchors": [
          {
            "id": "span-688f6091ef5be8e0b7a313c8210304f7",
            "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
            "paragraph_id": "para-29932fe847286dcbcc34a0043cac61af",
            "start": 19,
            "end": 35,
            "text": "site-63789530-05"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-647980ea806f6149cbb19727c9a9ab07",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-39258b8788aadb3bf17111a0ddf0d7db",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-9e42d4b88d74fb41328220a606db39c3",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-61f1c11cc3f4715327a5dd4d42d49e25",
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
      "unit_id": "unit-cd0b1323dd483ad4f17bba2b8d32ed1b",
      "answer": "option-9e42d4b88d74fb41328220a606db39c3",
      "evidence": {
        "anchors": [
          {
            "id": "span-4ac0cbf07cbe864620126b09e4f4185e",
            "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
            "paragraph_id": "para-3296977108699644af7e6b502e1d5448",
            "start": 19,
            "end": 35,
            "text": "site-63789530-06"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-647980ea806f6149cbb19727c9a9ab07",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-39258b8788aadb3bf17111a0ddf0d7db",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-9e42d4b88d74fb41328220a606db39c3",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-61f1c11cc3f4715327a5dd4d42d49e25",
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
      "unit_id": "unit-ea425a734924f29dd27919351a710c48",
      "answer": "option-61f1c11cc3f4715327a5dd4d42d49e25",
      "evidence": {
        "anchors": [
          {
            "id": "span-bbc788f8c1655fafab317ad47c96d12a",
            "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
            "paragraph_id": "para-e529351e3787e824bafaf9b22b615d55",
            "start": 19,
            "end": 35,
            "text": "site-63789530-07"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-647980ea806f6149cbb19727c9a9ab07",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-39258b8788aadb3bf17111a0ddf0d7db",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-9e42d4b88d74fb41328220a606db39c3",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-61f1c11cc3f4715327a5dd4d42d49e25",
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
      "unit_id": "unit-2168271c974975e226f31dac11dfd2ae",
      "answer": "option-2cbf554ebe771e1f6ba06c184a2314ab",
      "evidence": {
        "anchors": [
          {
            "id": "span-a20ffb87f1849b95a3f9ccf5fcd556f6",
            "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
            "paragraph_id": "para-63ea56e72badffa2711df46104195fe0",
            "start": 19,
            "end": 35,
            "text": "site-63789530-08"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-2cbf554ebe771e1f6ba06c184a2314ab",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-93947cc197cbbdc2deecc604a8db8937",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-03e9cab4f09c67c875fc8bd9293f0b0a",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-b855c336390388694db1903f27a34a6e",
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
      "unit_id": "unit-b7b354fddb47ac3dbffa0b8e92e3372d",
      "answer": "option-80275881ebe25f32101fe89c4ee95209",
      "evidence": {
        "anchors": [
          {
            "id": "span-9dff20b2d6ee257cd8a2dc0ac231e048",
            "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
            "paragraph_id": "para-7dcfe04018736238d4575c20f65a3e08",
            "start": 55,
            "end": 71,
            "text": "site-63789530-09"
          },
          {
            "id": "span-d53f843cc4fe3f9fdfc8e6454a10cd97",
            "passage_id": "passage-48a37d7a7326a58a75d090a5b7754a51",
            "paragraph_id": "para-5eb2191e6389dbe10ea0cece66169a12",
            "start": 0,
            "end": 35,
            "text": "The register lists site-63789530-02"
          }
        ],
        "searched_paragraph_ids": [],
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
          "option": "option-80275881ebe25f32101fe89c4ee95209",
          "support": "supported",
          "defensible": true,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option a."
        },
        {
          "option": "option-0d4c4c5b493bede457ea58811ee5099d",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option b."
        },
        {
          "option": "option-2aecdb5476801db6d3c8455758e24771",
          "support": "contradicted",
          "defensible": false,
          "partially_correct": false,
          "ambiguous": false,
          "explanation": "Synthetic fixture verdict for option c."
        },
        {
          "option": "option-a8a7a8e82f1515006d55a0c0f72ca097",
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
            "paragraph": "para-7dcfe04018736238d4575c20f65a3e08",
            "contribution": "Synthetic contribution from a."
          },
          {
            "paragraph": "para-5eb2191e6389dbe10ea0cece66169a12",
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
      "unit_id": "unit-b8e476aa51d81d1d825720fcef9bf36a",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-3ac12ed1c7fdf42e5e6f5e21457a0b98",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-bf78621b1563538bb69e2d18c7d2a3bf",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-b97ab8d08ac49ea80cc833a3598e6676",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-854c4f81e8ee0cb378d79ce535d4ef76",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-eeeeb298c56d270273b7a99478a4899c",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-cd0b1323dd483ad4f17bba2b8d32ed1b",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-ea425a734924f29dd27919351a710c48",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-2168271c974975e226f31dac11dfd2ae",
      "source": "reviewer_selected"
    },
    {
      "unit_id": "unit-b7b354fddb47ac3dbffa0b8e92e3372d",
      "source": "reviewer_selected"
    }
  ]
}
```

### 2026-12-28 19:55:54 +0330 · review · question-dependencies

[Event 50](events/000050-20261228-195554+0330-review-question-dependencies.json)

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

### 2026-12-28 19:55:54 +0330 · review · validation-rejected

[Event 32](events/000032-20261228-195554+0330-review-validation-rejected.json)

```
{
  "defects": [
    {
      "stage": "review",
      "code": "review_ambiguous",
      "entity": "q-a-5",
      "path": [
        "questions",
        "q-a-5",
        "options",
        "b"
      ],
      "observed": {
        "explanation": "Options a and b are both defensible.",
        "alternative": {
          "option": "option-f40f437934f69df7d6ce2c522238e611",
          "support": "supported",
          "defensible": true,
          "partially_correct": true,
          "ambiguous": true,
          "explanation": "Option b expresses a competing reading of the same criterion."
        }
      },
      "category": "educational",
      "severity": "blocking",
      "expected": "Revise the item so only one answer is defensible.",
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
        "question_prompt": "What site-63789530 detail appears at number 5?",
        "paragraphs": [],
        "sentence_ids": [],
        "full_passage_in_packet": true
      },
      "recoverability": "refine_question"
    },
    {
      "stage": "review",
      "code": "review_ambiguity",
      "entity": "q-a-5",
      "path": [
        "questions",
        "q-a-5",
        "options",
        "b"
      ],
      "observed": {
        "reason": "Option b is a second answer to the existing stem.",
        "affected_ids": [
          "unit-854c4f81e8ee0cb378d79ce535d4ef76"
        ],
        "affected_slots": [
          "q-a-5"
        ],
        "evidence_identifiers": [],
        "relationship": null
      },
      "category": "educational",
      "severity": "blocking",
      "expected": "Revise the question so only one answer is defensible.",
      "required_correction": "Revise the question so only one answer is defensible.",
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
        "question_prompt": "What site-63789530 detail appears at number 5?",
        "paragraphs": [],
        "sentence_ids": [],
        "full_passage_in_packet": true
      },
      "recoverability": "refine_question"
    },
    {
      "stage": "review",
      "code": "review_distractors",
      "entity": "q-a-5",
      "path": [
        "questions",
        "q-a-5",
        "options",
        "b"
      ],
      "observed": {
        "reason": "One option is defensible.",
        "affected_ids": [
          "unit-854c4f81e8ee0cb378d79ce535d4ef76"
        ],
        "affected_slots": [
          "q-a-5"
        ],
        "evidence_identifiers": [],
        "relationship": null
      },
      "category": "educational",
      "severity": "major",
      "expected": "Replace weak alternatives with plausible but unsupported readings.",
      "required_correction": "Replace weak alternatives with plausible but unsupported readings.",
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
        "question_prompt": "What site-63789530 detail appears at number 5?",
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

### 2026-12-28 19:55:54 +0330 · refine · before-refinement

[Event 36](events/000036-20261228-195554+0330-refine-before-refinement.json)

```
{
  "draft": {
    "passages": [
      {
        "slot": "passage-a",
        "title": "site-63789530",
        "paragraphs": [
          {
            "ref": "a",
            "text": "The register lists site-63789530-00, site-63789530-01, site-63789530-09. 9481180: The new assistant was patient with callers and always let them explain what had happened. 5890969: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9485066: Once the shelves were empty, people brought the books down to the tram stop together. 2203886: Once the shelves were empty, people brought the books down to the tram stop together. 7307560 4912349 6112463 8713716 216926 2822669"
          },
          {
            "ref": "b",
            "text": "The register lists site-63789530-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 7586165: When the rain stopped, the younger volunteers carried every box back inside. 1329109: A month earlier, these changes would have seemed impossible to everyone in the room. 4195447: Several neighbours hoped to share the equipment, although the old timetable made that hard. 351612 5718323 4565814 2039488 2409622 9659307 3162334 1937006 9739127 2715636 7001914 8090849 8947040"
          },
          {
            "ref": "c",
            "text": "The register lists site-63789530-02. 8728034: The manager cancelled the appointment and put the newspapers back on their original shelf. 8218118: Once the shelves were empty, people brought the books down to the tram stop together. 7075324: A month earlier, these changes would have seemed impossible to everyone in the room. 4925772: Older visitors wanted a bench beside the water so they could rest during the walk. 9730270 2188166 9270976 5223515 2641041 1706134 4944751 991492 9519663"
          },
          {
            "ref": "d",
            "text": "The register lists site-63789530-03. 8759344: Older visitors wanted a bench beside the water so they could rest during the walk. 3768392: One director worried that changing the entrance would make the building harder to find. 8895877: The group met without a formal chair, since nobody had offered to lead the discussion. 2240361: The new assistant was patient with callers and always let them explain what had happened. 3064252 8339364 8548979 5759721 942817 6791071 9694543 1539823"
          },
          {
            "ref": "e",
            "text": "The register lists site-63789530-04. 3376212: Before the holidays, the committee asked residents to write one observation on a postcard. 7688375: People agreed to keep detailed records and come back before the end of the month. 1205539: One director worried that changing the entrance would make the building harder to find. 4210738: Several neighbours hoped to share the equipment, although the old timetable made that hard. 4710908 7344909 1610085 3512228 3269216 9063197 4838483 2805703 6320616 8482463"
          },
          {
            "ref": "f",
            "text": "The register lists site-63789530-05. 138660: People agreed to keep detailed records and come back before the end of the month. 5359196: The group met without a formal chair, since nobody had offered to lead the discussion. 1176905: Several neighbours hoped to share the equipment, although the old timetable made that hard. 8423073: Older visitors wanted a bench beside the water so they could rest during the walk. 1770007 7016581 9441999 1146307 855808 2863355 6486609 7993521"
          },
          {
            "ref": "g",
            "text": "The register lists site-63789530-06. 5166175: Several neighbours hoped to share the equipment, although the old timetable made that hard. 5343239: The manager cancelled the appointment and put the newspapers back on their original shelf. 2480242: The group met without a formal chair, since nobody had offered to lead the discussion. 4772646: At first, the application arrived in a sealed envelope that someone left by the main door. 1702758 7439771 6147259 4665554 2450182 2704473 7941529 5210328"
          },
          {
            "ref": "h",
            "text": "The register lists site-63789530-07. 3904088: The manager cancelled the appointment and put the newspapers back on their original shelf. 4223724: One director worried that changing the entrance would make the building harder to find. 7100868: A month earlier, these changes would have seemed impossible to everyone in the room. 9368584: People agreed to keep detailed records and come back before the end of the month. 1985667 9665085 5320063 5873785 322240 6683265 9831783 3701826 8817890 1587650"
          },
          {
            "ref": "i",
            "text": "The register lists site-63789530-08. 9421090: Before the holidays, the committee asked residents to write one observation on a postcard. 1454633: Before the holidays, the committee asked residents to write one observation on a postcard. 8266828: Several neighbours hoped to share the equipment, although the old timetable made that hard. 8286202: People agreed to keep detailed records and come back before the end of the month. 8564677 2904383 4577650 8284395 8333923 4866276 2166972 4174892 3875838 3849507"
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
        "prompt": "What site-63789530 detail appears at number 1?",
        "justification": "Fixture",
        "family": "SHORT_ANSWER",
        "answer": [
          "site-63789530-00"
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
              "text": "site-63789530-00"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-2",
        "prompt": "What site-63789530 detail appears at number 2?",
        "justification": "Fixture",
        "family": "SHORT_ANSWER",
        "answer": [
          "site-63789530-01"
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
              "text": "site-63789530-01"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-3",
        "prompt": "What site-63789530 detail appears at number 3?",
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
              "text": "site-63789530-02"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-4",
        "prompt": "What site-63789530 detail appears at number 4?",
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
        "prompt": "What site-63789530 detail appears at number 5?",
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
              "text": "site-63789530-04"
            },
            {
              "paragraph": "g",
              "text": "The register lists site-63789530-06"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-6",
        "prompt": "What site-63789530 detail appears at number 6?",
        "justification": "Fixture",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "group": "g-e",
        "answer": "b",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "f",
              "text": "site-63789530-05"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-7",
        "prompt": "What site-63789530 detail appears at number 7?",
        "justification": "Fixture",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "group": "g-e",
        "answer": "c",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "g",
              "text": "site-63789530-06"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-8",
        "prompt": "What site-63789530 detail appears at number 8?",
        "justification": "Fixture",
        "family": "MATCHING_SENTENCE_ENDINGS",
        "group": "g-e",
        "answer": "d",
        "evidence": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "h",
              "text": "site-63789530-07"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-9",
        "prompt": "What site-63789530 detail appears at number 9?",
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
              "text": "site-63789530-08"
            }
          ],
          "sentence_ids": []
        }
      },
      {
        "slot": "q-a-10",
        "prompt": "What site-63789530 detail appears at number 10?",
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
              "text": "site-63789530-09"
            },
            {
              "paragraph": "c",
              "text": "The register lists site-63789530-02"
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
      "stage": "review",
      "code": "review_ambiguous",
      "entity": "q-a-5",
      "path": [
        "questions",
        "q-a-5",
        "options",
        "b"
      ],
      "observed": {
        "explanation": "Options a and b are both defensible.",
        "alternative": {
          "option": "option-f40f437934f69df7d6ce2c522238e611",
          "support": "supported",
          "defensible": true,
          "partially_correct": true,
          "ambiguous": true,
          "explanation": "Option b expresses a competing reading of the same criterion."
        }
      },
      "category": "educational",
      "severity": "blocking",
      "expected": "Revise the item so only one answer is defensible.",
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
        "question_prompt": "What site-63789530 detail appears at number 5?",
        "paragraphs": [
          {
            "ref": "e",
            "text": "The register lists site-63789530-04. 3376212: Before the holidays, the committee asked residents to write one observation on a postcard. 7688375: People agreed to keep detailed records and come back before the end of the month. 1205539: One director worried that changing the entrance would make the building harder to find. 4210738: Several neighbours hoped to share the equipment, although the old timetable made that hard. 4710908 7344909 1610085 3512228 3269216 9063197 4838483 2805703 6320616 8482463"
          },
          {
            "ref": "g",
            "text": "The register lists site-63789530-06. 5166175: Several neighbours hoped to share the equipment, although the old timetable made that hard. 5343239: The manager cancelled the appointment and put the newspapers back on their original shelf. 2480242: The group met without a formal chair, since nobody had offered to lead the discussion. 4772646: At first, the application arrived in a sealed envelope that someone left by the main door. 1702758 7439771 6147259 4665554 2450182 2704473 7941529 5210328"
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
      "question_id": "unit-854c4f81e8ee0cb378d79ce535d4ef76",
      "slot_id": "q-a-5",
      "family": "MULTIPLE_CHOICE",
      "competency": "R01",
      "difficulty": "B1",
      "defective_field": [
        "options",
        "b"
      ],
      "reviewer_explanation": "Options a and b are both defensible.",
      "supporting_evidence": {
        "author": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "e",
              "text": "site-63789530-04"
            },
            {
              "paragraph": "g",
              "text": "The register lists site-63789530-06"
            }
          ],
          "sentence_ids": []
        },
        "independent": []
      },
      "repair_action": "replace_distractor",
      "editable_fields": [
        [
          "options",
          "b"
        ]
      ],
      "repair_scope": [
        "q-a-5"
      ]
    },
    {
      "stage": "review",
      "code": "review_ambiguity",
      "entity": "q-a-5",
      "path": [
        "questions",
        "q-a-5",
        "options",
        "b"
      ],
      "observed": {
        "reason": "Option b is a second answer to the existing stem.",
        "affected_ids": [
          "unit-854c4f81e8ee0cb378d79ce535d4ef76"
        ],
        "affected_slots": [
          "q-a-5"
        ],
        "evidence_identifiers": [],
        "relationship": null
      },
      "category": "educational",
      "severity": "blocking",
      "expected": "Revise the question so only one answer is defensible.",
      "required_correction": "Revise the question so only one answer is defensible.",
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
        "question_prompt": "What site-63789530 detail appears at number 5?",
        "paragraphs": [
          {
            "ref": "e",
            "text": "The register lists site-63789530-04. 3376212: Before the holidays, the committee asked residents to write one observation on a postcard. 7688375: People agreed to keep detailed records and come back before the end of the month. 1205539: One director worried that changing the entrance would make the building harder to find. 4210738: Several neighbours hoped to share the equipment, although the old timetable made that hard. 4710908 7344909 1610085 3512228 3269216 9063197 4838483 2805703 6320616 8482463"
          },
          {
            "ref": "g",
            "text": "The register lists site-63789530-06. 5166175: Several neighbours hoped to share the equipment, although the old timetable made that hard. 5343239: The manager cancelled the appointment and put the newspapers back on their original shelf. 2480242: The group met without a formal chair, since nobody had offered to lead the discussion. 4772646: At first, the application arrived in a sealed envelope that someone left by the main door. 1702758 7439771 6147259 4665554 2450182 2704473 7941529 5210328"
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
      "question_id": "unit-854c4f81e8ee0cb378d79ce535d4ef76",
      "slot_id": "q-a-5",
      "family": "MULTIPLE_CHOICE",
      "competency": "R01",
      "difficulty": "B1",
      "defective_field": [
        "options",
        "b"
      ],
      "reviewer_explanation": "Option b is a second answer to the existing stem.",
      "supporting_evidence": {
        "author": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "e",
              "text": "site-63789530-04"
            },
            {
              "paragraph": "g",
              "text": "The register lists site-63789530-06"
            }
          ],
          "sentence_ids": []
        },
        "independent": []
      },
      "repair_action": "replace_distractor",
      "editable_fields": [
        [
          "options",
          "b"
        ]
      ],
      "repair_scope": [
        "q-a-5"
      ]
    },
    {
      "stage": "review",
      "code": "review_distractors",
      "entity": "q-a-5",
      "path": [
        "questions",
        "q-a-5",
        "options",
        "b"
      ],
      "observed": {
        "reason": "One option is defensible.",
        "affected_ids": [
          "unit-854c4f81e8ee0cb378d79ce535d4ef76"
        ],
        "affected_slots": [
          "q-a-5"
        ],
        "evidence_identifiers": [],
        "relationship": null
      },
      "category": "educational",
      "severity": "major",
      "expected": "Replace weak alternatives with plausible but unsupported readings.",
      "required_correction": "Replace weak alternatives with plausible but unsupported readings.",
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
        "question_prompt": "What site-63789530 detail appears at number 5?",
        "paragraphs": [
          {
            "ref": "e",
            "text": "The register lists site-63789530-04. 3376212: Before the holidays, the committee asked residents to write one observation on a postcard. 7688375: People agreed to keep detailed records and come back before the end of the month. 1205539: One director worried that changing the entrance would make the building harder to find. 4210738: Several neighbours hoped to share the equipment, although the old timetable made that hard. 4710908 7344909 1610085 3512228 3269216 9063197 4838483 2805703 6320616 8482463"
          },
          {
            "ref": "g",
            "text": "The register lists site-63789530-06. 5166175: Several neighbours hoped to share the equipment, although the old timetable made that hard. 5343239: The manager cancelled the appointment and put the newspapers back on their original shelf. 2480242: The group met without a formal chair, since nobody had offered to lead the discussion. 4772646: At first, the application arrived in a sealed envelope that someone left by the main door. 1702758 7439771 6147259 4665554 2450182 2704473 7941529 5210328"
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
      "question_id": "unit-854c4f81e8ee0cb378d79ce535d4ef76",
      "slot_id": "q-a-5",
      "family": "MULTIPLE_CHOICE",
      "competency": "R01",
      "difficulty": "B1",
      "defective_field": [
        "options",
        "b"
      ],
      "reviewer_explanation": "One option is defensible.",
      "supporting_evidence": {
        "author": {
          "kind": "text",
          "anchors": [
            {
              "paragraph": "e",
              "text": "site-63789530-04"
            },
            {
              "paragraph": "g",
              "text": "The register lists site-63789530-06"
            }
          ],
          "sentence_ids": []
        },
        "independent": []
      },
      "repair_action": "replace_distractor",
      "editable_fields": [
        [
          "options",
          "b"
        ]
      ],
      "repair_scope": [
        "q-a-5"
      ]
    }
  ],
  "frozen_passage_fingerprint": "65a86637a2279d872eb79e3eb5c75d1cfcf7c0e2e88a0e056e6ee4cae083d634"
}
```

### 2026-12-28 19:55:54 +0330 · refine · operation-started

[Event 37](events/000037-20261228-195554+0330-refine-operation-started.json)

```
{
  "module_id": "f70e457f-7ad2-4ff4-824f-5f10bf50902e",
  "operation": "refine",
  "request": {
    "_candidate_id": "f70e457f-7ad2-4ff4-824f-5f10bf50902e",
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
        "code": "review_ambiguous",
        "entity": "q-a-5",
        "path": [
          "questions",
          "q-a-5",
          "options",
          "b"
        ],
        "observed": {
          "explanation": "Options a and b are both defensible.",
          "alternative": {
            "option": "option-f40f437934f69df7d6ce2c522238e611",
            "support": "supported",
            "defensible": true,
            "partially_correct": true,
            "ambiguous": true,
            "explanation": "Option b expresses a competing reading of the same criterion."
          }
        },
        "category": "educational",
        "severity": "blocking",
        "expected": "Revise the item so only one answer is defensible.",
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
          "question_prompt": "What site-63789530 detail appears at number 5?",
          "paragraphs": [
            {
              "ref": "e",
              "text": "The register lists site-63789530-04. 3376212: Before the holidays, the committee asked residents to write one observation on a postcard. 7688375: People agreed to keep detailed records and come back before the end of the month. 1205539: One director worried that changing the entrance would make the building harder to find. 4210738: Several neighbours hoped to share the equipment, although the old timetable made that hard. 4710908 7344909 1610085 3512228 3269216 9063197 4838483 2805703 6320616 8482463"
            },
            {
              "ref": "g",
              "text": "The register lists site-63789530-06. 5166175: Several neighbours hoped to share the equipment, although the old timetable made that hard. 5343239: The manager cancelled the appointment and put the newspapers back on their original shelf. 2480242: The group met without a formal chair, since nobody had offered to lead the discussion. 4772646: At first, the application arrived in a sealed envelope that someone left by the main door. 1702758 7439771 6147259 4665554 2450182 2704473 7941529 5210328"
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
        "question_id": "unit-854c4f81e8ee0cb378d79ce535d4ef76",
        "slot_id": "q-a-5",
        "family": "MULTIPLE_CHOICE",
        "competency": "R01",
        "difficulty": "B1",
        "defective_field": [
          "options",
          "b"
        ],
        "reviewer_explanation": "Options a and b are both defensible.",
        "supporting_evidence": {
          "author": {
            "kind": "text",
            "anchors": [
              {
                "paragraph": "e",
                "text": "site-63789530-04"
              },
              {
                "paragraph": "g",
                "text": "The register lists site-63789530-06"
              }
            ],
            "sentence_ids": []
          },
          "independent": []
        },
        "repair_action": "replace_distractor",
        "editable_fields": [
          [
            "options",
            "b"
          ]
        ],
        "repair_scope": [
          "q-a-5"
        ]
      },
      {
        "stage": "review",
        "code": "review_ambiguity",
        "entity": "q-a-5",
        "path": [
          "questions",
          "q-a-5",
          "options",
          "b"
        ],
        "observed": {
          "reason": "Option b is a second answer to the existing stem.",
          "affected_ids": [
            "unit-854c4f81e8ee0cb378d79ce535d4ef76"
          ],
          "affected_slots": [
            "q-a-5"
          ],
          "evidence_identifiers": [],
          "relationship": null
        },
        "category": "educational",
        "severity": "blocking",
        "expected": "Revise the question so only one answer is defensible.",
        "required_correction": "Revise the question so only one answer is defensible.",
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
          "question_prompt": "What site-63789530 detail appears at number 5?",
          "paragraphs": [
            {
              "ref": "e",
              "text": "The register lists site-63789530-04. 3376212: Before the holidays, the committee asked residents to write one observation on a postcard. 7688375: People agreed to keep detailed records and come back before the end of the month. 1205539: One director worried that changing the entrance would make the building harder to find. 4210738: Several neighbours hoped to share the equipment, although the old timetable made that hard. 4710908 7344909 1610085 3512228 3269216 9063197 4838483 2805703 6320616 8482463"
            },
            {
              "ref": "g",
              "text": "The register lists site-63789530-06. 5166175: Several neighbours hoped to share the equipment, although the old timetable made that hard. 5343239: The manager cancelled the appointment and put the newspapers back on their original shelf. 2480242: The group met without a formal chair, since nobody had offered to lead the discussion. 4772646: At first, the application arrived in a sealed envelope that someone left by the main door. 1702758 7439771 6147259 4665554 2450182 2704473 7941529 5210328"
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
        "question_id": "unit-854c4f81e8ee0cb378d79ce535d4ef76",
        "slot_id": "q-a-5",
        "family": "MULTIPLE_CHOICE",
        "competency": "R01",
        "difficulty": "B1",
        "defective_field": [
          "options",
          "b"
        ],
        "reviewer_explanation": "Option b is a second answer to the existing stem.",
        "supporting_evidence": {
          "author": {
            "kind": "text",
            "anchors": [
              {
                "paragraph": "e",
                "text": "site-63789530-04"
              },
              {
                "paragraph": "g",
                "text": "The register lists site-63789530-06"
              }
            ],
            "sentence_ids": []
          },
          "independent": []
        },
        "repair_action": "replace_distractor",
        "editable_fields": [
          [
            "options",
            "b"
          ]
        ],
        "repair_scope": [
          "q-a-5"
        ]
      },
      {
        "stage": "review",
        "code": "review_distractors",
        "entity": "q-a-5",
        "path": [
          "questions",
          "q-a-5",
          "options",
          "b"
        ],
        "observed": {
          "reason": "One option is defensible.",
          "affected_ids": [
            "unit-854c4f81e8ee0cb378d79ce535d4ef76"
          ],
          "affected_slots": [
            "q-a-5"
          ],
          "evidence_identifiers": [],
          "relationship": null
        },
        "category": "educational",
        "severity": "major",
        "expected": "Replace weak alternatives with plausible but unsupported readings.",
        "required_correction": "Replace weak alternatives with plausible but unsupported readings.",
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
          "question_prompt": "What site-63789530 detail appears at number 5?",
          "paragraphs": [
            {
              "ref": "e",
              "text": "The register lists site-63789530-04. 3376212: Before the holidays, the committee asked residents to write one observation on a postcard. 7688375: People agreed to keep detailed records and come back before the end of the month. 1205539: One director worried that changing the entrance would make the building harder to find. 4210738: Several neighbours hoped to share the equipment, although the old timetable made that hard. 4710908 7344909 1610085 3512228 3269216 9063197 4838483 2805703 6320616 8482463"
            },
            {
              "ref": "g",
              "text": "The register lists site-63789530-06. 5166175: Several neighbours hoped to share the equipment, although the old timetable made that hard. 5343239: The manager cancelled the appointment and put the newspapers back on their original shelf. 2480242: The group met without a formal chair, since nobody had offered to lead the discussion. 4772646: At first, the application arrived in a sealed envelope that someone left by the main door. 1702758 7439771 6147259 4665554 2450182 2704473 7941529 5210328"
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
        "question_id": "unit-854c4f81e8ee0cb378d79ce535d4ef76",
        "slot_id": "q-a-5",
        "family": "MULTIPLE_CHOICE",
        "competency": "R01",
        "difficulty": "B1",
        "defective_field": [
          "options",
          "b"
        ],
        "reviewer_explanation": "One option is defensible.",
        "supporting_evidence": {
          "author": {
            "kind": "text",
            "anchors": [
              {
                "paragraph": "e",
                "text": "site-63789530-04"
              },
              {
                "paragraph": "g",
                "text": "The register lists site-63789530-06"
              }
            ],
            "sentence_ids": []
          },
          "independent": []
        },
        "repair_action": "replace_distractor",
        "editable_fields": [
          [
            "options",
            "b"
          ]
        ],
        "repair_scope": [
          "q-a-5"
        ]
      }
    ],
    "previous_draft": {
      "passages": [
        {
          "slot": "passage-a",
          "title": "site-63789530",
          "paragraphs": [
            {
              "ref": "a",
              "text": "The register lists site-63789530-00, site-63789530-01, site-63789530-09. 9481180: The new assistant was patient with callers and always let them explain what had happened. 5890969: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9485066: Once the shelves were empty, people brought the books down to the tram stop together. 2203886: Once the shelves were empty, people brought the books down to the tram stop together. 7307560 4912349 6112463 8713716 216926 2822669"
            },
            {
              "ref": "b",
              "text": "The register lists site-63789530-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 7586165: When the rain stopped, the younger volunteers carried every box back inside. 1329109: A month earlier, these changes would have seemed impossible to everyone in the room. 4195447: Several neighbours hoped to share the equipment, although the old timetable made that hard. 351612 5718323 4565814 2039488 2409622 9659307 3162334 1937006 9739127 2715636 7001914 8090849 8947040"
            },
            {
              "ref": "c",
              "text": "The register lists site-63789530-02. 8728034: The manager cancelled the appointment and put the newspapers back on their original shelf. 8218118: Once the shelves were empty, people brought the books down to the tram stop together. 7075324: A month earlier, these changes would have seemed impossible to everyone in the room. 4925772: Older visitors wanted a bench beside the water so they could rest during the walk. 9730270 2188166 9270976 5223515 2641041 1706134 4944751 991492 9519663"
            },
            {
              "ref": "d",
              "text": "The register lists site-63789530-03. 8759344: Older visitors wanted a bench beside the water so they could rest during the walk. 3768392: One director worried that changing the entrance would make the building harder to find. 8895877: The group met without a formal chair, since nobody had offered to lead the discussion. 2240361: The new assistant was patient with callers and always let them explain what had happened. 3064252 8339364 8548979 5759721 942817 6791071 9694543 1539823"
            },
            {
              "ref": "e",
              "text": "The register lists site-63789530-04. 3376212: Before the holidays, the committee asked residents to write one observation on a postcard. 7688375: People agreed to keep detailed records and come back before the end of the month. 1205539: One director worried that changing the entrance would make the building harder to find. 4210738: Several neighbours hoped to share the equipment, although the old timetable made that hard. 4710908 7344909 1610085 3512228 3269216 9063197 4838483 2805703 6320616 8482463"
            },
            {
              "ref": "f",
              "text": "The register lists site-63789530-05. 138660: People agreed to keep detailed records and come back before the end of the month. 5359196: The group met without a formal chair, since nobody had offered to lead the discussion. 1176905: Several neighbours hoped to share the equipment, although the old timetable made that hard. 8423073: Older visitors wanted a bench beside the water so they could rest during the walk. 1770007 7016581 9441999 1146307 855808 2863355 6486609 7993521"
            },
            {
              "ref": "g",
              "text": "The register lists site-63789530-06. 5166175: Several neighbours hoped to share the equipment, although the old timetable made that hard. 5343239: The manager cancelled the appointment and put the newspapers back on their original shelf. 2480242: The group met without a formal chair, since nobody had offered to lead the discussion. 4772646: At first, the application arrived in a sealed envelope that someone left by the main door. 1702758 7439771 6147259 4665554 2450182 2704473 7941529 5210328"
            },
            {
              "ref": "h",
              "text": "The register lists site-63789530-07. 3904088: The manager cancelled the appointment and put the newspapers back on their original shelf. 4223724: One director worried that changing the entrance would make the building harder to find. 7100868: A month earlier, these changes would have seemed impossible to everyone in the room. 9368584: People agreed to keep detailed records and come back before the end of the month. 1985667 9665085 5320063 5873785 322240 6683265 9831783 3701826 8817890 1587650"
            },
            {
              "ref": "i",
              "text": "The register lists site-63789530-08. 9421090: Before the holidays, the committee asked residents to write one observation on a postcard. 1454633: Before the holidays, the committee asked residents to write one observation on a postcard. 8266828: Several neighbours hoped to share the equipment, although the old timetable made that hard. 8286202: People agreed to keep detailed records and come back before the end of the month. 8564677 2904383 4577650 8284395 8333923 4866276 2166972 4174892 3875838 3849507"
            }
          ],
          "groups": []
        }
      ],
      "questions": [
        {
          "slot": "q-a-5",
          "prompt": "What site-63789530 detail appears at number 5?",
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
                "text": "site-63789530-04"
              },
              {
                "paragraph": "g",
                "text": "The register lists site-63789530-06"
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
    "slot_feasibility": [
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
        "text": "[a1] The register lists site-63789530-00, site-63789530-01, site-63789530-09. [a2] 9481180: The new assistant was patient with callers and always let them explain what had happened. [a3] 5890969: Several neighbours hoped to share the equipment, although the old timetable made that hard. [a4] 9485066: Once the shelves were empty, people brought the books down to the tram stop together. [a5] 2203886: Once the shelves were empty, people brought the books down to the tram stop together. [a6] 7307560 4912349 6112463 8713716 216926 2822669"
      },
      {
        "ref": "b",
        "text": "[b1] The register lists site-63789530-03. [b2] It is open. [b3] The cabinet and the ledger are locked, and the noticeboard is covered. [b4] 7586165: When the rain stopped, the younger volunteers carried every box back inside. [b5] 1329109: A month earlier, these changes would have seemed impossible to everyone in the room. [b6] 4195447: Several neighbours hoped to share the equipment, although the old timetable made that hard. [b7] 351612 5718323 4565814 2039488 2409622 9659307 3162334 1937006 9739127 2715636 7001914 8090849 8947040"
      },
      {
        "ref": "c",
        "text": "[c1] The register lists site-63789530-02. [c2] 8728034: The manager cancelled the appointment and put the newspapers back on their original shelf. [c3] 8218118: Once the shelves were empty, people brought the books down to the tram stop together. [c4] 7075324: A month earlier, these changes would have seemed impossible to everyone in the room. [c5] 4925772: Older visitors wanted a bench beside the water so they could rest during the walk. [c6] 9730270 2188166 9270976 5223515 2641041 1706134 4944751 991492 9519663"
      },
      {
        "ref": "d",
        "text": "[d1] The register lists site-63789530-03. [d2] 8759344: Older visitors wanted a bench beside the water so they could rest during the walk. [d3] 3768392: One director worried that changing the entrance would make the building harder to find. [d4] 8895877: The group met without a formal chair, since nobody had offered to lead the discussion. [d5] 2240361: The new assistant was patient with callers and always let them explain what had happened. [d6] 3064252 8339364 8548979 5759721 942817 6791071 9694543 1539823"
      },
      {
        "ref": "e",
        "text": "[e1] The register lists site-63789530-04. [e2] 3376212: Before the holidays, the committee asked residents to write one observation on a postcard. [e3] 7688375: People agreed to keep detailed records and come back before the end of the month. [e4] 1205539: One director worried that changing the entrance would make the building harder to find. [e5] 4210738: Several neighbours hoped to share the equipment, although the old timetable made that hard. [e6] 4710908 7344909 1610085 3512228 3269216 9063197 4838483 2805703 6320616 8482463"
      },
      {
        "ref": "f",
        "text": "[f1] The register lists site-63789530-05. [f2] 138660: People agreed to keep detailed records and come back before the end of the month. [f3] 5359196: The group met without a formal chair, since nobody had offered to lead the discussion. [f4] 1176905: Several neighbours hoped to share the equipment, although the old timetable made that hard. [f5] 8423073: Older visitors wanted a bench beside the water so they could rest during the walk. [f6] 1770007 7016581 9441999 1146307 855808 2863355 6486609 7993521"
      },
      {
        "ref": "g",
        "text": "[g1] The register lists site-63789530-06. [g2] 5166175: Several neighbours hoped to share the equipment, although the old timetable made that hard. [g3] 5343239: The manager cancelled the appointment and put the newspapers back on their original shelf. [g4] 2480242: The group met without a formal chair, since nobody had offered to lead the discussion. [g5] 4772646: At first, the application arrived in a sealed envelope that someone left by the main door. [g6] 1702758 7439771 6147259 4665554 2450182 2704473 7941529 5210328"
      },
      {
        "ref": "h",
        "text": "[h1] The register lists site-63789530-07. [h2] 3904088: The manager cancelled the appointment and put the newspapers back on their original shelf. [h3] 4223724: One director worried that changing the entrance would make the building harder to find. [h4] 7100868: A month earlier, these changes would have seemed impossible to everyone in the room. [h5] 9368584: People agreed to keep detailed records and come back before the end of the month. [h6] 1985667 9665085 5320063 5873785 322240 6683265 9831783 3701826 8817890 1587650"
      },
      {
        "ref": "i",
        "text": "[i1] The register lists site-63789530-08. [i2] 9421090: Before the holidays, the committee asked residents to write one observation on a postcard. [i3] 1454633: Before the holidays, the committee asked residents to write one observation on a postcard. [i4] 8266828: Several neighbours hoped to share the equipment, although the old timetable made that hard. [i5] 8286202: People agreed to keep detailed records and come back before the end of the month. [i6] 8564677 2904383 4577650 8284395 8333923 4866276 2166972 4174892 3875838 3849507"
      }
    ],
    "passage_version": "e3aa4844ddb098a3eebc649df905053e73e2e959b46c0cb0eb52c051247f0cfd",
    "sentence_index_version": "sentence-index-1",
    "sentence_index": [
      {
        "id": "a1",
        "paragraph": "a",
        "start": 0,
        "end": 72,
        "text": "The register lists site-63789530-00, site-63789530-01, site-63789530-09."
      },
      {
        "id": "a2",
        "paragraph": "a",
        "start": 73,
        "end": 171,
        "text": "9481180: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "a3",
        "paragraph": "a",
        "start": 172,
        "end": 272,
        "text": "5890969: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "a4",
        "paragraph": "a",
        "start": 273,
        "end": 367,
        "text": "9485066: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "a5",
        "paragraph": "a",
        "start": 368,
        "end": 462,
        "text": "2203886: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "a6",
        "paragraph": "a",
        "start": 463,
        "end": 509,
        "text": "7307560 4912349 6112463 8713716 216926 2822669"
      },
      {
        "id": "b1",
        "paragraph": "b",
        "start": 0,
        "end": 36,
        "text": "The register lists site-63789530-03."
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
        "end": 205,
        "text": "7586165: When the rain stopped, the younger volunteers carried every box back inside."
      },
      {
        "id": "b5",
        "paragraph": "b",
        "start": 206,
        "end": 299,
        "text": "1329109: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "b6",
        "paragraph": "b",
        "start": 300,
        "end": 400,
        "text": "4195447: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "b7",
        "paragraph": "b",
        "start": 401,
        "end": 503,
        "text": "351612 5718323 4565814 2039488 2409622 9659307 3162334 1937006 9739127 2715636 7001914 8090849 8947040"
      },
      {
        "id": "c1",
        "paragraph": "c",
        "start": 0,
        "end": 36,
        "text": "The register lists site-63789530-02."
      },
      {
        "id": "c2",
        "paragraph": "c",
        "start": 37,
        "end": 136,
        "text": "8728034: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "c3",
        "paragraph": "c",
        "start": 137,
        "end": 231,
        "text": "8218118: Once the shelves were empty, people brought the books down to the tram stop together."
      },
      {
        "id": "c4",
        "paragraph": "c",
        "start": 232,
        "end": 325,
        "text": "7075324: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "c5",
        "paragraph": "c",
        "start": 326,
        "end": 417,
        "text": "4925772: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "c6",
        "paragraph": "c",
        "start": 418,
        "end": 488,
        "text": "9730270 2188166 9270976 5223515 2641041 1706134 4944751 991492 9519663"
      },
      {
        "id": "d1",
        "paragraph": "d",
        "start": 0,
        "end": 36,
        "text": "The register lists site-63789530-03."
      },
      {
        "id": "d2",
        "paragraph": "d",
        "start": 37,
        "end": 128,
        "text": "8759344: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "d3",
        "paragraph": "d",
        "start": 129,
        "end": 225,
        "text": "3768392: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "d4",
        "paragraph": "d",
        "start": 226,
        "end": 321,
        "text": "8895877: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "d5",
        "paragraph": "d",
        "start": 322,
        "end": 420,
        "text": "2240361: The new assistant was patient with callers and always let them explain what had happened."
      },
      {
        "id": "d6",
        "paragraph": "d",
        "start": 421,
        "end": 483,
        "text": "3064252 8339364 8548979 5759721 942817 6791071 9694543 1539823"
      },
      {
        "id": "e1",
        "paragraph": "e",
        "start": 0,
        "end": 36,
        "text": "The register lists site-63789530-04."
      },
      {
        "id": "e2",
        "paragraph": "e",
        "start": 37,
        "end": 136,
        "text": "3376212: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "e3",
        "paragraph": "e",
        "start": 137,
        "end": 227,
        "text": "7688375: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "e4",
        "paragraph": "e",
        "start": 228,
        "end": 324,
        "text": "1205539: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "e5",
        "paragraph": "e",
        "start": 325,
        "end": 425,
        "text": "4210738: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "e6",
        "paragraph": "e",
        "start": 426,
        "end": 505,
        "text": "4710908 7344909 1610085 3512228 3269216 9063197 4838483 2805703 6320616 8482463"
      },
      {
        "id": "f1",
        "paragraph": "f",
        "start": 0,
        "end": 36,
        "text": "The register lists site-63789530-05."
      },
      {
        "id": "f2",
        "paragraph": "f",
        "start": 37,
        "end": 126,
        "text": "138660: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "f3",
        "paragraph": "f",
        "start": 127,
        "end": 222,
        "text": "5359196: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "f4",
        "paragraph": "f",
        "start": 223,
        "end": 323,
        "text": "1176905: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "f5",
        "paragraph": "f",
        "start": 324,
        "end": 415,
        "text": "8423073: Older visitors wanted a bench beside the water so they could rest during the walk."
      },
      {
        "id": "f6",
        "paragraph": "f",
        "start": 416,
        "end": 478,
        "text": "1770007 7016581 9441999 1146307 855808 2863355 6486609 7993521"
      },
      {
        "id": "g1",
        "paragraph": "g",
        "start": 0,
        "end": 36,
        "text": "The register lists site-63789530-06."
      },
      {
        "id": "g2",
        "paragraph": "g",
        "start": 37,
        "end": 137,
        "text": "5166175: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "g3",
        "paragraph": "g",
        "start": 138,
        "end": 237,
        "text": "5343239: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "g4",
        "paragraph": "g",
        "start": 238,
        "end": 333,
        "text": "2480242: The group met without a formal chair, since nobody had offered to lead the discussion."
      },
      {
        "id": "g5",
        "paragraph": "g",
        "start": 334,
        "end": 433,
        "text": "4772646: At first, the application arrived in a sealed envelope that someone left by the main door."
      },
      {
        "id": "g6",
        "paragraph": "g",
        "start": 434,
        "end": 497,
        "text": "1702758 7439771 6147259 4665554 2450182 2704473 7941529 5210328"
      },
      {
        "id": "h1",
        "paragraph": "h",
        "start": 0,
        "end": 36,
        "text": "The register lists site-63789530-07."
      },
      {
        "id": "h2",
        "paragraph": "h",
        "start": 37,
        "end": 136,
        "text": "3904088: The manager cancelled the appointment and put the newspapers back on their original shelf."
      },
      {
        "id": "h3",
        "paragraph": "h",
        "start": 137,
        "end": 233,
        "text": "4223724: One director worried that changing the entrance would make the building harder to find."
      },
      {
        "id": "h4",
        "paragraph": "h",
        "start": 234,
        "end": 327,
        "text": "7100868: A month earlier, these changes would have seemed impossible to everyone in the room."
      },
      {
        "id": "h5",
        "paragraph": "h",
        "start": 328,
        "end": 418,
        "text": "9368584: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "h6",
        "paragraph": "h",
        "start": 419,
        "end": 497,
        "text": "1985667 9665085 5320063 5873785 322240 6683265 9831783 3701826 8817890 1587650"
      },
      {
        "id": "i1",
        "paragraph": "i",
        "start": 0,
        "end": 36,
        "text": "The register lists site-63789530-08."
      },
      {
        "id": "i2",
        "paragraph": "i",
        "start": 37,
        "end": 136,
        "text": "9421090: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "i3",
        "paragraph": "i",
        "start": 137,
        "end": 236,
        "text": "1454633: Before the holidays, the committee asked residents to write one observation on a postcard."
      },
      {
        "id": "i4",
        "paragraph": "i",
        "start": 237,
        "end": 337,
        "text": "8266828: Several neighbours hoped to share the equipment, although the old timetable made that hard."
      },
      {
        "id": "i5",
        "paragraph": "i",
        "start": 338,
        "end": 428,
        "text": "8286202: People agreed to keep detailed records and come back before the end of the month."
      },
      {
        "id": "i6",
        "paragraph": "i",
        "start": 429,
        "end": 508,
        "text": "8564677 2904383 4577650 8284395 8333923 4866276 2166972 4174892 3875838 3849507"
      }
    ]
  }
}
```

### 2026-12-28 19:55:54 +0330 · refine · decoded-response

[Event 38](events/000038-20261228-195554+0330-refine-decoded-response.json)

```
{
  "questions": {
    "q-a-5": {
      "slot": "q-a-5",
      "prompt": "What site-63789530 detail appears at number 5?",
      "justification": "Fixture",
      "family": "MULTIPLE_CHOICE",
      "options": [
        {
          "ref": "a",
          "text": "Option a"
        },
        {
          "ref": "b",
          "text": "A new plausible alternative."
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
            "text": "site-63789530-04"
          },
          {
            "paragraph": "g",
            "text": "The register lists site-63789530-06"
          }
        ],
        "sentence_ids": []
      }
    }
  }
}
```

### 2026-12-28 19:55:54 +0330 · refine · validated-response

[Event 39](events/000039-20261228-195554+0330-refine-validated-response.json)

```
{
  "passages": [
    {
      "slot": "passage-a",
      "title": "site-63789530",
      "paragraphs": [
        {
          "ref": "a",
          "text": "The register lists site-63789530-00, site-63789530-01, site-63789530-09. 9481180: The new assistant was patient with callers and always let them explain what had happened. 5890969: Several neighbours hoped to share the equipment, although the old timetable made that hard. 9485066: Once the shelves were empty, people brought the books down to the tram stop together. 2203886: Once the shelves were empty, people brought the books down to the tram stop together. 7307560 4912349 6112463 8713716 216926 2822669"
        },
        {
          "ref": "b",
          "text": "The register lists site-63789530-03. It is open. The cabinet and the ledger are locked, and the noticeboard is covered. 7586165: When the rain stopped, the younger volunteers carried every box back inside. 1329109: A month earlier, these changes would have seemed impossible to everyone in the room. 4195447: Several neighbours hoped to share the equipment, although the old timetable made that hard. 351612 5718323 4565814 2039488 2409622 9659307 3162334 1937006 9739127 2715636 7001914 8090849 8947040"
        },
        {
          "ref": "c",
          "text": "The register lists site-63789530-02. 8728034: The manager cancelled the appointment and put the newspapers back on their original shelf. 8218118: Once the shelves were empty, people brought the books down to the tram stop together. 7075324: A month earlier, these changes would have seemed impossible to everyone in the room. 4925772: Older visitors wanted a bench beside the water so they could rest during the walk. 9730270 2188166 9270976 5223515 2641041 1706134 4944751 991492 9519663"
        },
        {
          "ref": "d",
          "text": "The register lists site-63789530-03. 8759344: Older visitors wanted a bench beside the water so they could rest during the walk. 3768392: One director worried that changing the entrance would make the building harder to find. 8895877: The group met without a formal chair, since nobody had offered to lead the discussion. 2240361: The new assistant was patient with callers and always let them explain what had happened. 3064252 8339364 8548979 5759721 942817 6791071 9694543 1539823"
        },
        {
          "ref": "e",
          "text": "The register lists site-63789530-04. 3376212: Before the holidays, the committee asked residents to write one observation on a postcard. 7688375: People agreed to keep detailed records and come back before the end of the month. 1205539: One director worried that changing the entrance would make the building harder to find. 4210738: Several neighbours hoped to share the equipment, although the old timetable made that hard. 4710908 7344909 1610085 3512228 3269216 9063197 4838483 2805703 6320616 8482463"
        },
        {
          "ref": "f",
          "text": "The register lists site-63789530-05. 138660: People agreed to keep detailed records and come back before the end of the month. 5359196: The group met without a formal chair, since nobody had offered to lead the discussion. 1176905: Several neighbours hoped to share the equipment, although the old timetable made that hard. 8423073: Older visitors wanted a bench beside the water so they could rest during the walk. 1770007 7016581 9441999 1146307 855808 2863355 6486609 7993521"
        },
        {
          "ref": "g",
          "text": "The register lists site-63789530-06. 5166175: Several neighbours hoped to share the equipment, although the old timetable made that hard. 5343239: The manager cancelled the appointment and put the newspapers back on their original shelf. 2480242: The group met without a formal chair, since nobody had offered to lead the discussion. 4772646: At first, the application arrived in a sealed envelope that someone left by the main door. 1702758 7439771 6147259 4665554 2450182 2704473 7941529 5210328"
        },
        {
          "ref": "h",
          "text": "The register lists site-63789530-07. 3904088: The manager cancelled the appointment and put the newspapers back on their original shelf. 4223724: One director worried that changing the entrance would make the building harder to find. 7100868: A month earlier, these changes would have seemed impossible to everyone in the room. 9368584: People agreed to keep detailed records and come back before the end of the month. 1985667 9665085 5320063 5873785 322240 6683265 9831783 3701826 8817890 1587650"
        },
        {
          "ref": "i",
          "text": "The register lists site-63789530-08. 9421090: Before the holidays, the committee asked residents to write one observation on a postcard. 1454633: Before the holidays, the committee asked residents to write one observation on a postcard. 8266828: Several neighbours hoped to share the equipment, although the old timetable made that hard. 8286202: People agreed to keep detailed records and come back before the end of the month. 8564677 2904383 4577650 8284395 8333923 4866276 2166972 4174892 3875838 3849507"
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
      "prompt": "What site-63789530 detail appears at number 1?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-63789530-00"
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
            "text": "site-63789530-00"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-2",
      "prompt": "What site-63789530 detail appears at number 2?",
      "justification": "Fixture",
      "family": "SHORT_ANSWER",
      "answer": [
        "site-63789530-01"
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
            "text": "site-63789530-01"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-3",
      "prompt": "What site-63789530 detail appears at number 3?",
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
            "text": "site-63789530-02"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-4",
      "prompt": "What site-63789530 detail appears at number 4?",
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
      "prompt": "What site-63789530 detail appears at number 5?",
      "justification": "Fixture",
      "family": "MULTIPLE_CHOICE",
      "options": [
        {
          "ref": "a",
          "text": "Option a"
        },
        {
          "ref": "b",
          "text": "A new plausible alternative."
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
            "text": "site-63789530-04"
          },
          {
            "paragraph": "g",
            "text": "The register lists site-63789530-06"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-6",
      "prompt": "What site-63789530 detail appears at number 6?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-e",
      "answer": "b",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "f",
            "text": "site-63789530-05"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-7",
      "prompt": "What site-63789530 detail appears at number 7?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-e",
      "answer": "c",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "g",
            "text": "site-63789530-06"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-8",
      "prompt": "What site-63789530 detail appears at number 8?",
      "justification": "Fixture",
      "family": "MATCHING_SENTENCE_ENDINGS",
      "group": "g-e",
      "answer": "d",
      "evidence": {
        "kind": "text",
        "anchors": [
          {
            "paragraph": "h",
            "text": "site-63789530-07"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-9",
      "prompt": "What site-63789530 detail appears at number 9?",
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
            "text": "site-63789530-08"
          }
        ],
        "sentence_ids": []
      }
    },
    {
      "slot": "q-a-10",
      "prompt": "What site-63789530 detail appears at number 10?",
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
            "text": "site-63789530-09"
          },
          {
            "paragraph": "c",
            "text": "The register lists site-63789530-02"
          }
        ],
        "sentence_ids": []
      }
    }
  ],
  "rationale": "Offline fixture"
}
```

### 2026-12-28 19:55:54 +0330 · refine · refinement-validated

[Event 42](events/000042-20261228-195554+0330-refine-refinement-validated.json)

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
        "prompt": "What site-63789530 detail appears at number 5?",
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
              "text": "site-63789530-04"
            },
            {
              "paragraph": "g",
              "text": "The register lists site-63789530-06"
            }
          ],
          "sentence_ids": []
        }
      },
      "after": {
        "slot": "q-a-5",
        "prompt": "What site-63789530 detail appears at number 5?",
        "justification": "Fixture",
        "family": "MULTIPLE_CHOICE",
        "options": [
          {
            "ref": "a",
            "text": "Option a"
          },
          {
            "ref": "b",
            "text": "A new plausible alternative."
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
              "text": "site-63789530-04"
            },
            {
              "paragraph": "g",
              "text": "The register lists site-63789530-06"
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
  "frozen_passage_fingerprint": "7641b1bcdef1b1419230f74a5bb4af248c556dcbbfe039ab9c45538a93873dfd",
  "requires_fresh_review": true
}
```

### 2026-12-28 19:55:54 +0330 · refine · fresh-review-decision

[Event 51](events/000051-20261228-195554+0330-refine-fresh-review-decision.json)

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
  "completed": "2026-12-28 19:55:54 +0330",
  "last_completed_stage": "approval",
  "final_rejection_reason": "Not available",
  "retry_number": 0,
  "recovery_count": 0,
  "inference_operations_started": 7,
  "reason": null,
  "chain_operations": 7,
  "elapsed_ms": 2445,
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
